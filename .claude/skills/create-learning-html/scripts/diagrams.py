"""Turn small text blocks into themed diagrams. Every block starts with `Title | takeaway`."""
import json
import math
import re
import xml.etree.ElementTree as ET
from html import escape as esc
from textwrap import wrap


def need(ok, message):
    if not ok:
        raise ValueError(message)


def cells(line, low, high=None):
    values = [v.strip() for v in line.split('|')]
    need(low <= len(values) <= (high or low) and all(values),
         f'Expected {low}{"–" + str(high) if high else ""} filled fields separated by |: {line[:70]}')
    return values


def frame(kind, head, body):
    title, takeaway = cells(head, 2)
    return (f'<figure class="diagram {kind}"><div class="kicker">{esc(title)}</div>{body}'
            f'<figcaption>{INLINE(takeaway)}</figcaption></figure>')


INLINE = esc  # learn.py replaces this with its inline Markdown formatter


def marked(name):
    return (name[2:], ' class="key"') if name.startswith('* ') else (name, '')


def flow(lines, _):
    need(len(lines) >= 3, 'flow needs at least two steps')
    items = []
    for line in lines[1:]:
        name, text = cells(line, 2)
        name, key = marked(name)
        items.append(f'<li{key}><b>{INLINE(name)}</b><span>{INLINE(text)}</span></li>')
    tall = ' tall' if len(items) > 5 else ''
    return frame('flow', lines[0], f'<ol class="chain{tall}">{"".join(items)}</ol>')


def layers(lines, _):
    need(len(lines) >= 3, 'layers needs at least two layers, top first')
    items = []
    for line in lines[1:]:
        name, text = cells(line, 2)
        name, key = marked(name)
        items.append(f'<li{key}><b>{INLINE(name)}</b><span>{INLINE(text)}</span></li>')
    return frame('layers', lines[0], f'<ol>{"".join(items)}</ol>')


def timeline(lines, _):
    need(len(lines) >= 3, 'timeline needs at least two moments')
    items = []
    for line in lines[1:]:
        when, what = cells(line, 2)
        when, key = marked(when)
        items.append(f'<li{key}><b>{INLINE(when)}</b><span>{INLINE(what)}</span></li>')
    return frame('timeline', lines[0], f'<ol>{"".join(items)}</ol>')


def compare(lines, _):
    """Each further line is `Column title | point | point…`."""
    need(3 <= len(lines) <= 5, 'compare needs two to four columns')
    cols = []
    for line in lines[1:]:
        name, *points = cells(line, 2, 9)
        name, key = marked(name)
        cols.append(f'<div{key}><b>{INLINE(name)}</b><ul>{"".join("<li>" + INLINE(p) + "</li>" for p in points)}</ul></div>')
    return frame('compare', lines[0], f'<div class="cols">{"".join(cols)}</div>')


def decision(lines, _):
    """Second line is the question; then `condition | outcome`."""
    need(len(lines) >= 4, 'decision needs a question and at least two branches')
    branches = []
    for line in lines[2:]:
        when, then = cells(line, 2)
        when, key = marked(when)
        branches.append(f'<li{key}><b>{INLINE(when)}</b><span>{INLINE(then)}</span></li>')
    return frame('decision', lines[0],
                 f'<div class="question">{INLINE(lines[1].strip())}</div><ul class="branches">{"".join(branches)}</ul>')


def tree(lines, _):
    """Two spaces of indentation per level. `name | note`, note optional."""
    need(len(lines) >= 3, 'tree needs a root and a child')
    out, depth = [], -1
    for line in lines[1:]:
        pad = len(line) - len(line.lstrip(' '))
        level = pad // 2
        need(pad % 2 == 0 and level <= depth + 1 and (level or depth < 0), 'Indent tree by two spaces under a single root')
        values = cells(line, 1, 2)
        name, key = marked(values[0])
        if level > depth:
            out.append('<ul>')
        else:
            out.append('</li>' + '</ul></li>' * (depth - level))
        note = f'<span>{INLINE(values[1])}</span>' if len(values) > 1 else ''
        out.append(f'<li><div{key}><b>{INLINE(name)}</b>{note}</div>')
        depth = level
    out.append('</li></ul>' * (depth + 1))
    return frame('tree', lines[0], ''.join(out))


