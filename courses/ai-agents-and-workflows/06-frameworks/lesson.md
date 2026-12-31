# Trace a request through eve and CrewAI
Summary: A framework can manage the agent loop, but you still define each tool, each handoff and what counts as success.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 6 · 97–112
Kind: course
Learned: 2026-12-31
Level: Intermediate
Tags: eve, CrewAI, frameworks, Slack, delegation
Series: AI Agents & Workflows
Part: 6

## The big idea

```compare
Two ways to organize work | Start with the interaction you need to support.
eve demo | A customer asks a follow-up | Keep the conversation and tools together
CrewAI demo | A researcher hands off findings | Specify the output of each task
```

A library is code your program calls. A framework provides a structure and calls your code at defined points. In both course projects, find the place where your own code gets control back. That is where you can test the behavior that matters.

## How it works

### Follow a customer request in eve

```tree
Inside the support project | A new chat channel can reuse the same refund policy.
Support agent
  Instructions | Define the support role
  Knowledge | Store the refund policy
  Skills | Explain the review procedure
  * Tools | Look up orders and request refunds
  Channels | Local chat or Slack
```

The course uses a file-based project. A knowledge document supplies facts. A skill describes a procedure. A tool can read or change the simulated store. If an order number is ambiguous, ask which order the customer means before preparing a refund.

A **channel** carries messages to and from the agent. The Slack example needs a reachable endpoint for incoming events. Test the same refusal in local chat and in Slack. The outcome should remain the same even if the approval controls look different.

### Follow a report through CrewAI

```flow
From topic to report | A useful handoff says exactly what the next task receives.
Inputs | Topic and year
Researcher | Gather ten relevant findings
* Handoff | Pass findings to the analyst
Analyst | Expand the findings into a Markdown report
```

The agent describes who does the work, including role, goal and available tools. The task describes what to deliver. The crew coordinates execution. The course configures a researcher and reporting analyst, then starts the run with a topic and year.

Give the search capability to the researcher. If the analyst must justify every paragraph, include a source and date with each finding. A polished paragraph cannot recover evidence the first task dropped.

## In practice

### Test one boundary in each project

| Change | Expected observation |
| --- | --- |
| Deny the simulated refund | The balance stays unchanged |
| Switch the support channel | Review still happens |
| Remove sources from research | The analyst flags unsupported findings |
| Change the input year | Both tasks use the new scope |

These are acceptance tests to add. For the report, inspect the intermediate findings before grading the final Markdown. If the findings are old, fix retrieval. If they are current but the report uses an old date, inspect the handoff and reporting instructions.

## Check yourself

```quiz
A refund works in chat but bypasses approval in Slack. Where should the rule live? | Enforce it in the shared action path so both channels must pass the same check.
A report needs citations but research returns only headlines. Which task should change first? | Require the researcher to supply evidence with each finding.
A framework handles tool discovery. What still needs review? | Inspect which tools are enabled, what data they can reach and who may authorize changes.
```

## Keep this

- Lectures 98–105 walk through the [eve support project](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/framework).
- Lectures 107–112 build the [CrewAI research project](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/04-third-party/research-crew-finished). Check [task configuration](https://docs.crewai.com/en/concepts/tasks) before adapting the older example.
- To compare frameworks, trace the same failure from user request to final response.
