# Building AI Agents & Workflows
Summary: Start with a document summarizer for one person. Turn it into a shared service, then decide which decisions the model should make and which your code should keep.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 3, lectures 21–25
Kind: course
Learned: 2026-12-31
Level: Beginner
Tags: architecture, workflows, n8n, Python, SDK, hosting, agent design
Series: AI Agents & Workflows
Part: 3
Lectures: 21-25
Tab: How to build it

## The big idea

You finish a meeting with three pages of notes. You want a short summary you can read on your phone. You could paste the notes into an assistant and be done in a minute.

Then a teammate asks for the same thing after every meeting. Another wants a form that works for everyone. Someone suggests building an agent. Before you choose a tool, **draw one successful run**.

```drawing
One job, two implementations | Both versions use a model to write a summary. The builder chooses the sequence.
step | Start with the input and result. Could a teammate tell whether this job succeeded?
step | The visual project accepts a file, extracts text, generates a summary and shows it in the browser.
step | The Python project reads text or a file and saves the result. Match each function to the visual step above it.
step | Only the highlighted stage asks a model for help. Neither project asks it to choose the next step.
<svg viewBox="0 0 640 306">
<rect class="box ghost" x="16" y="12" width="608" height="48" rx="12"/><text class="strong" x="320" y="42">Meeting notes   →   A short summary</text><g data-step="2"><text class="strong start" x="18" y="91">Visual workflow</text><rect class="box " x="16" y="106" width="136" height="54" rx="12"/><text class="strong" x="84" y="138">Upload</text><path class="line arrow" d="M154 133h16"/><rect class="box " x="173" y="106" width="136" height="54" rx="12"/><text class="strong" x="241" y="138">Extract text</text><path class="line arrow" d="M311 133h16"/><rect class="box accent" x="330" y="106" width="136" height="54" rx="12"/><text class="strong" x="398" y="138">Generate</text><path class="line arrow" d="M468 133h16"/><rect class="box " x="487" y="106" width="136" height="54" rx="12"/><text class="strong" x="555" y="138">Show result</text></g>
<g data-step="3"><text class="strong start" x="18" y="194">Python workflow</text><rect class="box " x="16" y="207" width="136" height="54" rx="12"/><text class="mono" x="84" y="239">--file</text><path class="line arrow" d="M154 234h16"/><rect class="box " x="173" y="207" width="136" height="54" rx="12"/><text class="mono" x="241" y="239">load_source</text><path class="line arrow" d="M311 234h16"/><rect class="box accent" x="330" y="207" width="136" height="54" rx="12"/><text class="mono" x="398" y="239">summarize</text><path class="line arrow" d="M468 234h16"/><rect class="box " x="487" y="207" width="136" height="54" rx="12"/><text class="mono" x="555" y="239">write_summary</text></g>
<g data-step="4"><rect class="box ghost" x="323" y="98" width="150" height="171" rx="12"/><text class="strong accent" x="398" y="290">One model call</text></g>

</svg>
```

Lecture 21 moves from using an agent to designing one. Lecture 22 introduces three ways to build. This illustration uses two projects from later in the course so you can see exactly what each choice buys you.

The difference at the right edge matters. A summary shown in a browser is useful to the person who submitted the form. A file saved on a laptop can feed another local program. Neither result automatically appears on a teammate's phone.

## How it works

### Three ways to turn an idea into software

```compare
Who describes the steps? | Try changing what happens when the source document is empty.
Visual builder | Connect operations on a canvas | Add a validation step or an error branch
Code | Write functions and tests | Reject empty input before calling the model
Hosted prompt builder | Describe the desired app in words | Ask for the change and test the generated app
```

In a visual builder such as n8n, a **node** is a configured operation. A connection carries its output to the next node. If you have used Xcode's Interface Builder, the canvas may feel familiar. Here the connections describe the movement of data during a run.

With **code**, you choose the interfaces between steps. You can test how a file reader handles an empty document without calling a model. You also own the failures, packaging and maintenance that come with that control.

The instructor uses **vibe coding** in a specific sense here. A hosted service takes a natural-language description, generates the application and runs it for you. How much you can inspect or change depends on the platform. Asking an assistant to write Swift inside your own repository leaves you in charge of the project and its release.

