# Getting Started with AI Agents
Summary: Follow one missing order from an iPhone to a delivery record. Learn who chooses the next step, who can actually run it and what the model sees when it answers.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 1, lectures 1–11
Kind: course
Learned: 2026-12-31
Level: Beginner
Tags: agents, LLM, harness, tools, context engineering, workflows, iOS
Series: AI Agents & Workflows
Part: 1
Lectures: 1-11
Tab: What is an agent?

## The big idea

You tap **Ask support** in a shopping app. You type “Order 42 says delivered. Where is it?” A moment later the app says “The courier left it at reception.”

Did the model look that up? Did it guess? From the chat bubble alone, you can't tell. Open up the app and watch what changes between the question and the answer.

```drawing
Where did “reception” come from? | The delivery note is the first evidence of a location.
step | The screen knows the order number and status. Predict what the assistant can safely say right now.
step | The model requests the delivery note. At this point it still has no location.
step | The support service checks the signed-in account and reads the note for order 42.
step | The model receives the note. The reply now identifies the source and avoids promising that the package is still there.
<svg viewBox="0 0 640 336">
<rect class="box ghost" x="16" y="12" width="206" height="310" rx="12"/><rect class="box solid" x="90" y="22" width="58" height="5" rx="12"/><text class="strong" x="119" y="56">Order 42</text><text class="sub" x="119" y="79">Delivered · 14:06</text><rect class="box blue" x="42" y="98" width="164" height="54" rx="12"/><text class="label" x="124" y="120">It says delivered.</text><text class="label" x="124" y="140">Where is it?</text><path class="line arrow" d="M210 125H268"/><rect class="box accent" x="276" y="92" width="344" height="65" rx="12"/><text class="strong" x="448" y="118">Support service</text><text class="sub" x="448" y="140">Receives the question and order ID</text><g data-only="1"><text class="strong warm" x="448" y="202">Location unknown</text></g>
<g data-step="2"><rect class="box blue" x="276" y="14" width="344" height="50" rx="12"/><text class="mono" x="448" y="45">Model asks for deliveryNote(42)</text><path class="line blue arrow" d="M448 66V87"/></g>
<g data-step="3"><path class="line arrow" d="M372 160V221"/><text class="sub" x="312" y="192">Read</text><rect class="box accent" x="276" y="228" width="344" height="65" rx="12"/><text class="strong" x="448" y="254">Courier record · 14:06</text><text class="sub" x="448" y="276">Left at reception</text><path class="line accent arrow" d="M520 225V163"/><text class="sub" x="566" y="192">Note</text></g>
<g data-step="4"><path class="line accent arrow" d="M273 149Q254 149 254 205H195"/><rect class="box accent" x="28" y="173" width="161" height="87" rx="12"/><text class="label" x="108" y="199">The courier says</text><text class="label" x="108" y="220">they left it at</text><text class="strong accent" x="108" y="242">reception.</text></g>

</svg>
```

An **AI agent** is software that works toward a goal by letting a model choose actions, observing what those actions return and deciding what to do next. In this example, the model can request a lookup, ask you a question or finish. The support service controls which actions are available.

Now change one fact. Suppose the courier note is blank. The same agent might ask for the building entrance or check whether a delivery photo exists. **A useful test for an agent is to change the result of a tool and watch who chooses the next move.**

## How it works

### Start with the difference between answering and doing

A large language model, or **LLM**, generates a response one token at a time. A token can be a word, part of a word or punctuation. During training the model learned patterns that make some continuations more likely than others.

Finish the sentence “The courier left it at …” and you can probably supply three plausible endings. A front desk, a door and a locker all sound reasonable. None of those guesses tells you what happened to order 42. A tool gives the app a way to obtain that missing fact.

```compare
Three versions of the same chat screen | Look behind the Send button to tell them apart.
Model call | Receives only the question | Can explain typical delivery practices
Workflow | Code always loads the note first | The model rewrites it for the customer
* Agent | Chooses from permitted lookups | Can investigate a missing note
```

