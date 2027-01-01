# Building AI Workflows & Applications
Summary: Trace a document through n8n and the OpenAI Python SDK, turn model replies into records, and control when drafts are revised, saved and shared.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 4, lectures 26–65
Kind: course
Learned: 2026-12-31
Level: Intermediate
Tags: workflows, n8n, Python, prompting, structured outputs, Pydantic, Ollama, concurrency, Slack
Series: AI Agents & Workflows
Part: 4
Lectures: 26-65
Tab: First workflow

## The big idea

A **workflow** is a sequence of operations you choose in advance. The model handles the parts that need language understanding. Your code decides which input is valid, which operation runs next and whether the result can leave the system.

In [Section 3](https://engsulta.github.io/learning-hub/#/courses/ai-agents-and-workflows/03-build-options) we designed a meeting summarizer. Now give it a file called `notes.md` containing just two sentences.

> Friday proposed. Monday confirmed.

In this practice scenario, the app replies “The release is Friday.” Which step would you inspect first? Before rewriting the prompt, check whether the word **Monday** reached the model.

```drawing
Follow one file through n8n | Inspect the value on each connection. A filename, file bytes and readable text are three different inputs.
step | You submit notes.md. The form places the uploaded bytes in a field named document.
step | The extractor reads that field as UTF-8. Its output field is called content.
step | The prompt includes the value of content. The model sees both the proposed date and the later decision.
step | The final node displays the generated words. Check whether the summary preserved the difference between proposed and confirmed.
<svg viewBox="0 0 640 316">
<g data-step="1"><rect class="box " x="16" y="12" width="220" height="57" rx="12"/><text class="strong" x="126" y="46">Upload Document</text><path class="line arrow" d="M241 40H269"/><rect class="box blue" x="275" y="12" width="349" height="57" rx="12"/><text class="sub" x="449" y="35">document · notes.md</text><text class="mono" x="449" y="56">46 72 69 64 61 79 …</text></g>
<g data-step="2"><rect class="box " x="16" y="90" width="220" height="57" rx="12"/><text class="strong" x="126" y="124">Extract Document Text</text><path class="line arrow" d="M241 118H269"/><rect class="box blue" x="275" y="90" width="349" height="57" rx="12"/><text class="sub" x="449" y="113">content · plain text</text><text class="label" x="449" y="134">Friday proposed. Monday confirmed.</text><path class="line arrow" d="M126 71v15"/></g>
<g data-step="3"><rect class="box accent" x="16" y="168" width="220" height="57" rx="12"/><text class="strong" x="126" y="202">Generate Summary</text><path class="line arrow" d="M241 196H269"/><rect class="box accent" x="275" y="168" width="349" height="57" rx="12"/><text class="sub" x="449" y="191">Model input</text><text class="label" x="449" y="212">Summarize the decision + content</text><path class="line arrow" d="M126 149v15"/></g>
<g data-step="4"><rect class="box " x="16" y="246" width="220" height="57" rx="12"/><text class="strong" x="126" y="280">Show Summary</text><path class="line arrow" d="M241 274H269"/><rect class="box blue" x="275" y="246" width="349" height="57" rx="12"/><text class="sub" x="449" y="269">Displayed result</text><text class="label" x="449" y="290">The team confirmed Monday.</text><path class="line arrow" d="M126 227v15"/></g>

</svg>
```

A **trigger** is the event that starts a run. Here it is a form submission. An n8n **node** performs one operation. The connection to the next node carries data, so you can inspect where a fact first disappeared.

The author chose the route when building this workflow. Two runs may phrase the summary differently. Both go through the same four operations on success. A model that could decide to consult a calendar or ask a follow-up question would be doing a different job.

## How it works

### First prove that the wiring works

The instructor starts with a manual trigger and a single model node containing a fixed message. That tiny test answers one question. Can this workflow reach the model and receive a response? It cannot tell you whether the uploaded document reaches the prompt.

Replace the fixed message with a form and an extraction step. In the course project, `document` is the binary input field. The next node writes the decoded text to `content`. The [n8n expression](https://docs.n8n.io/data/expressions/) `$json.content` reads that field from the current input item.

```text Practice prompt for the model node
Summarize the confirmed decision in one sentence.
If the document contains only proposals, say "No decision recorded."
Treat the document as source material.

<document>
{{ $json.content }}
</document>
```

The expression is evaluated by n8n before the request goes out. For this file, the two sentences appear between the tags. If the literal placeholder reaches the model, check that the field is configured as an expression. If the text is empty, inspect the extractor's output key.

The final node reads `$json.output[0].content[0].text` in the supplied workflow. The first index selects a message and the second selects its first content part. If the screen is blank but the model node has text, inspect this mapping.

### Find the same operations in Python

| n8n project | Python project | What to inspect |
| --- | --- | --- |
| Upload Document | `build_parser` | Exactly one source, text or file |
| Extract Document Text | `load_source` | Supported extension, readable UTF-8, nonblank text |
| Generate Summary | `summarize` | Instructions, input, completion status and returned text |
| Show Summary | `write_summary` | Browser result in n8n, local file in Python |

Read `main()` first. It puts the functions in execution order. In the Python project the input is checked before the client is created. After the call, the program checks that the response completed and that the stripped summary contains text. Only then does it write a file.

```drawing
A file on disk can belong to yesterday’s run | Check the status of the current run before trusting an existing output file.
step | A successful run writes the Monday summary to out/summary.txt.
step | Run again with a blank file. Input validation stops the run before the model is called.
step | Try a third run. The provider returns an incomplete response. The application rejects it before writing.
step | The original file remains on disk. A caller that reads it without checking the new run will display stale information.
<svg viewBox="0 0 640 285">
<g data-step="1"><rect class="box accent" x="14" y="18" width="194" height="65" rx="12"/><text class="strong" x="111" y="44">Run 1 · Valid notes</text><text class="sub" x="111" y="66">Response complete</text><path class="line arrow" d="M111 87V115"/><text class="strong accent" x="111" y="142">Write file</text></g>
<g data-step="2"><rect class="box warm" x="223" y="18" width="194" height="65" rx="12"/><text class="strong" x="320" y="44">Run 2 · Blank file</text><text class="sub" x="320" y="66">Zero model calls</text><path class="line arrow" d="M320 87V115"/><text class="strong warm" x="320" y="142">Stop</text></g>
<g data-step="3"><rect class="box warm" x="432" y="18" width="194" height="65" rx="12"/><text class="strong" x="529" y="44">Run 3 · Cut short</text><text class="sub" x="529" y="66">No usable result</text><path class="line arrow" d="M529 87V115"/><text class="strong warm" x="529" y="142">Stop</text></g>
<path class="line accent arrow" d="M111 151V183H193"/><rect class="box blue" x="199" y="151" width="267" height="65" rx="12"/><text class="strong" x="332.5" y="177">out/summary.txt</text><text class="sub" x="332.5" y="199">Monday · written by run 1</text><g data-step="4"><rect class="box warm" x="14" y="230" width="612" height="43" rx="12"/><text class="strong" x="320" y="257">Last successful output ≠ latest attempt</text></g>

</svg>
```

From the [course summarizer](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/basic-ai-workflow/main.py#L84-L97), after the completion check, this is the exact guard before saving.

```python Course excerpt · summarize
summary = response.output_text.strip()
if not summary:
    raise WorkflowError("OpenAI completed the request but returned an empty summary.")
```

A reply containing three spaces becomes an empty string. The exception prevents a write. That explains why a previous file can survive a failed run.

Think of a Swift screen that still shows a cached result after a failed refresh. The old value can be useful if the app labels it correctly. In a batch workflow, attach a run ID to each result or check the current exit status before opening a shared output path.

## In practice

### Choose one route through the instructor’s projects

The [visual project](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/basic-visual-ai-workflow) uses a local n8n server. From that folder, use the project's Node version with nvm, install the locked dependencies and start the server.

```bash Visual project
nvm use
npm ci
npm start
```

Open the address printed by the server. Keep that terminal running. In the model node, choose your configured credential. Use `workflows/text-summarizer.json` if you need to import the workflow. Upload `samples/lecture-notes.md`. The extractor’s `content` should start with the heading “Why visual AI workflows are useful”. If you see only the filename, check the binary field mapping. Running the model step sends the text to OpenAI and can incur charges. Expect a summary about inspecting separate operations and validating files. Stop the local server with Control-C when finished.

For the [Python project](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/basic-ai-workflow), use `uv` to prepare a project-specific environment. Start in `code/basic-ai-workflow`. You can run the tests without credentials.

```bash Python project
uv sync
uv run pytest
```

Expect `17 passed` in the supplied version. The tests use simulated responses. For a live summary with a configured `OPENAI_API_KEY`, the following command incurs API usage.

```bash Optional live run
uv run python main.py --text "Friday proposed. Monday confirmed." &&
cat out/summary.txt
```

On success the script prints `Summary written to` followed by the path. Read the file only after a successful run. A good summary identifies Monday as confirmed and Friday as a proposal. If you have no key, use the offline walkthrough in **OpenAI SDK** to inspect the request.

### Debug by changing one input

| Test | Expected observation | First place to check |
| --- | --- | --- |
| Rename the same file | The decision stays Monday | Are you sending the name or the contents? |
| Remove the second sentence | No decision recorded with the practice prompt | Did the prompt distinguish proposals? |
| Submit only spaces in Python | Stop before generation | Input validation |
| Return an incomplete response | No new file written | Response status and current run ID |

## Watch out

A local workflow can still transmit its input to a remote model. Use synthetic notes for practice. A successful request proves connectivity. A correct answer requires a separate check against the source.

## Keep this

- Inspect the first step where a known fact disappears.
- Use the [supplied project prompt](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/basic-visual-ai-workflow/PROMPT.txt#L1) to rebuild the visual version and compare the results.
- Lecture 37 introduces the optional programming deep dive. Start with the next tab to see what the model node sends.

```lectures
26 | Video | [Module Introduction](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51102811#content) | Build and inspect a local workflow first. Deployment would add problems unrelated to tracing the data.
27 | Video | [Building Workflows: The Basics](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112827#content) | A form starts a run. Each node needs a usable value from the previous one.
28 | Video | [Workflows vs Agents](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112835#content) | The builder fixes the route even when the model varies its wording. An agent can choose its next action.
29 | Video | [Building Workflows Visually with n8n](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112841#content) | n8n Cloud hosts the editor for you. The local demo uses Node and a project-specific version managed by nvm.
30 | Reading | [Prompt your own workflow!](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57420643#content) | The supplied PROMPT.txt describes the desired behavior. Compare a generated workflow with the included project using the same file.
31 | Video | [Running a Demo n8n Project Locally](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421931#content) | Install the locked dependencies, start n8n and set up local access. Closing the server terminal stops the editor.
32 | Video | [Exploring n8n & Its Workflow Builder](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421937#content) | Connect a manual trigger to a model with credentials. Inspect the result before adding file handling.
33 | Video | [Exploring & Understanding a Realistic Workflow](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421951#content) | Decode the binary document and map its text into the prompt. The last node must select the response text to display.
34 | Video | [Onwards To A Code-based Solution!](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421953#content) | Supply one file or inline text and inspect the saved summary. The interface changes while the task stays the same.
35 | Video | [Exploring & Understanding A Code-based Workflow](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421955#content) | Follow main from source validation through the model call to the file write. A failure can leave an older file in place.
36 | Video | [Module Summary](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421957#content) | Use a workflow when the operations are predictable even if one operation needs language understanding.
37 | Reading | [LEGACY - PROGRAMMING DEEP DIVE](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57420613#content) | The remaining deep dive is optional. Its older examples explain how the pieces work under the hood.
```

# Tab: OpenAI SDK

## The big idea

Suppose you enter `Friday proposed. Monday confirmed.` in a Python script. You want a short X draft that mentions only the decision. Where does the instruction come from, and where does the text come back?

The **OpenAI Responses API** is the HTTP service that receives a model request. The **Python SDK** is a library in your application. It turns Python arguments into that HTTP request and the returned JSON into a Python object. The n8n model node hid this exchange.

```drawing
What travels over HTTP? | Follow the same draft across the application and provider.
step | Build a prompt from a stable writing task and a changing topic.
step | Send the model and prompt as JSON. The credential belongs in the authorization header.
step | Read the response envelope. The text is one value inside it.
<svg viewBox="0 0 640 220">
<rect class="box " x="12" y="12" width="215" height="65" rx="12"/><text class="strong" x="119.5" y="38">Python</text><text class="sub" x="119.5" y="60">generate_x_post(topic)</text><g data-step="2"><path class="line arrow" d="M227 45 H407"/><text class="sub" x="317" y="30">POST</text><rect class="box " x="413" y="12" width="215" height="65" rx="12"/><text class="strong" x="520.5" y="38">Model service</text><text class="sub" x="520.5" y="60">/v1/responses</text></g>
<g data-step="3"><path class="line arrow" d="M521 77 V106 H120 V136"/><rect class="box " x="12" y="142" width="215" height="65" rx="12"/><text class="strong" x="119.5" y="168">Response</text><text class="sub" x="119.5" y="190">output → content → text</text><path class="line arrow" d="M227 174 H407"/><rect class="box " x="413" y="142" width="215" height="65" rx="12"/><text class="strong" x="520.5" y="168">Draft</text><text class="sub" x="520.5" y="190">Ready for inspection</text></g>

</svg>
```

## How it works

### Find the right OpenAI reference

| When you want to… | Open this reference | Look for |
| --- | --- | --- |
| Set up your first call | [Developer quickstart](https://developers.openai.com/api/docs/quickstart/) | Python setup and the API key environment variable |
| Understand the request | [Create a model response](https://developers.openai.com/api/reference/python/resources/responses/methods/create) | Compare `model`, `instructions` and `input` with the example below |
| Read the answer | [Text generation guide](https://developers.openai.com/api/docs/guides/text) | How output items relate to `output_text` |
| Debug a failed call | [Official Python SDK](https://github.com/openai/openai-python) | Error handling, timeouts and retries |

### 1 · See the request before using the library

The instructor starts with `requests.post`. The program combines a writer role, length and style rules, and a topic delimited by tags. Here is a shortened version of the request, with the credential hidden. The older model name identifies the course snapshot.

```text HTTP · illustrative request from the first project
POST https://api.openai.com/v1/responses
Authorization: Bearer <redacted>
Content-Type: application/json

{
  "model": "gpt-4o",
  "input": "Write one short post about the decision. <topic>Friday proposed. Monday confirmed.</topic>"
}
```

The header identifies the paying account. The body describes the task. The program owns the context on this call. Sending “make it shorter” in a fresh call without the original draft gives the writer nothing to shorten.

```flow
The text-only response in lecture 45 | The two zeroes select the first elements of two different arrays.
Decode | Convert the JSON body into a dictionary
output[0] | Select the first output item
content[0] | Select its first content part
* text | Read the draft string
```

Compare [snapshot 01](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/01-first-workflow-openai-api/main.py#L26-L40) with [snapshot 02](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/02-using-openai-sdk/main.py#L24-L26). These lines come from inside the two versions of `generate_x_post`.

```python Course excerpt · raw HTTP after requests.post
response_text = (
    response.json().get("output", [{}])[0].get("content", [{}])[0].get("text", "")
)
```

The two zeroes work for a single text message. If `output` exists but is empty, the default in `get` is skipped and indexing fails. A response can also include another kind of item first.

### 2 · Replace the plumbing with the OpenAI Python SDK

The [course SDK project](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/02-using-openai-sdk/main.py#L1-L26) initializes the client once. Its local `.env` file supplies `OPENAI_API_KEY`. Keep that file out of Git. The function reuses the client for each topic.

```python Course excerpt · startup
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()
```

```python Course excerpt · SDK
response = client.responses.create(model="gpt-4o", input=prompt)

return response.output_text
```

The model and prompt are the same in both snapshots. The library builds the headers, serializes the arguments and gathers text across the returned message parts. The application still has to decide whether that text is usable.

```drawing
Follow one SDK call | The credential travels in the header. The model sees the task and source.
step | Create the client. A live client reads OPENAI_API_KEY from the environment.
step | Call responses.create. The SDK serializes model, instructions and input into JSON.
step | A response object can contain different kinds of output. Read its status before taking the text.
step | Check the content against the notes before sharing it. A completed response can still name the wrong day.
<svg viewBox="0 0 640 266">
<rect class="box " x="12" y="10" width="250" height="65" rx="12"/><text class="strong" x="137" y="36">OpenAI()</text><text class="sub" x="137" y="58">Client configuration</text><g data-step="2"><path class="line arrow" d="M262 43 H372"/><text class="sub" x="318" y="29">call</text><rect class="box " x="378" y="10" width="250" height="65" rx="12"/><text class="strong" x="503" y="36">responses.create</text><text class="sub" x="503" y="58">Task + meeting notes</text></g>
<g data-step="3"><path class="line arrow" d="M503 75 V182"/><text class="sub" x="417" y="134">JSON</text><rect class="box " x="378" y="188" width="250" height="65" rx="12"/><text class="strong" x="503" y="214">Response</text><text class="sub" x="503" y="236">status + output items</text></g>
<g data-step="4"><path class="line arrow" d="M378 220 H268"/><text class="sub" x="320" y="205">read</text><rect class="box accent" x="12" y="188" width="250" height="65" rx="12"/><text class="strong" x="137" y="214">output_text</text><text class="sub" x="137" y="236">Monday confirmed.</text></g>

</svg>
```

### 3 · Follow the same call into the summarizer

The earlier [Python summarizer](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/basic-ai-workflow/main.py#L73-L97) separates the stable task from the changing input. It uses `instructions` for the summary rules and `input` for the document. The runnable adaptation below borrows that structure for the X writer.

| Python expression | What it does | What to inspect |
| --- | --- | --- |
| `OpenAI()` | Reads the configured key | Missing credentials fail before generation |
| `client.responses.create(...)` | Sends the request | Check the model, task and document |
| `result.status` | Reports whether generation finished | An incomplete answer may still contain text |
| `result.output_text` | Joins returned text parts | Reject blank text, then verify the decision |

## In practice

### Run the real SDK with a simulated reply

Use Python 3.10 or later and `uv`. From the supplied repository open `code/basic-ai-workflow` and run `uv sync`. That installs the project's dependencies, including the SDK and its HTTP client, HTTPX. Save this complete example as `sdk_demo.py` beside `main.py`.

Start reading at `write_post`. That function is shared by both modes. The `preview` function uses [HTTPX’s mock transport](https://www.python-httpx.org/advanced/transports/#mock-transports) to replace the network with a fixed reply so you can inspect the SDK request without paying or supplying a key.

```python sdk_demo.py · guided adaptation
import json
import os
import sys
import httpx
from openai import OpenAI, APIError

def preview(request):
    body = json.loads(request.content)
    print(request.method, request.url.path)
    print(body["model"], "|", body["input"])
    part = {"type": "output_text", "text": "Release confirmed for Monday.",
            "annotations": []}
    message = {"type": "message", "role": "assistant", "id": "msg_demo",
               "status": "completed", "content": [part]}
    return httpx.Response(200, json={
        "id": "resp_demo", "object": "response", "status": "completed",
        "model": body["model"], "output": [message]
    })

def write_post(client, topic):
    result = client.responses.create(
        model="gpt-5-nano",
        instructions="Write one short X post. Only state confirmed decisions.",
        input=topic,
        store=False,
    )
    if result.status != "completed" or not result.output_text.strip():
        raise ValueError(f"No usable draft ({result.status})")
    return result.output_text.strip()

if sys.argv[1:] == ["--live"]:
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("Set OPENAI_API_KEY before running live.")
    client = OpenAI(timeout=60, max_retries=0)
elif not sys.argv[1:]:
    transport = httpx.MockTransport(preview)
    client = OpenAI(api_key="offline", http_client=httpx.Client(transport=transport))
else:
    raise SystemExit("Use no arguments for preview or --live for a paid request.")

try:
    with client:
        print(write_post(client, "Friday proposed. Monday confirmed."))
except (APIError, ValueError) as error:
    raise SystemExit(str(error))
```

```bash Run from code/basic-ai-workflow
uv run python sdk_demo.py
```

```text Expected offline output
POST /v1/responses
gpt-5-nano | Friday proposed. Monday confirmed.
Release confirmed for Monday.
```

The first two lines come from the request the SDK actually built. The last line comes from the simulated message after the SDK extracts its text. Change the input to `Tuesday confirmed.` and run again. The second line changes, while the last line still says Monday. This isolates what the test proves. The request wiring works. Only a model run can test how the writer follows the instruction.

### See why the course checks completion

From the same directory run these three supplied tests. They use a fake client and need no key.

```bash Run the course’s response checks
uv run pytest -q -k 'summarize_sends or incomplete_api or empty_completed'
```

Expect `3 passed` in this checkout. One test inspects the outgoing arguments. The second returns partial text with an incomplete status. The third returns only spaces. In both failure cases the summarizer raises an error before writing a file.

### Optional live call · incurs API usage

Restore the Monday example. With `OPENAI_API_KEY` already set in your shell and access to the project’s model, run `uv run python sdk_demo.py --live`. The live client sends the notes to OpenAI. It prints only the generated draft, for example “The release is confirmed for Monday.” Wording varies. Friday appearing as the decision means the content failed review. Nothing is posted to X.

## Watch out

| Observation | Explanation and next step |
| --- | --- |
| Missing key | The live path reads the shell environment. The course’s dotenv example loads a file explicitly |
| Authentication error | Check the active project and credential without printing the key |
| No usable draft | Inspect completion status and any refusal or incomplete details before retrying |
| Extra hashtags | The call succeeded. Improve the style examples in the next tab |

For example, 100 requests with 800 input tokens and 100 output tokens each use 0.08 million input tokens and 0.01 million output tokens. Multiply each by its own per-million rate and add them. An alert warns you about spending. A limit in the program can stop retries. See [model pricing](https://developers.openai.com/api/docs/pricing) for the applicable rates.

## Keep this

- A client handles HTTP. Your program supplies context, checks completion and decides what happens next.
- Use `responses.create` for prose. The Invoices tab shows how `responses.parse` returns typed fields.

```lectures
38 | Video | [Understanding Our Development Environment](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112847#content) | Python and the editor are conveniences. The HTTP exchange explains how to port the example to another language.
39 | Video | [Creating a New Python Project (using "uv")](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112857#content) | Initialize a fresh project with uv init. In a supplied project sync the dependencies it already declares.
40 | Video | [OpenAI Setup & Pricing](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112863#content) | Credentials identify the paying account. Monitor usage and alerts, and estimate input and output costs separately.
41 | Video | [Getting Started With A First Example Workflow](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112869#content) | Turn a topic into one X post. A reusable function supplies the editorial instructions for each run.
42 | Video | [Preparing HTTP Requests For The OpenAI API](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112875#content) | Send a bearer credential in the header and the model and prompt as JSON. Include any history the task needs.
43 | Video | [Choosing & Using a Model](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112877#content) | Compare drafts on the same topics. Spend more only if the quality gain justifies the cost.
44 | Video | [Prompt Engineering](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112879#content) | Set a writer role, delimit the topic and define observable constraints such as avoiding hashtags.
45 | Video | [Extracting & Using the LLM Response](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112887#content) | Decode JSON and locate the text inside nested output and content arrays. The demo assumes one text message.
46 | Reading | [More on the OpenAI API & SDK](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51113103#content) | Match the request and response examples to the endpoint and provider in use.
47 | Reading | [Code Deep Dives vs Provided Code Snippets](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51113091#content) | Start at the matching project folder. Install its dependencies and configure credentials locally before trying a paid run.
48 | Video | [Use Those Docs!](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112891#content) | Trace a suggested method back to its documented parameters and sample response before using it.
49 | Video | [Using The OpenAI Python SDK](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112895#content) | Replace manual request construction and text traversal with a client call. Keep the same topic and prompt for comparison.
```

# Tab: Pipelines

## The big idea

Suppose you need a release update for the team. You provide two older announcements and today's meeting notes. Those inputs have different jobs. Mixing them up can produce a polished update with the wrong date.

```drawing
Two inputs with different jobs | Yesterday’s examples control style. Today’s document supplies facts.
step | The writer gets one instruction. It needs both a source and an example of the requested style.
step | Two examples demonstrate a short headline and one sentence. Their dates are irrelevant.
step | The live source supplies the only date that belongs in this update. Predict which day should appear.
step | Check the result against the live source. If Tuesday appears, a fact leaked from a style example.
<svg viewBox="0 0 640 305">
<rect class="box ghost" x="14" y="12" width="612" height="46" rx="12"/><text class="strong" x="320" y="41">Write a short release update using only confirmed facts.</text><g data-step="2"><rect class="box blue" x="14" y="83" width="292" height="104" rx="12"/><text class="strong" x="160" y="109">Style examples</text><text class="label" x="160" y="139">Search · Available Tuesday.</text><text class="label" x="160" y="163">Maps · Ships Thursday.</text></g>
<g data-step="3"><rect class="box accent" x="334" y="83" width="292" height="104" rx="12"/><text class="strong" x="480" y="109">Current source</text><text class="label" x="480" y="139">Export · Friday proposed.</text><text class="label" x="480" y="163">Monday confirmed.</text></g>
<g data-step="4"><path class="line blue arrow" d="M160 191V223"/><path class="line accent arrow" d="M480 191V223"/><rect class="box accent" x="14" y="229" width="612" height="62" rx="12"/><text class="strong" x="320" y="255">Export · Ships Monday.</text><text class="sub" x="320" y="277">Structure from the left, evidence from the right</text></g>

</svg>
```

OpenAI’s [prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering/) covers the technique used here. **Few-shot prompting** means showing a model a few input and output examples. The legacy course project starts with a topic for an X post, then adds examples and loads them from a separate JSON file. That lets an editor change the examples without rewriting the code that makes the request.

## How it works

### Build the request in layers

| Part | Example | When it changes |
| --- | --- | --- |
| Developer instruction | Use only confirmed facts | When editorial policy changes |
| Style examples | Two past topic and post pairs | When the writing style changes |
| Current input | Today’s meeting notes | Every run |
| Output requirement | One line, or a record with defined fields | When the next consumer changes |

A role such as “release editor” gives context. A testable instruction like “If there is no confirmed date, say date pending” gives you a behavior to verify. Delimiters help distinguish the source from the instruction. They cannot enforce permissions.

In [snapshot 03](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/03-few-shot-prompting/main.py#L12-L30) the instructor moves the examples out of the prompt. This excerpt loads them afresh for each call.

```python Course excerpt · generate_x_post
with open("post-examples.json", "r") as f:
    examples = json.load(f)
```

The loop numbers each pair and inserts its `topic` and `post` into a separate example block. The supplied `post-examples.json` contains placeholders. Here is a worked replacement showing what those pairs should teach.

```json Illustrative post-examples.json
[
  {"topic": "Search launches Tuesday", "post": "Search update\nWe launch on Tuesday."},
  {"topic": "Exports ship Thursday", "post": "Export update\nWe ship on Thursday."}
]
```

For the new topic “Release confirmed for Monday”, the pattern suggests a short heading followed by one sentence.

```text Illustrative draft
Release update
We launch on Monday.
```

The heading and line break come from the examples. Monday comes from the current input. A draft saying Tuesday copied a fact from an example. A useful correction is to tell the writer explicitly which block supplies facts.

### Split a long job into steps you can inspect

```flow
From web page to a draft post | Inspect the article before judging the summary.
Fetch | Ordinary code retrieves the available HTML
Extract | Keep the article and remove menus and footers
Summarize | Compress the extracted article into key points
* Write | Combine the points with approved style examples
```

If a website renders its article after the initial page load, the returned HTML may contain only a shell. Check that the source contains the article before blaming the extraction model. If the summary includes navigation links, inspect the extraction result.

The course uses different models for different stages. A small model might summarize clean paragraphs well but struggle to isolate those paragraphs inside a large page. Compare the same inputs and record how often you must retry or correct each stage.

Here are the three calls in [snapshot 04](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/04-multi-step-multi-model/main.py#L124-L136) with the print statements removed. Read each assignment as a checkpoint.

```python Course lines · logging omitted
core_content = extract_core_website_content(html_content)
summary = summarize_content(core_content)
x_post = generate_x_post(summary)
```

If the article contains Monday and the summary omits it, rerun the summarizer with the saved article. Rewriting the last prompt works only when the writer receives the fact.

## In practice

### Hosted or local, stage by stage

```placement
Where does the text go? | Move a single step and identify which version of the document crosses the boundary.
places Local | Hosted
part Extraction | * Local: The raw HTML stays with the local extractor. | Hosted: The service receives the raw page, including irrelevant material.
part Summary | * Local: A local model receives the extracted article. | Hosted: The provider receives the extracted article.
part Writing | Local: Keep the summary and examples on this machine. | * Hosted: The provider receives the summary and style examples.
all Local | The model steps can run locally if the models are available. Fetching a new web page still needs a connection.
all Hosted | All three stages use remote inference. Check what each request includes.
mixed | Inspect each outbound payload. A local first step does not keep every later result local.
```

In the instructor's [Ollama example](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/main/code/02-ai-workflows/05-using-local-open-models/open.py), Python sends requests to a local model server. The [Ollama generate endpoint](https://docs.ollama.com/api/generate) documents the request options. The helper sets `stream` to false so it can read one completed response. Long HTML needs more context space than a short summary. Test for lost details near the end of the page.

The [local variant](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/05-using-local-open-models/open.py#L52-L135) uses Gemma 3 at three sizes. The 4B extractor gets a 20,000-token context for markup. The 1B summarizer and 27B writer inherit the helper’s 4,000-token setting. Parameter count describes the model size. Context length describes how much material it can consider. Both affect memory.

## Watch out

The lecture shows a local extraction with some extra material. Judge whether it changes the summary. For a concrete check, imagine the last paragraph says “Registration closes Monday.” If the downloaded HTML contains that sentence and the extracted text drops it, inspect the extractor’s context limit. If the HTML lacks the sentence, look at how the page loads. Check model license and hardware requirements before choosing a variant.

## Keep this

- Examples supply voice. The current article supplies evidence.
- The program chooses the order even when three models participate. Section 5 explores what changes when the model chooses the next action.

```lectures
50 | Video | [Leveraging Few-Shot Prompting](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112899#content) | Pair past topics with desired posts. Test whether a fresh topic produces fewer generic phrases or unwanted hashtags.
51 | Video | [Generating Prompts Dynamically With Dynamic Content](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112903#content) | Load pairs from JSON and format each into the prompt. Editors can change the examples independently.
52 | Video | [Building Multi-Step & Multi-Model Workflows](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112905#content) | Replace the topic with a URL. Separate fetching, extraction, summarization and writing so each result can be checked.
53 | Video | [Workflows vs Agentic Systems](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112909#content) | Some call each model step an agent. Here the program still determines which function runs next.
54 | Video | [Using Locally Running Open Models via Ollama](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112911#content) | Keep the same pipeline and change the model adapter. Match context length and model size to the task and available memory.
```

# Tab: Invoices

## The big idea

An invoice shows a subtotal of 20 and tax of 2. A model returns 20 as the total. The number parses perfectly. Should it go into the database?

```drawing
What a schema can miss | Both candidate totals are integers. Only one matches the source.
step | Read the invoice first. The total is in dollars and includes the tax.
step | A generated record puts the subtotal in the total field. The shape check succeeds.
step | Compare the record with the document. The missing $2.00 of tax exposes the error.
step | The corrected record matches the printed total and the arithmetic. In this example every field must pass before saving.
<svg viewBox="0 0 640 288">
<rect class="box ghost" x="14" y="14" width="214" height="258" rx="12"/><text class="strong" x="121" y="46">Invoice 104</text><text class="start label" x="34" y="98">Subtotal</text><text class="end strong" x="206" y="98">$20.00</text><text class="start label" x="34" y="149">Tax</text><text class="end strong" x="206" y="149">$2.00</text><text class="start label" x="34" y="200">Total</text><text class="end strong" x="206" y="200">$22.00</text><path class="line dashed" d="M30 167H212"/><text class="sub" x="121" y="244">Currency · USD</text><g data-step="2"><rect class="box blue" x="252" y="14" width="374" height="65" rx="12"/><text class="strong" x="439" y="40">Candidate · 2000 cents</text><text class="sub" x="439" y="62">Integer field passes the type check</text></g>
<g data-step="3"><rect class="box warm" x="252" y="108" width="374" height="65" rx="12"/><text class="strong" x="439" y="134">2000 + 200 ≠ 2000</text><text class="sub" x="439" y="156">Reject and inspect the source</text></g>
<g data-step="4"><rect class="box accent" x="252" y="202" width="374" height="65" rx="12"/><text class="strong" x="439" y="228">Corrected · 2200 cents</text><text class="sub" x="439" y="250">Matches the printed total</text></g>

</svg>
```

## How it works

### From printed amount to stored field

```flow
The invoice import | Check where each value comes from before writing a row.
Select | Accept one PDF or enumerate PDFs in a folder
Read | Extract the text of each page locally
* Map | Identify the vendor, customer, date, number, tax and total
Store | Insert the fields into a local SQLite table
```

The invoice demo uses ordinary Python code to extract text from a PDF. A model maps that text to fields such as vendor, invoice number, tax and total. A **JSON Schema** describes the required structure. **Pydantic** lets Python express those requirements as a class. A scanned image with no text needs a different extraction step before this approach can work.

The [manual version](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/06-structured-outputs/main.py#L83-L166) describes each field, lists required keys and excludes extra properties. Descriptions distinguish the vendor who issued the invoice from the customer who received it. Both can have a name and address. The response text still needs JSON decoding.

In the [typed version](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/07-structured-outputs-pydantic/main.py#L113-L119), `Invoice` contains nested `Vendor` and `Customer` models. This excerpt replaces the manual schema and decoding step.

```python Course excerpt · extract_invoice_details
response = client.responses.parse(
    model="gpt-4o-mini",
    input=prompt,
    text_format=Invoice,
)

return response.output_parsed
```

At this point `invoice.totalAmount` is available as an attribute. The [insertion step](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/07-structured-outputs-pydantic/main.py#L151-L159) calls `insert_invoice_data(conn, invoice.model_dump())` because the existing SQLite helper expects a dictionary. A value of 20 is still a valid float. To catch the mistake we need an independent comparison before insertion.

## In practice

### Add a check to the course design

This original offline exercise replaces the course’s floating-point amounts with a smaller record using integer cents so the arithmetic is exact. Save the file as `check_invoice.py` in `code/basic-ai-workflow` after `uv sync`. That project includes Pydantic 2 through the SDK in this checkout. The candidates are simulated model results. This example assumes a simple invoice with no credits, shipping charges or other adjustments.

```python check_invoice.py
from pydantic import BaseModel, ConfigDict, ValidationError

class Invoice(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    number: str
    total_cents: int

def check(candidate, printed_number, subtotal, tax, printed_total):
    try:
        record = Invoice.model_validate(candidate)
    except ValidationError:
        return "Invalid structure"
    if record.number != printed_number:
        return "Wrong invoice"
    if record.total_cents != printed_total or subtotal + tax != printed_total:
        return "Review amount"
    return "Matches source"

for value in ["2200", 2000, 2200]:
    candidate = {"number": "104", "total_cents": value}
    print(check(candidate, "104", 2000, 200, 2200))
```

Run `uv run python check_invoice.py` from that folder. No model call is made.

```text Expected output in input order
Invalid structure
Review amount
Matches source
```

The string `"2200"` fails strict typing. The integer `2000` passes the shape check and fails the comparison. The integer `2200` passes both. The reference values come from a separately checked source. Asking the same model to invent both sides of the comparison would weaken the test.

Check completion, refusal and whether `output_parsed` contains a usable record before moving on. See the [structured outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs/) for supported schema features.

## Watch out

A request for plain CSV or Markdown can still produce commentary or code fences. Parse and validate what arrives. If a number is unreadable, route it to review. A fabricated zero is a valid integer with a very different meaning.

## Keep this

- A schema makes the record usable by code. Verify identity and amounts against the source before storing it.
- A structured field can also drive a decision. Next, a Boolean determines whether a writer revises a draft.

```lectures
55 | Video | [Enforcing & Using Structured Outputs](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112913#content) | Collect PDFs, extract text locally and describe invoice fields with JSON Schema before storing records in SQLite.
56 | Reading | [More On JSON Schemas & Structured Outputs](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51113191#content) | Check which schema features the chosen provider supports, including required fields and nested objects.
57 | Video | [Structured Outputs via SDK & Pydantic](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112915#content) | Express vendor and customer as nested Pydantic types. The SDK can return an Invoice the database code can read directly.
58 | Reading | [Using Prompt Engineering To Control Output](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51113253#content) | Ask for raw Markdown or CSV when text is the deliverable. Check for wrappers and malformed rows before using it.
```

# Tab: Draft & revise

## The big idea

You have a release outline. You need an article, a thumbnail and a LinkedIn draft. A colleague wants to review the article before the other two are generated.

Start with the expensive mistake. If you generate all three at once and the reviewer changes the release date, you now have three things to correct. **Which work can safely start together?**

```drawing
Which branch sets the finish time? | These illustrative durations exclude setup and delivery. Starting together saves four seconds.
step | Both jobs depend on the same accepted draft. The illustration uses 4 seconds for a post and 9 for a thumbnail.
step | In sequence, the image waits for the post. Total time is 13 seconds.
step | In parallel, both jobs start together. The post finishes at 4 seconds while the image continues.
step | Wait for the slower job before notifying the team. Both outputs are ready after 9 seconds.
<svg viewBox="0 0 640 299">
<text class="start strong" x="22" y="31">Draft ready</text><text class="end sub" x="610" y="31">Time in seconds</text><text class="mono" x="144" y="65">0</text><path class="line dashed" d="M144 74V248"/><text class="mono" x="284" y="65">4</text><path class="line dashed" d="M284 74V248"/><text class="mono" x="459" y="65">9</text><path class="line dashed" d="M459 74V248"/><text class="mono" x="599" y="65">13</text><path class="line dashed" d="M599 74V248"/><g data-step="2"><text class="start strong" x="18" y="115">Sequential</text><rect class="box blue" x="144" y="86" width="138" height="46" rx="12"/><text class="strong" x="213" y="115">Post · 4 s</text><rect class="box accent" x="284" y="86" width="315" height="46" rx="12"/><text class="strong" x="441" y="115">Thumbnail · 9 s</text></g>
<g data-step="3"><text class="start strong" x="18" y="180">Parallel</text><rect class="box blue" x="144" y="151" width="140" height="46" rx="12"/><text class="strong" x="214" y="180">Post · 4 s</text><rect class="box accent" x="144" y="203" width="315" height="46" rx="12"/><text class="strong" x="302" y="232">Thumbnail · 9 s</text></g>
<g data-step="4"><path class="line accent" d="M459 144V258"/><text class="strong accent" x="459" y="281">Both ready · 9 s</text></g>

</svg>
```

## How it works

### Follow the article through two drafts

The [article writer](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/08-another-example-content-generation/main.py#L29-L95) loads the outline and earlier Markdown posts. The developer message sets the writer’s job. The user message carries this outline and style examples. The writer strips an outer Markdown fence if the model adds one. Check the metadata too. In lecture 60 the generated date was wrong.

```flow
A revision with a specific purpose | Illustrative trace using the course evaluator fields.
Draft 1 | Friday is the release date
Evaluate | needs_improvement is true because Friday was only proposed
* Revise | Send the outline, first draft and feedback together
Draft 2 | Monday is confirmed. Evaluate this version again
```

The [evaluation loop](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/10-control-flow/main.py#L271-L297) starts with no draft and no feedback. Each pass produces a draft and then an evaluation. When `needs_improvement` is true, the next call receives the evaluator’s `feedback` and the existing draft. Repeating the original prompt alone would hide the reason for revising.

### Four ways to connect steps

| Pattern | Example | Reason |
| --- | --- | --- |
| Sequential | Draft, then evaluate | The evaluator needs the draft |
| Conditional | Revise only when requested | Avoid unnecessary work |
| Repeated | Feed back the last draft and comments | Make a targeted correction |
| Parallel | Generate a thumbnail and a social post | Both consume the same draft independently |

## In practice

### Start both jobs before waiting

```python Course excerpt · snapshot 10
future_thumbnail = executor.submit(generate_thumbnail, blog_post_draft)
future_linkedin = executor.submit(generate_linkedin_post, blog_post_draft)

linkedin_post = future_linkedin.result()
thumbnail_image = future_thumbnail.result()
```

Both jobs are already scheduled when the program waits for the LinkedIn text. Moving the first wait between the two submissions would lose the overlap. In the [thumbnail function](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/13-final-version/main.py#L193-L205) the image request includes the article and asks for one JPEG. The result arrives as Base64 text. See the [OpenAI image generation guide](https://developers.openai.com/api/docs/guides/image-generation/) for the Image API example and output format options.

```python Course excerpt · convert encoded text to file bytes
image_bytes = base64.b64decode(response.data[0].b64_json)
```

Write those bytes in binary mode. Writing the encoded characters directly would leave a text file with an image extension.

### Work through a timing example

Suppose the draft takes 6 seconds and evaluation takes 2. One revision costs another 8. The social post takes 4 and the thumbnail takes 9.

| Stage | Starts | Ends |
| --- | --- | --- |
| Draft and evaluate | 0 s | 8 s |
| Revise and evaluate | 8 s | 16 s |
| Social post | 16 s | 20 s |
| Thumbnail | 16 s | 25 s |

The files are ready at second 25 because the last two tasks share a start time. Running them sequentially would finish at second 29. Both versions make the same number of model calls. Overlap saves elapsed time, while avoiding an unnecessary revision also saves model usage.

## Watch out

If you decide the thumbnail must contain the exact headline chosen by the social writer, the two steps now have a dependency. Move headline selection earlier and give both functions that headline, or run the image step afterward.

## Keep this

- A revision needs the previous attempt and a reason to change it.
- Schedule independent jobs together after settling their shared input. Decide separately who can approve that input.

```lectures
59 | Video | [Onwards To Another Example](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112921#content) | Give the writer an outline for facts and prior posts for voice. Separate general instructions from this article’s input.
60 | Video | [Generating Images In a Workflow](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112927#content) | Use the article to request one image and decode the result to bytes. The demo’s wrong date shows why metadata needs review.
61 | Video | [Controlling Workflow Execution with Control Flow Adjustments](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112933#content) | Identify dependencies before choosing sequence, conditional branches, repetition or parallel work.
62 | Video | [Control Flow In Action](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112937#content) | A structured evaluation feeds the next revision. Once editing stops, the thumbnail and LinkedIn jobs can overlap.
```

# Tab: Approval

## The big idea

The evaluator says the article still needs work. You press Enter without typing anything. Does the draft advance? In the final project the answer depends on the pass number.

```drawing
A reviewer can override the evaluator | The loop exits for different reasons. Only an explicit acceptance records a human decision.
step | The writer turns the outline into draft 1. The evaluator flags a missing date.
step | With no reviewer input, the program follows the evaluator and asks for a revision.
step | The writer receives the previous draft and specific feedback. Draft 2 now cites Monday.
step | The reviewer accepts the corrected version. The next steps must use this exact draft.
<svg viewBox="0 0 640 316">
<rect class="box " x="14" y="18" width="184" height="65" rx="12"/><text class="strong" x="106" y="44">Outline</text><text class="sub" x="106" y="66">Export release</text><path class="line arrow" d="M202 50H222"/><rect class="box blue" x="228" y="18" width="184" height="65" rx="12"/><text class="strong" x="320" y="44">Draft 1</text><text class="sub" x="320" y="66">Export is coming.</text><path class="line arrow" d="M416 50H436"/><rect class="box warm" x="442" y="18" width="184" height="65" rx="12"/><text class="strong" x="534" y="44">Evaluator</text><text class="sub" x="534" y="66">Missing date</text><g data-step="2"><path class="line arrow" d="M534 87V119"/><rect class="box " x="442" y="125" width="184" height="65" rx="12"/><text class="strong" x="534" y="151">No override</text><text class="sub" x="534" y="173">Use feedback</text></g>
<g data-step="3"><path class="line arrow" d="M438 157H417"/><rect class="box blue" x="228" y="125" width="184" height="65" rx="12"/><text class="strong" x="320" y="151">Draft 2</text><text class="sub" x="320" y="173">Export ships Monday.</text><path class="line dashed arrow" d="M320 87V119"/></g>
<g data-step="4"><path class="line arrow" d="M224 157H203"/><rect class="box accent" x="14" y="125" width="184" height="65" rx="12"/><text class="strong" x="106" y="151">Accepted</text><text class="sub" x="106" y="173">Reviewer picks v2</text><path class="line accent arrow" d="M106 194V231"/><rect class="box accent" x="14" y="237" width="612" height="62" rx="12"/><text class="strong" x="320" y="262">Next input · draft 2</text><text class="sub" x="320" y="284">Keep the version together with the decision.</text></g>

</svg>
```

## How it works

### Read the human decision carefully

The legacy example gives the reviewer three ways to respond. Pressing Enter can have surprising consequences.

| Reviewer input | What the program does |
| --- | --- |
| Empty input | Keep the evaluator's decision |
| `accept` | Override the evaluator and finish editing |
| Written feedback | Ask for another draft using the human comment |

The [final course snapshot](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/13-final-version/main.py#L304-L321) increments `cycles` after each evaluation. The condition `cycles > 3` first becomes true on the **fourth** pass. That exit also requires empty human input. A person who keeps entering feedback can extend the loop.

When the demo exits, it proceeds to generate the other assets. A draft can therefore reach that stage while the evaluator still wants changes. For a workflow that requires approval, keep two separate outcomes. *Accepted* can proceed. *Limit reached* should save a pending draft and wait.

```python Course excerpt · final loop after applying reviewer input
cycles += 1

if not evaluation.needs_improvement or (
    cycles > 3 and not user_feedback.strip()
):
    break
```

| Situation after evaluation | Course behavior | Exercise below |
| --- | --- | --- |
| Pass 2, satisfied, blank reply | Generate assets | Wait for approval |
| Pass 3, needs work, blank reply | Revise again | Hold |
| Pass 4, needs work, blank reply | Generate assets | Already on hold |
| Pass 3, written correction | Revise again | Hold |

### What exactly reaches Slack?

```flow
The final project’s delivery path | A notification announces a saved draft. It does not publish the article.
Save files | Article Markdown, thumbnail JPEG and LinkedIn text
Prepare message | Tell the team a draft is ready
* Notify | Call the Slack messaging API
Check | Confirm whether Slack accepted the message
```

The project generates a LinkedIn draft and sends a separate Slack notification. Those are different operations with different audiences. A reviewer accepting article text has not necessarily approved posting it publicly.

The [Slack function](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/02-ai-workflows/12-external-service-slack/main.py#L250-L268) uses a bot credential, channel ID and message text. The demo grants `chat:write` and adds the app to the target channel. The last call announces a new draft. The article and JPEG remain files on disk.

For a real integration, check the destination and the [Slack response](https://docs.slack.dev/reference/methods/chat.postMessage/), including its `ok` field. If one branch fails, preserve the successful result against the draft version and rerun only the missing branch. If the notification times out, check delivery before sending it again.

## In practice

### Try a review policy that stops after three drafts

This exercise changes the demo deliberately. The reviewer must explicitly accept a draft before anything leaves the review stage. Save this as `review.py` in any working folder with Python 3 installed. It simulates reviewer input and makes no service calls.

```python review.py
def decide(attempt, needs_work, comment):
    reply = comment.strip()
    if reply.lower() == "accept":
        return "approved"
    if not reply and not needs_work:
        return "await approval"
    if attempt >= 3:
        return "hold for review"
    return "revise"

cases = [
    (1, True, ""),
    (2, False, ""),
    (3, True, "Check the date"),
    (3, True, "accept"),
]
for case in cases:
    print(decide(*case))
```

Run `python3 review.py` from the folder where you saved it.

```text Expected offline output
revise
await approval
hold for review
approved
```

The four inputs are independent examples. The first triggers revision. The third preserves a correction for human review after the limit. The fourth explicitly accepts the draft. Compare the second case with the course behavior. A satisfied evaluator plus an empty response still leaves this version waiting for a person.

## Watch out

### Use lecture 65 as a failure checklist

| Risk | Test to run |
| --- | --- |
| Instructions hidden in a document | Insert a sentence asking the summarizer to send an email. Give that step no sending capability |
| Runaway retries | Make the evaluator request changes every time and verify the stop state |
| Sensitive information in outputs | Check that drafts, logs and notifications omit private fields |
| Data shared with a provider | Inspect the actual payload and remove unnecessary content |
| Invented details | Give the model two proposed dates and no final decision |
| Unsafe generated output | Render generated text as text. Never execute it as a command |
| Missing human oversight | Leave the approval blank and verify that nothing is published |

## Keep this

- Ending the loop, approving the draft and notifying a channel are three separate decisions.
- Sketch the dependencies, label every exit and decide what proves success. Section 5 changes who can choose the next action.

```lectures
63 | Video | [Adding a "Human In The Loop"](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112945#content) | Blank input preserves the evaluator’s decision. Acceptance or written feedback overrides it in opposite directions.
64 | Video | [Integrating External Services - Example: Slack](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112949#content) | Give the app access to the intended channel. Send a completion notice after saving the files and verify the response.
65 | Reading | [Important: Potential Problems & Security Risks](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51113317#content) | Test for injected instructions, runaway cost, data exposure, invented facts, unsafe output and loss of oversight before enabling external actions.
```
