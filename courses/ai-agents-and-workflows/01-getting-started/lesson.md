# Who chooses the next step?
Summary: A workflow follows a route you design. An agent can choose its next action after seeing what happened.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 1 · 1–11
Kind: course
Learned: 2026-12-31
Level: Beginner
Tags: agents, workflows, context, tools
Series: AI Agents & Workflows
Part: 1

## The big idea

```compare
One spreadsheet, two jobs | Look at who decides what happens after the file opens.
Workflow | Total sales by month | Always group, sum and export
* Agent | Explain a sales dip | Inspect the data and choose a lead
```

Suppose June sales fell by half. A monthly report can give you that number on schedule. Investigating the drop is a different job. If June contains only fifteen days, the next useful step is to check the export date. If all thirty days are present, you might compare stores instead.

A large language model (LLM) can suggest either investigation. An **agent harness** is the program around the model that gives it a task, runs permitted actions and returns the evidence.

## How it works

### Follow one turn

```sequence
The missing fortnight | The model learns the date range from a tool result.
App | Model | Explain June
Model | App | < Check dates
App | Model | File covers June 1–15
Model | App | < Compare equal spans
```

The model receives a description of a tool, such as a function that reads one column. The app holds the actual file access. It can accept the request, reject it or report a missing file. Each outcome changes what the model can reasonably say next.

### Decide what the model sees

The **context window** is the limited amount of information the model can use in one request. Instructions, the question, tool descriptions and earlier results all compete for space. A long session may need compaction, which replaces older details with a shorter account.

For this investigation, keep the date range, units and source filename. Send counts by day before sending thousands of rows. A summary that drops the June cutoff makes the next comparison misleading.

## In practice

A general agent might write a small program to inspect a CSV. A specialist might only have a sales lookup with two date arguments. The specialist is easier to constrain. The general agent can handle unfamiliar formats.

Ask where each operation happens. A desktop app may read a local file and send selected rows to a remote model. A server agent needs its own route to that same file.

## Check yourself

```quiz
A fixed pipeline asks a model for a summary. What controls its next step? | The pipeline. It can always save the summary even though the wording varies.
A tool reports no access. Can the agent conclude that June has no sales? | No. It learned about permissions and still has no sales evidence.
Which detail must survive compaction before comparing June with May? | The cutoff on June 15. Compare the same number of days or obtain the full month.
```

## Keep this

- Lectures 2–5 cover scope and where an agent runs.
- Lectures 7–11 connect the harness, tools and context to the choice of workflow.
- Try drawing the first point where new evidence could change your plan. That is a candidate for an agent decision.
