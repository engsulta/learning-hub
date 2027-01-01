# Using & Steering AI Agents
Summary: Two agents read the same sales file. Their answers differ by $14,885.97. Trace the difference through project rules, skills and memory, then decide when the agent must wait for you.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 2, lectures 12–20
Kind: course
Learned: 2026-12-31
Level: Beginner
Tags: context engineering, tools, sandbox, AGENTS.md, skills, memory, approval
Series: AI Agents & Workflows
Part: 2
Lectures: 12-20
Tab: Steer the agent

## The big idea

You open the course's `sales.csv` and ask “How much revenue did we make?” One assistant says **$32,488.76**. Another says **$17,602.79**. Both added the numbers correctly.

Before you switch models, try to explain the gap. These are two calculations you can reproduce on the course data. The difference comes from one instruction.

```drawing
Which orders count? | The project counts completed and shipped orders. All 300 rows stay in the source file.
step | The bar represents 300 orders. Adding every total includes orders that never became sales.
step | Separate the rows by status. Which two groups would you include under the project rule?
step | Keep 147 completed and 26 shipped orders. The other 127 remain available for other questions.
step | Compare the dollar totals. The bars above count orders, so their widths tell you nothing about each group’s dollar value.
<svg viewBox="0 0 640 303">
<text class="strong start" x="20" y="28">300 orders</text><text class="end sub" x="620" y="28">One currency · USD</text><g data-only="1"><rect class="box blue" x="20" y="48" width="600" height="54" rx="12"/><text class="strong" x="320" y="80">All rows · $32,488.76</text></g>
<g data-step="2"><rect class="box accent" x="20" y="48" width="291" height="54" rx="12"/><text class="strong" x="166" y="81">147</text><text class="sub" x="166" y="132">Completed</text><rect class="box accent" x="314" y="48" width="49" height="54" rx="12"/><text class="strong" x="339" y="81">26</text><text class="sub" x="339" y="132">Shipped</text><rect class="box warm" x="366" y="48" width="89" height="54" rx="12"/><text class="strong" x="411" y="81">46</text><text class="sub" x="411" y="132">Processing</text><rect class="box warm" x="458" y="48" width="91" height="54" rx="12"/><text class="strong" x="504" y="81">47</text><text class="sub" x="504" y="132">Refunded</text><rect class="box warm" x="552" y="48" width="65" height="54" rx="12"/><text class="strong" x="585" y="81">34</text><text class="sub" x="585" y="132">Cancelled</text></g>
<g data-step="3"><rect class="box accent" x="20" y="175" width="286" height="65" rx="12"/><text class="strong" x="163" y="201">173 included</text><text class="sub" x="163" y="223">Completed + Shipped</text><rect class="box warm" x="334" y="175" width="286" height="65" rx="12"/><text class="strong" x="477" y="201">127 excluded</text><text class="sub" x="477" y="223">Processing + Refunded + Cancelled</text></g>
<g data-step="4"><text class="strong accent" x="163" y="276">$17,602.79</text><text class="strong warm" x="477" y="276">$14,885.97</text></g>

</svg>
```

The file contains an amount on every row, including cancelled orders. The project's definition tells us which amounts belong in revenue. If we were investigating cancellations, those same excluded rows would be essential.

