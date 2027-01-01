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
Tab: Workflow or agent?

## The big idea

**Lecture 113 · Course Roundup.** The instructor’s final assignment is to find a task you repeat and build something that helps. Decide whether AI adds value at all. If it does, the next choice is who decides what happens next. Several AI steps can work together in a fixed order. An agent can choose among tools as the request unfolds.

```drawing
One document, three different jobs | A comparison using the earlier course projects.
step | When the output must match the input exactly, a model introduces an unnecessary opportunity to change it.
step | The wording varies, but the application knows the next operation before the model replies.
step | The request determines whether to summarize, create a PDF, or first ask for missing text.
<svg viewBox="0 0 640 262">
<g data-step="1"><rect class="box " x="6" y="5" width="288" height="70" rx="12"/><text class="strong" x="150" y="33">Archive the notes</text><text class="sub" x="150" y="57">Keep the text intact</text><rect class="box accent" x="346" y="5" width="288" height="70" rx="12"/><text class="strong" x="490" y="33">Ordinary code</text><text class="sub" x="490" y="57">Copy the file</text><path class="line arrow" d="M296 40 h43"/></g>
<g data-step="2"><rect class="box " x="6" y="91" width="288" height="70" rx="12"/><text class="strong" x="150" y="119">Summarize every file</text><text class="sub" x="150" y="143">Always save the summary</text><rect class="box accent" x="346" y="91" width="288" height="70" rx="12"/><text class="strong" x="490" y="119">AI workflow</text><text class="sub" x="490" y="143">Read → summarize → save</text><path class="line arrow" d="M296 126 h43"/></g>
<g data-step="3"><rect class="box " x="6" y="177" width="288" height="70" rx="12"/><text class="strong" x="150" y="205">Handle a chat request</text><text class="sub" x="150" y="229">Text, PDF or both?</text><rect class="box accent" x="346" y="177" width="288" height="70" rx="12"/><text class="strong" x="490" y="205">Agent with tools</text><text class="sub" x="490" y="229">Choose the next action</text><path class="line arrow" d="M296 212 h43"/></g>
</svg>
```