### When you choose code, how much do you write?

```drawing
Follow one model request | Each layer can take over a different responsibility. You still define success.
step | Start with the behavior you own. Reject blank notes and show an error if no summary comes back.
step | At the HTTP level, your program builds the provider request and interprets its response.
step | With a provider SDK, your app calls a method. The library handles the request format. Your code still checks the result.
step | A framework can also coordinate steps or a tool loop. Check where it lets you stop, observe and test a run.
<svg viewBox="0 0 640 284">
<rect class="box accent" x="18" y="12" width="604" height="55" rx="12"/><text class="strong" x="320" y="36">Your feature</text><text class="sub" x="320" y="56">Validate input · check output · decide what the user sees</text><g data-step="2"><path class="line arrow" d="M116 71V98"/><rect class="box " x="20" y="104" width="192" height="105" rx="12"/><text class="strong" x="116" y="132">HTTP</text><text class="sub" x="116" y="162">Build the request</text><text class="sub" x="116" y="185">Parse the response</text><path class="line arrow" d="M116 212V237"/></g>
<g data-step="3"><path class="line arrow" d="M320 71V98"/><rect class="box blue" x="224" y="104" width="192" height="105" rx="12"/><text class="strong" x="320" y="132">Provider SDK</text><text class="sub" x="320" y="162">Call a typed method</text><text class="sub" x="320" y="185">Inspect the result</text><path class="line arrow" d="M320 212V237"/></g>
<g data-step="4"><path class="line arrow" d="M524 71V98"/><rect class="box " x="428" y="104" width="192" height="105" rx="12"/><text class="strong" x="524" y="132">Framework</text><text class="sub" x="524" y="162">Configure the run</text><text class="sub" x="524" y="185">Observe each step</text><path class="line arrow" d="M524 212V237"/></g>
<rect class="box ghost" x="18" y="242" width="604" height="35" rx="12"/><text class="label" x="320" y="265">Model service</text>
</svg>
```

An **SDK**, or software development kit, gives you a supported way to call a service from your language. A **framework** can supply a larger structure for running the program. These layers can coexist. A framework may use a provider SDK that sends HTTP requests.

The Python demo is a useful middle ground. The application owns the order of its functions. An SDK sends the model request. The application then checks whether the response completed before it saves anything.

## In practice

### Test the boundary without a model

This exercise uses a stand-in function that records calls. It lets you test one requirement without a network connection or API key. A blank upload should never reach the model.

```python test_summary.py
calls = []

def fake_model(text):
    calls.append(text)
    return "  Release Friday.  "

def summarize(source, generate):
    text = source.strip()
    if not text:
        raise ValueError("Empty document")
    result = generate(text).strip()
    if not result:
        raise ValueError("Empty summary")
    return result

for source in ["   ", "  Release is on Friday.  "]:
    try:
        print(summarize(source, fake_model))
    except ValueError as error:
        print(error)

assert calls == ["Release is on Friday."]
print("Model calls:", len(calls))
```

You should see `Empty document`, then `Release Friday.`, then `Model calls: 1`. The assertion checks the exact text that reached the stand-in. It says nothing about whether a real model would preserve the date. That needs a separate content test.

### Choose based on a change you expect

Ask for a second feature. “When someone uploads an unsupported file, show them the accepted formats.” In a visual editor, find the node that owns this check. In code, find the function and its tests. In a hosted builder, try an invalid upload and see what evidence the platform gives you about the failure.

## Watch out

The number of boxes tells you little about autonomy. Four fixed operations can live on a canvas or in Python. A single visual node can also hide a complete agent loop. Find the place where the next action is selected.

## Check yourself

```quiz
An assistant writes all the Swift code, but you review it and ship the app. Which build path is this? | A code-based project. You still control the implementation and release.
A workflow has eight nodes and calls three models. What would make it an agent? | A model would need to choose actions based on results in a loop. The node count alone tells you very little.
A library makes the HTTP request. Who checks that the summary is useful? | Your application defines success and must check it, even when a library handles transport.
Why run the blank document test with a stand-in? | You can prove exactly how many calls were made without paying for inference or depending on generated wording.
```

