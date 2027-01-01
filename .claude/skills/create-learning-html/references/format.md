# lesson.md format

```text
# Title: the idea, not the video's name
Summary: One or two sentences to remember in six months.
Source: [Video title](https://…) · Speaker or channel
Kind: wwdc
Learned: 2026-12-29
Level: Intermediate
Tags: concurrency, actors
Series: AI Agents & Workflows
Part: 3
```

`Summary`, `Source`, `Kind` and `Learned` are required. `Kind` is one of video, wwdc, course, article, book, docs, practice, note. `Level` is Beginner, Intermediate or Advanced. Use `Series` and `Part` only for a real series. `Source` for a note can be plain text such as `Hands-on work`.

## Sections, in this order

| Heading | Purpose | Needs |
| --- | --- | --- |
| `## The big idea` | The mental model. The problem, then the idea, linked to something familiar. | A drawing |
| `## How it works` | The mechanism, step by step, under `###` headings. | A drawing |
| `## Code walkthrough` | For technical lessons, continue the instructor’s example across versions. Show the code and values at each step. | A code block |
| `## In practice` | Prefer a guided run with setup, input, command, expected output and interpretation. | |
| `## Watch out` | Optional. Mistakes, limits and when not to use it. | |
| `## Check yourself` | Legacy or explicitly requested only. Omit by default. | A quiz |
| `## Keep this` | A cheat sheet: a short table or list, key links and timestamps, what to learn next. | |

For a Python example built in steps, use fences labeled `python+ demo.py Step name` for the working parts in execution order. Finish with a `complete demo.py` fence, empty or containing the final driver or offline fixture. The renderer joins only those parts in this tab, with a copyable full file inside a disclosure. Use ordinary `python` fences for earlier snapshots, alternate versions and explanations so they stay out of the assembled file. Test the final file before sharing.

## Tabs

Add a tab when a lesson grows a second part that a reader may want on its own, such as basics and then integration. Name the first tab with `Tab: Basics` in the header, then start the next one with a line:

```text
# Tab: Add another provider
```

Each tab has its own explanation, drawings and takeaway. For a course section, choose the tab count after reviewing all material. For standalone topics prefer two or three tabs. Link to a tab with `#t2`, or to a section in it with `#t2-practice`.

## Text

Paragraphs, `-` and `1.` lists (one level), `>` callouts, tables, `###` headings, **bold**, *italic*, `code` and http(s) links. In a table cell write a literal pipe as `\|`. Raw HTML is shown as text.

Code fences take a language and an optional label: ` ```swift Counter.swift `.

Images go on their own line as `![caption](picture.png)`, stored in the lesson folder, under 4 MB. They are embedded in the page. Use your own screenshots; draw instead of copying slides.

Only when requested, a quiz has one `Question | answer` per line:

````text
```quiz
Why does the second call wait? | The actor runs one task at a time, so it queues.
```
````

## Hand-made pages

Any HTML file in any folder is published as it is, with no `lesson.md` needed. The hub uses its `<title>` and `<meta name="description">`. For a full card, add `<meta name="learning-summary" content="…">` and the same for `kind`, `learned`, `level`, `tags`, `series`, `part`, `minutes`.

The hub shows it in a sandboxed frame, so storage and network calls that need the site's origin only work from "Full page".

## Lecture maps

Use a header such as `Lectures: 26-65` for a numbered section. Spread the following blocks across the tabs. Each item must appear once across the whole lesson. Use the exact title as a Markdown link. The final takeaway can be omitted for a source-only entry. The renderer combines the blocks for a tab above its first heading and keeps gaps in the numbering visible. For Udemy, use the public www.udemy.com host and the lecture ID from the selected lecture URL. The reader can switch the site to a Business account locally.

```lectures
26 | Video | [Module Introduction](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51102811#content) | Run the summarizer locally so you can inspect every intermediate value.
27 | Video | [Building Workflows: The Basics](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112827#content)
```

The check verifies numbering, not comprehension. Compare the rows against your source notes and teach the important changes in the main text.
