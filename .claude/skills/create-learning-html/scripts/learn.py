#!/usr/bin/env python3
"""Render lessons and build the learning hub. Python 3.9+, standard library only.

  learn.py check  git/rebase/lesson.md   validate without writing
  learn.py render git/rebase/lesson.md   write index.html next to it
  learn.py build                         render every lesson, then write the hub to index.html
  learn.py site                          build, then copy what gets published to _site/
  learn.py list                          folders and pages
"""
import argparse
import base64
import html
import json
import os
import re
import shutil
import sys
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

import diagrams
from diagrams import need

SKILL = Path(__file__).resolve().parents[1]
REPO = SKILL.parents[2]
esc = html.escape

KIND = {'video': 'Video', 'wwdc': 'WWDC', 'course': 'Course', 'article': 'Article', 'book': 'Book',
        'docs': 'Docs', 'practice': 'Hands-on', 'note': 'Today I learned'}
LEVELS = ('Beginner', 'Intermediate', 'Advanced')
SECTIONS = {  # heading: (anchor, short label, required)
    'The big idea': ('idea', 'Idea', True),
    'How it works': ('how', 'How', True),
    'Code walkthrough': ('code', 'Code', False),
    'In practice': ('practice', 'Practice', False),
    'Watch out': ('watch', 'Watch out', False),
    'Check yourself': ('check', 'Check', False),
    'Keep this': ('keep', 'Keep', True),
}
FIELDS = ('Summary', 'Source', 'Kind', 'Learned', 'Level', 'Tags', 'Series', 'Part', 'Tab', 'Lectures')
SECRET = r'(?i)Bearer\s+[\w.~-]{20,}|\bgh[pousr]_\w{30,}|\bsk-[\w-]{20,}|\bAKIA[0-9A-Z]{16}\b|-----BEGIN [A-Z ]*PRIVATE KEY'


def inline(text):
    out, pos = [], 0
    for m in re.finditer(r'`([^`]+)`|\*\*(.+?)\*\*|(?<![\w*])\*([^*\s][^*]*)\*(?![\w*])|\[([^\]]+)\]\((https?://[^\s)]+|#[\w-]+)\)', text):
        out.append(esc(text[pos:m.start()]))
        if m[1]:
            out.append(f'<code>{esc(m[1])}</code>')
        elif m[2]:
            out.append(f'<strong>{inline(m[2])}</strong>')
        elif m[3]:
            out.append(f'<em>{inline(m[3])}</em>')
        else:
            away = '' if m[5].startswith('#') else ' target="_blank" rel="noopener noreferrer"'
            out.append(f'<a href="{esc(m[5])}"{away}>{esc(m[4])}</a>')
        pos = m.end()
    return ''.join(out) + esc(text[pos:])


diagrams.INLINE = inline

WORDS = ('actor any as async await break case catch class const continue def default defer do elif else enum export extends '
         'extension false final finally fn for from func function guard if import in init interface internal is lambda let match '
         'mutating new nil none None not null open or and override package pass private protocol public raise return self Self '
         'some static struct super switch then done fi esac throw throws true True False try type typealias var void where while with yield '
         'SELECT FROM WHERE JOIN INSERT UPDATE DELETE').split()


def highlight(code, lang):
    hash_comment = lang in ('python', 'py', 'bash', 'sh', 'zsh', 'yaml', 'yml', 'ruby', 'toml', 'dockerfile')
    if lang in ('text', 'output', 'diff', 'markdown', 'md', 'html', 'xml'):
        return esc(code)
    comment = r'(?<!\S)#[^\n]*' if hash_comment else r'(?<!:)//[^\n]*|/\*.*?\*/|(?<!\S)--\s[^\n]*'
    # Triple quotes first, so a docstring is one string instead of three.
    token = re.compile(rf'(?P<c>{comment})|(?P<s>"""[\s\S]*?"""|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|`[^`\n]*`)'
                       rf'|(?P<n>\b\d[\d_.]*\b)|(?P<k>(?<!\w)[@#]\w+|\b(?:{"|".join(WORDS)})\b)', re.S)
    out, pos = [], 0
    for m in token.finditer(code):
        out += [esc(code[pos:m.start()]), f'<i class="{m.lastgroup}">{esc(m[0])}</i>']
        pos = m.end()
    return ''.join(out) + esc(code[pos:])


