import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import learn
from diagrams import KINDS

LESSON = '''# Title & more
Summary: A **short** idea.
Source: [Docs](https://example.com)
Kind: note
Learned: 2026-01-02

## The big idea
```flow
T | why
One | a
Two | b
```
## How it works
```layers
T | why
Top | a
Bottom | b
```
## Check yourself
```quiz
Q1 | A1
Q2 | A2
Q3 | A3
```
## Keep this
| A | B |
| --- | --- |
| `x \\| y` | 2 |
'''


class Case(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name).resolve()
        (root / 'topics.json').write_text('[{"id":"git","title":"Git","about":""}]')
        self.addCleanup(setattr, learn, 'REPO', learn.REPO)
        learn.REPO = root

    def lesson(self, text=LESSON, topic='git', slug='one'):
        folder = learn.REPO / topic / slug
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'lesson.md').write_text(text)
        return folder / 'lesson.md'

    def fails(self, text, message):
        with self.assertRaisesRegex(ValueError, message):
            learn.render(self.lesson(text))

    def test_render(self):
        page = learn.render(self.lesson())
        self.assertIn('<title>Title &amp; more</title>', page)
        self.assertIn('content="A short idea."', page)
        self.assertIn('<code>x | y</code>', page)
        self.assertNotIn('@@', page)

    def test_raw_html_is_escaped(self):
        page = learn.render(self.lesson(LESSON.replace('## Keep this', '## Keep this\n<script>bad()</script>')))
        self.assertIn('&lt;script&gt;bad()', page)

    def test_structure_errors(self):
        self.fails(LESSON.replace('Kind: note', 'Kind: blog'), 'Kind must be')
        self.fails(LESSON.replace('## Keep this', '## Other'), 'Unknown section')
        self.fails(LESSON.replace('Q3 | A3\n', ''), 'three questions')
        self.fails(LESSON + 'ghp_' + 'a' * 36, 'secret')

    def test_guided_lesson_without_quiz(self):
        intro, rest = LESSON.split('## Check yourself')
        src = intro + '## In practice\nRun the example and expect 42.\n## Keep this' + rest.split('## Keep this')[1]
        head, body = src.split('## The big idea')
        page = learn.render(self.lesson(head + 'Tab: Start\n## The big idea' + body + '# Tab: Next\n## The big idea' + body))
        self.assertIn('href="#t2-practice"', page)
        self.assertNotIn('Check yourself', page)
        self.assertNotIn('href="#check"', page)
        self.fails(LESSON.replace('```quiz', '```text'), 'Add a quiz block')

    def test_lectures(self):
        src = LESSON.replace('Kind: note', 'Kind: course\nLectures: 7-8')
        src += '\n```lectures\n7 | Video | Input | Read it.\n8 | Reading | Output | Check it.\n```'
        self.assertIn('Source lectures · 7–8', learn.render(self.lesson(src)))
        self.fails(src.replace('8 | Reading', '7 | Reading'), 'exactly once')
        self.fails(src.replace('7-8', '7-9'), 'exactly once')
        self.fails(src.replace('Lectures: 7-8', ''), 'lecture range')
        self.fails(src.replace('7 | Video', '7 |'), 'takeaway')

    def test_source_links_across_tabs(self):
        head, part = LESSON.split('## The big idea')
        head += 'Lectures: 1-3\nTab: First\n'
        part = '## The big idea' + part
        src = head + part + """```lectures
1 | Video | [First](https://www.udemy.com/course/demo/learn/lecture/123#content)
3 | Reading | Third | Notes
```
# Tab: Second
""" + part + '```lectures\n2 | Video | Other\n```'
        page = learn.render(self.lesson(src))
        self.assertIn('Source lectures · 1, 3', page)
        self.assertLess(page.index('Source lectures · 1'), page.index('<section id="idea"'))
        self.assertIn('lecture/123#content" target="_blank"', page)
        self.assertIn('Source lectures · 2', page)

    def test_code_walkthrough(self):
        src = LESSON.replace('## Check yourself', '## Code walkthrough\n```python\nprint(42)\n```\n## In practice\nRun it.\n## Check yourself')
        page = learn.render(self.lesson(src))
        self.assertIn('href="#code"', page)
        self.assertLess(page.index('id="how"'), page.index('id="code"'))
        self.assertLess(page.index('id="code"'), page.index('id="practice"'))
        self.fails(src.replace('```python\nprint(42)\n```', 'Missing'), 'Show code')
        self.fails(src.replace('## In practice', '## How it works'), 'out of order')

    def test_program_assembly(self):
        chunks = """```python+ demo.py Input
x = 42
```
```text Output
42
```
```python+ demo.py Display
print(x)
```
"""
        page = learn.render(self.lesson(LESSON + chunks + '```complete demo.py\n# end\n```'))
        self.assertIn('Complete file · demo.py', page)
        self.assertIn(learn.highlight('x = 42\n\nprint(x)\n\n# end', 'python'), page)
        self.fails(LESSON + chunks, 'Missing complete')
        self.fails(LESSON + '```complete demo.py\n```', 'No earlier parts')

    def test_tabs(self):
        head, sections = LESSON.split('## The big idea', 1)
        sections = '## The big idea' + sections
        page = learn.render(self.lesson(head.replace('Kind:', 'Tab: Basics\nKind:') + sections + '# Tab: More & more\n' + sections))
        for text in ('id="idea"', 'id="t2-idea"', 'href="#t2-keep"', 'More &amp; more', 'id="t2" aria-labelledby="tab-2"'):
            self.assertEqual(page.count(text), 1, text)
        self.fails(LESSON + '# Tab: X\n' + sections, 'name the first one')
        self.fails(head.replace('Kind:', 'Tab: A\nKind:') + sections + '# Tab: B\n## Keep this\nx', 'Tab "B": Missing')

    def test_any_html_in_any_folder(self):
        self.lesson()
        self.lesson(topic='new-topic/deep', slug='two')
        for name, text in {'git/hand.html': '<title>Mine</title><p></script>', 'git/app/index.html': '<title>App</title>',
                           'git/app/more.html': '', 'git/app/img/a.js': '1', '.hidden/x.html': '', 'loose.html': '<title>Loose</title>'}.items():
            path = learn.REPO / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        (learn.REPO / 'empty').mkdir()
        (learn.REPO / 'empty/.gitkeep').touch()
        learn.publish()
        folders, pages = learn.scan()
        self.assertEqual([f['id'] for f in folders], ['git', 'empty', 'git/app', 'new-topic', 'new-topic/deep'])
        self.assertEqual({p['id']: p['folder'] for p in pages},
                         {'git/one': 'git', 'new-topic/deep/two': 'new-topic/deep', 'git/hand.html': 'git',
                          'git/app/index.html': 'git/app', 'git/app/more.html': 'git/app', 'loose.html': ''})
        self.assertIn('href="../../../index.html"', (learn.REPO / 'new-topic/deep/two/index.html').read_text())
        site = learn.REPO / '_site'
        self.assertTrue((site / 'index.html').exists() and (site / 'git/app/img/a.js').exists())
        self.assertFalse(list(site.rglob('*.md')) + list(site.rglob('.*')))

    def test_drawing(self):
        def draw(inner, steps=''):
            return KINDS['drawing'](['T | why', *steps.splitlines(), f'<svg viewBox="0 0 400 200">{inner}</svg>'], 'd1')
        page = draw('<path class="line arrow" d="M0 0H9" data-step="2"/>', 'step | a\nstep | b')
        self.assertIn('marker-end="url(#d1)"', page)
        for bad, message in (('<script/>', 'not supported'), ('<rect onclick="x"/>', 'not supported'), ('<rect class="red"/>', 'Unknown'),
                             ('<text x="390" y="50">A long label at the edge</text>', 'outside'), ('<rect data-step="1"/>', 'no matching')):
            with self.assertRaisesRegex(ValueError, message):
                draw(bad)

    def test_interactive_blocks(self):
        advisor = 'T | w\nplace A | x\nplace B | y\nneed Offline & fast | + "a" | - b\nneed Cheap | ~ c | + d'
        page = KINDS['advisor'](advisor.splitlines(), 'd1')
        self.assertIn('<button type="button" aria-pressed="false">Offline &amp; fast</button>', page)
        self.assertNotIn('"a"', page.split('data-advisor=')[1])
        placement = 'T | w\nplaces A | B\npart X | A: one | * B: two\npart Y | A: "q"\nall A | easy\nmixed | hard'
        page = KINDS['placement'](placement.splitlines(), 'd1')
        self.assertEqual(page.count('aria-pressed="true"'), 2)
        self.assertIn('<p aria-live="polite">two</p>', page)
        for kind, text, message in (('advisor', advisor + '\nneed X | + a', 'Expected 3'), ('advisor', advisor.replace('- b', 'b'), 'Start every reason'),
                                    ('advisor', advisor + '\nother', 'lines start with'), ('placement', placement.replace('* B', 'C'), 'name from places')):
            with self.assertRaisesRegex(ValueError, message):
                KINDS[kind](text.splitlines(), 'd1')

    def test_every_diagram(self):
        samples = {'timeline': 'T | w\n1 | a\n2 | b', 'compare': 'T | w\nA | 1 | 2\n* B | 3', 'decision': 'T | w\nWhy?\nA | 1\nB | 2',
                   'tree': 'T | w\nroot\n  a | n\n    b\n  c', 'cycle': 'T | w\na\n* b\nc', 'sequence': 'T | w\nA | B | hi\nB | A | < ok'}
        for name, text in samples.items():
            page = KINDS[name](text.splitlines(), 'd1')
            for tag in ('ul', 'li', 'ol', 'div', 'svg'):
                self.assertEqual(page.count(f'<{tag}>') + page.count(f'<{tag} '), page.count(f'</{tag}>'), name)


if __name__ == '__main__':
    unittest.main()
