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
| `## In practice` | Prefer a guided run with setup, input, command, expected output and interpretation. | |
| `## Watch out` | Optional. Mistakes, limits and when not to use it. | |
| `## Check yourself` | Legacy or explicitly requested only. Omit by default. | A quiz |
| `## Keep this` | A cheat sheet: a short table or list, key links and timestamps, what to learn next. | |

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

Use a header such as `Lectures: 26-65` for a numbered section. Spread the following blocks across the tabs. Each item must appear once across the whole lesson. Use the type from the syllabus and write the takeaway in your own words.

```lectures
26 | Video | Scope | Run the summarizer locally so you can inspect every intermediate value.
27 | Reading | Setup | The supplied project already pins its dependencies. Sync it before running the example.
```

The check verifies numbering, not comprehension. Compare the rows against your source notes and teach the important changes in the main text.