In [Getting Started](https://engsulta.github.io/learning-hub/#/courses/ai-agents-and-workflows/01-getting-started), the harness ran the model's requested tools. Here you are the person using that harness. **What can you change before the model makes its first decision?**

## How it works

### Three ways to change the outcome

```layers
Preparing a sales analysis | Each control solves a different kind of failure.
Environment and tools | Let the agent read the sales export and run calculations.
* Instructions | Explain which statuses count toward revenue.
Skills | Give the agent a repeatable procedure for checking the figures.
```

A **tool** is an operation such as reading a file. The **environment** determines which files that operation can reach. A **sandbox** is an enforced boundary around work the program can perform. A folder mentioned in your prompt becomes a boundary only if the software enforces it.

### Pick the smallest useful workspace

```drawing
What does the agent have access to? | Reading a dataset and saving a report require separate capabilities.
step | The file reader exists, but this session has no folder attached. Giving it the filename alone cannot supply the rows.
step | Share a working copy of the sales folder. Leave unrelated documents outside the workspace.
step | Allow reports to be written in a separate output folder. Keep the original export read-only where the host supports it.
<svg viewBox="0 0 640 255">
<rect class="box ghost" x="16" y="14" width="608" height="225" rx="12"/><text class="start strong" x="35" y="42">Your computer</text><rect class="box blue" x="36" y="97" width="162" height="65" rx="12"/><text class="strong" x="117" y="123">Agent</text><text class="sub" x="117" y="145">File tools</text><rect class="box " x="340" y="55" width="256" height="65" rx="12"/><text class="strong" x="468" y="81">sales.csv</text><text class="sub" x="468" y="103">Read source</text><rect class="box " x="340" y="149" width="256" height="65" rx="12"/><text class="strong" x="468" y="175">reports/</text><text class="sub" x="468" y="197">Write output</text><g data-only="1"><text class="warm strong" x="268" y="102">No access</text></g>
<g data-step="2"><path class="line accent arrow" d="M203 114H267V88H334"/><text class="sub" x="244" y="75">Read</text></g>
<g data-step="3"><path class="line blue arrow" d="M203 148H267V183H334"/><text class="sub" x="240" y="202">Write</text></g>

</svg>
```

The course demonstrates a folder-based setup. Your app may expose different controls. If it only offers a writable folder, give it a disposable copy. If it has no file reader, look for a supported connector or upload option. A plugin can add a tool. Check what it can access before enabling it.

### When would a different model help?

A focused assistant with a single tested sales query has few decisions to make. A general assistant facing unfamiliar column names, mixed currencies and missing dates must plan several steps. A more capable model may handle that ambiguity better. Compare candidates with identical files, rules and tools.

| Symptom | First check | Why |
| --- | --- | --- |
| Cannot open the export | File access | The model never saw the rows |
| Includes cancelled orders | Definition and active instructions | The arithmetic may be correct |
| Counts repeated order IDs twice | Analysis procedure | A row may be one item in an order |
| Still mishandles unusual cases | Compare models on the same examples | You have isolated the decision that failed |

## In practice

### Reproduce the result without an AI account

Run this with Python 3 from the course's [claude-data-analysis folder](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/claude-data-analysis). It reads the file without changing it. The two assertions check the assumptions that make this short calculation valid for the demo.

```python check_sales.py
import csv
from decimal import Decimal

with open("sales.csv", newline="", encoding="utf-8-sig") as file:
    rows = list(csv.DictReader(file))

assert {r["currency"] for r in rows} == {"USD"}
assert len({r["order_id"] for r in rows}) == len(rows)

def total(orders):
    return sum(Decimal(r["total_amount"]) for r in orders)

eligible = [r for r in rows
            if r["order_status"] in {"Completed", "Shipped"}]
print(len(rows), total(rows))
print(len(eligible), total(eligible))
print(total(eligible) / len(eligible))
```

You should see 300 rows totaling $32,488.76 and 173 eligible orders totaling $17,602.79. Average order value is **$101.75** after rounding. Dividing by 300 instead would mix two different populations.

### Give the agent a test you can grade

> Using the full sales export, report revenue and average order value in USD. Follow the project definition. Show the included statuses, order count and date range. If a definition is missing, ask before choosing one.

The file spans January 3, 2024 through December 29, 2025. Ask for the full range first. A request for “last month” introduces another decision about the reference date.

## Watch out

The course project defines its own revenue measure using the order total after discounts and including tax. Another project may define revenue differently. Carry the calculation method into a new workspace only after checking its rules.

## Check yourself

```quiz
A better model still returns $32,488.76. What would you inspect first? | Ask which statuses it included and check whether it received the project's revenue rule.
Why keep the excluded orders in the file? | They are needed for other questions, such as the share of orders cancelled.
What changes if an order has three line items? | Determine what each amount represents and count distinct eligible orders before computing an average.
Can a folder name in a prompt prevent writes outside that folder? | Only the host or underlying permission system can enforce that restriction.
```

## Keep this

- Lectures 12–13 introduce instructions, skills and environment. Lectures 14–15 cover access and model choice.
- Check **access**, then **definitions**, then **procedure**. Compare models after those inputs are stable.
- Next, make the correct calculation repeatable without pasting the whole procedure into every chat.

```lectures
12 | Video | [Module Introduction](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421879#content)
13 | Video | [Three Main Ways For Controlling AI Agents You Should Know](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421881#content)
14 | Video | [Managing Agent Tools & The Environment](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421883#content)
15 | Video | [Choosing The Right Model](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421887#content)
```

# Tab: Instructions & skills

## The big idea

You got the right figures. Tomorrow a teammate opens a fresh session in the same folder and asks for a report. Which parts of today's conversation should they have to repeat?

```drawing
From a blank chat to an analysis | A skill can be available before its full instructions enter the conversation.
step | The app supplies its built-in instructions. A supported project file adds the revenue rule for this workspace.
step | The harness lists three skills by name and description. It can select a procedure without reading all three manuals.
step | The user asks for revenue. The agent loads the analytics instructions. Layout and PDF export can wait.
step | The analytics skill points to the sales data contract. The agent reads it to learn what each row and field means.
<svg viewBox="0 0 640 320">
<rect class="box ghost" x="14" y="12" width="612" height="294" rx="12"/><text class="start strong" x="32" y="39">What the model can use</text><rect class="box blue" x="28" y="55" width="276" height="65" rx="12"/><text class="strong" x="166" y="81">App instructions</text><text class="sub" x="166" y="103">Explain uncertainty</text><rect class="box accent" x="330" y="55" width="278" height="65" rx="12"/><text class="strong" x="469" y="81">Project rules</text><text class="sub" x="469" y="103">Count Completed and Shipped</text><g data-step="2"><rect class="box accent" x="28" y="140" width="186" height="42" rx="12"/><text class="mono" x="121" y="166">data-analytics</text><rect class="box " x="224" y="140" width="186" height="42" rx="12"/><text class="mono" x="317" y="166">create-report</text><rect class="box " x="420" y="140" width="186" height="42" rx="12"/><text class="mono" x="513" y="166">export-report-pdf</text></g>
<g data-step="3"><path class="line accent arrow" d="M121 186V219"/><rect class="box accent" x="28" y="225" width="222" height="65" rx="12"/><text class="strong" x="139" y="251">SKILL.md</text><text class="sub" x="139" y="273">Check the dataset first</text></g>
<g data-step="4"><path class="line arrow" d="M254 257H327"/><rect class="box blue" x="333" y="225" width="275" height="65" rx="12"/><text class="strong" x="470.5" y="251">Sales data contract</text><text class="sub" x="470.5" y="273">Verify IDs, currency and totals</text></g>

</svg>
```

A **project instruction** covers work throughout a project. A **skill** is a procedure the agent can load for a particular kind of task. A **tool** performs an operation. Reading a recipe for a report doesn't give the agent access to the sales file.

## How it works

### Decide what belongs in the project

The developer may supply a system instruction such as “Explain gaps in the available evidence.” You might never see that instruction in chat. Your project can supply more specific conventions. A single request adds today's goal.

```compare
How often should the agent see this? | Put information where it lasts for exactly as long as it is useful.
Every task here | Use this project's metric definitions | Keep customer details out of reports
* Only during analysis | Inspect IDs and currencies | Reconcile totals by status
Just this request | Compare March with April | Return a short table
```

The course includes `AGENTS.md` and `CLAUDE.md` for different hosts. These are ordinary Markdown files. A harness must discover and read the appropriate one. Some hosts apply additional rules from nested folders. Check the active working directory and which file the host recognizes before debugging the wording.

### Follow the files in the demo

```tree
Inside the course project | The analytics procedure points to its own detailed reference.
claude-data-analysis
  CLAUDE.md | Project conventions
  AGENTS.md | Instructions for another host
  sales.csv | Source data
  .claude/skills
    * data-analytics
      SKILL.md | When and how to analyze
      references
        sales-data-contract.md | Field and metric rules
    create-report | HTML layout and checks
    export-report-pdf | Print and export
```

The demo also includes a parallel `.agents/skills` directory. Folder conventions depend on the host. A custom support assistant with no file tools may ignore this entire layout.

### Read only what the task needs

In lecture 18 the instructor demonstrates **progressive disclosure**. The agent starts with a short description, opens the selected procedure and follows references when needed. A template, a validation script and a long data dictionary can stay out of an unrelated chat.

Try asking for an HTML report after the calculation. Now a second skill becomes useful. A request to change only the report's typography should leave the sales calculation alone.

## In practice

### Write a rule and a skill for different jobs

Here is a short project rule for our exercise. It records a decision that should stay consistent across analyses.

```markdown AGENTS.md
Use Completed and Shipped orders for revenue.
State the source, period and currency with each total.
Ask before combining different currencies.
```

Here is an original example of a skill that checks the work. The lines between the two sets of dashes are **metadata**. The description helps the agent decide when to open the rest.

```markdown check-sales/SKILL.md
---
name: check-sales
description: Verify sales CSV totals and order counts before reporting revenue.
---

1. Inspect order IDs, currencies and statuses.
2. Apply the project's revenue definition.
3. Group eligible orders by status and add the subtotals.
4. Compare that sum with the filtered total. Report any difference.
```

### Test whether the skill activates for the right reason

| Request | Expected behavior |
| --- | --- |
| Check the revenue total | Use the analysis procedure and report the subtotals |
| Make the existing title larger | Change presentation without recalculating revenue |
| Produce a PDF from new data | Analyze, build the report, then export |

For the first test, the completed orders contribute **$16,116.81** and shipped orders contribute **$1,485.98**. Their sum matches $17,602.79. If your host shows activity, inspect the files it read. A correct answer alone doesn't prove the intended skill ran.

## Watch out

A vague description such as “helps with reports” also matches layout work. Name the input, task and expected result. If the skill never appears in the host's available list, check the folder and metadata before rewriting the procedure.

## Check yourself

```quiz
Why keep the revenue definition outside the PDF export skill? | Analysis without a PDF must use the same definition.
A skill is listed in the session. Has the agent read its data dictionary? | Discovery can expose only the name and description. The reference needs a separate read.
A new project contains both instruction files with different rules. What should you check? | Determine which files this host loads and resolve the conflicting definitions at their source.
Why might a specialist ignore every skill folder? | Its harness may have no discovery mechanism or file access. Its tools and instructions can be built in.
```

## Keep this

- Lectures 16–17 separate developer instructions from project conventions. Lecture 18 demonstrates skill discovery.
- Compare the [AGENTS.md convention](https://agents.md/) with the [Agent Skills specification](https://agentskills.io/specification).
- This hub uses the same idea. A project rule points lesson authors to `create-learning-html`. That skill supplies the drawing format and the renderer turns the lesson into HTML.

```lectures
16 | Video | [Understanding Developer-provided System Instructions](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421891#content)
17 | Video | [Providing Your Own Instructions & Understanding AGENTS.md / CLAUDE.md](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421895#content)
18 | Video | [Understanding Agent Skills](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421899#content)
```

# Tab: Memory & approval

## The big idea

Last Friday you asked the assistant to show two key figures at the top of every report. You also approved a one-time refund for order 42. On Monday, which decision should the assistant carry into a new session?

```drawing
Two sessions, one preference | A stored preference can guide a new draft. A prior approval applies to its original action.
step | Friday’s session contains two facts with different lifetimes. Choose which one should affect Monday.
step | The harness saves the layout preference. The refund decision stays with the original transaction.
step | Monday starts with a fresh conversation. The harness retrieves the preference and supplies it to the model.
step | The new report uses two figures. A refund for another order still needs its own review.
<svg viewBox="0 0 640 298">
<text class="strong" x="110" y="30">Friday</text><text class="strong" x="320" y="30">Between sessions</text><text class="strong" x="530" y="30">Monday</text><rect class="box blue" x="16" y="54" width="188" height="65" rx="12"/><text class="strong" x="110" y="80">Report layout</text><text class="sub" x="110" y="102">Lead with two figures</text><rect class="box warm" x="16" y="168" width="188" height="65" rx="12"/><text class="strong" x="110" y="194">Order 42</text><text class="sub" x="110" y="216">Refund approved</text><g data-step="2"><path class="line arrow" d="M207 86H222"/><rect class="box accent" x="228" y="54" width="184" height="65" rx="12"/><text class="strong" x="320" y="80">Preference</text><text class="sub" x="320" y="102">Two figures first</text><path class="line arrow" d="M207 200H222"/><rect class="box " x="228" y="168" width="184" height="65" rx="12"/><text class="strong" x="320" y="194">Order history</text><text class="sub" x="320" y="216">Only order 42</text></g>
<g data-step="3"><path class="line accent arrow" d="M415 86H430"/><rect class="box accent" x="436" y="54" width="188" height="65" rx="12"/><text class="strong" x="530" y="80">New report</text><text class="sub" x="530" y="102">Revenue and orders</text></g>
<g data-step="4"><rect class="box warm" x="436" y="168" width="188" height="65" rx="12"/><text class="strong" x="530" y="194">Order 57</text><text class="sub" x="530" y="216">Awaiting review</text><text class="strong warm" x="320" y="273">A new action needs a new decision.</text></g>

</svg>
```

The course calls this first capability **memory**. A program saves a useful fact and retrieves it later. The second capability is **human review**. The program pauses an action until a person decides. The two mechanisms answer different questions.

## How it works

### A new chat can still know your preferences

A session contains the current exchange. A later session can recover a preference only if something saves it and makes it available again. That might be a built-in memory system, a file in your project or a setting the app reads on startup.

The instructor's sales assistant remembers a preference for two KPIs, or key performance indicators. In our exercise those are revenue and eligible order count. Save the choice of metrics. Recalculate their values from each new export.

```flow
A small file-based memory experiment | A saved file matters only if the next session reads it.
Choose | Keep the preference to show revenue and order count first
Save | Put the preference in memory/report.md
* Retrieve | Ask the project instructions to load that file for reporting
Apply | Calculate both values from the new input
```

If you already maintain one short project file, a separate memory folder may add little. It becomes useful when preferences change independently of the team's shared definitions. An assistant without a file reader needs another retrieval mechanism.

### Pause at the point where an action would happen

Imagine Monday’s order 57 has the same missing-delivery problem as order 42 in Section 1. This time the support agent proposes a $24 refund. This is a fictional example. Before advancing the diagram, decide when the order balance may change.

```drawing
What happens after a refusal? | The harness can keep the conversation going while the refund remains blocked.
step | The model proposes a refund. No funds have moved.
step | The harness pauses before invoking the refund tool. It presents the order, amount and reason to the reviewer.
step | The reviewer declines. The harness returns a refusal to the model and skips the refund operation.
step | The model can draft an explanation. The account still has no new refund.
<svg viewBox="0 0 640 296">
<rect class="box blue" x="14" y="22" width="186" height="65" rx="12"/><text class="strong" x="107" y="48">Model request</text><text class="sub" x="107" y="70">Order 57 · $24</text><rect class="box " x="440" y="22" width="186" height="65" rx="12"/><text class="strong" x="533" y="48">Refund tool</text><text class="sub" x="533" y="70">No execution</text><g data-step="2"><path class="line arrow" d="M204 54H219"/><rect class="box warm" x="225" y="22" width="190" height="65" rx="12"/><text class="strong" x="320" y="48">Harness pauses</text><text class="sub" x="320" y="70">Missing delivery</text><path class="line arrow" d="M320 91V123"/><rect class="box " x="225" y="129" width="190" height="65" rx="12"/><text class="strong" x="320" y="155">Human reviewer</text><text class="sub" x="320" y="177">Inspect the proposal</text></g>
<g data-step="3"><path class="line warm arrow" d="M221 161H206"/><rect class="box warm" x="14" y="129" width="186" height="65" rx="12"/><text class="strong" x="107" y="155">Declined</text><text class="sub" x="107" y="177">Tell the model</text><text class="strong warm" x="428" y="60">×</text></g>
<g data-step="4"><path class="line arrow" d="M107 197V231"/><rect class="box accent" x="14" y="237" width="612" height="44" rx="12"/><text class="strong" x="320" y="265">Draft an explanation   ·   Amount refunded $0</text></g>

</svg>
```

On approval, the harness can call the tool and inspect the result. Approval permits an attempt. A receipt or a verified order update tells you whether it succeeded. If the tool fails, the customer still needs an accurate status.

## In practice

### Make two fresh sessions disagree on purpose

1. Ask for a report with two headline figures. Save only that layout preference using a supported memory feature or a project file.
2. Start a fresh session in the same workspace. Ask for the report without repeating the layout. Inspect whether the preference was retrieved.
3. For this run only, ask for a detailed table first. Check that the exception stays local to the request.
4. Start another session with updated data. The layout should return to two figures and the numbers should change.

If old numbers appear, inspect the saved text. “Show revenue and orders” is reusable. “Show $17,602.79 and 173 orders” describes one export.

### Choose where a human belongs

```advisor
Which review policy fits this operation? | Pick the action first. Then add an account restriction to see which choices remain.
place Run automatically | Execute a permitted, low-impact operation within its defined scope.
place Ask first | Show the exact proposed change and wait for a decision.
place Block | Stop the operation and explain what requirement is missing.
need Read a permitted local sample | + The sample is already in scope. | ~ Review adds delay.. | ~ Blocking prevents the analysis.
need Change a customer balance with review | - A person must decide first. | + Review the order and amount. | ~ No change can occur.
need Access is outside the account | - The account lacks access. | - Approval cannot supply missing account rights. | + Stop before retrieving any data.
```

Test the refused path as carefully as the approved path. Give the reviewer a clear decision, then check the action log. A refusal should produce zero executions. A timeout should leave the proposal pending or expired, never silently approved.

## Watch out

A request to change $24 to $42 after approval changes the proposal. Ask the reviewer to inspect the new amount. If two tools can perform the same write, both must apply the review policy.

## Check yourself

```quiz
Why might the assistant remember a preference but forget yesterday's conversation? | The harness may retrieve a single saved preference without loading the earlier chat.
Why did a memory file have no effect in a new session? | It may never have been retrieved. Check file access and the instructions or code responsible for loading it.
A reviewer approves a refund but the service times out. What can the assistant safely report? | Approval is confirmed. Execution is uncertain. Check the transaction status before trying again.
Can the assistant draft a response after a refusal? | Yes, if drafting is permitted. It must respect the decision and leave the refund untouched.
```

## Keep this

- Lecture 19 explains cross-session memory. Lecture 20 places human review between a model request and a tool invocation.
- Before saving a fact, ask whether it will still be true in the next session. Before performing an action, check who can authorize it and what proves it succeeded.
- When you build your own agent, these features become design choices. A narrow specialist may need a single lookup and no persistent memory at all.

```lectures
19 | Video | [Understanding Agent Memory](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421905#content)
20 | Video | [Sometimes Important: Humans In The Loop](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421907#content)
```