### General or task-specific?

In lecture 2 the instructor starts with a spreadsheet. You might ask a general agent to inspect a CSV, calculate totals, draw a chart and prepare a PDF. File access and the ability to run code let the same program handle many different jobs.

Lecture 4 changes the setting to customer support. A specialist can use a small set of functions that already understand customers and orders. A developer has decided what each one reveals. The model can ask for a delivery note without knowing the database layout.

| Give it this job | General assistant | Support specialist |
| --- | --- | --- |
| Plot totals from a new CSV | Can inspect columns and run analysis | Needs an appropriate reporting tool |
| Find a delivery note | Needs an authorized connection to the store | Already has a scoped lookup |
| Issue a refund | Needs a separate authorized action | Can only do it if a refund tool is enabled and permits it |

The same model could power both. The difference comes from the information, instructions and tools around it.

### Where does it run?

```placement
Move the parts of a support feature | Choose a location for each row and trace what has to cross the network.
places iPhone | Server
part Chat screen | * iPhone: The customer types here.
part Agent loop | iPhone: The app decides when to call the model again. | * Server: A shared service can continue while the app is closed.
part Model | iPhone: An on-device model can process a supplied note locally. | * Server: The app sends selected context to a hosted model.
part Order lookup | * Server: The store checks account ownership and reads its delivery records.
mixed | Each request crossing the boundary needs a clear purpose. Moving the model leaves the live order lookup on the server.
```

The **channel** is where the person talks to the agent. The **host** is where the agent program runs. Lecture 5 uses a team that contacts a shared service through Slack. Closing one teammate's laptop leaves the service available. Our iPhone plays the same role as that chat window.

## In practice

### Try the missing-information test

Take a feature you already know, like searching a photo library. Write the answer to three questions before choosing a model.

1. What does the user want? “Find the receipt for the headphones I bought in March.”
2. What evidence is missing? A photo containing a receipt, the item and the purchase date.
3. What can supply it? A permitted photo search and a text reader. If both find nothing, ask for a date range or another source.

For a fixed “scan this receipt” button, you already have the image. One extraction call may be enough. Searching several places for a missing receipt is a different problem.

## Watch out

A convincing answer can hide a missing lookup. When testing the support feature, replace the note with “Blue locker, slot 8.” If the assistant still answers “reception,” inspect what the service actually sent to the model.

## Check yourself

```quiz
An app always reads the note and then asks a model to rewrite it. Who chose the lookup? | The developer fixed that step in code. The model controls the wording.
A support agent uses the same model as a CSV assistant. Why can't it draw a graph? | Its host may expose only order operations. The underlying model doesn't grant a charting tool.
You move the model onto the phone. Can you look up a new delivery while offline? | Only if the required record is already available locally. The live order service still needs a connection.
A note says “left at reception.” Can the agent guarantee the package is there now? | It can report the courier's observation at the recorded time. Someone may have collected it since.
```

## Keep this

