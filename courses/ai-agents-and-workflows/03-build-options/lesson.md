# Choose how to build and where to run
Summary: Choose the building tools for the logic you need, then choose a host that can reach the data when the work starts.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 3 · 21–25
Kind: course
Learned: 2026-12-31
Level: Beginner
Tags: architecture, n8n, hosting, SDK
Series: AI Agents & Workflows
Part: 3

## The big idea

```compare
Three routes to a document summary | The same task fits several implementations.
Existing app | Ask for a summary | Useful for occasional work
Visual editor | Connect a form to a model | Easy to inspect each step
* Code | Define input and error handling | Easy to test unusual cases
```

A designer needs to summarize one PDF today. A team needs to summarize every upload overnight. Both can use the same model. Only the second job needs an unattended trigger, a reliable destination and someone responsible for failed runs.

## How it works

### Choose who owns the logic

A visual builder such as n8n connects **nodes**, individual operations with inputs and outputs. A developer can also call a model over HTTP, use an SDK (a library that handles the provider's request format), or adopt a framework that manages the execution loop.

A useful test is to describe a failure. If an empty PDF must produce a specific error and leave an audit record, find where you would implement and test that rule in each option.

### Place the work near its inputs

```advisor
Where can the job run? | Toggle requirements for the document processor.
place Laptop | A local program reads files while the machine is awake.
place Shared server | A service handles incoming requests for the team.
need Files must stay on this laptop | + Use local processing throughout. | - Uploading the files breaks the rule.
need Runs when the laptop is off | - The job has no running host. | + A server can receive overnight events.
need One shared endpoint | - A sleeping laptop is unreliable. | + The team has one address.
none | Revisit the constraints. A local step could prepare a permitted extract before the laptop sleeps.
```

Hosting the program and hosting the model are separate decisions. Trace the actual text sent to inference, the step where a model produces its answer. Running a Python script on your laptop can still send the document elsewhere.

## In practice

Sketch an overnight job as four boxes on paper. Label each with its owner.

| Box | Decision |
| --- | --- |
| Trigger | Who can upload a file? |
| Processor | Where does extraction run? |
| Model | Which text can leave the processor? |
| Destination | Who can read the stored result? |

If the team later asks for a chat that investigates missing data, add a list of allowed tools, a place for session history and a stopping rule. Keep the existing upload path for predictable jobs.

## Check yourself

```quiz
A local script calls a hosted model. Where does the document text go? | Whatever text the script includes in the request reaches the hosted provider.
A workflow needs custom retry rules. What should you test before switching to code? | Try expressing the failure path in the visual editor and check whether you can reproduce and inspect it.
Who handles the 2 a.m. upload if the developer's laptop sleeps? | An always-available service or queue must accept it, or the job has to wait.
```

## Keep this

- Lectures 22–23 separate who builds the system from who runs it.
- Lectures 24–25 compare code, libraries and frameworks.
- Start with one input, one result and one deliberate failure. Use the smallest setup that handles all three.