## Keep this

- Lectures 21–22 cover build options. Lecture 24 compares writing your own code with using libraries, SDKs and frameworks.
- Compare the instructor's [visual workflow](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/basic-visual-ai-workflow) with the [Python implementation](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/basic-ai-workflow).
- Next, keep the same four steps and move them off your laptop. Which assumptions break?

```lectures
21 | Video | [Module Introduction](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421911#content)
22 | Video | [Options For Building Agents & Workflows](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421915#content)
24 | Video | [Options When Building WITH Code](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421921#content)
```

# Tab: Who runs it?

## The big idea

You send a teammate a link to your meeting summarizer. It works during the afternoon. At 18:10, after you close your laptop, the same link stops working. Did the model go offline?

The model may be working perfectly. The program responsible for calling it was running on your desk.

```drawing
Who built it? Where does it run? | Any row can use a remote model. The columns describe where the application runs.
step | You write a script and run it beside your notes. Your laptop must be awake.
step | Keep your code and move it to a shared server. It now needs an upload or a connection to shared storage.
step | Keep the notes local but install a desktop assistant written by someone else. The builder changed. The host is still your laptop.
step | Open a hosted assistant in the browser. The service runs elsewhere and needs a way to receive the document.
<svg viewBox="0 0 640 268">
<text class="strong" x="244" y="35">On your laptop</text><text class="strong" x="500" y="35">On a server</text><text class="strong" x="58" y="100">Your team</text><text class="strong" x="58" y="205">Vendor</text><rect class="box ghost" x="110" y="52" width="518" height="201" rx="12"/><path class="line dashed" d="M370 53V251"/><path class="line dashed" d="M112 152H626"/><g data-step="1"><rect class="box accent" x="124" y="70" width="232" height="65" rx="12"/><text class="strong" x="240" y="96">Local script</text><text class="sub" x="240" y="118">Reads notes.md</text></g>
<g data-step="2"><rect class="box blue" x="380" y="70" width="232" height="65" rx="12"/><text class="strong" x="496" y="96">Team service</text><text class="sub" x="496" y="118">Accepts uploads</text></g>
<g data-step="3"><rect class="box accent" x="124" y="169" width="232" height="65" rx="12"/><text class="strong" x="240" y="195">Desktop assistant</text><text class="sub" x="240" y="217">Reads a shared folder</text></g>
<g data-step="4"><rect class="box blue" x="380" y="169" width="232" height="65" rx="12"/><text class="strong" x="496" y="195">Web assistant</text><text class="sub" x="496" y="217">Receives a document</text></g>

</svg>
```

Lecture 23 separates two decisions that teams often make together. **Who builds the application?** And **which machine runs it when a request arrives?** You can change either answer independently.

## How it works

### Separate the screen, the worker and the model

The **interface** receives the request. The **worker** is the program that runs the steps. The **model** generates the summary. On a small project, all three might run on one device. On a shared service, each could run in a different place.

The instructor describes a team contacting an agent through Slack. Slack is where people type. The agent loop runs on a shared server. Replacing the chat window with an iPhone screen would change the interface while leaving the worker in place.

