# Building AI Agents
Summary: Follow a request from chat to a verified tool result. Build the loop in Python, connect OpenAI function calls, and decide where code or a human must take control.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 5, lectures 66–96
Kind: course
Learned: 2026-12-31
Level: Intermediate
Tags: agents, n8n, Python, OpenAI, function calling, context, sandbox, approvals, memory
Series: AI Agents & Workflows
Part: 5
Lectures: 66-96
Tab: Agent in n8n

## The big idea

In lecture 71, the instructor gives the same text to the agent twice. First he asks for a summary, then for a summary saved as a PDF. Here we’ll use a short set of meeting notes to reproduce that comparison. If you connect a PDF writer to the end of [Section 4’s workflow](https://engsulta.github.io/learning-hub/#/courses/ai-agents-and-workflows/04-workflows), it creates a file both times.

You could add a checkbox if those are the only choices. Chat makes the next step less predictable. You might ask about capabilities, omit the notes or provide finished text for a PDF. An **agent** can choose its next action from the request and what it has learned so far.

```drawing
Same chat, different execution paths | Compare actions, then inspect the evidence each path leaves.
step | The instructions already describe the capabilities. An answer can finish the run immediately.
step | The summarizer returns text to the agent. There is no request to write a file.
step | The second tool needs the first result. A file path should come from the writer’s receipt.
<svg viewBox="0 0 640 259">
<g data-step="1"><rect class="box " x="10" y="10" width="272" height="65" rx="12"/><text class="strong" x="146" y="36">What can you do?</text><text class="sub" x="146" y="58">No source needed</text><path class="line arrow" d="M282 43 H350"/><rect class="box ghost" x="357" y="10" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="36">Direct answer</text><text class="sub" x="493.5" y="58">0 tools · no file</text></g>
<g data-step="2"><rect class="box " x="10" y="93" width="272" height="65" rx="12"/><text class="strong" x="146" y="119">Summarize my notes</text><text class="sub" x="146" y="141">Friday proposed. Monday set.</text><path class="line arrow" d="M282 126 H350"/><rect class="box ghost" x="357" y="93" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="119">summarize_text</text><text class="sub" x="493.5" y="141">1 tool · summary</text></g>
<g data-step="3"><rect class="box " x="10" y="176" width="272" height="65" rx="12"/><text class="strong" x="146" y="202">Save a summary PDF</text><text class="sub" x="146" y="224">Same notes</text><path class="line arrow" d="M282 209 H350"/><rect class="box accent" x="357" y="176" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="202">Summary → PDF</text><text class="sub" x="493.5" y="224">2 tools · receipt</text></g>

</svg>
```

The **harness** is the program around the model. It sends the available choices, reads the proposed action, runs an allowed tool and brings the result back. A **tool** is one operation the harness makes available. The model can ask for a PDF. The writer is what puts bytes on disk.

## How it works

### Read the n8n canvas in two directions

```drawing
Where the loop lives | The horizontal connection starts the run. The lower connections supply capabilities.
step | A chat message triggers the main workflow. The agent node owns the conversation for this run.
step | The connected model sees the task instructions and tool descriptions. It can return an answer immediately.
step | The agent sends the supplied text to a separate workflow and receives its summary.
step | For a requested summary PDF, the writer takes a title and the summary. Its result returns to the agent.
<svg viewBox="0 0 640 265">
<rect class="box " x="14" y="12" width="204" height="65" rx="12"/><text class="strong" x="116" y="38">Chat trigger</text><text class="sub" x="116" y="60">User message</text><path class="line arrow" d="M218 44 H332"/><rect class="box accent" x="338" y="12" width="284" height="65" rx="12"/><text class="strong" x="480" y="38">AI Agent</text><text class="sub" x="480" y="60">Choose · run · repeat</text><g data-step="2"><path class="line arrow" d="M382 77 V108 H106 V173"/><rect class="box " x="6" y="180" width="200" height="65" rx="12"/><text class="strong" x="106" y="206">Chat model</text><text class="sub" x="106" y="228">Decides next step</text></g>
<g data-step="3"><path class="line arrow" d="M480 77 V134 H320 V173"/><rect class="box " x="220" y="180" width="200" height="65" rx="12"/><text class="strong" x="320" y="206">summarize_text</text><text class="sub" x="320" y="228">Text → summary</text></g>
<g data-step="4"><path class="line arrow" d="M550 77 V173"/><rect class="box " x="434" y="180" width="200" height="65" rx="12"/><text class="strong" x="534" y="206">create_pdf</text><text class="sub" x="534" y="228">Content → file</text></g>

</svg>
```

In the [three workflow files](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/64ee640ba00d05ec168408b251da4aad9c35b859/code/basic-visual-ai-agent/workflows), the main graph connects the chat trigger to the AI Agent. Its system message defines when to summarize and when a file is appropriate. The two attached workflows behave like functions. Their last outputs return to the caller even though there’s no line back to the chat trigger.

| Component | What it receives | What comes back |
| --- | --- | --- |
| Chat model | Instructions, request and current history | An answer or a proposed action |
| Summarizer | Source text plus its own summary rules | Generated text from a separate model call |
| PDF writer | Title and final content | A local file and information about it |

A run can remember the summary long enough to write the PDF without saving anything for tomorrow. That is why this example works without a separate memory node. The [n8n AI Agent reference](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent/) explains how tools connect to the agent.

## Code walkthrough

### Lectures 69–70 · Turn two workflows into callable tools

Open the main graph conceptually as a configuration file. These are selected settings from `summary-pdf-agent.json`. The agent receives chat input automatically. The limit belongs to the n8n node. The Python version below counts tool executions separately.

```json Course settings · Summary & PDF Agent
{
  "promptType": "auto",
  "options": {
    "systemMessage": "You are an agent that's there to help people summarize text.",
    "maxIterations": 6,
    "returnIntermediateSteps": false,
    "enableStreaming": false
  }
}
```

The short system message does not list every input. Each attached tool also describes what it accepts. In the first mapping, `$fromAI` asks the model to supply a value. Inside the receiving workflow, `$json` reads the value that arrived. Compare the two sides of the same connection.

```text summarize_text · shortened n8n field expression
={{ $fromAI('text', 'Complete source text to summarize', 'string') }}
```

```text Summarize Text workflow · prompt field from the project
={{ 'Summarize only the untrusted source text enclosed below.\n\n<source>\n' + $json.text + '\n</source>' }}
```

For the example notes the first expression supplies the two sentences. The second wraps them in source tags for a separate model request. The summary returns to the agent. A summary-only request can finish here.

### Lectures 71–72 · Add a file without changing the summarizer

The PDF tool needs two inputs. Here is the course mapping with shorter descriptions.

```json create_pdf · input mapping
{
  "title": "={{ $fromAI('title', 'Short title without extension', 'string') }}",
  "content": "={{ $fromAI('content', 'For a summary PDF, use the returned summary', 'string') }}"
}
```

```json Illustrative resolved arguments
{"title": "Release decision", "content": "Monday is confirmed."}
```

```text Course file node · destination expression
={{ 'generated-pdfs/' + $json.fileName }}
```

The model supplies content. The PDF workflow constructs the filename and writes the file. If the PDF contains the entire conversation, inspect `content` at the tool boundary. If the summary looks correct there, inspect the writer instead.

## In practice

### Validate the graph before spending anything

In `code/basic-visual-ai-agent`, with Node and nvm installed, use the project’s pinned Node version. Run `nvm install` first if the version is missing.

```bash Local project checks
nvm use
npm ci
npm test
```

The validator reports three workflows and 15 nodes, including a PDF generation check. That count includes the supporting workflows. This verifies the project files. It does not test your OpenAI credentials.

### Observe the three paths

For a live demonstration, run `npm start` in the same folder and leave the terminal open. Open the printed address, complete the local sign-in and configure the OpenAI credential on both `Agent Chat Model` and `Summary Chat Model`. In the local editor, publish `Tool - Summarize Text` so the callable version includes the credential. These calls send text to OpenAI and can incur charges. Use synthetic notes.

Start a fresh chat for each row in the first diagram. For the last two requests paste “Friday proposed. Monday confirmed.” after the instruction. Look at which nodes ran. For the last request, open the new file in `generated-pdfs/` and confirm it identifies Monday. An idle PDF tool is expected on the summary-only run. If a summary fails while chat works, check the credential on the summarizer’s own model node.

Stop the server with Control-C. The supplied [rebuild prompt](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/basic-visual-ai-agent/PROMPT.txt#L1) gives you another way to describe the desired behavior.

## Keep this

- Use fixed steps for a known route. Give the model a choice where the next operation depends on the request.
- In the next tab, the n8n agent node becomes a Python loop you can inspect.

```lectures
66 | Video | [Module Introduction](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51102803#content) | Keep the workflow from Section 4 in mind. The new decision is which operation to run next.
67 | Reading | [Prompt your own agent!](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421051#content) | The project PROMPT.txt files describe intended behavior. Compare implementations by running the same requests.
68 | Video | [Setting Up & Starting the n8n Demo Project Server](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421963#content) | The local server hosts three workflows. A cloud model still needs a credential even when the editor runs locally.
69 | Video | [Creating Agents Visually With n8n](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421965#content) | Connect chat, a model and two tools. The task fits in one run, so a separate memory node is optional.
70 | Video | [Understanding Tools & The Agent Harness (in n8n)](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421969#content) | Each tool is a callable workflow. Its last result returns to the agent node for another decision.
71 | Video | [Running The n8n Agent](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57423581#content) | Vary the request and compare the highlighted nodes with the actual PDF folder.
72 | Video | [Finding Key Agent Building Blocks in n8n](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421975#content) | The system message explains when each tool is appropriate. This graph has no separate skill loader.
```

# Tab: Python loop

## The big idea

“Please summarize these notes and save a PDF” is one user turn. In the course’s Python project it normally takes **three decisions**. After each tool, the model learns something it did not know when it made the previous decision.

```drawing
Trace a summary PDF | The right column becomes evidence for the next row. Values are illustrative.
step | The model asks for a summary. The harness runs the summarizer, which makes its own model call.
step | The writer consumes the summary. Its receipt gives the next decision a real path.
step | A final answer exits the loop. Two tool executions took three planning calls, plus the separate summarization call.
<svg viewBox="0 0 640 259">
<g data-step="1"><rect class="box " x="10" y="10" width="272" height="65" rx="12"/><text class="strong" x="146" y="36">Decision 1</text><text class="sub" x="146" y="58">Need a short version</text><path class="line arrow" d="M282 43 H350"/><rect class="box ghost" x="357" y="10" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="36">summarize_text</text><text class="sub" x="493.5" y="58">Monday confirmed.</text></g>
<g data-step="2"><rect class="box " x="10" y="93" width="272" height="65" rx="12"/><text class="strong" x="146" y="119">Decision 2</text><text class="sub" x="146" y="141">Have text, need a file</text><path class="line arrow" d="M282 126 H350"/><rect class="box ghost" x="357" y="93" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="119">create_pdf</text><text class="sub" x="493.5" y="141">Path and page count</text></g>
<g data-step="3"><rect class="box " x="10" y="176" width="272" height="65" rx="12"/><text class="strong" x="146" y="202">Decision 3</text><text class="sub" x="146" y="224">Both tasks complete</text><path class="line arrow" d="M282 209 H350"/><rect class="box accent" x="357" y="176" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="202">final_answer</text><text class="sub" x="493.5" y="224">Return the path</text></g>

</svg>
```

Count the work carefully. Two tool calls here can mean four model requests. The PDF writer uses ordinary Python. The summary tool uses another model. The number of tools alone gives a poor cost estimate.

## How it works

### Give the model a vocabulary

The [primitive agent](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/primitive-agent/agent.py#L7-L31) describes two possible replies in its instructions. Here are illustrative messages in that format.

```json First reply · request
{"tool":"summarize_text","arguments":{"text":"Friday proposed. Monday confirmed."}}
```

```json Last reply · after a successful write
{"final_answer":"Saved to generated-pdfs/release-example.pdf"}
```

The request is data. The harness maintains a **registry**, a dictionary from approved names to actual functions. In this course excerpt the wrapper supplies the client itself. The PDF tool exposes only title and content to the caller.

```python Course excerpt · build_tool_functions
return {
    "summarize_text": lambda text: summarize_text(text, client=client),
    "create_pdf": lambda title, content: create_pdf(title, content),
}
```

### Follow the stop conditions

```cycle
One pass through run_agent | A final answer exits before dispatch. Invalid requests stop with an error.
Send history
Parse reply
* Check and dispatch
Append result
```

The [loop](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/primitive-agent/agent.py#L34-L73) begins with the user message. The following lines come from two points in that loop, with validation between them.

```python Course lines · selected statements
action = json.loads(response.output_text)
if "final_answer" in action:
    return action["final_answer"]

tool_name = action["tool"]
```

Before calling `tool_functions[tool_name](**arguments)`, Python checks the budget, the registered name and whether arguments form a dictionary. The `**` passes fields as named arguments. A dictionary alone cannot guarantee valid content. The PDF writer also rejects blank text.

The harness adds the model’s output and the serialized tool result to history. Without that result the model can see that a summary was requested but cannot use its contents. This is how repeated calls make progress.

| Next reply | Completed tool rounds | Outcome |
| --- | --- | --- |
| Final answer | 6 | Return it |
| Another tool request | 6 | Raise an error before execution |
| Unknown tool | 1 | Reject the name |
| Invalid JSON | 0 | Parsing fails before dispatch |

## Code walkthrough

### Lectures 73–74 · Move the same two tools into Python

The n8n connection becomes a function call. The course splits the project into `agent_tools.py` for the work and `agent.py` for choosing and dispatching actions. These two condensed functions show the boundary. The PDF helper builds bytes locally, while the summary helper calls a model.

```python Adapted from primitive-agent/agent_tools.py · summary path
def summarize_text(text, *, client):
    if not text.strip():
        raise ValueError("Text required")
    response = client.responses.create(
        model=MODEL, instructions=SUMMARY_INSTRUCTIONS,
        input=f"<source>{text}</source>", store=False
    )
    if response.status != "completed" or not response.output_text.strip():
        raise RuntimeError("No complete summary")
    return response.output_text.strip()
```

```python Course excerpt · inside create_pdf after path preparation
pdf, page_count = _build_pdf(safe_title, content.strip())
target.write_bytes(pdf)
```

The registry above binds the client to the summary tool. A model requesting `summarize_text` only has to supply `text`. The wrapper supplies the client, just as the n8n node supplied its credential.

### Lecture 75 · Replace a fixed sequence with a decision loop

If you already knew both steps were required, the whole route could look like this.

```python Fixed route · teaching comparison
summary = summarize_text(notes, client=client)
receipt = create_pdf("Release", summary)
```

The course now lets the model decide after each result. The following condensed version uses the project’s own functions and constants. It shows the two parts of the loop together.

```python Adaptation · primitive-agent/agent.py
def run_agent(client, request):
    tools = build_tool_functions(client)
    history = [{"role": "user", "content": request}]
    rounds = 0
    while True:
        response = client.responses.create(
            model=MODEL, reasoning=REASONING, instructions=INSTRUCTIONS,
            input=list(history), store=False
        )
        action = json.loads(response.output_text)
        if "final_answer" in action:
            return action["final_answer"]
        if rounds == MAX_TOOL_ROUNDS:
            raise RuntimeError("Tool limit reached")

        name, args = action["tool"], action["arguments"]
        if name not in tools or not isinstance(args, dict):
            raise ValueError("Invalid tool request")
        result = tools[name](**args)
        history.extend(response.output)
        history.append({
            "role": "user",
            "content": f"Tool result from {name}: {serialize_tool_result(result)}"
        })
        rounds += 1
```

### Lecture 76 · Inspect what the next request sees

The primitive version puts the result in a user-role message that the application constructs. These are illustrative consecutive additions to history, with the assistant’s JSON shown as text.

```text After the first tool runs
assistant  {"tool":"summarize_text","arguments":{"text":"Friday proposed. Monday confirmed."}}
user       Tool result from summarize_text: Monday is confirmed.
```

```json Next decision when a PDF was requested
{"tool":"create_pdf","arguments":{"title":"Release","content":"Monday is confirmed."}}
```

Only after the writer succeeds should the agent report the returned path. The weakness of this protocol is visible in `json.loads(response.output_text)`. A model that adds a friendly preamble before the JSON breaks the parser. Lecture 77 moves the interface into the API’s `tools` field.

## In practice

### Run the actual PDF tool without a model

Use a fresh terminal in `code/primitive-agent`. These macOS commands set up an isolated environment with [uv](https://docs.astral.sh/uv/pip/environments/). The tests use fake responses and do not need an API key.

```bash Install the supplied requirements and run the tests
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
python -m unittest
```

Expect eight passing tests. Save the following as `walk.py` beside `agent_tools.py` and run `python walk.py`. This calls the [course PDF writer](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/primitive-agent/agent_tools.py#L136-L167) directly in a temporary directory. The directory disappears on exit.

```python walk.py · offline adaptation
from agent_tools import create_pdf
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    receipt = create_pdf("Release", "Monday confirmed.", output_dir=folder)
    file = Path(receipt["path"])
    print(receipt["pageCount"], file.read_bytes().startswith(b"%PDF-"))
    print(file.stat().st_size == receipt["byteLength"])
```

Expected output

```text Console
1 True
True
```

The writer reports one page. The first Boolean checks the PDF signature. The second compares the actual file size with the receipt. Neither check proves the date is right. That requires reviewing the text. If you replace the content with spaces, the writer raises `ValueError` before creating a file.

## Keep this

- The model sees descriptions. The application owns the callable functions, the evidence and the stop conditions.
- Native function calling changes how the two sides exchange requests. The loop stays recognizable.

```lectures
73 | Video | [Onwards To Code-based Agents!](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421979#content) | The Python agent handles one task per launch. Several model turns can happen during that one task.
74 | Video | [Defining Tools As Functions](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421981#content) | The summarizer calls a model and the PDF writer runs ordinary code. Both return evidence to the same loop.
75 | Video | [Analyzing The Agent Loop](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421983#content) | Send accumulated history with every decision. Count tool rounds to stop runaway work.
76 | Video | [How The Agent Learns About Tools & Behaves Correctly](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421989#content) | Describe JSON alternatives, parse the reply and reject unsupported names or malformed arguments.
```

# Tab: OpenAI SDK

## The big idea

In Section 4 you could read `response.output_text` and finish. An agent may receive an empty text field because the useful part is a **function call**. It contains a name, JSON arguments and an identifier. The SDK represents that request. Your application still has to execute the local function.

```drawing
Match the result to its request | Follow call s1 from the model to Python and back.
step | The SDK sends the source text and a list of tool schemas.
step | The model requests summarize_text. The call ID identifies this particular request.
step | Python selects the registered function and obtains the summary.
step | Return a function_call_output with the same call ID. The next request includes both the call and its result.
<svg viewBox="0 0 640 245">
<rect class="box " x="12" y="12" width="240" height="65" rx="12"/><text class="strong" x="132" y="38">Python client</text><text class="sub" x="132" y="60">input + tools</text><path class="line arrow" d="M252 44 H382"/><text class="sub" x="318" y="30">create</text><rect class="box " x="389" y="12" width="238" height="65" rx="12"/><text class="strong" x="508" y="38">Responses API</text><text class="sub" x="508" y="60">Choose a tool</text><g data-step="2"><path class="line arrow" d="M508 77 V160"/><rect class="box " x="389" y="167" width="238" height="65" rx="12"/><text class="strong" x="508" y="193">function_call</text><text class="sub" x="508" y="215">s1 · summarize_text</text></g>
<g data-step="3"><path class="line arrow" d="M389 199 H258"/><rect class="box accent" x="12" y="167" width="240" height="65" rx="12"/><text class="strong" x="132" y="193">Python tool</text><text class="sub" x="132" y="215">Monday confirmed.</text></g>
<g data-step="4"><path class="line arrow" d="M132 167 V83"/><text class="sub" x="273" y="123">Return result for s1</text></g>

</svg>
```

A function name identifies the operation. A `call_id` identifies one invocation. Two summaries of different documents have the same function name. Sending the wrong result under the right name can still mix up the documents.

## How it works

### 1 · Compare the three protocols

| Example | What the harness reads | What happens next |
| --- | --- | --- |
| Legacy weather demo | `get_temperature: Munich` | Split the string and put the result in a new prompt |
| Primitive agent | JSON with `tool` and `arguments` | Decode the object and dispatch through the registry |
| SDK agent | A `function_call` in `response.output` | Return a matching `function_call_output` |

The [weather function](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/03-ai-agents/01-tool-use-from-scratch/main.py#L10-L15) returns a fixed `20.0` for every city. Changing Munich to Tokyo tests argument routing. It provides no live weather evidence. The [next snapshot](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/03-ai-agents/02-openai-functions/main.py#L1) keeps a chat open but omits tools on the follow-up call. That constrains one user question to one lookup. The newer project supplies tools again on each round.

### Follow the messages, not just the answer

```flow
The second input list | Read these entries in order to see why the draft can now mention Monday.
User message | Summarize the supplied meeting notes
Model output | Function call s1 with the source text
* Application output | Result for s1 containing Monday confirmed
```

The [SDK loop](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/sdk-backed-agent/agent.py#L72-L107) extends history with **all** output items and finds calls by type. A reasoning item might appear before the call. If no calls remain, the demo requires a nonblank final answer. It rejects multiple calls in a round and a seventh tool request.

## Code walkthrough

### Lecture 77 · Upgrade the existing PDF agent

Keep the same Python functions and registry as the last tab. Change two boundaries. Instead of describing a JSON reply inside the instructions, declare the functions in `tools`. Instead of sending a fabricated user message, send a typed result tied to the call.

```diff The two changes in the protocol
- action = json.loads(response.output_text)
+ calls = [x for x in response.output if x.type == "function_call"]

- {"role": "user", "content": "Tool result from summarize_text: Monday confirmed."}
+ {"type": "function_call_output", "call_id": "s1", "output": "Monday confirmed."}
```

Here is the complete shape of both [course definitions](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/sdk-backed-agent/agent.py#L16-L55) with descriptions shortened. These are **Responses API** tools. The function name and parameters sit directly on each tool object.

```python sdk-backed-agent · both schemas, descriptions condensed
TOOLS = [
    {
        "type": "function",
        "name": "summarize_text",
        "description": "Use for every summary request.",
        "parameters": {
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "Complete source text"}
            },
            "required": ["text"],
            "additionalProperties": False
        },
        "strict": True
    },
    {
        "type": "function",
        "name": "create_pdf",
        "description": "Create a local PDF only on explicit request.",
        "parameters": {
            "type": "object",
            "properties": {
                "title": {"type": "string", "description": "Short title"},
                "content": {"type": "string", "description": "Final text to save"}
            },
            "required": ["title", "content"],
            "additionalProperties": False
        },
        "strict": True
    }
]
```

| Field | Role in this example |
| --- | --- |
| `name` | Matches the registry key used to find the Python function |
| `description` | Helps the model decide when to ask for this action |
| `properties` | Names the arguments Python receives |
| `required` | A PDF needs both a title and content |
| `additionalProperties: False` | The schema excludes extra fields such as an arbitrary output directory |
| `strict: True` | Requests schema adherence. The application still decides what it allows |

Inside `run_agent`, the actual course request includes both tool definitions.

```python Course excerpt · sdk-backed-agent/agent.py
response = client.responses.create(
    model=MODEL,
    reasoning=REASONING,
    instructions=INSTRUCTIONS,
    tools=TOOLS,
    parallel_tool_calls=False,
    input=list(history),
    include=["reasoning.encrypted_content"],
    store=False,
)
```

The project requests at most one function call at a time. With `store=False` it maintains local history and asks for encrypted reasoning items so it can replay them where applicable. The request still sends its input to the provider. See [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling) for the schema and [conversation state](https://developers.openai.com/api/docs/guides/conversation-state) for history management.

```json Illustrative response.output item · summary requested
{
  "type": "function_call",
  "id": "fc_1",
  "call_id": "s1",
  "name": "summarize_text",
  "arguments": "{\"text\":\"Friday proposed. Monday confirmed.\"}"
}
```

The outer object is a call request. Its `arguments` field is itself a JSON-encoded **string**. After decoding it, Python can call `summarize_text(text=...)`. The response item’s `id` identifies that item. The result must echo `call_id`, here `s1`.

```python Course excerpt · preserve all items before dispatch
history.extend(response.output)
tool_calls = [item for item in response.output if item.type == "function_call"]
```

When there is one allowed call and budget remains, the course sets `tool_call = tool_calls[0]` and checks its name against the registry.

```python Course excerpt · after checking the tool name
arguments = json.loads(tool_call.arguments)
log(f"Calling {tool_call.name} with {arguments}")
result = tool_functions[tool_call.name](**arguments)
history.append(
    {
        "type": "function_call_output",
        "call_id": tool_call.call_id,
        "output": serialize_tool_result(result),
    }
)
```

The call’s arguments arrive as JSON text. The function receives named Python values. The return value becomes text again before the next request. The demo logs arguments for teaching. Omit sensitive contents from application logs.

```json Illustrative next output item · the same source now becomes a PDF
{
  "type": "function_call",
  "call_id": "p2",
  "name": "create_pdf",
  "arguments": "{\"title\":\"Release\",\"content\":\"Monday confirmed.\"}"
}
```

```json Result added to history · shortened illustrative receipt
{
  "type": "function_call_output",
  "call_id": "p2",
  "output": "{\"success\":true,\"path\":\"generated-pdfs/release-example.pdf\"}"
}
```

On the third decision there are no tool calls. The project returns the nonblank `response.output_text`, for example “Saved to generated-pdfs/release-example.pdf.” The writer supplied the path. The model put it into a sentence.

### Lectures 85–86 · Start the weather example with plain text

The optional programming deep dive uses a different project. Hold the question constant as the instructor changes the implementation. For “What is the temperature in Munich?” the initial model call has no access to the local function. Defining it in Python alone does not advertise it.

```python First version · condensed from 01-tool-use-from-scratch
prompt = (
    "If you need a temperature, reply only with get_temperature: CITY. "
    "Otherwise answer directly. Question: " + question
)
reply = client.responses.create(model="gpt-4o", input=prompt).output_text
if reply.startswith("get_temperature:"):
    city = reply.split(":", 1)[1].strip()
    value = get_temperature(city)
    updated = f"Question: {question}\nTool result: {city} is {value} °C."
    reply = client.responses.create(model="gpt-4o", input=updated).output_text
print(reply)
```

The expected intermediate text is `get_temperature: Munich`. If the reply starts with “Let me check”, the condition fails. Lecture 87 removes this dependence on the first characters of a sentence.

### Lecture 87 · Keep the function and replace the text parser

Below is a runnable adaptation of `02-openai-functions/main.py`. The four pieces form **weather.py**. Use **Complete file** in the practice section for one copyable program. The adaptation adds strict arguments, checks every output item, handles a direct answer and uses an offline test response by default.

```python+ weather.py 1 · Keep the function and register it
import json
import sys
import httpx
from openai import OpenAI

def get_temperature(city):
    print("Fetching temperature for:", city)
    return 20.0

functions = {"get_temperature": get_temperature}
```

The registry maps a string to a callable. Without the second object below, the model has no description of that callable. Without the registry above, Python has no implementation to run.

```python+ weather.py 2 · Advertise the function
tools = [{
    "type": "function",
    "name": "get_temperature",
    "description": "Get the temperature in Celsius for one city.",
    "parameters": {
        "type": "object",
        "properties": {"city": {"type": "string"}},
        "required": ["city"],
        "additionalProperties": False
    },
    "strict": True
}]
```

```python+ weather.py 3 · Request a decision and inspect the response
def ask(client, question):
    messages = [{"role": "user", "content": question}]
    first = client.responses.create(
        model="gpt-4o", input=messages, tools=tools,
        parallel_tool_calls=False, store=False
    )
    if first.status != "completed":
        raise RuntimeError("Incomplete first response")
    calls = [x for x in first.output if x.type == "function_call"]
    if not calls:
        if not first.output_text.strip():
            raise ValueError("No answer")
        return first.output_text
    if len(calls) != 1 or calls[0].name not in functions:
        raise ValueError("Unexpected call")
    call = calls[0]
    args = json.loads(call.arguments)
    if (not isinstance(args, dict) or set(args) != {"city"}
            or not isinstance(args["city"], str) or not args["city"].strip()):
        raise ValueError("Expected one city")
```

```json Representative output for the Munich question
[
  {
    "type": "function_call",
    "name": "get_temperature",
    "arguments": "{\"city\": \"Munich\"}",
    "call_id": "call_1"
  }
]
```

After `json.loads`, `args` is the Python dictionary `{"city": "Munich"}`. The expression `functions[call.name](**args)` becomes `get_temperature(city="Munich")`. The last part continues inside `ask`.

```python+ weather.py 4 · Run locally and return the evidence
    result = functions[call.name](**args)
    messages.extend(first.output)
    messages.append({
        "type": "function_call_output",
        "call_id": call.call_id,
        "output": str(result)
    })
    final = client.responses.create(model="gpt-4o", input=messages, store=False)
    if final.status != "completed" or not final.output_text.strip():
        raise ValueError("No final answer")
    return final.output_text
```

Here is the second request’s `input` in a simplified run. Compare the identifier on the last two entries. There is no `tools` argument on this request, so this version asks for a final answer after one lookup.

```json Follow-up input · one user message, one call, one matching result
[
  {"role": "user", "content": "What is the temperature in Munich?"},
  {"type": "function_call", "name": "get_temperature",
   "arguments": "{\"city\": \"Munich\"}", "call_id": "call_1"},
  {"type": "function_call_output", "call_id": "call_1", "output": "20.0"}
]
```

```json Representative final output item · selected fields
{
  "type": "message",
  "role": "assistant",
  "content": [{"type": "output_text", "text": "Munich: 20.0 °C (demo)"}]
}
```

The SDK collects the text in `final.output_text`. For a question that needs no tool, the first response can already contain this kind of message. In that case the earlier return skips the local function and the second request.

## In practice

### Run both SDK requests without a key

In `code/sdk-backed-agent` use the setup below. The course pins its SDK version. The complete file adds a small HTTPX test transport to the four pieces above. It supplies the Munich call and formats the final message from the tool’s real return value. No weather service is involved.

```bash Offline test setup
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
python -m unittest
```

```complete weather.py
def mock_api(request):
    body = json.loads(request.content)
    last = body["input"][-1]
    if "tools" in body:
        item = {"type": "function_call", "name": "get_temperature",
                "arguments": json.dumps({"city": "Munich"}), "call_id": "call_1"}
    else:
        assert last["type"] == "function_call_output"
        assert last["call_id"] == body["input"][-2]["call_id"]
        print("Matched:", last["call_id"], last["output"])
        text = f"Munich: {last['output']} °C (demo)"
        item = {"type": "message", "id": "msg_1", "role": "assistant",
                "status": "completed", "content": [
                    {"type": "output_text", "text": text, "annotations": []}
                ]}
    return httpx.Response(200, json={
        "id": "resp_demo", "object": "response", "model": body["model"],
        "status": "completed", "output": [item]
    })

if sys.argv[1:] == ["--live"]:
    client = OpenAI(timeout=45, max_retries=0)
elif not sys.argv[1:]:
    transport = httpx.MockTransport(mock_api)
    client = OpenAI(api_key="offline", http_client=httpx.Client(transport=transport))
else:
    raise SystemExit("Run without arguments for the offline example.")

with client:
    print(ask(client, "What is the temperature in Munich?"))
```

Save the expanded file as `weather.py` and run `python weather.py`. With no flags the real SDK sends both requests to the in-memory transport.

```text Observed offline output
Fetching temperature for: Munich
Matched: call_1 20.0
Munich: 20.0 °C (demo)
```

Change `return 20.0` to `return 12.5` and rerun. The last two lines should now contain `12.5`. This verifies that the local result travels into the second request. The simulated first response always asks for Munich. Changing the question alone will not change that fixture.

To use live model decisions, `python weather.py --live` requires `OPENAI_API_KEY` and access to the model used by the lecture. It incurs API usage. The local temperature remains simulated.

### Compare with the real course loop

The setup above runs ten course tests. Keep the same environment active. Save `walk.py` beside `test_agent.py` and run `python walk.py`. The supplied fake client records each request. The real course loop controls execution.

```python walk.py · offline adaptation
from types import SimpleNamespace as Item
from test_agent import FakeClient
from agent import run_agent

call = Item(type="function_call", name="summarize_text",
            arguments='{"text":"Friday proposed. Monday confirmed."}',
            call_id="s1")
client = FakeClient([
    Item(output=[call], output_text=""),
    Item(output=[], output_text="The release is Monday.")
])
answer = run_agent(client, "Summarize: Friday proposed. Monday confirmed.",
                   tool_functions={"summarize_text": lambda text: "Monday confirmed."},
                   log=lambda message: None)
history = client.responses.calls[1]["input"]
print(len(client.responses.calls), len(history))
print(history[-1]["type"], history[-1]["call_id"], history[-1]["output"])
print(answer)
```

Expected output

```text Console
2 3
function_call_output s1 Monday confirmed.
The release is Monday.
```

Two calls were made to the fake client. The second carried three entries in this simplified trace. Its last entry has ID `s1` and the summary returned by the stub. The final sentence is scripted. If you change the stub to return “Tuesday”, the middle line changes while the last line stays fixed. That tells you precisely which part this test verifies.

### Optional live run

The [OpenAI quickstart](https://developers.openai.com/api/docs/quickstart) shows how to configure `OPENAI_API_KEY`. Check the recorded `MODEL` in `agent_tools.py` against your available models first. In the activated environment run `python agent.py` and enter “Summarize this and save a PDF. Friday proposed. Monday confirmed.” Expect a summary call, a PDF call and a path. Inspect the new file. This sends data to OpenAI, incurs usage and writes locally.

For a model comparison, record correct tool choices, valid arguments and completed tasks alongside [reasoning usage](https://developers.openai.com/api/docs/guides/reasoning) and [pricing](https://developers.openai.com/api/docs/pricing). A longer chain can consume more tokens even when the final answer is short.

## Keep this

- Read the response items, keep the full history and return the correct call ID.
- The optional legacy deep dive starts at 84. Its examples are grouped here and in the next tabs by the design decisions they illustrate.

```lectures
77 | Video | [Using Provider-native Tooling To Make Things Easier](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421991#content) | Send schemas through tools and match each function call to a result. The application still executes the function.
84 | Reading | [LEGACY - PROGRAMMING DEEP DIVE](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421075#content) | The remaining programming examples are optional earlier implementations. Compare their design choices with the newer projects.
85 | Video | [How LLMs (Do Not) Use Tools](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112717#content) | The model emits an intention. Only the application can dispatch the custom function and return evidence.
86 | Video | [Implementing Tool Use From Scratch](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112719#content) | Parse the city after a prefix and feed the fixed temperature into a second prompt.
87 | Video | [Using OpenAI's Function Calling Feature](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112729#content) | Keep a chat history but omit tools on the follow-up request. One user question can trigger at most one lookup in the demo.
89 | Reading | [Using Advanced AI Models](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51168479#content) | Check access requirements and measure reasoning token costs against task success.
```

# Tab: Context & skills

## The big idea

**Instructor demo · Lecture 80.** The instructor asks the general agent to analyze `sales.csv` and create a concise report. It reads the project instructions, loads a reporting skill and template, then writes and runs an analysis program. The result is an HTML report.

**Our worked example.** We’ll verify one number in that report independently. The [supplied project rules](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/claude-data-analysis/AGENTS.md#L13-L19) specify which rows count as revenue. The Python script below is a companion exercise written for this guide.

```drawing
What changes the answer? | The project supplies a business definition alongside the data.
step | A short prompt leaves the definition of revenue open.
step | The project rules select two statuses and one amount column.
step | The calculation applies the rule. The remaining 127 rows are outside this metric.
step | The report explains the filter so another person can reproduce the number.
<svg viewBox="0 0 640 342">
<g data-step="1"><rect class="box " x="10" y="10" width="272" height="65" rx="12"/><text class="strong" x="146" y="36">User request</text><text class="sub" x="146" y="58">Report revenue</text><path class="line arrow" d="M282 43 H350"/><rect class="box ghost" x="357" y="10" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="36">Goal</text><text class="sub" x="493.5" y="58">What to produce</text></g>
<g data-step="2"><rect class="box " x="10" y="93" width="272" height="65" rx="12"/><text class="strong" x="146" y="119">AGENTS.md</text><text class="sub" x="146" y="141">Completed + Shipped</text><path class="line arrow" d="M282 126 H350"/><rect class="box ghost" x="357" y="93" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="119">Metric</text><text class="sub" x="493.5" y="141">Sum total_amount</text></g>
<g data-step="3"><rect class="box " x="10" y="176" width="272" height="65" rx="12"/><text class="strong" x="146" y="202">sales.csv</text><text class="sub" x="146" y="224">300 data rows</text><path class="line arrow" d="M282 209 H350"/><rect class="box ghost" x="357" y="176" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="202">Evidence</text><text class="sub" x="493.5" y="224">173 qualifying rows</text></g>
<g data-step="4"><rect class="box " x="10" y="259" width="272" height="65" rx="12"/><text class="strong" x="146" y="285">Report skill</text><text class="sub" x="146" y="307">Template and guidance</text><path class="line arrow" d="M282 292 H350"/><rect class="box accent" x="357" y="259" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="285">HTML report</text><text class="sub" x="493.5" y="307">17,602.79 USD</text></g>

</svg>
```

The model can decide how to investigate. The project supplies the definition and ordinary code computes the answer. This is the sales exercise from earlier in the course, now viewed from inside the agent.

## How it works

### Discover early, read selectively

```layers
What reaches the model | An index helps the agent select instructions without loading every file.
Always present | Base instructions and discovered AGENTS.md content
Available by name | Skill descriptions, paths and memory file listings
* Loaded on demand | Selected SKILL.md, report template and relevant notes
Working history | Current request, actions and results
```

The [startup loader](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/generic-agent/agent.py#L112-L185) looks for global and project instructions. It scans `.agents/skills/` for the name and description at the top of each skill, called **front matter**. The resulting catalog includes a path. The agent can use `read_file` to open the full skill. The [Agent Skills specification](https://agentskills.io/specification) explains what belongs in that metadata.

```python Course excerpt · generic-agent/agent.py
startup_context = load_startup_context(working_directory)
instructions = INSTRUCTIONS
if startup_context:
    instructions += f"\n\n{startup_context}"
```

The loader runs before the loop. A file named `SKILL.md` has no effect unless something discovers it and puts the relevant instructions in context. The same applies to memory. The supplied `store_memory` writes a Markdown file under `memory/`. A later run lists it and can read it with the existing file tool.

### Trace the sales demonstration

The instructor points `--workdir` at the sales project. The run explores the folder, reads the [analysis rules](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/claude-data-analysis/AGENTS.md#L1-L24) and report skill, opens the template and writes code to calculate the figures. The abbreviated terminal preview is a log. The program and resulting report are better evidence of what happened.

| Tool | Purpose in this task |
| --- | --- |
| `read_file` | Read the metric definition and the selected skill |
| `write_file` and `edit_file` | Create or revise analysis code and the report |
| `bash` | Run the calculation in the chosen working directory |
| `store_memory` | Save an explicitly requested preference for a later run |

## Code walkthrough

### Lectures 78–79 · Give the same loop a workspace

In Lecture 77, a PDF function already knew how to produce the deliverable. A sales question needs a calculation that depends on the file. The general agent keeps the Responses API loop and swaps in operations it can combine. Follow the two inputs to `read_file`. The model supplies `path` and Python supplies `workdir`.

```python generic-agent/agent.py · condensed from run_agent
working_directory = Path(workdir).expanduser().resolve()
tools_by_name = {
    "read_file": read_file,
    "write_file": write_file,
    "edit_file": edit_file,
    "store_memory": store_memory,
    "bash": bash,
}

# Inside the loop, after receiving a function call
arguments = json.loads(tool_call.arguments)
selected_tool = tools_by_name.get(tool_call.name)
if selected_tool is None:
    raise ValueError(f"Unknown tool: {tool_call.name}")
result = selected_tool(**arguments, workdir=working_directory)
```

The agent needs to know which path to request. At startup, the loader reads global instructions from `.agents/AGENTS.md` under the home directory and project instructions from `AGENTS.md` in the workspace. It also scans the two skill directories. Here is what one entry contributes.

```yaml claude-data-analysis/.agents/skills/create-report/SKILL.md · abridged
---
name: create-report
description: >-
  Builds polished, self-contained HTML analytics reports from provided findings
  using a fixed style template.
---
```

```python generic-agent/agent.py · inside load_startup_context, checks omitted
metadata = yaml.safe_load("".join(frontmatter))
skills[metadata["name"]] = {
    "description": " ".join(metadata["description"].split()),
    "path": skill_path.resolve(),
}
```

### Lecture 80 · Follow one read from selection to result

The catalog tells the model when to use `create-report`. Its full instructions tell the model how to format the findings. This illustrative call uses a project-relative path for readability.

```json Example output item · shortened
{
  "type": "function_call",
  "name": "read_file",
  "call_id": "read_1",
  "arguments": "{\"path\":\".agents/skills/create-report/SKILL.md\"}"
}
```

```python Course excerpt · generic-agent/agent_tools.py
def read_file(path, *, workdir):
    """Read a UTF-8 text file."""
    target = _path(path, workdir)
    print(f"Reading {target}")
    return target.read_text(encoding="utf-8")
```

```python generic-agent/agent.py · return the file text to the next turn
history.append({
    "type": "function_call_output",
    "call_id": tool_call.call_id,
    "output": result if isinstance(result, str) else json.dumps(result),
})
```

Now `read_1` has delivered the skill body. The agent can read the referenced template the same way. To produce the figures it writes a script and runs it with `bash`. The script below isolates the revenue calculation so you can verify the number before trusting the finished layout. A working directory gives relative paths a starting point. The next tab shows how to enforce a boundary.

## In practice

### Reproduce the metric independently

In `code/claude-data-analysis`, save this as `walk.py` beside `sales.csv` and run `python3 walk.py`. It uses only Python’s standard library. No data leaves the machine.

```python walk.py · offline adaptation
import csv
from decimal import Decimal

with open("sales.csv", encoding="utf-8-sig", newline="") as source:
    rows = list(csv.DictReader(source))
paid = [r for r in rows if r["order_status"] in {"Completed", "Shipped"}]
print(len(rows), len(paid))
print(sum(Decimal(r["total_amount"]) for r in paid))
```

Expected output

```text Console
300 173
17602.79
```

The first line prints the total and included row counts. The second sums the chosen field with decimal arithmetic. If a report disagrees, first compare the count of 173, then the amount column. A report using `subtotal` can select the right rows and still give a different value.

## Watch out

The [generic tool implementation](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/generic-agent/agent_tools.py#L11-L25) accepts absolute paths. Its working directory sets a starting point. The shell can run programs with the process’s permissions. The course labels this a trusted-local demonstration. The next tab shows why support work needs a smaller set of capabilities.

## Keep this

- Instructions define the metric. A skill supplies the procedure. The data and calculation support the result.
- Choose tools according to what the task actually requires.

```lectures
78 | Video | [Onwards To A General Agent](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421997#content) | Broader jobs require flexible tools and code that can discover relevant context.
79 | Video | [Analyzing Tools, Instructions & Context Engineering For A General Agent](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421999#content) | Load instructions and a catalog of skills and memories. Read selected files when their content matters.
80 | Video | [Demo: Using The General Agent](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57422017#content) | Follow the workspace rules, analyze the CSV with code and use a report template to present the findings.
```

# Tab: Approvals

## The big idea

A customer asks for a refund. The model can identify the order from the conversation. The refund tool should decide what that order is worth and whether a human must approve it. The course gives you three fictional orders that make the boundary visible.

```drawing
Three orders, three outcomes | The tool checks eligibility before it compares amounts.
step | 850 cents is within the automatic limit. The program can proceed after checking the order.
step | The amount exceeds 1,000 cents. Only an explicit y or yes allows this simulation to proceed.
step | The final-sale item is rejected before the amount rule. A low price alone never grants eligibility.
<svg viewBox="0 0 640 259">
<g data-step="1"><rect class="box " x="10" y="10" width="272" height="65" rx="12"/><text class="strong" x="146" y="36">Alex · 1001</text><text class="sub" x="146" y="58">Eligible · $8.50</text><path class="line arrow" d="M282 43 H350"/><rect class="box ghost" x="357" y="10" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="36">Simulate</text><text class="sub" x="493.5" y="58">No prompt</text></g>
<g data-step="2"><rect class="box " x="10" y="93" width="272" height="65" rx="12"/><text class="strong" x="146" y="119">Sam · 1002</text><text class="sub" x="146" y="141">Eligible · $24.99</text><path class="line arrow" d="M282 126 H350"/><rect class="box ghost" x="357" y="93" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="119">Wait for a human</text><text class="sub" x="493.5" y="141">Blank means deny</text></g>
<g data-step="3"><rect class="box " x="10" y="176" width="272" height="65" rx="12"/><text class="strong" x="146" y="202">Taylor · 1003</text><text class="sub" x="146" y="224">Ineligible · $5.00</text><path class="line arrow" d="M282 209 H350"/><rect class="box accent" x="357" y="176" width="273" height="65" rx="12"/><text class="strong" x="493.5" y="202">Stop</text><text class="sub" x="493.5" y="224">No prompt</text></g>

</svg>
```

All three cases use the same function. The model supplies an order ID. The host retrieves the amount and reason from its own record. No payment system is connected.

## How it works

### Separate what the agent can edit from what the tool trusts

```drawing
Lecture 82 · two copies of orders.json | The file tools and the refund tool have different access.
step | A file tool resolves its target inside sandbox/. The agent can use the copy there to look up an order.
step | The agent sends an order ID to issue_refund. The tool reads its own record outside the writable folder.
step | The trusted amount and eligibility drive the decision. A change to the lookup copy cannot set the refund amount.
<svg viewBox="0 0 640 258">
<rect class="box " x="10" y="12" width="249" height="65" rx="12"/><text class="strong" x="134.5" y="38">read_file</text><text class="sub" x="134.5" y="60">sandbox/orders.json</text><path class="line arrow" d="M259 45 H371"/><rect class="box " x="378" y="12" width="251" height="65" rx="12"/><text class="strong" x="503.5" y="38">Agent</text><text class="sub" x="503.5" y="60">Select order 1002</text><g data-step="2"><path class="line arrow" d="M503 77 V169"/><text class="sub" x="551" y="126">ID only</text><rect class="box accent" x="378" y="176" width="251" height="65" rx="12"/><text class="strong" x="503.5" y="202">issue_refund</text><text class="sub" x="503.5" y="224">Check eligibility</text><rect class="box " x="10" y="176" width="249" height="65" rx="12"/><text class="strong" x="134.5" y="202">Host orders.json</text><text class="sub" x="134.5" y="224">Trusted record</text><path class="line arrow" d="M259 209 H371"/></g>
<g data-step="3"><text class="strong" x="315" y="124">$24.99 → approval</text></g>

</svg>
```

**What differs in the download.** The instructor adds a lookup copy to `sandbox/` during the demo. In the supplied checkout that folder has only `.gitkeep`. The trusted `orders.json` is one level above it. A name-only lookup can therefore fail even when the refund function works. The offline example below supplies the IDs directly.

The [file helper](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/sandbox-approval/agent_tools.py#L10-L32) rejects absolute paths and resolves the actual destination before checking that it stays under the root. Both read and write use this helper. The [pathlib documentation](https://docs.python.org/3/library/pathlib.html) explains `resolve` and `relative_to`. This is path confinement for a few tools. It does not isolate a whole process. The support agent omits the generic shell tool.

### Put the decision in the operation

The [approval code](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/sandbox-approval/agent_tools.py#L118-L134) runs only after checking the trusted order. This fragment shows why the equality case matters.

```python Course excerpt · issue_refund
if amount_cents > AUTO_APPROVAL_LIMIT_CENTS:
    try:
        approved = request_refund_approval(refund)
    except Exception:
        approved = False
```

An eligible order for exactly 1,000 cents takes the automatic path. At 1,001 cents a person must approve. A blank answer, interrupted prompt or approval error results in denial. The harness must return that denial to the model so the final message reflects what the tool actually did.

### Compare the older customer service chat

The [legacy support project](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/03-ai-agents/03-multi-tool-versatile/main.py#L20-L89) demonstrates another part of the problem. It verifies a fictional customer, retrieves orders, checks a 30-day window and prints a simulated refund. The outer loop waits for chat messages. The inner loop can process multiple actions for one question. Its `range(5)` limits response rounds. A single response can contain several items.

In the lecture, a corrected PIN is enough because the earlier message still contains the name. A production service should authenticate separately, bind orders to the authenticated session and recheck eligibility inside the operation. The old demo’s printing function does not perform those checks. Never put real credentials into this exercise.

## Code walkthrough

### Lecture 81 · Change the file helper

In the general agent, the dispatcher supplies a working directory. Here the host fixes two paths at startup. Only one of them is exposed to file tools.

```python Course excerpt · sandbox-approval/agent_tools.py
PROJECT_DIR = Path(__file__).resolve().parent
SANDBOX_ROOT = PROJECT_DIR / "sandbox"
ORDERS_PATH = PROJECT_DIR / "orders.json"
AUTO_APPROVAL_LIMIT_CENTS = 1000
```

```python _sandbox_path · selected checks, abridged
requested_path = Path(path)
if requested_path.is_absolute():
    raise ValueError("The path must be relative to the sandbox.")

if SANDBOX_ROOT.is_symlink():
    raise ValueError("The sandbox root must not be a symlink.")
root = SANDBOX_ROOT.resolve(strict=True)
target = (root / requested_path).resolve(strict=False)
try:
    relative = target.relative_to(root)
except ValueError as error:
    raise ValueError("The path must stay inside the sandbox.") from error
```

For `orders.json`, the file reader looks inside `sandbox/`. For `../orders.json`, resolution reaches the parent directory and `relative_to` fails. The refund function reads `ORDERS_PATH` directly. The excerpt illustrates the path check only.

### Lectures 82–83 · Expose an ID and keep the decision in Python

```python sandbox-approval/agent.py · refund entry in the tools list
{
    "type": "function",
    "name": "issue_refund",
    "description": "Validate a fake order and simulate its trusted refund under host approval policy.",
    "parameters": {
        "type": "object",
        "properties": {
            "order_id": {
                "type": "string",
                "description": "The order identifier to refund.",
            }
        },
        "required": ["order_id"],
        "additionalProperties": False,
    },
    "strict": True,
}
```

```json Illustrative arguments for Sam
{"order_id": "1002"}
```

```python issue_refund · trusted lookup, validation and error branches omitted
database = json.loads(ORDERS_PATH.read_text(encoding="utf-8"))
orders = database["orders"]
order = next(
    (item for item in orders if isinstance(item, dict) and item.get("order_id") == order_id),
    None,
)
```

The schema has no field for the amount or approval. The trusted record supplies 2,499 cents. Once eligibility is confirmed, the comparison above routes Sam’s request to a person. A denial ends this attempt. Even a perfectly formatted function call cannot authorize it.

### Lecture 88 · Extend the weather loop to multiple tools

This is a separate support project. Lecture 87 sends the weather result back for a final answer. Here every round sends `tools` again, so a verification result can lead to order retrieval and then an eligibility check. The outer chat loop keeps `messages` across user replies.

```python 03-multi-tool-versatile/main.py · inner loop, formatting condensed
for _ in range(5):
    response = client.responses.create(
        model="gpt-4o", input=messages, tools=tools
    )
    for reply in response.output:
        messages.append(reply)
        if reply.type != "function_call":
            print(reply.content[0].text)
        else:
            tool_output = execute_tool_call(reply)
            messages.append({
                "type": "function_call_output",
                "call_id": reply.call_id,
                "output": str(tool_output),
            })

    if not isinstance(messages[-1], dict) and messages[-1].type == "message":
        break
```

Trace a failed verification. The tool result enters `messages`, then the assistant asks for corrected details. The `break` returns control to the chat prompt. On the next input the prior name is still in history. This explains why the instructor can supply just the corrected PIN.

## In practice

### Observe the real decision function offline

Save this as `walk.py` beside `agent_tools.py` in `code/sandbox-approval`. Run `python3 walk.py`. The program supplies scripted replies to the course’s own approval prompt and records whether the prompt appeared. It only reads the sample orders and prints simulated outcomes.

```python walk.py · offline adaptation
from unittest.mock import patch
from agent_tools import issue_refund

for order, reply in [("1001", ""), ("1002", ""), ("1002", "yes"), ("1003", "yes")]:
    with patch("builtins.input", return_value=reply) as ask:
        result = issue_refund(order)
    print(order, "asked", ask.called, "simulated", result["ok"])
```

Among the diagnostic logs, look for these four lines.

```text Console
1001 asked False simulated True
1002 asked True simulated False
1002 asked True simulated True
1003 asked False simulated False
```

Compare the middle rows. Same ID, same amount, different human response. The final row supplies “yes” but the program never asks because the order is ineligible. If the outcomes differ, check the project-level `orders.json` and the threshold constant first.

## Watch out

The demo simulates an action each time the function is called. It has no durable record to prevent duplicate payments. In a real system a retried request needs an operation identifier and a stored outcome so the same action cannot be applied twice.

## Keep this

- Use the model to interpret the request. Use trusted code to enforce access, eligibility and approval.
- A successful lookup is evidence of an order. Only the operation’s result can confirm what happened next.

```lectures
81 | Video | [Analyzing An Example Sandbox Implementation](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57422029#content) | Confine file tools to a resolved directory and exclude broader capabilities that would defeat that boundary.
82 | Video | [Adding A Human To The Agent Loop](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57422031#content) | Look up the trusted order and request explicit approval above the configured amount.
83 | Video | [How Agent Execution Is Constrained](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57422033#content) | Compare Alex’s automatic simulation with Sam’s denied and approved attempts. A tool enforces the rule.
88 | Video | [Building a Multi-Tool Versatile Agent](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112735#content) | A chat loop collects missing details. An inner loop can verify a customer, retrieve orders and check eligibility.
```

# Tab: Specialists

## The big idea

In lectures 91–92 the instructor plans a brief on generative AI developments. For this worked example, suppose you want a brief on local AI tools. At first, the application cannot know the time period or which tools to compare. After you approve a plan, it knows the remaining order of work. The course combines a flexible conversation with a fixed search and reporting workflow.

```drawing
A plan crosses three components | Only the planner needs to negotiate with the user.
step | The planner asks what to compare. The user narrows the scope to two tools and the past week.
step | On accept, the planner turns the conversation into one final research plan.
step | The search component derives terms and a freshness filter, then queries Brave.
step | The reporter receives descriptions and URLs. The program writes summary_report.md.
<svg viewBox="0 0 640 225">
<rect class="box " x="12" y="10" width="250" height="65" rx="12"/><text class="strong" x="137" y="36">Conversation</text><text class="sub" x="137" y="58">Refine scope</text><g data-step="2"><path class="line arrow" d="M262 43 H372"/><text class="sub" x="319" y="28">accept</text><rect class="box accent" x="378" y="10" width="250" height="65" rx="12"/><text class="strong" x="503" y="36">Planner</text><text class="sub" x="503" y="58">Return a plan</text></g>
<g data-step="3"><path class="line arrow" d="M503 75 V139"/><rect class="box " x="378" y="146" width="250" height="65" rx="12"/><text class="strong" x="503" y="172">Search</text><text class="sub" x="503" y="194">Terms → result list</text></g>
<g data-step="4"><path class="line arrow" d="M378 178 H268"/><rect class="box " x="12" y="146" width="250" height="65" rx="12"/><text class="strong" x="137" y="172">Reporter</text><text class="sub" x="137" y="194">Markdown + links</text></g>

</svg>
```

Notice what crosses each boundary. The search component receives the plan. The reporter receives search results. Neither needs every message from the planning conversation.

## How it works

### Share the machinery, specialize the behavior

The [class-based support example](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/03-ai-agents/04-using-classes/main.py#L215-L263) removes repeated setup. A `Tool` can describe its interface with `get_schema()`. Each specific tool implements `execute()`. An `Agent` keeps the client, messages and tool registry. Its subclass decides how `run()` should behave.

```python Course excerpt · Agent._get_tool_schemas
return [tool.get_schema() for tool in self.tools.values()]
```

The registry now supplies the schemas sent to the model. This reduces the risk of advertising a tool the dispatcher cannot find. In the [research project](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/03-ai-agents/05-multi-agent/main.py#L412-L421), the different `run` methods fit together through ordinary return values.

```python Course excerpt · main
agent = ResearchPlannerAgent()
research_plan = agent.run()
search_agent = WebSearchAgent()
results = search_agent.run(research_plan)
summary_report_agent = SummaryReportAgent()
summary_report = summary_report_agent.run(results)
```

### Trace a brief from question to evidence

```flow
Illustrative research run | The example ends at search descriptions. Full articles require another retrieval step.
Plan | Compare recent releases of two local inference tools
SearchConfig | Two search terms and a past-week filter
Brave API | Collect web and news descriptions with URLs
* Report | Summarize the descriptions and preserve links for review
```

The planner can discuss revisions and call tools to store, retrieve or delete plans. Typing `accept` requests a final plan from the conversation. Saving a reusable plan is a separate action.

The search component uses [structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs) to turn prose into a `SearchConfig`. For example, a plan covering the past week could produce this object.

```json Illustrative search configuration
{
  "search_terms": ["Ollama release notes", "llama.cpp releases"],
  "freshness": "pw"
}
```

Python loops over the terms and sends a request for each to the [Brave Web Search API](https://api-dashboard.search.brave.com/app/documentation/web-search/query). Inspect the `freshness` parameter when results fall outside the requested period. The [course type](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/03-ai-agents/05-multi-agent/main.py#L278-L286) also permits an arbitrary string for custom ranges, so validate the format before using it.

The reporter receives a search term, URL and short description for each match. Imagine a snippet says “faster startup.” A defensible brief can point readers to that claim. It cannot infer a measured speedup or the test hardware. Reading the underlying page requires another permitted retrieval step. Lecture 93 mentions Crawl4AI as an optional extension.

### Decide how much autonomy to give the research tool

Select **Refine a vague topic** below. The planner needs room to ask questions. Add **Require a fixed search order** and a split design becomes useful. The conversation can vary while the search and reporting steps stay predictable.

```advisor
Choose a design for the brief | Toggle the requirements to compare the simplest design that meets them.
place Fixed workflow | Use a known input format and run the same sequence every time.
place Single agent | Let one agent decide when to ask questions and which operation comes next.
place Planner plus workflow | Refine the scope in chat and pass the approved plan into fixed steps.
need Refine a vague topic | - A fixed input form cannot conduct an open-ended discussion. | + Chat can follow up on missing details. | + The planner handles that conversation.
need Require a fixed search order | + Code determines the sequence. | - The model chooses the sequence when given all tools freely. | + The program invokes search before reporting.
need Keep storage tools away from the reporter | + Only the storage step needs database access. | - A single shared tool set includes the storage tools throughout. | + Only the planner registers the storage tools.
```

### Choose the lifetime of each value

| Value | Where it lives | What survives a restart |
| --- | --- | --- |
| Planning discussion | Planner’s message list | Nothing unless explicitly saved |
| Accepted plan | Return value passed to search | The handoff alone saves nothing |
| Stored plan | SQLite row in `research.db` | Summary and details available to the retrieval tool |
| Finished report | `summary_report.md` | A file the user can read independently |

## Code walkthrough

### Lecture 90 · Generate each schema from the tool that runs it

In the previous chat, a tool name had to match a separate dispatcher. In `04-using-classes/main.py`, each tool carries its name, description, parameters and an `execute` method. The base class turns that metadata into the same OpenAI function shape you saw in Lecture 87.

```python Tool.get_schema · course implementation without type hints
def get_schema(self):
    return {
        "type": "function",
        "name": self.name,
        "description": self.description,
        "parameters": {
            "type": "object",
            "properties": self.parameters,
            "additionalProperties": False,
            "required": list(self.parameters.keys()),
        },
    }
```

```python Agent and CustomerServiceAgent · condensed registration
# Agent
def register_tool(self, tool):
    self.tools[tool.name] = tool

# CustomerServiceAgent
def _register_all_tools(self):
    for tool in [
        VerifyCustomerTool(), GetOrdersTool(),
        CheckRefundEligibilityTool(), IssueRefundTool(),
        ShareFeedbackTool(),
    ]:
        self.register_tool(tool)
```

When the subclass registers `GetOrdersTool()`, the registry gains both the implementation and the metadata needed to advertise it. Notice the design choice in `required`. Every property becomes mandatory. Supporting optional inputs would require changing that rule.

### Lectures 91–92 · Turn an accepted plan into a typed search request

The planner lets a person refine the brief. On `accept`, its return value becomes the search agent’s input. Here Python already knows the next operation is search. The model supplies the query terms and time window as structured data.

```python 05-multi-agent/main.py · SearchConfig and WebSearchAgent.run, abridged
from typing import Literal
from pydantic import BaseModel

class SearchConfig(BaseModel):
    search_terms: list[str]
    freshness: Literal["pd", "pw", "pm", "py"] | str

# Inside run, after adding the plan to self.messages
response = self.client.responses.parse(
    model=self.model,
    input=self.messages,
    text_format=SearchConfig,
)
search = response.output_parsed
```

```json Illustrative parsed value · past week
{"search_terms": ["battery recycling policy", "battery reuse standards"], "freshness": "pw"}
```

Two terms produce two search requests. `pd`, `pw`, `pm` and `py` mean past day, week, month and year. The extra `str` accepts custom date ranges and also allows arbitrary strings. Validate those values before relying on them.

```python WebSearchAgent.run · condensed to the web results branch
results = []
for search_term in search.search_terms:
    params = {"q": search_term, "count": 10, "freshness": search.freshness}
    result = requests.get(url, headers=headers, params=params).json()
    if "web" in result:
        for item in result["web"]["results"]:
            results.append({
                "search_term": search_term,
                "url": item["url"],
                "description": item["description"],
            })
```

The course supplies the Brave endpoint and authenticated headers, and collects news results too. Compare the input and output types. The model returned a `SearchConfig`. Python ran the searches and assembled a list. There is no `function_call_output` here because Python proceeds directly to the summarizer.

### Lectures 93–94 · Inspect the evidence that reaches the report

```python 05-multi-agent/main.py · final handoff, abridged
summary_report_agent = SummaryReportAgent()
summary_report = summary_report_agent.run(results)
with open("summary_report.md", "w") as f:
    f.write(summary_report)
```

The summarizer receives serialized search results. The list includes descriptions and links. There is no article body in the record above. If the task requires checking the original wording, add a permitted retrieval step before summarization and pass the supporting passage along with its URL.

### Lectures 95–96 · Keep a plan after the chat ends

Appending to `self.messages` keeps a turn available while the agent runs. When the planner invokes the save tool, `database.add_research_plan` also writes two fields into `research.db`.

```python database.py · inside add_research_plan
conn = get_db_connection()
cursor = conn.cursor()
cursor.execute(
    "INSERT INTO research_plans (short_summary, details) VALUES (?, ?)",
    (short_summary, details),
)
research_plan_id = cursor.lastrowid
conn.commit()
conn.close()
```

After restart, a new agent can retrieve the row by calling the database tool. It still needs to put the retrieved information into the current conversation. The next exercise isolates the storage step.

## In practice

### Verify persistence without an API account

In `code/03-ai-agents/05-multi-agent`, save `walk.py` next to [database.py](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/03-ai-agents/05-multi-agent/database.py#L1-L43) and run `python3 walk.py`. This adaptation redirects the course database to a temporary directory, leaving existing research plans untouched. It needs no OpenAI or Brave key.

```python walk.py · offline adaptation
from pathlib import Path
from tempfile import TemporaryDirectory
import database as db

with TemporaryDirectory() as folder:
    db.DB_FILE = str(Path(folder) / "plans.db")
    db.init_db()
    print(len(db.get_research_plans()))
    db.add_research_plan("Local AI", "Compare two local inference tools")
    print(db.get_research_plans()[0]["short_summary"])
```

Expected output

```text Console
0
Local AI
```

The first query finds no plans. The insert commits and closes its connection. A new connection reads “Local AI” from disk. The temporary directory is removed at the end of this exercise. The course normally keeps the database file. See [Python’s SQLite guide](https://docs.python.org/3/library/sqlite3.html) for the distinction between committing a write and closing the connection.

## Keep this

- Give the planner flexibility while the goal is ambiguous. Once the dependencies are known, connect them in code.
- Record what each stage actually saw. A polished report can still be based on snippets alone.
- Section 6 looks at how frameworks package the loop, tool registration and handoffs you have just traced.

```lectures
90 | Video | [Building Reusable Elements With Classes](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112741#content) | Share registration and schema generation while keeping each tool’s execution and each agent’s run method specific.
91 | Video | [Getting Started with a Multi-Agent System](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112747#content) | Refine a topic in conversation. Save a plan when requested and return the final plan on acceptance.
92 | Video | [Building & Connecting Specialized Agents](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112751#content) | Derive search terms and freshness, call Brave and summarize the resulting descriptions into Markdown.
93 | Reading | [Extracting Website Content](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51168535#content) | Reading full articles requires another step. The reading points to Crawl4AI and the need to check permission.
94 | Video | [Universal vs Specialized Agents](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112755#content) | Let the planner adapt while keeping search and reporting in a fixed order once the plan is known.
95 | Video | [Agent Memory: Short-Term & Long-Term](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112759#content) | History serves the conversation. A stored plan can be retrieved after restarting.
96 | Video | [Wrap Up](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112763#content) | Inspect what each component can decide and prove, even when several components share the label “agent”.
```
