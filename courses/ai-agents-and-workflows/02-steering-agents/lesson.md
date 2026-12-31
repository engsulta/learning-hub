# Give an agent the right instructions and permissions
Summary: Put durable rules in project instructions, repeatable procedures in skills and permission checks in the tool that acts.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 2 · 12–20
Kind: course
Learned: 2026-12-31
Level: Beginner
Tags: instructions, skills, memory, approval
Series: AI Agents & Workflows
Part: 2

## The big idea

```layers
Preparing a weekly report | Each layer answers a different question.
Request | Which week should I summarize?
Project rules | Which totals belong in every report?
Skill | How do I build the charts?
Memory | Which layout did the reader prefer?
* Permissions | Can I send the report?
```

Imagine asking for the same report every Friday. Repeating the chart recipe in every message wastes time. Saving this week's date range as a permanent preference creates a subtler error. Next Friday the report may quietly cover the wrong week.

## How it works

### Match the information to its lifetime

Developer instructions describe the application's job. Project files such as `AGENTS.md` or `CLAUDE.md` can add local conventions when the harness reads them. Use a short rule such as “Show the reporting period beside every total.”

A **skill** is a reusable procedure. A harness can discover a skill from its description and load the detailed instructions when the request matches. A folder containing `SKILL.md` does nothing on its own. Check that the host discovers it and can access the files it references.

Memory carries selected information across sessions. A preferred currency can be useful. A previous recipient list deserves a fresh check before delivery.

### Separate advice from authority

```decision
A draft is ready | The send operation checks the decision before it runs.
Did a reviewer approve this version and recipient?
Yes | Send the approved draft
No | Keep it as a draft
```

Choose a model by trying realistic tasks, including incomplete requests. Then give it the smallest useful set of tools. A better writer still needs a reliable check before sending. If the recipient or attachment changes, review the new combination.

## In practice

Test the setup with three requests in fresh sessions.

| Request | What to inspect |
| --- | --- |
| Summarize this week | Dates and currency appear |
| Chart these totals | The chart procedure loads |
| Send it to everyone | Delivery waits for a named audience and approval |

On refusal, return that decision to the agent. It can revise the draft or stop. A second delivery tool must enforce the same rule.

## Check yourself

```quiz
The agent ignores a valid skill file. What do you check first? | Check whether this harness discovers that directory and whether the description matches the request.
Why might a report use last week's dates in a fresh chat? | A remembered value or project instruction may be supplying stale dates.
A reviewer approved a draft and the agent changed an attachment. What now? | Request approval for the changed package before delivery.
```

## Keep this

- Lectures 13–17 cover environment, model choice and instructions.
- Lectures 18–20 cover procedures, remembered context and human review.
- Keep a test where approval is refused. Verify that nothing leaves the app.