def quiz(lines):
    """`Question | answer` per line."""
    need(len(lines) >= 3, 'Ask at least three questions')
    cards = []
    for line in lines:
        q, sep, a = line.partition(' | ')
        need(q.strip() and sep and a.strip(), 'Each quiz line is `Question | answer`')
        cards.append(f'<details><summary><span>{inline(q.strip())}</span></summary><p>{inline(a.strip())}</p></details>')
    return f'<div class="quiz">{"".join(cards)}</div>'


def lecture_map(lines):
    rows, ids = [], []
    for line in lines:
        fields = [v.strip() for v in line.split(' | ', 3)]
        need(len(fields) in (3, 4) and all(fields) and re.fullmatch(r'[0-9]+', fields[0])
             and fields[1] in ('Video', 'Reading'), 'Use number | Video or Reading | topic | optional takeaway')
        number, kind, topic = fields[:3]
        ids.append(int(number))
        note = inline(fields[3]) if len(fields) == 4 else ''
        rows.append(f'<p data-lecture="{ids[-1]}"><strong>{ids[-1]} · {kind} · {inline(topic)}</strong>{note}</p>')
    ranges = []
    for n in sorted(ids):
        if ranges and ranges[-1][1] == n - 1:
            ranges[-1][1] = n
        else:
            ranges.append([n, n])
    span = ', '.join(str(a) if a == b else f'{a}–{b}' for a, b in ranges)
    settings = ''
    if any('https://www.udemy.com/course/' in line for line in lines):
        settings = ('<div class="udemy-settings"><label>Udemy site <input value="www.udemy.com" '
                    'autocomplete="off" spellcheck="false"></label><button type="button">Update links</button>'
                    '<small role="status">For Udemy Business, enter your organization’s site here. '
                    'Clear the field to restore www.udemy.com.</small></div>')
    return (f'<details class="lectures"><summary>Source lectures · {span}</summary>'
            f'{settings}{"".join(rows)}</details>')


def check_lectures(span, content):
    ids = [int(n) for n in re.findall(r'<p data-lecture="([0-9]+)">', content)]
    if not ids and span is None:
        return
    match = re.fullmatch(r'([0-9]+)-([0-9]+)', span or '')
    need(match, 'Give the lecture range in the header, e.g. Lectures: 26-65')
    first, last = map(int, match.groups())
    need(first <= last and len(set(ids)) == len(ids) == last - first + 1
         and min(ids) == first and max(ids) == last, f'Include each lecture in {span} exactly once')


def fence(info, body, count):
    lang, _, label = info.partition(' ')
    need(re.fullmatch(r'[\w+-]+', lang) and body.strip(), 'Give every fence a language and content')
    lines = [l for l in body.splitlines() if l.strip()]
    if lang in diagrams.KINDS:
        return diagrams.KINDS[lang](lines, f'd{count}')
    if lang == 'lectures':
        return lecture_map(lines)
    if lang == 'quiz':
        return quiz(lines)
    return (f'<div class="snippet"><div><span>{esc(label or lang)}</span><button type="button" class="copy">Copy</button></div>'
            f'<pre tabindex="0"><code>{highlight(body, lang)}</code></pre></div>')


def picture(folder, src, alt):
    path = (folder / src).resolve()
    need(folder in path.parents and path.is_file(), f'Image not found inside the lesson folder: {src}')
    data = path.read_bytes()
    kind = ('png' if data.startswith(b'\x89PNG') else 'jpeg' if data.startswith(b'\xff\xd8\xff')
            else 'webp' if data[8:12] == b'WEBP' else 'gif' if data.startswith(b'GIF8') else None)
    need(kind and len(data) < 4_000_000, f'Use a PNG, JPEG, WebP or GIF under 4 MB: {src}')
    return (f'<figure class="shot"><img alt="{esc(alt)}" src="data:image/{kind};base64,{base64.b64encode(data).decode()}">'
            f'<figcaption>{inline(alt)}</figcaption></figure>')