```drawing
The laptop closes at 18:00 | A shared trigger needs a running worker and a reachable copy of the input.
step | At 17:55 the workflow runs on a laptop with access to local notes.
step | At 18:10 a teammate requests a summary from a phone. The laptop is asleep.
step | You move the worker to a server. It can accept the job, but a local filename gives it no access to the document.
step | The teammate uploads the notes to the service. The worker reads the upload and returns the result to the phone.
<svg viewBox="0 0 640 288">
<rect class="box blue" x="18" y="30" width="166" height="65" rx="12"/><text class="strong" x="101" y="56">Phone</text><text class="sub" x="101" y="78">Request summary</text><rect class="box " x="446" y="30" width="176" height="65" rx="12"/><text class="strong" x="534" y="56">Laptop</text><text class="sub" x="534" y="78">Local notes.md</text><g data-only="1"><path class="line arrow" d="M190 62H440"/><text class="sub" x="316" y="48">17:55 · online</text></g>
<g data-step="2"><rect class="box warm" x="214" y="35" width="206" height="55" rx="12"/><text class="strong warm" x="317" y="68">18:10 · laptop asleep</text></g>
<g data-step="3"><rect class="box accent" x="230" y="166" width="178" height="65" rx="12"/><text class="strong" x="319" y="192">Server</text><text class="sub" x="319" y="214">Runs the workflow</text><path class="line arrow" d="M102 99V187H224"/><text class="sub" x="150" y="174">Request</text></g>
<g data-only="3"><rect class="box warm" x="444" y="166" width="178" height="65" rx="12"/><text class="strong" x="533" y="192">Missing file</text><text class="sub" x="533" y="214">Local path only</text></g>
<g data-step="4"><rect class="box blue" x="444" y="166" width="178" height="65" rx="12"/><text class="strong" x="533" y="192">Uploaded file</text><text class="sub" x="533" y="214">Readable by worker</text><path class="line blue arrow" d="M440 197H414"/><path class="line accent arrow" d="M318 235V258H42V101"/><text class="sub accent" x="164" y="249">Summary</text></g>

</svg>
```

Moving software can remove access it used to have. A server cannot open a teammate's local file just because the request contains `notes.md`. It needs the contents, an uploaded file identifier or an authorized connection to the location that holds the file.

### Move one piece at a time

```placement
Build the phone version | Move the worker and model independently. Trace where the meeting text goes each time.
places Phone | Server
part Interface | * Phone: A user chooses a document and taps Summarize.
part Source | * Phone: The selected file starts on the device. A remote worker needs an upload or the extracted text. | Server: The document is in shared storage. A phone worker needs permission to retrieve it.
part Worker | Phone: The app controls the sequence while it can run. | * Server: A shared process can finish a submitted job after the screen closes.
part Model | Phone: The device must receive the text and be available during generation. | * Server: The worker sends selected text to the hosted model.
all Phone | This design can work offline if the model and the complete document are already on the device.
mixed | Trace every handoff. A worker can only finish if it can reach both the input and the model.
```

Try moving just the worker to the phone. The document may remain in the same folder, yet its text still travels to the hosted model. Now move the model onto the phone too. You have removed a network dependency. You still need the device to finish the job.

### Who operates the service?

A visual editor doesn't settle this question. You can design a workflow yourself and use a hosted service to run it. You can also operate the runtime yourself. In both cases someone must investigate failed runs, update connections and decide who can see each result.

| Requirement | First design to test | Failure to simulate |
| --- | --- | --- |
| Summarize private notes offline | Local file, worker and model | Turn off the network |
| Accept uploads from several people | Shared worker and per-user access | Try to read another user's result |
| Finish after the phone disconnects | Server holds the job, input and result | Disconnect after upload |
| Keep raw notes on the device | Extract permitted information locally | Inspect the outgoing request |

## In practice

### Sketch a handoff for a mobile app

Here is one possible design for a slow summary. This is a practice extension of the course example. A job ID is a reference you can use to ask about work later.

1. The phone uploads the selected document. The server stores it and returns job `J17`.
2. The worker loads the saved input and generates the summary. The phone can disconnect.
3. The worker stores either a result or a specific failure under `J17`.
4. The user reopens the app. The service checks that the signed-in user owns `J17` before returning its status.

Try closing the app halfway through step 1. The server may have received only half the file. Now close it after step 1. The server has what it needs to continue. Those two interruptions should produce different recovery behavior.

## Watch out

A shared service does not imply shared documents. Four people can use the same worker while each sees only their own uploads. Make the access rule explicit before choosing where to keep results.

## Check yourself

```quiz
A local Python script calls a hosted model. Where does the workflow run? | On the machine running Python. The model performs one remote step.
Your team built a workflow in a hosted visual builder. Who built it and who operates the runtime? | Your team designed the workflow. The hosting provider operates the runtime, while your team still owns the workflow logic.
A server receives only a local file path. What is missing? | A usable route to the data, such as a completed upload or a permitted shared-storage reference.
Why might a server worker still depend on the phone? | Its model or its only copy of the document might still be on the phone.
```