**Hub exercise.** The roundup introduces no new code. We’ll revisit the instructor’s [fixed summarizer](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/basic-ai-workflow/main.py#L124-L135) and [two-tool agent](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/sdk-backed-agent/agent.py#L9-L14) with one short input. The test data and comparison below are additions to this guide.

## How it works

### Change the request while keeping the notes fixed

```text Practice input
Friday proposed. Monday confirmed.
```

```decision
Who can choose the route? | A simple interface can remove a model decision.
Can the caller select the exact output in advance?
Yes | Use a fixed route with a PDF option
No | Let the agent interpret the request and propose tools
```

If your form already has a PDF checkbox, code can route the result. If your interface is an open chat, a person might ask to preserve the wording, request a summary, or ask for a PDF of the summary. Those requests require different inputs to the writer.

| Request | Expected tool sequence | What to verify |
| --- | --- | --- |
| Summarize these notes | `summarize_text` | Monday is the decision. No file exists. |
| Put the original notes in a PDF | `create_pdf` | Both sentences survive, including the proposal. |
| Make a PDF of the summary | `summarize_text` then `create_pdf` | The file holds the summary. Friday stays out. |

## Code walkthrough

### First locate the decision in the instructor’s code

```python Section 4 · basic-ai-workflow/main.py, selected statements
text = load_source(text=args.text, file_path=args.file)
with OpenAI(api_key=api_key, timeout=60.0) as client:
    summary = summarize(client, text=text, model=args.model)
output_path = write_summary(summary)
```

The workflow always calls `write_summary` after successful summarization. The [agent loop](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/sdk-backed-agent/agent.py#L84-L106) instead receives a tool name, decodes the arguments and records a result for the next turn.

```python Section 5 · sdk-backed-agent/agent.py, condensed
arguments = json.loads(tool_call.arguments)
result = tool_functions[tool_call.name](**arguments)
history.append({
    "type": "function_call_output",
    "call_id": tool_call.call_id,
    "output": serialize_tool_result(result),
})
```

The loop checks the requested name against the registry. The instruction to create a PDF only on an explicit request lives in the prompt. If unwanted files matter, enforce that rule in the application too.

### Run three requests through the real loop

The following companion test uses the instructor’s [FakeClient](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/sdk-backed-agent/test_agent.py#L10-L21) to supply scripted responses. The summary is fixed. The [PDF writer](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/sdk-backed-agent/agent_tools.py) runs for real in a temporary directory. This separates two questions. Does the loop execute the supplied calls correctly? Would a live model choose the right calls? This exercise tests the first.

```python+ roundup.py 1 · Define the input and scripted model replies
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace as Item

from agent import run_agent
from agent_tools import create_pdf
from test_agent import FakeClient

notes = "Friday proposed. Monday confirmed."
summary = "Monday confirmed."

def call(name, key, **args):
    action = Item(type="function_call", name=name, call_id=key,
                  arguments=json.dumps(args))
    return Item(output=[action], output_text="")

shorten = call("summarize_text", "s1", text=notes)
original = call("create_pdf", "p1", title="Notes", content=notes)
digest = call("create_pdf", "p2", title="Decision", content=summary)
```

For the third request, `p2` should use the result of `s1`. The script checks the actual content passed to the writer and the bytes in the file. The course writer leaves these short ASCII sentences readable in the PDF stream.

```python+ roundup.py 2 · Observe execution instead of trusting the final message
def trial(request, replies, expected):
    trace = []
    with TemporaryDirectory() as folder:
        def summarize(text):
            assert text == notes
            trace.append("summarize")
            return summary

        def write(title, content):
            assert expected is not None, "Unexpected PDF"
            assert content == expected, "Wrong text sent to PDF"
            trace.append("write")
            receipt = create_pdf(title, content, output_dir=folder)
            data = Path(receipt["path"]).read_bytes()
            assert data.startswith(b"%PDF") and expected.encode() in data
            assert (b"Friday" in data) == ("Friday" in expected)
            return receipt

        client = FakeClient([*replies, Item(output=[], output_text="Done")])
        run_agent(client, request + " " + notes,
                  tool_functions={"summarize_text": summarize, "create_pdf": write},
                  log=lambda message: None)
        files = list(Path(folder).glob("*.pdf"))
        assert len(files) == int(expected is not None)
        inputs = client.responses.calls[-1]["input"]
        ids = [x["call_id"] for x in inputs
               if isinstance(x, dict) and x.get("type") == "function_call_output"]
        assert ids == [reply.output[0].call_id for reply in replies]
        print(" -> ".join(trace), "|", ",".join(ids), "| PDFs", len(files))
```

## In practice

### Run the comparison offline

In the downloaded repository’s `code/sdk-backed-agent/` folder, save the complete file below as `roundup.py` alongside `agent.py` and `test_agent.py`. Use Python 3.10 or later. Installation needs package access. The test needs no API key and deletes its temporary files on exit.

```complete roundup.py
trial("Summarize.", [shorten], None)
trial("Save the original as PDF.", [original], notes)
trial("Summarize and save as PDF.", [shorten, digest], summary)
```

```bash macOS or Linux · from code/sdk-backed-agent
python3 -m venv .venv-roundup
source .venv-roundup/bin/activate
python -m pip install -r requirements.txt
python roundup.py
```

```text Expected console output
summarize | s1 | PDFs 0
write | p1 | PDFs 1
summarize -> write | s1,p2 | PDFs 1
```

Read the last two lines. Both produce a file, but only one summarizes first. In the last `trial` change `[shorten, digest]` to `[shorten, original]` and run again. Expect `AssertionError: Wrong text sent to PDF`. The writer received the unedited notes, even though a summary was available. Restore `digest` to make the test pass again.

## Keep this

Start with the output you can verify. If you already know the route, encode it. When a model chooses the route, check the actions and their arguments as well as the final answer.

```lectures
113 | Video | [Course Roundup](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51168471#content) | Choose a recurring problem, decide whether AI helps and compare a sequence of steps with an agent that selects tools. The offline exercise revisits Sections 4 and 5.
```

# Tab: Your next project

## The big idea

**Reading 114 · Bonus Lecture.** The instructor shares optional learning resources. The [course catalog](https://academind.com/courses) and [subscription page](https://pro.academind.com/) cover structured study. [Tutorials](https://academind.com/tutorials) and the [Academind channel](https://youtube.com/c/academind) offer shorter examples. The reading also links to the instructor’s and Academind’s social profiles. It adds no technical steps.

**Hub practice guide.** Use the roundup’s advice to turn one recurring task into an experiment. Start where the work usually goes wrong.

```flow
From recurring task to useful test | Example from the previous tab.
Problem | A proposal sometimes appears as a final decision
Evidence | Keep the notes and the confirmed decision together
* Smallest change | Ask for confirmed decisions only
Compare | Check for missing decisions and invented ones
```

## How it works

### Find the lesson that addresses the failure

```layers
Where to look first | Follow the error back to the earliest point it appears.
Delivery | A file appeared without a request
Action | The writer received the original notes
* Interpretation | The summary promoted a proposal to a decision
Source | The notes never confirmed a decision
```

| Symptom | Revisit | Change one thing |
| --- | --- | --- |
| Too many tools for a simple task | [1 · Workflow or agent?](https://engsulta.github.io/learning-hub/#/courses/ai-agents-and-workflows/01-getting-started) | Replace one predictable choice with a fixed step |
| The summary invents a date | [2 · Steering agents](https://engsulta.github.io/learning-hub/#/courses/ai-agents-and-workflows/02-steering-agents) | Specify what to do when evidence is missing |
| Unclear where execution belongs | [3 · Build options](https://engsulta.github.io/learning-hub/#/courses/ai-agents-and-workflows/03-build-options) | Decide who can access the input and write files |
| A bad draft reaches the next step | [4 · Workflows](https://engsulta.github.io/learning-hub/#/courses/ai-agents-and-workflows/04-workflows) | Inspect the intermediate summary before saving |
| The right tool gets the wrong text | [5 · Agent loops](https://engsulta.github.io/learning-hub/#/courses/ai-agents-and-workflows/05-building-agents) | Match the tool output to the next call’s arguments |
| A new channel can trigger an action | [6 · Frameworks](https://engsulta.github.io/learning-hub/#/courses/ai-agents-and-workflows/06-frameworks) | Check the caller and the approval rule separately |

## In practice

### Try the same job with one fact removed

Use the following instruction in a fresh chat with a model you already use. These are invented practice notes. Model answers vary and your provider may charge for use.

```text Practice prompt
Return only the confirmed release day.
If the notes contain no confirmed day, return "Undecided".
Treat a proposal as tentative.

Notes: Friday proposed. Monday confirmed.
```

Expect `Monday`. Repeat in a fresh chat with just `Friday proposed.` Expect `Undecided`. A model that answers Friday has supplied a decision the notes never made. Keep this case when you revise the instructions. The offline test in the first tab uses a fixed summary, so editing its input alone cannot evaluate model judgment.

### Decide whether the automation earns its place

Run the manual process and the proposed workflow on the same small batch. Record how often you correct the decision, how many unwanted files appear and how long review takes. If a form with a PDF checkbox meets the same needs, keep the simpler route. If requests vary, save one example of each route and repeat the comparison after each change.

## Keep this

A useful first project has a recurring input, a visible result and a failure you can reproduce. Keep the failed example alongside the successful one.

```lectures
114 | Reading | [Bonus Lecture](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51168473#content) | Optional Academind courses, tutorials and community links. The project guide below is a hub extension of Lecture 113.
```