def table(rows):
    parsed = [[c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', r.strip()[1:-1])] for r in rows]
    need(len(parsed) >= 3 and all(len(r) == len(parsed[0]) for r in parsed)
         and all(re.fullmatch(':?-+:?', c) for c in parsed[1]), 'Check the table: header, separator and equal columns: ' + rows[0][:60])
    line = lambda r, t: '<tr>' + ''.join(f'<{t}>{inline(c)}</{t}>' for c in r) + '</tr>'
    return (f'<div class="table" tabindex="0"><table><thead>{line(parsed[0], "th")}</thead>'
            f'<tbody>{"".join(line(r, "td") for r in parsed[2:])}</tbody></table></div>')


BLOCK = re.compile(r'#{1,6} |```|\||!\[|[-*] |\d+\. |> ')


def body(lines, folder, prefix='', count=0):
    out, sections, lectures = [], [], []
    programs = {}
    lines = list(lines)
    while lines:
        line = lines.pop(0).rstrip()
        if not line.strip():
            continue
        if line.startswith('## '):
            name = line[3:].strip()
            need(name in SECTIONS, f'Unknown section "{name}". Use: {", ".join(SECTIONS)}')
            order = list(SECTIONS)
            need(not sections or order.index(name) > order.index(sections[-1]), f'"{name}" is out of order')
            out.append(('</section>' if sections else '') + f'<section id="{prefix}{SECTIONS[name][0]}"><h2><span>{len(sections) + 1}</span>{name}</h2>')
            sections.append(name)
            continue
        need(sections, 'Content must sit under a ## section: ' + line[:60])
        if line.startswith('### '):
            count += 1
            out.append(f'<h3 id="part-{count}"><a href="#part-{count}">{inline(line[4:])}</a></h3>')
        elif line.startswith('```'):
            code = []
            while lines and lines[0].strip() != '```':
                code.append(lines.pop(0))
            need(lines, 'Unclosed code fence: ' + line)
            lines.pop(0)
            count += 1
            try:
                info = line[3:].strip()
                if info.startswith(('python+ ', 'complete ')):
                    mode, filename, *rest = info.split(maxsplit=2)
                    need(re.fullmatch(r'[\w-]+\.py', filename), 'Name a Python file')
                    if mode == 'python+':
                        programs.setdefault(filename, []).append('\n'.join(code))
                        label = filename + (' · ' + rest[0] if rest else '')
                        out.append(fence('python ' + label, '\n'.join(code), count))
                    else:
                        need(filename in programs, 'No earlier parts for ' + filename)
                        parts = programs.pop(filename)
                        if code:
                            parts.append('\n'.join(code))
                        source = '\n\n'.join(parts)
                        snippet = fence('python ' + filename, source, count)
                        out.append(f'<details class="program"><summary>Complete file · {esc(filename)}</summary>{snippet}</details>')
                elif info == 'lectures':
                    lectures.extend(row for row in code if row.strip())
                else:
                    out.append(fence(line[3:].strip(), '\n'.join(code), count))
            except ValueError as e:
                raise ValueError(f'{line.strip()} block "{(code or [""])[0][:50]}": {e}') from None
        elif line.startswith('|'):
            rows = [line]
            while lines and lines[0].startswith('|'):
                rows.append(lines.pop(0).rstrip())
            out.append(table(rows))
        elif line.startswith('!['):
            m = re.fullmatch(r'!\[(.+?)\]\((.+?)\)', line)
            need(m, 'Put each captioned image on its own line')
            out.append(picture(folder, m[2], m[1]))
        elif re.match(r'([-*]|\d+\.) ', line):
            tag = 'ol' if line[0].isdigit() else 'ul'
            pattern = r'\d+\. ' if tag == 'ol' else r'[-*] '
            items = [re.sub(pattern, '', line, count=1)]
            while lines and lines[0].strip() and (re.match(pattern, lines[0]) or re.match(r' {2,}\S', lines[0])):
                nxt = lines.pop(0).rstrip()
                if re.match(pattern, nxt):
                    items.append(re.sub(pattern, '', nxt, count=1))
                else:
                    need(not re.match(r'\s+([-*]|\d+\.) ', nxt), 'Nested lists are not supported; use a tree or a table')
                    items[-1] += ' ' + nxt.strip()
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(i)}</li>' for i in items) + f'</{tag}>')
        elif line.startswith('> '):
            text = [line[2:]]
            while lines and lines[0].startswith('> '):
                text.append(lines.pop(0)[2:].rstrip())
            out.append(f'<aside>{inline(" ".join(text))}</aside>')
        else:
            need(not line.startswith('#'), 'Only ## and ### headings are supported: ' + line)
            text = [line.strip()]
            while lines and lines[0].strip() and not BLOCK.match(lines[0]):
                text.append(lines.pop(0).strip())
            out.append(f'<p>{inline(" ".join(text))}</p>')
    need(not programs, 'Missing complete block for ' + ', '.join(programs))
    for name, (_, _, required) in SECTIONS.items():
        need(not required or name in sections, f'Missing section "## {name}"')
    content = ''.join(out) + '</section>'
    parts = dict(zip(sections, content.split('</section>')))
    for name in ('The big idea', 'How it works'):
        need('<figure' in parts[name], f'Draw something in "{name}": a flow, cycle, layers, drawing…')
    if 'Code walkthrough' in parts:
        need('class="snippet"' in parts['Code walkthrough'], 'Show code in the walkthrough')
    if 'Check yourself' in parts:
        need('class="quiz"' in parts['Check yourself'], 'Add a quiz block to "Check yourself"')
    return (lecture_map(lectures) if lectures else '') + content, sections


def panels(lines, folder, first):
    """One panel per tab. `# Tab: Name` starts a new one with its own set of sections."""
    groups, fenced = [(first, [])], False
    for line in lines:
        fenced ^= line.startswith('```')
        if not fenced and line.startswith('# Tab: '):
            groups.append((line[7:].strip(), []))
        else:
            groups[-1][1].append(line)
    need(len(groups) == 1 or first, 'A lesson with tabs needs "Tab: Name" in the header to name the first one')
    out, tabs, total = [], [], 0
    for i, (name, part) in enumerate(groups, 1):
        prefix = f't{i}-' if i > 1 else ''
        try:
            content, sections = body(part, folder, prefix, i * 1000 if i > 1 else 0)
        except ValueError as e:
            raise ValueError(f'Tab "{name}": {e}' if len(groups) > 1 else str(e)) from None
        reading = re.sub(r'<details class="program">.*?</details>', '', content, flags=re.S)
        minutes = max(1, round(len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', reading, flags=re.S).split()) / 200))
        total += minutes
        links = ''.join(f'<a href="#{prefix}{SECTIONS[s][0]}">{SECTIONS[s][1]}</a>' for s in sections)
        nav = f'<nav aria-label="Lesson sections"><div>{links}</div></nav>'
        if len(groups) == 1:
            return nav + content, '', total
        tabs.append(f'<button type="button" role="tab" id="tab-{i}" aria-controls="t{i}">{esc(name)}<small>{minutes} min</small></button>')
        out.append(f'<div class="panel" role="tabpanel" id="t{i}" aria-labelledby="tab-{i}">{nav}{content}</div>')
    return ''.join(out), f'<div class="tabs" role="tablist" aria-label="Parts of this lesson">{"".join(tabs)}</div>', total


def names():
    """Display names and order for folders. A folder that is not listed still appears, named after itself."""
    return json.loads((REPO / 'topics.json').read_text(encoding='utf-8'))


def pretty(name):
    text = re.sub(r'[-_]+', ' ', name).strip()
    return text[:1].upper() + text[1:]


def render(source):
    source = source.resolve()
    raw = source.read_text(encoding='utf-8')
    need(not re.search(SECRET, raw), 'This looks like it contains a secret. Remove it before publishing')
    lines = raw.strip().splitlines()
    need(lines and lines[0].startswith('# '), 'Start with "# Title"')
    title, meta = lines.pop(0)[2:].strip(), {}
    while lines and not lines[0].startswith('## '):
        line = lines.pop(0).strip()
        if line:
            key, sep, value = line.partition(':')
            need(sep and key in FIELDS and value.strip() and key not in meta, f'Header line must be one of {", ".join(FIELDS)}: {line[:70]}')
            meta[key] = value.strip()
    for key in ('Summary', 'Source', 'Kind', 'Learned'):
        need(key in meta, f'Missing "{key}:" in the header')
    need(meta['Kind'].lower() in KIND, f'Kind must be one of {", ".join(KIND)}')
    need(meta.get('Level', LEVELS[0]) in LEVELS, f'Level must be one of {", ".join(LEVELS)}')
    need(re.fullmatch(r'\d{4}-\d\d-\d\d', meta['Learned']), 'Learned must be YYYY-MM-DD')
    learned = date.fromisoformat(meta['Learned'])
    need('Part' not in meta or ('Series' in meta and meta['Part'].isdigit()), 'Part is a number and needs a Series')
    content, tabs, minutes = panels(lines, source.parent, meta.get('Tab', ''))
    check_lectures(meta.get('Lectures'), content)
    css = asset('theme.css') + asset('lesson.css')
    if 'class="udemy-settings"' in content:
        css += asset('udemy.css')
        content += '<script>' + asset('udemy.js') + '</script>'
    if tabs.count('role="tab"') > 3:
        css += '.tabs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(126px,100%),1fr))}.tabs button{overflow-wrap:anywhere}'
    need(REPO in source.parents, f'Keep lessons inside {REPO}')
    place = source.parent.relative_to(REPO).parts
    need(len(place) > 1, 'Put a lesson in its own folder inside a topic, such as git/rebase/lesson.md')
    topic = next((t['title'] for t in names() if t['id'] == place[0]), pretty(place[0]))
    kind = KIND[meta['Kind'].lower()]
    plain = re.sub(r'<[^>]+>', '', inline(meta['Summary']))
    tags = [t.strip() for t in meta.get('Tags', '').split(',') if t.strip()]
    series = meta.get('Series', '')
    facts = {'Source': inline(meta['Source']), 'Learned': f'{learned.day} {learned:%B %Y}'}
    if series:
        facts['Series'] = esc(series) + (f' · part {meta["Part"]}' if 'Part' in meta else '')
    if tags:
        facts['Tags'] = ' '.join(f'<em>{esc(t)}</em>' for t in tags)
    head = {'title': title, 'summary': html.unescape(plain), 'kind': kind, 'learned': meta['Learned'], 'level': meta.get('Level', ''),
            'tags': ', '.join(tags), 'series': series, 'part': meta.get('Part', ''), 'minutes': minutes}
    data = {
        'title': esc(title), 'summary': inline(meta['Summary']), 'topic': esc(topic), 'body': content, 'kind': kind,
        'meta': '\n'.join(f'<meta name="learning-{k}" content="{esc(str(v))}">' for k, v in head.items()),
        'pills': ''.join(f'<span>{esc(p)}</span>' for p in (kind, meta.get('Level'), f'{minutes} min read') if p),
        'facts': ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in facts.items()),
        'tabs': tabs,
        'home': '../' * len(place) + 'index.html', 'css': css,
    }
    return fill(asset('lesson.html'), data)


def asset(name):
    return (SKILL / 'assets' / name).read_text(encoding='utf-8')


def fill(template, data):
    return re.sub(r'@@(\w+)@@', lambda m: data[m[1]], template)


class Head(HTMLParser):
    """Read what the hub needs from any HTML page, generated or hand-made."""
    def __init__(self):
        super().__init__()
        self.meta, self.title, self.on = {}, '', False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.on = tag == 'title' and not self.title
        if tag == 'meta' and attrs.get('name'):
            self.meta[attrs['name'].lower()] = attrs.get('content') or ''

    def handle_endtag(self, tag):
        self.on = False

    def handle_data(self, data):
        if self.on:
            self.title += data


def describe(path):
    head = Head()
    head.feed((REPO / path).read_text(encoding='utf-8', errors='replace'))
    get = lambda k: head.meta.get('learning-' + k, '')
    stem = path.parent.name if path.name == 'index.html' else path.stem
    part = get('part')
    return {'file': path.as_posix(), 'title': get('title') or head.title.strip() or pretty(stem),
            'summary': get('summary') or head.meta.get('description', ''), 'kind': get('kind') or 'Page',
            'learned': get('learned'), 'level': get('level'), 'series': get('series'), 'part': int(part) if part.isdigit() else 0,
            'minutes': get('minutes'), 'tags': [t.strip() for t in get('tags').split(',') if t.strip()]}


def walk():
    """Every visible file, as paths relative to the repository. Hidden folders and build output are skipped."""
    for base, dirs, files in os.walk(REPO):
        dirs[:] = sorted(d for d in dirs if not d.startswith('.') and d not in ('_site', 'node_modules', '__pycache__'))
        for name in sorted(files):
            yield (Path(base) / name).relative_to(REPO)


def scan():
    """Return the folder tree and the pages in it, from whatever HTML the folders hold."""
    files = list(walk())
    html_files = [f for f in files if f.suffix.lower() in ('.html', '.htm') and f != Path('index.html')]
    pages, folders = [], {f.parent for f in files if f.name == '.gitkeep'} | {Path(t['id']) for t in names()}
    for path in html_files:
        folder, ident = path.parent, path.as_posix()
        # git/rebase/index.html alone in its folder is the page "rebase" in git, not a folder with one file.
        if path.name == 'index.html' and len(path.parts) > 2 and not any(o != path and folder in o.parents for o in html_files):
            folder, ident = folder.parent, folder.as_posix()
        folders.add(folder)
        pages.append({'id': ident, 'folder': '' if folder == Path('.') else folder.as_posix(), **describe(path)})
    folders |= {p for f in folders for p in f.parents}
    known = {t['id']: (i, t) for i, t in enumerate(names())}
    tree = []
    for f in folders - {Path('.')}:
        order, info = known.get(f.as_posix(), (len(known), {}))
        tree.append((order, f.as_posix().casefold(), {'id': f.as_posix(), 'parent': '' if f.parent == Path('.') else f.parent.as_posix(),
                                                      'title': info.get('title') or pretty(f.name), 'about': info.get('about', '')}))
    tree = [t[2] for t in sorted(tree, key=lambda t: t[:2])]
    pages.sort(key=lambda p: p['title'].casefold())
    pages.sort(key=lambda p: p['learned'], reverse=True)
    return tree, pages


def build():
    errors = []
    for path in [f for f in walk() if f.name == 'lesson.md']:
        try:
            (REPO / path).with_name('index.html').write_text(render(REPO / path), encoding='utf-8')
        except ValueError as e:
            errors.append(f'{path}: {e}')
    need(not errors, '\n'.join(errors))
    folders, pages = scan()
    payload = json.dumps({'folders': folders, 'pages': pages}, ensure_ascii=False).replace('<', r'\u003c')
    hub = REPO / 'index.html'
    hub.write_text(fill(asset('hub.html'), {'css': asset('theme.css'), 'data': payload}), encoding='utf-8')
    print(f'{len(pages)} page{"s" * (len(pages) != 1)} in {len(folders)} folders → {hub}')


def publish():
    build()
    site = REPO / '_site'
    shutil.rmtree(site, ignore_errors=True)
    for path in walk():
        # Lesson sources and hidden files stay out of the site. Hand-made pages keep their own assets.
        if path.name.startswith('.') or path.suffix.lower() == '.md' or path == Path('topics.json'):
            continue
        dest = site / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / path, dest)
    print(f'Site ready in {site}')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('command', choices=['check', 'render', 'build', 'site', 'list'])
    parser.add_argument('lesson', type=Path, nargs='?')
    args = parser.parse_args()
    try:
        if args.command in ('check', 'render'):
            need(args.lesson and args.lesson.name == 'lesson.md', 'Pass the path to a lesson.md')
            page = render(args.lesson)
            if args.command == 'render':
                dest = args.lesson.with_name('index.html')
                dest.write_text(page, encoding='utf-8')
                print(dest.resolve())
            else:
                print('Lesson structure is valid')
        elif args.command == 'build':
            build()
        elif args.command == 'site':
            publish()
        else:
            folders, pages = scan()
            for folder in folders:
                print(f'{folder["id"]}/  {folder["title"]}')
                for page in pages:
                    if page['folder'] == folder['id']:
                        print(f'    {page["file"]}  {page["title"]}')
    except (OSError, ValueError) as e:
        sys.exit(f'error: {e}')


if __name__ == '__main__':
    main()
