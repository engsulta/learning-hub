# Choose a first project and prove it works
Summary: Start with a real recurring problem and add model decisions only where they improve the result.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 7 · 113–114
Kind: course
Learned: 2026-12-31
Level: Beginner
Tags: practice, evaluation, project design
Series: AI Agents & Workflows
Part: 7
Lectures: 113-114

## The big idea

```decision
A weekly feedback digest | Pick the smallest useful first version.
Can you specify the route for every submission?
Yes | Build a fixed workflow
No | Identify the decision that needs evidence
```

The roundup ends with a practical challenge to build something you actually need. Here is a practice project for applying that advice. Imagine receiving twenty feedback messages every Friday. You want a short digest that a teammate can verify.

## How it works

### Start with a baseline

```flow
One small experiment | Keep the original messages available for review.
Count | Group messages by existing labels
Summarize | Draft one sentence per group
* Verify | Match each sentence to message IDs
Review | Accept, edit or discard
```

First count the labels with ordinary code. Then try a model for the part that requires interpreting varied wording. Keep the input set fixed so you can compare the time spent editing with the time saved drafting.

### Find the decision that might need a tool

“App freezes” might describe an old issue or a new regression. If every message needs the same lookup, add a fixed step. If only some require investigation, let an agent choose whether to search a read-only issue list or ask for a version number. Stop after two lookups and flag unresolved cases.

## In practice

### Run a three-message trial

| ID | Feedback | Expected handling |
| --- | --- | --- |
| A | Export freezes on version 3 | Keep the version |
| B | Export hangs on version 3 | Group with A and retain both IDs |
| C | It broke again | Ask what failed |

A useful draft reads “Two people reported export freezes on version 3 (A, B). One report needs clarification (C).” If the summary counts three export failures, you have a concrete test to rerun after every change.

Measure unsupported claims, unresolved cases and editing minutes. A fast draft that needs a full rewrite can lose to a simple grouped list.

## Check yourself

```quiz
All messages already have reliable labels. What can ordinary code do? | Count and group them deterministically before asking for prose.
Why keep C separate even if the first two reports match? | C names no feature or version. Grouping it would invent evidence.
The agent makes the same lookup every time. What could you simplify? | Move that lookup into a fixed step and compare quality and cost again.
```

## Keep this

Lecture 113 closes with practice. Use this checklist for your next experiment.

- Write down one recurring job and one result you can inspect.
- Save a normal input, an ambiguous input and a failure.
- Compare a simple baseline with a model-assisted version.
- Add a tool only when you can describe the evidence it supplies and how the run ends.

```lectures
113 | Video | [Course Roundup](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51168471#content)
114 | Reading | [Bonus Lecture](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51168473#content)
```
