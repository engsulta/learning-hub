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
| `## In practice` | Optional. Code or a worked example the user can repeat. | |
| `## Watch out` | Optional. Mistakes, limits and when not to use it. | |
| `## Check yourself` | Three to six questions in a `quiz` block. | A quiz |
| `## Keep this` | A cheat sheet: a short table or list, key links and timestamps, what to learn next. | |

## Text

Paragraphs, `-` and `1.` lists (one level), `>` callouts, tables, `###` headings, **bold**, *italic*, `code` and http(s) links. In a table cell write a literal pipe as `\|`. Raw HTML is shown as text.

Code fences take a language and an optional label: ` ```swift Counter.swift `.

Images go on their own line as `![caption](picture.png)`, stored in the lesson folder, under 4 MB. They are embedded in the page. Use your own screenshots; draw instead of copying slides.

A quiz has one `Question | answer` per line:

````text
```quiz
Why does the second call wait? | The actor runs one task at a time, so it queues.
```
````

## Hand-made pages

Any HTML file in any folder is published as it is, with no `lesson.md` needed. The hub uses its `<title>` and `<meta name="description">`. For a full card, add `<meta name="learning-summary" content="…">` and the same for `kind`, `learned`, `level`, `tags`, `series`, `part`, `minutes`.

The hub shows it in a sandboxed frame, so storage and network calls that need the site's origin only work from "Full page".