## Keep this

- Lecture 23 asks who needs access, which data the program needs and where the work should run.
- For a deeper mobile example, see [Your iOS App and a Hosted Agent](https://engsulta.github.io/learning-hub/#/ai/ios-app-to-hosted-agent).
- A shared job can still be a fixed workflow. The final tab tests what would justify adding an agent.

```lectures
23 | Video | [WHO Builds It, WHERE Does It Run?](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421917#content)
```

# Tab: What to include

## The big idea

The team likes the summaries. Then a project lead says “The notes mention Friday and Monday. Can the app find the current release date before it writes the draft?”

There are two possible jobs hiding here. If the calendar is always authoritative and every meeting has an event ID, add a lookup to the workflow. If the assistant must decide whether to inspect a calendar, consult a decision log or ask a person, a bounded agent can help.

```drawing
One uncertain step inside a fixed workflow | The agent can investigate a missing date. The application still controls saving and delivery.
step | The original route always creates a summary and saves a draft.
step | A new request asks for the current release date. The notes mention both Friday and Monday.
step | The model requests a permitted calendar lookup. The result goes back to the model for another decision.
step | If the calendar is inconclusive, flag the date for review. Both outcomes return to the same draft step.
<svg viewBox="0 0 640 324">
<rect class="box " x="14" y="18" width="150" height="65" rx="12"/><text class="strong" x="89" y="44">Read notes</text><text class="sub" x="89" y="66">One document</text><path class="line arrow" d="M168 50H234"/><rect class="box blue" x="240" y="18" width="160" height="65" rx="12"/><text class="strong" x="320" y="44">Summarize</text><text class="sub" x="320" y="66">Find decisions</text><rect class="box " x="476" y="18" width="150" height="65" rx="12"/><text class="strong" x="551" y="44">Save draft</text><text class="sub" x="551" y="66">No sending</text><g data-only="1"><path class="line arrow" d="M405 50H470"/></g>
<g data-step="2"><path class="line arrow" d="M320 87V116"/><rect class="box warm" x="220" y="122" width="200" height="65" rx="12"/><text class="strong" x="320" y="148">Friday or Monday?</text><text class="sub" x="320" y="170">Evidence conflicts</text></g>
<g data-step="3"><rect class="box blue" x="16" y="223" width="174" height="65" rx="12"/><text class="strong" x="103" y="249">Calendar</text><text class="sub" x="103" y="271">Read one event</text><path class="line blue arrow" d="M233 190V204H104V218"/><path class="line accent arrow" d="M194 267H307V192"/><text class="sub" x="251" y="290">Result</text></g>
<g data-step="4"><rect class="box accent" x="442" y="212" width="182" height="65" rx="12"/><text class="strong" x="533" y="238">Resolve or flag</text><text class="sub" x="533" y="260">Cite the evidence</text><path class="line arrow" d="M422 153H477V206"/><path class="line accent arrow" d="M586 209V87"/></g>

</svg>
```

Lecture 25 asks which building blocks to include. Start by writing down the smallest decision you would let the model make. In this example, it can choose where to look for evidence. It has no reason to edit a calendar or email the team.

## How it works

### Give the agent a specific job

```layers
Design the investigation | Each layer answers a question you can test.
Goal | Identify the agreed release date and cite its source.
Instructions | Flag unresolved conflicts. Never invent a date.
Model | Choose a source and interpret the evidence.
Tools | Read a meeting event or search the decision log.
* Harness | Check access, return results and stop after two lookups.
```

The two-lookup limit is a design choice for this exercise. If both sources are inconclusive, the draft should say that the date needs confirmation. A stop rule is useful only when you also specify what happens at the limit.

The fixed version can call the same calendar service. In that version your code schedules the call. In the agent version the model can request it when a gap appears. A workflow can store a job ID, read a database and call an API without needing agent memory or a model-selected tool loop.

### Add a feature only when you can name its job

| Building block | A reason to include it | Decision for this case |
| --- | --- | --- |
| Sandbox | The agent handles local files or executes code | Use narrow read operations. Keep arbitrary code execution unavailable |
| Skill discovery | Several reusable procedures apply to different requests | Keep one short investigation procedure in the instructions |
| Session history | A second lookup must account for the first result | Keep evidence for this job |
| Long-term memory | A user's report preferences should follow them across meetings | Leave it out while every report uses one template |
| Human review | A person must decide before an external action | Save a draft and leave release announcements to a reviewer |

A skill file in a folder has no effect until the harness knows how to discover it. A preference saved yesterday helps only if the app retrieves it. These are implementation choices you met as a user in [Using & Steering AI Agents](https://engsulta.github.io/learning-hub/#/courses/ai-agents-and-workflows/02-steering-agents).

### Decide how much freedom to give the model

```advisor
Choose the smallest design for the job | Select one goal, then add a constraint. Read why an option drops out.
place Ordinary code | Use known fields and explicit rules.
place AI workflow | Give the model a language task inside a fixed sequence.
place Bounded agent | Allow a small set of evidence requests with a clear stopping rule.
need Copy a known calendar field | + Read the value directly. | ~ A model adds little here. | ~ A loop adds unnecessary decisions.
need Summarize free-form meeting notes | - A field copy cannot produce the requested summary. | + One generation step is sufficient. | + A tool-using assistant can also summarize.
need Choose follow-up sources based on evidence | - The source choice is open-ended. | - The required investigation has no fixed lookup order. | + Each result can change the next action.
need Every lookup must follow a fixed sequence | + Explicit rules determine the order. | + The model can write while the program schedules lookups. | - The investigator cannot choose its next lookup.
none | The lookup rules conflict. Separate a fixed intake path from cases a person should investigate, or clarify which decisions the model may make.
```

Try selecting the summary alone. Then add the need to choose sources. Finally require a fixed lookup sequence too. The conflict belongs in the requirements, before you pick an SDK or framework.

## In practice

### Write the smallest design you could ship

Use a fictional note that says “Friday proposed. Monday discussed. Final decision pending.” Then test three versions of the supporting evidence.

| Evidence available | Expected draft | Failure to catch |
| --- | --- | --- |
| Approved decision log says Monday | Monday, with a reference to the decision | Picks the first date in the notes |
| Calendar says Friday, log says Monday, neither is authoritative | Flag the conflict and cite both | Silently picks the most recent lookup |
| Neither source can be read | Explain that the date could not be verified | Treats missing access as proof of cancellation |

Start with a fixed version that reads both sources. Record the number of lookups, the supported answers and the cases flagged for review. Then compare a version that can stop after one authoritative result. If the agent saves no work and adds mistakes, keep the fixed version.

### A design note you can reuse

```text Meeting summary service
User          A teammate uploading a document from a phone
Input         One text file and a meeting ID
Output        A private draft with sources for disputed dates
Builder       Our team, using a provider SDK
Runtime       Shared worker with access to uploaded notes
Fixed steps   Validate, summarize, save the draft
Model choice  Which permitted source to inspect when dates conflict
Limits        Two read-only lookups, then flag uncertainty
Excluded      Sending, calendar edits and cross-session memory
```

## Watch out

A more capable model cannot resolve an organizational rule nobody has defined. If the calendar and decision log disagree, identify who owns the final decision. When one source always wins, encode that rule explicitly.

## Check yourself

```quiz
A new requirement says always read the calendar before writing. Do you need an agent? | A fixed lookup followed by a summary is enough when the order is known.
A job ID survives an app restart. Does the model need long-term memory? | No. The service can store job state and retrieve the result independently of a model's conversation.
Why give the investigator read-only tools? | Its task is to discover an existing decision. Editing a source would change the evidence it is supposed to report.
Both tools return inconclusive evidence. What should the second lookup trigger? | Stop under the exercise's limit and mark the date unresolved for a person.
```

## Keep this

- Lecture 25 separates core model, instructions and tools from optional capabilities such as skill discovery and persistent memory.
- Write down who builds it, where it runs, which data it needs, what the model can choose and how it stops.
- Section 4 starts with the predictable part of this design. Build the workflow first and test it with a real document.

```lectures
25 | Video | [Choosing Your Agent Building Blocks](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421923#content)
```