def svg_text(x, y, text, size, chars, cls='label'):
    rows = wrap(text, chars) or ['']
    top = y - (len(rows) - 1) * size * .62
    return ''.join(f'<text class="{cls}" x="{x:.0f}" y="{top + i * size * 1.24:.0f}">{esc(r)}</text>' for i, r in enumerate(rows))


def arrowhead(uid):
    return (f'<defs><marker id="{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            'orient="auto-start-reverse"><path class="head" d="M0 0 10 5 0 10z"/></marker></defs>')


def cycle(lines, uid):
    names = [cells(line, 1)[0] for line in lines[1:]]
    need(3 <= len(names) <= 7, 'cycle needs three to seven stages')
    need(all(len(n) <= 44 for n in names), 'Keep cycle stages under 45 characters')
    n, w, h, bw, bh = len(names), 720, 430, 170, 62
    points = [(w / 2 + 265 * math.cos(a), h / 2 + 165 * math.sin(a))
              for a in (2 * math.pi * i / n - math.pi / 2 for i in range(n))]

    def edge(a, b):
        """Where the line from the centre of a towards b leaves the box around a."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        scale = min((bw / 2 + 6) / abs(dx) if dx else 9, (bh / 2 + 6) / abs(dy) if dy else 9)
        return a[0] + dx * scale, a[1] + dy * scale
    h = round(max(y for _, y in points) + bh / 2 + 12)
    parts = [arrowhead(uid)]
    for i, p in enumerate(points):
        q = points[(i + 1) % n]
        (x1, y1), (x2, y2) = edge(p, q), edge(q, p)
        parts.append(f'<path class="line" marker-end="url(#{uid})" d="M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}"/>')
    for i, ((x, y), name) in enumerate(zip(points, names)):
        name, key = marked(name)
        parts.append(f'<rect class="box{" accent" if key else ""}" x="{x - bw / 2:.0f}" y="{y - bh / 2:.0f}" width="{bw}" height="{bh}" rx="12"/>'
                     + svg_text(x, y + 5, f'{i + 1}. {name}', 15, 21))
    label = esc(' → '.join(n.removeprefix('* ') for n in names + names[:1]))
    return frame('art', lines[0], f'<div class="scroll" tabindex="0"><svg role="img" aria-label="{label}" viewBox="0 0 {w} {h}">{"".join(parts)}</svg></div>')


def sequence(lines, uid):
    """`From | To | message`. A message starting with `<` is a dashed reply."""
    msgs = [cells(line, 3) for line in lines[1:]]
    actors = list(dict.fromkeys(a for m in msgs for a in m[:2]))
    need(len(msgs) >= 2 and len(actors) <= 6, 'sequence needs two or more messages and at most six actors')
    need(all(len(a) <= 19 for a in actors), 'Keep sequence actors under 20 characters')
    x = {a: 100 + i * 200 for i, a in enumerate(actors)}
    width, y, parts = 200 * len(actors), 54, []
    for a, b, msg in msgs:
        reply = msg.startswith('<')
        msg = msg.lstrip('< ')
        need(a != b, 'A sequence message needs two different actors')
        for row in wrap(msg, 24 * abs(x[a] - x[b]) // 200):
            y += 18
            parts.append(f'<text class="msg" x="{(x[a] + x[b]) / 2:.0f}" y="{y}">{esc(row)}</text>')
        y += 11
        tip = x[b] - 3 if x[b] > x[a] else x[b] + 3
        parts.append(f'<path class="line{" dashed" if reply else ""}" marker-end="url(#{uid})" d="M{x[a]} {y}H{tip}"/>')
        y += 18
    head = arrowhead(uid) + ''.join(
        f'<path class="life" d="M{p} 40V{y}"/><rect class="box accent" x="{p - 88}" y="4" width="176" height="36" rx="9"/>'
        f'<text class="strong" x="{p}" y="27">{esc(a)}</text>' for a, p in x.items())
    label = esc('. '.join(f'{a} to {b}: {m}' for a, b, m in msgs))
    return frame('art', lines[0], f'<div class="scroll" tabindex="0"><svg role="img" aria-label="{label}" viewBox="0 0 {width} {y + 6}" '
                 f'style="min-width:{len(actors) * 150}px">{head}{"".join(parts)}</svg></div>')


# ---- Interactive blocks --------------------------------------------------------------------

def data(value):
    return esc(json.dumps(value, ensure_ascii=False))


def advisor(lines, _):
    """`place Name | text` lines, simplest first, then `need Name | + why | ~ why | - why` with one reason per place.
    Optional `none | text` answers when every place is ruled out."""
    places, needs, none = [], [], 'No single place meets all of these. Split the work, or drop one requirement.'
    for line in lines[1:]:
        kind, _, rest = line.partition(' ')
        if kind == 'place':
            need(not needs, 'List every place before the first need')
            name, text = cells(rest, 2)
            places.append({'name': INLINE(name), 'text': INLINE(text)})
        elif kind == 'need':
            name, *why = cells(rest, len(places) + 1)
            need(all(re.match(r'[+~-] \S', w) for w in why), f'Start every reason with +, ~ or - : {name}')
            needs.append({'name': INLINE(name), 'why': [[w[0], INLINE(w[2:])] for w in why]})
        elif kind == 'none':
            none = cells(rest.lstrip('| '), 1)[0]
        else:
            need(False, f'advisor lines start with place, need or none: {line[:50]}')
    need(len(places) > 1 and len(needs) > 1, 'advisor needs two or more places and two or more needs')
    chips = ''.join(f'<button type="button" aria-pressed="false">{n["name"]}</button>' for n in needs)
    return frame('advisor', lines[0], f'<div class="chips" role="group" aria-label="Requirements">{chips}</div>'
                 f'<div class="advice" aria-live="polite" data-advisor="{data({"places": places, "needs": needs, "none": INLINE(none)})}"></div>')


def placement(lines, _):
    """`places A | B`, then `part Name | A: text | * B: text` (* is where it starts). `all A | text` and `mixed | text` sum it up."""
    places, parts, whole = [], [], {}
    for line in lines[1:]:
        kind, _, rest = line.partition(' ')
        if kind == 'places':
            places = cells(rest, 2, 4)
        elif kind == 'part':
            name, *options = cells(rest, 2, len(places) + 1)
            texts, start = {}, ''
            for option in options:
                where, sep, text = option.partition(': ')
                where, key = marked(where)
                need(sep and where in places and where not in texts, f'Write each option as `Place: text`, using a name from places: {option[:50]}')
                texts[where] = INLINE(text)
                start = where if key or not start else start
            parts.append((name, texts, start))
        elif kind == 'all':
            where, text = cells(rest, 2)
            need(where in places, f'Unknown place: {where}')
            whole[where] = INLINE(text)
        elif kind == 'mixed':
            whole['mixed'] = INLINE(cells(rest.lstrip('| '), 1)[0])
        else:
            need(False, f'placement lines start with places, part, all or mixed: {line[:50]}')
    need(places and len(parts) > 1, 'placement needs a places line and two or more parts')
    rows = ''
    for name, texts, start in parts:
        buttons = ''.join(f'<button type="button" aria-pressed="{str(p == start).lower()}" data-text="{esc(texts[p])}">{esc(p)}</button>' if p in texts
                          else '<i aria-hidden="true">–</i>' for p in places)
        rows += f'<div class="part" role="group" aria-label="{esc(name)}"><b>{INLINE(name)}</b><div class="spots">{buttons}</div><p aria-live="polite">{texts[start]}</p></div>'
    return frame('placement', lines[0], f'{rows}<div class="sum" aria-live="polite" data-whole="{data(whole)}"></div>')


# ---- Free drawing -------------------------------------------------------------------------

TAGS = {'svg', 'g', 'rect', 'circle', 'ellipse', 'line', 'polyline', 'polygon', 'path', 'text', 'tspan', 'title'}
ATTRS = {'viewBox', 'class', 'x', 'y', 'x1', 'y1', 'x2', 'y2', 'cx', 'cy', 'r', 'rx', 'ry', 'width', 'height', 'd',
         'points', 'transform', 'dx', 'dy', 'data-step', 'data-only'}
CLASSES = {'box', 'accent', 'warm', 'blue', 'ghost', 'solid', 'line', 'arrow', 'both', 'dashed', 'label', 'strong', 'sub', 'mono',
           'start', 'end', 'dot'}
SIZE = {'label': 15, 'strong': 16, 'sub': 13, 'mono': 13}


def drawing(lines, uid):
    """`Title | takeaway`, optional `step | caption` lines, then an <svg viewBox> using theme classes."""
    at = next((i for i, l in enumerate(lines) if l.lstrip().startswith('<svg')), None)
    need(at, 'drawing needs a title line followed by an <svg>')
    steps = [cells(l, 2) for l in lines[1:at] if l.strip()]
    need(all(s[0] == 'step' for s in steps) and len(steps) != 1, 'Between the title and <svg> use two or more `step | caption` lines')
    source = '\n'.join(lines[at:])
    need('<!' not in source and '<?' not in source, 'Plain SVG elements only')
    try:
        root = ET.fromstring(source)
    except ET.ParseError as e:
        raise ValueError(f'Drawing is not valid XML: {e}')
    box = re.fullmatch(r'0 0 (\d+) (\d+)', root.get('viewBox', ''))
    need(root.tag == 'svg' and box, 'Start the drawing with <svg viewBox="0 0 W H">')
    width, height = map(int, box.groups())
    need(300 <= width <= 960, 'Use a viewBox width between 300 and 960 so labels stay readable')
    used = set()
    shifted = set()
    for parent in root.iter():
        if parent.get('transform') or parent in shifted:
            shifted.update([parent, *parent])
    for el in root.iter():
        need(el.tag in TAGS, f'<{el.tag}> is not supported in drawings')
        for name, value in el.attrib.items():
            need(name in ATTRS, f'Attribute {name} is not supported; colour and type come from classes')
        names = el.get('class', '').split()
        need(set(names) <= CLASSES, f'Unknown drawing class: {" ".join(set(names) - CLASSES)}')
        for key in ('data-step', 'data-only'):
            if el.get(key):
                need(el.get(key).isdigit() and 1 <= int(el.get(key)) <= len(steps), f'{key}="{el.get(key)}" has no matching step caption')
                used.add(int(el.get(key)))
        if 'arrow' in names or 'both' in names:
            el.set('marker-end', f'url(#{uid})')
            if 'both' in names:
                el.set('marker-start', f'url(#{uid})')
        if el.tag == 'text':
            text = ''.join(el.itertext()).strip()
            size = next((SIZE[n] for n in names if n in SIZE), 15)
            # A rough width estimate catches labels that would be cut off.
            if el not in shifted and not len(el):
                x, y = float(el.get('x', 0)), float(el.get('y', 0))
                w = len(text) * size * (.6 if 'mono' in names else .53)
                left = x if 'start' in names else x - w if 'end' in names else x - w / 2
                need(left >= -4 and left + w <= width + 4 and size * .7 <= y <= height,
                     f'Label "{text}" runs outside the drawing (about {left:.0f}–{left + w:.0f} of {width})')
    need(not steps or max(used, default=0) == len(steps), 'The last step caption changes nothing: mark elements with data-step or data-only')
    title = cells(lines[0], 2)[0]
    root.set('role', 'img')
    root.set('aria-label', title + ('. ' + ' '.join(s[1] for s in steps) if steps else ''))
    root.set('style', f'min-width:{min(width, 560)}px')
    svg = ET.tostring(root, encoding='unicode').replace('>', '>' + arrowhead(uid), 1)
    body = f'<div class="scroll" tabindex="0">{svg}</div>'
    if steps:
        body += ('<div class="stepper"><button type="button" class="prev" aria-label="Previous step">←</button>'
                 '<ol aria-live="polite">' + ''.join(f'<li><b>{i}.</b> {INLINE(s[1])}</li>' for i, s in enumerate(steps, 1)) +
                 '</ol><button type="button" class="next" aria-label="Next step">Next →</button></div>')
    return frame('art' + (' steps' if steps else ''), lines[0], body)


KINDS = {f.__name__: f for f in (flow, layers, timeline, compare, decision, tree, cycle, sequence, advisor, placement, drawing)}
