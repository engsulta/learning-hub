# Build a tool loop that knows when to stop
Summary: The model proposes a tool call, the application checks and runs it, and the next turn uses the result.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 5 · 66–96
Kind: course
Learned: 2026-12-31
Level: Intermediate
Tags: function calling, tools, sandbox, memory, multi-agent
Series: AI Agents & Workflows
Part: 5

## The big idea

```cycle
A request for a one-page PDF | Stop on a final answer or when the budget runs out.
Read the task
Choose an action
* Check and run
Return evidence
```

“Summarize this document” and “Make a PDF of the summary” arrive in the same chat. A fixed sequence would create a file even for the first request. An agent can choose a summary tool, inspect its result and decide whether a file is necessary.

In n8n the agent node runs this loop. In the Python examples you can see the conversation history, the available functions and the decision to continue.

## How it works

### Tell the model what it can request

A **tool definition** gives a name, purpose and expected arguments. A PDF tool might require a title and body. Its implementation is the function that actually writes a document. The application keeps a registry mapping approved names to functions.

The first version teaches a text convention for requests and parses the reply. Native function calling supplies a structured request instead. Either way, the app must decide whether to execute it.

```sequence
One function call | A request for a PDF proves nothing about the file until the writer replies.
App | Model | Offer PDF tool
Model | App | < Call 7, title and body
App | Model | Call 7, disk full
Model | App | < Offer plain text
```

### Preserve the conversation

Keep the original request, the model's call and the matching result. A **call ID** connects a result to its request when several tools are involved. A failure is useful evidence. Reporting it gives the model a chance to offer an alternative without claiming that the file exists.

### Constrain the action

A general agent can inspect a spreadsheet, run analysis and write an HTML report. That flexibility needs boundaries. Restrict file operations to the intended working folder and run executable code in an isolated environment. A path check alone cannot contain arbitrary code.

For a refund, show the order and amount to a person before the write. A rejection must reach the next turn and prevent the transaction. Apply the rule to every path that can issue a refund.

## In practice

### Run a tiny simulation

Here a fixed list stands in for model replies. The tool reads a fictional inventory. Change `stock` to `delete` in the first request to see the application refuse it.

```python loop.py
inventory = {"pen": 4}
tools = {"stock": lambda item: inventory.get(item, 0)}
replies = [{"tool": "stock", "item": "pen"}, {"done": True}]
history = []
for reply in replies[:3]:
    if reply.get("done"):
        print("Finished", history)
        break
    name = reply.get("tool")
    item = reply.get("item")
    if name not in tools or not isinstance(item, str):
        print("Rejected")
        break
    history.append((name, item, tools[name](item)))
else:
    print("Stopped without a final answer")
```

The successful trace records four pens. In a live loop each new reply would depend on the accumulated history. Limit turns and elapsed time so a repeated failure has a predictable end.

### Decide whether to delegate

A research tool can return search snippets to a report writer. If nobody opens the pages, the report writer has only snippets. Splitting work across specialists helps when each has distinct tools or a verifiable output. It also introduces a handoff where evidence can disappear.

Session history serves the current task. Long-term memory stores selected facts outside the conversation for later retrieval. Keep a saved writing preference separate from a temporary authorization.

## Check yourself

```quiz
The model returns valid PDF arguments. Can the UI show a download link now? | Wait for a successful write and a usable file reference.
Why keep the failed call in history? | It explains what was tried and lets the model choose a different response.
A tool keeps returning the same error. What must terminate the loop? | The application enforces a turn, time or retry limit even if the model keeps asking.
Two agents agree on a claim from one search snippet. How many pages did they verify? | Zero. Agreement adds no source inspection.
```

## Keep this

- Lectures 68–77 compare visual agents, [manual parsing](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/primitive-agent) and [native tools](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/sdk-backed-agent).
- Lectures 78–83 explore the [general agent](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/generic-agent) and [approval checks](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/sandbox-approval).
- Lectures 85–95 revisit tool calls, reusable classes, delegation and memory. Compare lecture 87 with the [function calling guide](https://developers.openai.com/api/docs/guides/function-calling/).