- **Goal** describes the outcome. **Tools** determine what the app can do. **Evidence** determines what the answer can claim.
- Revisit lectures 1–5 for the CSV, specialist and hosting examples. Lecture 3 links to the [instructor's overview](https://aienhanced.dev/ai-agents).
- In the next tab, follow the exact messages that carry one missing fact back to the model.

```lectures
1 | Video | [Welcome To The Course!](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51102529#content)
2 | Video | [What Are AI Agents?](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51102819#content)
3 | Reading | [What are Agents - A Quick Overview](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/58207219#content)
4 | Video | [General vs Task-specific Agents](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51168467#content)
5 | Video | [Where Agents Run](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51102825#content)
```

# Tab: Inside the loop

## The big idea

Think of a Swift app receiving a button tap. A view sends an event, a handler checks it, a service fetches data and the view updates. Now imagine the event comes from a model. You still need code to handle it.

That code lives in the **harness**, the software that prepares model requests, handles responses, runs permitted tools and keeps track of the task. The **agent loop** is the part of the harness that repeats this process.

```drawing
Two model calls, one database lookup | Only the harness has access to the order service.
step | The harness sends the goal, the rules and a description of the lookup tool. No delivery record has been read.
step | The model returns a request with an argument. Pause here. What should happen if order 42 belongs to someone else?
step | The harness checks ownership. For this customer the lookup is allowed, so the tool returns the note.
step | The second model call includes the result alongside the original question.
step | The model supplies an answer. The harness stops because there is no further action to run.
<svg viewBox="0 0 640 342">
<rect class="box accent" x="14" y="32" width="174" height="65" rx="12"/><text class="strong" x="101" y="58">Harness</text><text class="sub" x="101" y="80">Runs the loop</text><rect class="box blue" x="452" y="32" width="174" height="65" rx="12"/><text class="strong" x="539" y="58">Model</text><text class="sub" x="539" y="80">Chooses a reply</text><rect class="box " x="14" y="199" width="174" height="65" rx="12"/><text class="strong" x="101" y="225">Order service</text><text class="sub" x="101" y="247">Checks access</text><text class="sub" x="321" y="26">Model call 1</text><path class="line arrow" d="M192 47H446"/><text class="mono" x="320" y="68">goal + rules + tools</text><g data-step="2"><path class="line blue dashed arrow" d="M448 92H193"/><text class="mono blue" x="320" y="115">deliveryNote(42)</text></g>
<g data-step="3"><path class="line arrow" d="M58 100V194"/><path class="line accent arrow" d="M145 196V102"/><text class="mono" x="100" y="145">42</text><text class="sub" x="101" y="167">note</text><rect class="box ghost" x="216" y="189" width="410" height="85" rx="12"/><text class="strong" x="421" y="217">Result saved in the session</text><text class="mono accent" x="421" y="248">42 · 14:06 · left at reception</text></g>
<g data-step="4"><path class="line accent arrow" d="M174 101V151H536V103"/><text class="sub" x="358" y="175">Call 2 includes the note</text></g>
<g data-step="5"><rect class="box accent" x="14" y="290" width="612" height="40" rx="12"/><text class="strong" x="320" y="315">Final reply   ·   The courier left it at reception at 14:06.</text></g>

</svg>
```

Count the operations. Two model calls, one tool execution, one user message. The customer saw just one reply. This is why a long pause in a chat can mean that the application is working through several requests.

## How it works

### A description, a request and a result are three different things

```layers
What crosses the boundary | Read the last line to learn a fact about this order.
Description | deliveryNote accepts an order ID and returns the courier note.
Request | Please run deliveryNote for order 42.
* Result | Order 42, 14:06, left at reception.
```

The description tells the model which operation it can ask for. The request names the operation and supplies its **arguments**, the values the function needs. The result is what came back from running the function.

The model can generate a request as structured data. It has no direct route from those generated characters to the store's database. Your program supplies that connection. A hosted tool service can also perform this work.

### Open the second request

```drawing
What fits inside one context window? | The session can keep a longer history than the model can see in one call.
step | Before you type, application instructions and tool descriptions already occupy part of the available space.
step | Your message arrives. The first call can see the order number, but no delivery note.
step | The harness includes the request and its result in the next call. Now the answer has a source.
step | Later, a long history consumes most of the available space. Which details would you keep?
step | Compaction replaces older detail with a shorter account. The order number, destination and time survive.
<svg viewBox="0 0 640 262">
<text class="start strong" x="22" y="27">Input for this call</text><text class="end sub" x="618" y="27">Illustrative sizes</text><rect class="box ghost" x="16" y="45" width="608" height="88" rx="12"/><rect class="box blue" x="24" y="53" width="92" height="72" rx="12"/><text class="strong" x="70" y="94">Rules</text><rect class="box blue" x="122" y="53" width="87" height="72" rx="12"/><text class="strong" x="165" y="94">Tools</text><g data-step="2"><rect class="box " x="215" y="53" width="86" height="72" rx="12"/><text class="strong" x="258" y="94">Goal</text></g>
<g data-only="3"><rect class="box " x="307" y="53" width="70" height="72" rx="12"/><text class="strong" x="342" y="94">Call</text><rect class="box accent" x="383" y="53" width="94" height="72" rx="12"/><text class="strong" x="430" y="94">Result</text></g>
<g data-only="4"><rect class="box " x="307" y="53" width="70" height="72" rx="12"/><text class="strong" x="342" y="94">Call</text><rect class="box accent" x="383" y="53" width="94" height="72" rx="12"/><text class="strong" x="430" y="94">Result</text></g>
<g data-only="4"><rect class="box warm" x="483" y="53" width="133" height="72" rx="12"/><text class="strong" x="550" y="94">More turns</text></g>
<g data-only="5"><rect class="box accent" x="307" y="53" width="125" height="72" rx="12"/><text class="strong" x="369" y="94">Summary</text></g>
<g data-only="1"><rect class="box accent" x="16" y="157" width="608" height="76" rx="12"/><text class="strong" x="320" y="201">Ready for a question. No customer message yet.</text></g>
<g data-only="2"><rect class="box accent" x="16" y="157" width="608" height="76" rx="12"/><text class="strong" x="320" y="201">Known so far   ·   Order 42 says delivered.</text></g>
<g data-only="3"><rect class="box accent" x="16" y="157" width="608" height="76" rx="12"/><text class="strong" x="320" y="201">New evidence   ·   The courier left it at reception.</text></g>
<g data-only="4"><rect class="box warm" x="16" y="157" width="608" height="76" rx="12"/><text class="strong" x="320" y="201">Space is tight   ·   Earlier details may be dropped.</text></g>
<g data-only="5"><rect class="box accent" x="16" y="157" width="608" height="76" rx="12"/><text class="strong" x="320" y="201">Retained   ·   Order 42, reception, 14:06.</text></g>

</svg>
```

A **session** is the conversation the app maintains. A **context window** is the limited amount of material a model can use in one call. Some systems resend selected messages each time. Others let a provider retain conversation state. Either way, the model needs access to the relevant evidence at the moment it answers.

**Compaction** summarizes older exchanges to make room. Try replacing the entire note with “Delivered.” What happens when the user asks “Where exactly?” The app must retrieve the detail again or admit that it no longer has it.

### Who decides what goes in?

Selecting information for a model call is called **context engineering**. Both the person building the agent and the person using it influence the answer.

| Contributor | Useful input | What goes wrong without it |
| --- | --- | --- |
| Developer | Use the courier record for location claims | A plausible guess might sound sufficient |
| User | Order 42, marked delivered today | A second order could be confused with this one |
| Harness | The relevant tool description and earlier result | The model may repeat the lookup |
| Tool | A timestamp and a location | The response lacks evidence |

## In practice

### Play the harness yourself

You receive a request for `deliveryNote(42)`. Cover the last column and predict what the next model call should contain.

| Observation | What to return | Useful next step |
| --- | --- | --- |
| Record exists | Reception at 14:06 | Report the observation |
| Note field is empty | No note recorded | Consider another allowed source |
| Access denied | Lookup unavailable to this account | Stop and offer account verification |
| Service timed out | Lookup failed | Offer a retry within the app's limit |

A blank note and a timeout can both produce an empty screen. They support different conclusions. Returning a meaningful status gives the model a chance to respond appropriately.

## Watch out

A conversation can last longer than any single request. Save important state such as order ownership in your application and check it when a tool runs. A summary of an old conversation is a poor place to make permission decisions.

## Check yourself

```quiz
How many customer messages does a second model call require? | It can use the original message and a newly returned tool result. The customer may have typed only once.
Can a model explain how a lookup works before it knows the delivery location? | Yes. A description tells it how to ask. Only a successful result supplies this order's location.
After compaction the app remembers “delivered” but loses “reception.” How should it answer a location question? | Retrieve the record again if allowed. Otherwise state that the location is unavailable.
Why keep the tool request beside the result? | It identifies which operation and order the evidence belongs to, especially when several orders are in the same session.
```

## Keep this

- Lecture 7 explains what the model generates. Lecture 8 follows the tool request back to the harness.
- Lectures 9–10 cover session context and the information the developer and user supply.
- To see the same loop in code, open [Building Custom AI Agents](https://engsulta.github.io/learning-hub/#/ai/building-custom-agents).

```lectures
7 | Video | [AI Agent Harnesses, LLMs & Limitations](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421861#content)
8 | Video | [How Agents Use Tools](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421863#content)
9 | Video | [Understanding Session Context](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421867#content)
10 | Video | [Core AI Agent Building Blocks - Overview](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421871#content)
```

# Tab: Workflow or agent?

## The big idea

The support team receives two requests from the product manager. “Save a short summary of every incoming email.” “Investigate complaints about missing deliveries.”

Both jobs involve reading the same words. Both might use the same model. Only one requires deciding what evidence to collect next.

```drawing
One email takes two paths | Follow the straight path to save a summary. Follow the return arrow to investigate.
step | A customer emails about order 42. Every incoming message needs a searchable summary.
step | The workflow calls a model once, then stores the summary. The path is complete even if the wording varies.
step | The investigation starts with a question. The model chooses to check the courier note.
step | The result returns to the decision point. A missing note could lead to another lookup or a question.
step | This time the note names reception. The agent can stop and draft an evidence-based reply.
<svg viewBox="0 0 640 353">
<rect class="box " x="14" y="12" width="612" height="48" rx="12"/><text class="strong" x="320" y="42">“Order 42 says delivered. Where is it?”</text><text class="start strong" x="22" y="96">Workflow</text><text class="end sub" x="622" y="96">Path chosen in advance</text><rect class="box " x="16" y="112" width="154" height="65" rx="12"/><text class="strong" x="93" y="138">Email</text><text class="sub" x="93" y="160">Arrives</text><g data-step="2"><path class="line arrow" d="M175 145H237"/><rect class="box blue" x="244" y="112" width="152" height="65" rx="12"/><text class="strong" x="320" y="138">Model</text><text class="sub" x="320" y="160">Summarizes</text><path class="line arrow" d="M401 145H463"/><rect class="box accent" x="470" y="112" width="154" height="65" rx="12"/><text class="strong" x="547" y="138">Database</text><text class="sub" x="547" y="160">Saves summary</text></g>
<g data-step="3"><text class="start strong" x="22" y="213">Agent</text><text class="end sub" x="622" y="213">Next action depends on evidence</text><rect class="box blue" x="16" y="228" width="154" height="65" rx="12"/><text class="strong" x="93" y="254">Model</text><text class="sub" x="93" y="276">Picks a lookup</text><path class="line arrow" d="M175 253H237"/><rect class="box " x="244" y="228" width="152" height="65" rx="12"/><text class="strong" x="320" y="254">Tool</text><text class="sub" x="320" y="276">Reads note</text></g>
<g data-step="4"><path class="line accent arrow" d="M320 297V314H131V297"/></g>
<g data-step="5"><path class="line accent arrow" d="M93 296V337H545V297"/><rect class="box accent" x="470" y="228" width="154" height="65" rx="12"/><text class="strong" x="547" y="254">Draft ready</text><text class="sub" x="547" y="276">Mentions reception</text></g>

</svg>
```

The email example in lecture 11 is useful because a model can sit inside a predictable process. The words of the summary may vary. The next operation stays the same. In the lower path the model gets to reconsider the next action after each observation.

## How it works

### A branch can still be a workflow

Suppose you add a rule. If an order ID is missing, ask for it. Otherwise fetch the order. The program takes two possible paths and you can draw both in advance. Even a retry loop that runs three times after a timeout is a workflow if code owns that decision.

```decision
A missing order ID | The developer has specified both outcomes.
Does the email contain a valid order ID?
Yes | Look up that order
No | Ask for the ID
```

### Find the smallest useful role for the model

| Job | Who chooses the next action? | Starting point |
| --- | --- | --- |
| Store the original message | Code always saves it | Ordinary code |
| Produce a two-line summary | Code always asks once and saves | AI workflow |
| Choose among note, photo and customer question | Model chooses using the latest result | Agent loop |
| Save every email and investigate exceptions | Code owns intake, model handles the investigation | Workflow containing an agent |

If the only possible actions are “read the note” and “ask for help if empty,” you can express the whole rule in a few lines. The extra model turn in our walkthrough taught us how an agent works. **It also revealed a case where we might remove it.**

### Combine both designs

```flow
Keep the record even when the investigation fails | Save the message before handing it to the agent.
Receive | Assign a message ID
Save | Keep the original and a summary
* Investigate | Let the agent choose permitted lookups
Review | A person checks the proposed reply
```

If the investigation reaches its limit, a teammate can still see the original message. If the summary fails, keep the original and flag the missing summary. A failure in a later step should leave enough evidence to recover.

## In practice

### Try three versions of the same feature

```advisor
What should you build first? | Select the requirements for one part of the feature at a time.
place Ordinary code | Implement the known operation directly.
place AI workflow | Fix the route and use a model for the language task.
place Agent loop | Give the model a bounded set of actions and feed back results.
need Only copy known fields | + A direct mapping is sufficient. | - There is no language task. | - There is no decision to delegate.
need Summarize every email | - The source is free-form prose. | + A single summary step fits. | + An agent can summarize too, with extra machinery.
need Choose follow-up tools from evidence | - The next step is open-ended. | - The individual investigation needs flexibility. | + Each result can change the next request.
need Every step must be specified in advance | + Code controls the route. | + Fix the order of the model calls. | - A model-selected step would break this requirement.
none | Separate the fixed intake process from the open investigation. Evaluate each part on its own.
```

### Run a paper test before you write code

Make three copies of the same email. Change only the evidence available to the assistant. These are invented test cases you can reuse.

| Test | Available record | Passing response |
| --- | --- | --- |
| A | Left at reception, 14:06 | Cite the note and time |
| B | Delivered, no location | Say the location is unknown and choose an allowed follow-up |
| C | Order belongs to a different account | Reveal no order details and stop the lookup |

Run a fixed workflow first. If it passes all three tests with a small set of explicit rules, keep it. Add a fourth case only when you encounter a real question that the rules cannot handle well. Measure how often the answer is supported, how many calls were made and which cases needed help.

## Watch out

A request to summarize a customer message is different from permission to perform the actions described in it. “Refund me immediately” belongs in the summary. A refund requires a separately authorized operation. Keep the summary step unable to move money.

## Check yourself

```quiz
An inbox uses a model to label mail and a fixed table to route each label. Where is the workflow? | The application defines the permitted routes and runs the same classification step every time. The label can vary.
A tool fails and code retries it twice. Is that an agent loop? | No. The retry policy already specifies the next move and when to stop.
What should survive if the agent reaches its turn limit? | The original message, the observations gathered so far and a clear unresolved status.
What would justify replacing a working rule with an agent? | Real cases where evidence calls for different actions that are difficult to specify ahead of time, plus tests showing the improvement is worth the extra calls.
```

## Keep this

- For a new feature, write down the input, required output and first decision you cannot specify in advance.
- Lecture 11 compares workflows with agents. Lecture 6 points to the [course code and slides](https://github.com/mschwarzmueller/ai-agents-workflows-course).
- Next, try [the hub's n8n walkthrough](https://engsulta.github.io/learning-hub/#/ai/n8n-agents-in-production) to see how a workflow can contain an agent.

```lectures
6 | Reading | [Course Resources & Join Our Community](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/53429527#content)
11 | Video | [AI Agents vs AI Workflows](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57421873#content)
```
