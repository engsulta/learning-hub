# Trace a request through eve and CrewAI
Summary: A framework can manage the agent loop, but you still define each tool, each handoff and what counts as success.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 6 · 97–112
Kind: course
Learned: 2026-12-31
Level: Intermediate
Tags: eve, CrewAI, frameworks, Slack, delegation
Series: AI Agents & Workflows
Part: 6
Lectures: 97-112
Tab: Framework choices

## The big idea

In [Section 5](https://engsulta.github.io/learning-hub/#/courses/ai-agents-and-workflows/05-building-agents) you wrote a loop that asked a model for an action, ran a function and sent back the result. Now imagine supporting that agent in a terminal and in Slack. Who loads the tools, pauses a refund for approval and resumes the conversation?

```drawing
Who owns each decision? | Follow the same three jobs across the course projects.
step | Your application keeps history and matches each call to a result.
step | The file supplies the function. The runtime can pause before executing it.
step | The application chooses the order. The framework carries the intermediate result.
<svg viewBox="0 0 640 262">
<g data-step="1"><rect class="box " x="6" y="5" width="288" height="70" rx="12"/><text class="strong" x="150" y="33">Handwritten Python</text><text class="sub" x="150" y="57">You run the loop</text><rect class="box accent" x="346" y="5" width="288" height="70" rx="12"/><text class="strong" x="490" y="33">Tool registry</text><text class="sub" x="490" y="57">You dispatch by name</text><path class="line arrow" d="M296 40 h43"/></g>
<g data-step="2"><rect class="box " x="6" y="91" width="288" height="70" rx="12"/><text class="strong" x="150" y="119">eve support agent</text><text class="sub" x="150" y="143">Files declare tools</text><rect class="box accent" x="346" y="91" width="288" height="70" rx="12"/><text class="strong" x="490" y="119">Framework runtime</text><text class="sub" x="490" y="143">Discover, approve, execute</text><path class="line arrow" d="M296 126 h43"/></g>
<g data-step="3"><rect class="box " x="6" y="177" width="288" height="70" rx="12"/><text class="strong" x="150" y="205">CrewAI research team</text><text class="sub" x="150" y="229">Methods declare tasks</text><rect class="box accent" x="346" y="177" width="288" height="70" rx="12"/><text class="strong" x="490" y="205">Sequential process</text><text class="sub" x="490" y="229">Pass findings to writer</text><path class="line arrow" d="M296 212 h43"/></g>
</svg>
```

The instructor builds **two separate projects**. First a single support agent serves several channels. Then two specialists collaborate on one report. A second communication channel and a second agent solve different problems.

## How it works

```layers
Where the framework fits | Start with the business decision and work down to executable code.
Application | Decide who may approve a refund
* Framework | Find tools and pause for approval
Model SDK | Send instructions and tool descriptions to a provider
Implementation | Apply a validated operation to a record
```

### Lectures 97–99 · Decide how much control to keep

A library supplies functions you call. A framework supplies a structure and calls your code at defined points. This is a spectrum. The instructor mentions LangGraph, Pydantic AI and the Vercel AI SDK before exploring eve and CrewAI.

| If you need… | Where the course puts the decision | What you still own |
| --- | --- | --- |
| A custom stopping rule | Explicit Python loop or lower-level library | Track history, handle errors, limit rounds |
| An internal assistant across channels | eve discovers files in `agent/` | Choose tools, permissions and policy |
| Research followed by a report | CrewAI registers tasks in order | Define each deliverable and judge its evidence |

## Code walkthrough

### Find the same responsibility in three places

```python Section 5 · sdk-backed-agent/agent.py, condensed
arguments = json.loads(tool_call.arguments)
result = tool_functions[tool_call.name](**arguments)
```

The registry maps a **name** to Python code. You can point to the exact line where an action occurs. In the next two projects, look for the declaration that lets the framework reach that line.

```typescript eve · agent/tools/issue_refund.ts, selected lines
export default defineTool({
  inputSchema,
  outputSchema,
  approval: always(),
  // description and execute omitted
})
```

```python CrewAI · finished researcher, condensed
@agent
def researcher(self):
    return Agent(config=self.agents_config["researcher"],
                 tools=[BraveSearchTool()], verbose=True)
```

The first project supplies the implementation of a sensitive operation. The second attaches an existing search integration to one role. In both, the model can request a capability only after the application exposes it.

## In practice

### Find the point where work becomes possible

From the downloaded repository’s `code/` directory, run these read-only commands in a Unix shell.

```bash Compare the two declarations
grep -n 'approval:' framework/agent/tools/issue_refund.ts
grep -n 'tools=' 04-third-party/research-crew-finished/research_crew/crew.py
```

Expect `approval: always()` and `tools=[BraveSearchTool()]`. The first line tells you when execution must wait. The second identifies who can request a search. If the second search returns nothing, check whether you opened the starter, where neither agent has a search tool.

## Keep this

When a framework hides the loop, locate the registration, the permission check and the observable result. These are the three places to inspect when a plausible answer conceals a missing action.

```lectures
97 | Video | [Module Introduction](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51102807#content) | Revisit the loop from Section 5 and decide which wiring a framework could take over.
98 | Video | [Library & Framework Options - An Overview](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57425567#content) | Survey libraries and frameworks before choosing TypeScript and Python examples.
99 | Video | [Libraries vs Frameworks](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57425569#content) | Compare the general-purpose AI SDK with the conventions that eve and CrewAI supply.
```

# Tab: eve support

## The big idea

**Lecture 104.** The instructor looks up a purchase of Node API Engineering, asks for a refund and approves a partial amount. The supplied [fake store](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/framework/agent/lib/fake_store.ts#L52-L76) identifies the example as Jordan Lee, user 1002. Follow the evidence behind that decision.

```drawing
From purchase to receipt | Amounts below use the playbook’s suggested starting point.
step | An exact lookup identifies the purchase. Match the enrollment to the purchased course.
step | The policy permits discretion. The playbook suggests half as a starting point.
step | A request in chat can trigger a proposal. Approval is a separate runtime event.
step | Only a successful result supports a claim that the simulated refund happened.
<svg viewBox="0 0 640 348">
<g data-step="1"><rect class="box " x="6" y="5" width="288" height="70" rx="12"/><text class="strong" x="150" y="33">1 · get_customer</text><text class="sub" x="150" y="57">1002 · txn_1002_a</text><rect class="box accent" x="346" y="5" width="288" height="70" rx="12"/><text class="strong" x="490" y="33">Paid $179.00</text><text class="sub" x="490" y="57">18 days ago · 55% complete</text><path class="line arrow" d="M296 40 h43"/></g>
<g data-step="2"><rect class="box " x="6" y="91" width="288" height="70" rx="12"/><text class="strong" x="150" y="119">2 · Consult policy</text><text class="sub" x="150" y="143">Within 30 days</text><rect class="box accent" x="346" y="91" width="288" height="70" rx="12"/><text class="strong" x="490" y="119">Partial is possible</text><text class="sub" x="490" y="143">40% &lt; progress &lt; 70%</text><path class="line arrow" d="M296 126 h43"/></g>
<g data-step="3"><rect class="box " x="6" y="177" width="288" height="70" rx="12"/><text class="strong" x="150" y="205">3 · Propose $89.50</text><text class="sub" x="150" y="229">amountCents = 8950</text><rect class="box accent" x="346" y="177" width="288" height="70" rx="12"/><text class="strong" x="490" y="205">Wait for a person</text><text class="sub" x="490" y="229">Allow or decline</text><path class="line arrow" d="M296 212 h43"/></g>
<g data-step="4"><rect class="box " x="6" y="263" width="288" height="70" rx="12"/><text class="strong" x="150" y="291">4 · After approval</text><text class="sub" x="150" y="315">issueRefund(input)</text><rect class="box accent" x="346" y="263" width="288" height="70" rx="12"/><text class="strong" x="490" y="291">partially_refunded</text><text class="sub" x="490" y="315">$89.50 still paid</text><path class="line arrow" d="M296 298 h43"/></g>
</svg>
```

## How it works

```flow
Choose the lookup | A name can match several accounts.
Name only | Search with find_customers
Several matches | Ask for an exact identifier before continuing
* Exact email or ID | Read the record with get_customer
Verified purchase | Compare date, progress and transaction status
```

### Lectures 100–101 · Read the file tree as configuration

```text code/framework · selected files
agent/
  agent.ts                    model
  instructions.md             operator-facing behavior
  tools/                      actions and disabled defaults
  lib/fake_store.ts           simulated customer records
  sandbox/sandbox.ts          network restrictions
  sandbox/workspace/knowledge-base/
    policies/support-policies.md
    support-playbooks/refund-requests.md
  channels/                   local and Slack entry points
```

Root-level `AGENTS.md` and `CLAUDE.md` guide the coding assistant that helped create the project. The running agent gets its role from [instructions.md](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/framework/agent/instructions.md#L5-L11). It supports internal staff and drafts replies. It has no customer email delivery step.

### Lectures 102–103 · Separate evidence, policy and permission

| Question | Where to look | What the answer controls |
| --- | --- | --- |
| Which purchase? | `find_customers` for ambiguous names, then `get_customer` | Exact account and transaction |
| Is a refund appropriate? | [Policy](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/framework/agent/sandbox/workspace/knowledge-base/policies/support-policies.md#L5-L11) and [playbook](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/framework/agent/sandbox/workspace/knowledge-base/support-playbooks/refund-requests.md#L27-L31) | Recommendation and amount |
| Can the action run? | `approval: always()` | Human decision before execution |
| What changed? | Return value from `issueRefund` | Status and remaining balance |

For a one-time purchase within 30 days, up to 40% completion can qualify for a full refund. Above 40% and below 70%, consider a partial refund. At 70% or more, an explicit exception is needed. Also check abuse flags. These are sample business rules. The fake store checks transaction state and balance, so approving the wrong policy decision can still produce a successful receipt.

## Code walkthrough

### Start with the brain and remove unused tools

```typescript Course excerpt · agent/agent.ts
import { openai } from "@ai-sdk/openai";
import { defineAgent } from "eve";
import { CUSTOMER_SUPPORT_MODEL } from "./lib/config.js";

export default defineAgent({
  model: openai(CUSTOMER_SUPPORT_MODEL),
});
```

[config.ts](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/framework/agent/lib/config.ts) reads `CUSTOMER_SUPPORT_AGENT_MODEL` and falls back to `gpt-4.1-mini` in this snapshot. Use a model available to your account. The same directory convention that enables custom tools lets you disable defaults.

```typescript agent/tools/bash.ts · write_file.ts follows the same pattern
import { disableTool } from "eve/tools";

export default disableTool();
```

```typescript agent/sandbox/sandbox.ts · backend configuration
backend: defaultBackend({
  vercel: { networkPolicy: "deny-all" },
  docker: { networkPolicy: "deny-all" },
  microsandbox: { networkPolicy: "deny-all" },
})
```

The sandbox can read bundled Markdown without searching the web. Its network policy applies to the sandbox. Model and channel connections still occur outside it. Lecture 103 mentions optional skills, schedules, evaluations and subagents. This project uses ordinary knowledge files.

### Follow the input through the approval gate

```typescript agent/tools/issue_refund.ts · condensed Zod schema and handler
import { defineTool } from "eve/tools";
import { always } from "eve/tools/approval";
import { z } from "zod";
import { issueRefund } from "../lib/fake_store.js";

const inputSchema = z.object({
  userId: z.number().int().positive(),
  transactionId: z.string().min(1).max(80),
  amountCents: z.number().int().positive().optional(),
  reason: z.string().min(3).max(500),
});

// The project also declares outputSchema and a description.
export default defineTool({
  description: "Refund a verified purchase after approval.",
  inputSchema,
  outputSchema,
  approval: always(),
  async execute(input) {
    return { ...issueRefund(input), diagnostics: ["Refund recorded."] };
  },
});
```

The [full definition](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/framework/agent/tools/issue_refund.ts) gives eve the input shape and execution function. Here is a worked proposal using the playbook’s 50% suggestion. The video confirms a partial refund without specifying its exact amount in the transcript.

```json Worked tool input
{"userId":1002,"transactionId":"txn_1002_a","amountCents":8950,"reason":"Mid-progress goodwill refund"}
```

```typescript agent/lib/fake_store.ts · how omission changes the request
const alreadyRefunded = purchase.refundedAmountCents ?? 0;
const remaining = purchase.amountCents - alreadyRefunded;
const amountCents = input.amountCents ?? remaining;
```

**Omitting `amountCents` requests the entire remaining balance.** A declined proposal stops before the store runs. After approval, the store rejects a chargeback, an already refunded purchase or an excessive amount.

## In practice

### Reproduce the receipt offline

From `code/framework` with Node.js 24 or newer, save this as `receipt.mjs`. It calls the supplied in-memory store directly, bypassing the UI for a unit test. It needs no credentials and moves no money.

```javascript receipt.mjs · companion test
import { getCustomer, issueRefund } from "./agent/lib/fake_store.ts";
const record = getCustomer({ userId: 1002 });
if (!record.found) throw Error("Missing fixture");
const purchase = record.customer.purchases[0];
console.log(purchase.productName, purchase.amountCents);
const proposal = {
  userId: 1002, transactionId: purchase.transactionId,
  amountCents: 8950, reason: "Mid-progress goodwill refund"
};
const result = issueRefund(proposal);
console.log(result.purchaseStatus, result.remainingPaidCents);
try {
  issueRefund({ ...proposal, amountCents: 8951 });
} catch (error) {
  console.log(error.message);
}
```

```bash Run from the framework directory
node receipt.mjs
```

```text Expected output
Node API Engineering 17900
partially_refunded 8950
amountCents 8951 exceeds remaining refundable balance 8950.
```

The second attempt exceeds the balance by one cent. Rerunning starts a fresh process with the original fixture. A missing module usually means the script is outside `framework/`.

### Recreate the instructor’s terminal session

In a fresh copy of the same directory, install dependencies and create a private `.env` from `.env.example` if one does not exist. Use Docker for the local sandbox.

```bash Setup and project tests
npm install
test -e .env || cp .env.example .env
npm run check
```

Set `OPENAI_API_KEY` privately and select `CUSTOMER_SUPPORT_AGENT_MODEL`. Run `npm run dev`. Model requests may cost money. Ask which purchases belong to `jordan.lee@example.com`, then request a refund for that purchase. Check for the correct transaction and an approval prompt. Decline to observe the stop path. If it asks about timing, compare the purchase date with today. The fixture is generated 18 days back.

## Keep this

A policy guides judgment. An approval pauses execution. A receipt proves what the tool changed. Check all three before drafting the reply.

```lectures
100 | Video | [An Introduction To The "eve" Framework](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57425571#content) | See how eve discovers model and tool files in a project.
101 | Video | [Diving Into An "eve" Project](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57425573#content) | Separate development instructions from the runtime model and system instructions.
102 | Video | [Configuring Tools For The "eve" Agent](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57425575#content) | Disable unnecessary capabilities and require approval for refunds.
103 | Video | [Connecting The Agent To A Knowledge Base & Skills](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57425577#content) | Put policy documents in a restricted workspace and distinguish them from optional skills.
104 | Video | [Seeing The "eve" Agent In Action](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57425579#content) | Follow the Node API purchase through lookup, policy review, approval and a partial refund.
```

# Tab: Slack channel

## The big idea

Lecture 105 moves the same support agent into Slack. An operator mentions the bot, asks about the fictional customer Maya Chen in a thread, then requests a refund. The operator sees approval buttons in Slack. The refund tool still has `approval: always()`.

```drawing
Two trips to the same endpoint | The first proposes an action. The second records a decision.
step | Slack delivers the event to the configured URL. A tunnel forwards it to the local server.
step | Allowed staff can start a turn. A mention can include messages since the previous reply.
step | An event subscription receives messages. Interactivity carries the button action.
step | Approval lets the tool attempt the refund. Declining leaves the purchase unchanged.
<svg viewBox="0 0 640 348">
<g data-step="1"><rect class="box " x="6" y="5" width="288" height="70" rx="12"/><text class="strong" x="150" y="33">Slack mention</text><text class="sub" x="150" y="57">app_mention</text><rect class="box accent" x="346" y="5" width="288" height="70" rx="12"/><text class="strong" x="490" y="33">Public HTTPS endpoint</text><text class="sub" x="490" y="57">/eve/v1/slack</text><path class="line arrow" d="M296 40 h43"/></g>
<g data-step="2"><rect class="box " x="6" y="91" width="288" height="70" rx="12"/><text class="strong" x="150" y="119">Channel handler</text><text class="sub" x="150" y="143">Check member ID</text><rect class="box accent" x="346" y="91" width="288" height="70" rx="12"/><text class="strong" x="490" y="119">Existing agent</text><text class="sub" x="490" y="143">Load recent thread context</text><path class="line arrow" d="M296 126 h43"/></g>
<g data-step="3"><rect class="box " x="6" y="177" width="288" height="70" rx="12"/><text class="strong" x="150" y="205">Refund proposed</text><text class="sub" x="150" y="229">Execution paused</text><rect class="box accent" x="346" y="177" width="288" height="70" rx="12"/><text class="strong" x="490" y="205">Slack interaction</text><text class="sub" x="490" y="229">Operator sees buttons</text><path class="line arrow" d="M296 212 h43"/></g>
<g data-step="4"><rect class="box " x="6" y="263" width="288" height="70" rx="12"/><text class="strong" x="150" y="291">Allow or decline</text><text class="sub" x="150" y="315">Interactive callback</text><rect class="box accent" x="346" y="263" width="288" height="70" rx="12"/><text class="strong" x="490" y="291">Resume or stop</text><text class="sub" x="490" y="315">Same approval rule</text><path class="line arrow" d="M296 298 h43"/></g>
</svg>
```

## How it works

### Lecture 106 · Why a tunnel appears in the demo

`localhost` points back to the machine using it. Slack cannot use your local address to reach your laptop. A tunnel client opens an outbound connection and provides a temporary public address. The server and tunnel must both stay running.

```flow
The request path | Replace PORT with the port printed by the server.
Slack | HTTPS POST to the public host plus /eve/v1/slack
Tunnel | Forward the path to http://localhost:PORT
* eve | Match the channel and check the caller
Support tool | Require a separate approval before a refund
```

The [Cloudflare Quick Tunnel guide](https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/) describes temporary development URLs. Anyone who knows the address can reach the exposed service. Use an isolated test service with fictional data, authentication and no sensitive endpoints. Stop both processes when the demonstration ends.

## Code walkthrough

### Trace a message through the supplied channel

```typescript agent/channels/slack.ts · member check
function allowedSlackUserIds(): string[] {
  return csvEnv("ALLOWED_SLACK_USER_IDS");
}

function isAllowedUser(userId: string | undefined): boolean {
  const allowed = allowedSlackUserIds();
  if (allowed.length === 0) return false;
  return Boolean(userId && allowed.includes(userId));
}
```

```typescript Course excerpt · direct-message handler
async onDirectMessage(ctx, message) {
  if (!isAllowedUser(message.author?.userId)) return null;
  return { auth: defaultSlackAuth(message, ctx) };
}
```

```typescript Course excerpt · inside onAppMention after the same ID check
const auth = defaultSlackAuth(message, ctx);
const prior = await loadThreadContextMessages(ctx.thread, message, {
  since: "last-agent-reply",
});
if (prior.length === 0) return { auth };
```

The [remaining handler](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/framework/agent/channels/slack.ts#L15-L36) formats the recent messages and adds them to `context`. In the demo the operator mentions the bot again for follow-ups. A message sitting in the thread can supply context without starting a turn.

### Reconstruct the course configuration

The recording configures a Slack app manually. [Vercel’s newer walkthrough](https://vercel.com/academy/building-agents-with-eve/add-slack) uses a managed connector. The following settings belong to the supplied project.

```text Private .env · placeholders only
SLACK_BOT_TOKEN=<bot token from OAuth & Permissions>
SLACK_SIGNING_SECRET=<signing secret from Basic Information>
ALLOWED_SLACK_USER_IDS=U_DEMO_1,U_DEMO_2
```

The token lets the bot call Slack. The [signing secret](https://docs.slack.dev/authentication/verifying-requests-from-slack/) verifies incoming Slack requests. The ID list decides which members may use the bot. Replace the illustrative IDs with member IDs from the test workspace.

| Setup in the recording | Purpose |
| --- | --- |
| Start `npm run dev:no-ui` and note the port | Serve the agent without the terminal chat |
| In another terminal run `cloudflared tunnel --url http://localhost:PORT` with the actual port | Obtain a temporary HTTPS origin for the isolated demo |
| Create a blank app in a test workspace, add scoped bot permissions and install it | Obtain the credentials above and restart the agent with them |
| Enable Event Subscriptions at `https://HOST/eve/v1/slack` | Wait for verification, subscribe to `app_mention` and `message.im` and save |
| Disable Socket Mode and enable Interactivity at the same URL | Receive button actions over HTTP |
| Enable Messages in App Home, permit messages, invite the app | Test a mention and mention again in the thread |

The recorded bot scopes are `app_mentions:read`, `chat:write`, `im:history`, `im:read`, `im:write`, `channels:history` and `groups:history`. Review the access needed for your own workspace before installing. The demo can incur model charges and send real Slack messages.

## In practice

### Test a rejected sender without exposing a server

From `code/framework` with Node 24+, paste this offline adaptation into a terminal. It imports the actual list parser and reproduces the channel predicate.

```bash Offline member check
node --input-type=module <<'JS'
import { csvEnv } from "./agent/lib/config.ts";
for (const ids of ["", "U_DEMO_1, U_DEMO_2"]) {
  process.env.ALLOWED_SLACK_USER_IDS = ids;
  const allowed = csvEnv("ALLOWED_SLACK_USER_IDS");
  console.log(allowed.includes("U_DEMO_2"), allowed.includes("U_OTHER"));
}
JS
```

Expect `false false` then `true false`. An empty list blocks everyone. The parser trims the space before the second ID. If messages work but approval buttons fail, inspect the Interactivity URL. If neither works, inspect the current public URL, server port and member ID.

## Keep this

Reachability, verified origin, member permission and approval answer four different questions. A verified webhook alone says nothing about whether a particular refund should run.

```lectures
105 | Video | [Deep Dive: Connecting Slack As A Channel](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57425583#content) | Connect the existing agent to Slack, carry thread context and return the approval through an interactive button.
106 | Reading | [More On Tunnels / cloudflared](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57425589#content) | Understand the outbound tunnel, temporary public URL, exposure risk and teardown.
```

# Tab: CrewAI agents & tasks

## The big idea

The instructor revisits Section 5’s research project in a separate, earlier recording. The new version starts with a topic and ends with `report.md`. It skips the earlier conversation to negotiate and save a research plan. The main question is how one task’s output reaches the next agent.

```drawing
Read the crew as two assignments | Follow the same topic through both YAML files.
step | The topic changes each run. The same agent and task definitions can be reused.
step | The role describes the worker. The task describes what the worker should hand over.
step | Sequential execution carries the findings forward as context.
step | A file proves that text was written. It cannot prove a search actually ran.
<svg viewBox="0 0 640 348">
<g data-step="1"><rect class="box " x="6" y="5" width="288" height="70" rx="12"/><text class="strong" x="150" y="33">1 · main.py</text><text class="sub" x="150" y="57">topic + current_year</text><rect class="box accent" x="346" y="5" width="288" height="70" rx="12"/><text class="strong" x="490" y="33">Template values</text><text class="sub" x="490" y="57">Fill the placeholders</text><path class="line arrow" d="M296 40 h43"/></g>
<g data-step="2"><rect class="box " x="6" y="91" width="288" height="70" rx="12"/><text class="strong" x="150" y="119">2 · researcher</text><text class="sub" x="150" y="143">Role and goal</text><rect class="box accent" x="346" y="91" width="288" height="70" rx="12"/><text class="strong" x="490" y="119">research_task</text><text class="sub" x="490" y="143">Ten relevant findings</text><path class="line arrow" d="M296 126 h43"/></g>
<g data-step="3"><rect class="box " x="6" y="177" width="288" height="70" rx="12"/><text class="strong" x="150" y="205">3 · reporting_analyst</text><text class="sub" x="150" y="229">Receives prior findings</text><rect class="box accent" x="346" y="177" width="288" height="70" rx="12"/><text class="strong" x="490" y="205">reporting_task</text><text class="sub" x="490" y="229">Expand into sections</text><path class="line arrow" d="M296 212 h43"/></g>
<g data-step="4"><rect class="box " x="6" y="263" width="288" height="70" rx="12"/><text class="strong" x="150" y="291">4 · Output file</text><text class="sub" x="150" y="315">Markdown text</text><rect class="box accent" x="346" y="263" width="288" height="70" rx="12"/><text class="strong" x="490" y="291">report.md</text><text class="sub" x="490" y="315">Inspect the saved result</text><path class="line arrow" d="M296 298 h43"/></g>
</svg>
```

## How it works

```layers
What the decorators collect | Read the Python class alongside the configuration.
@CrewBase | Prepare the project class and its configuration
@agent | Construct workers from agents.yaml
@task | Assign each deliverable in tasks.yaml
* @crew | Combine agents and tasks in a sequential process
```

### Lectures 107–108 · Identify the correct project

The instructor chooses CrewAI for a first example after discussing LangGraph’s learning curve. The course uses a **crew** of agents. [Current quickstart material](https://docs.crewai.com/en/quickstart) can start with a Flow scaffold. Use these paths from `code/04-third-party/` to match the supplied versions.

| File | Starter | Finished |
| --- | --- | --- |
| Python package | `research_crew-start/src/research_crew/` | `research-crew-finished/research_crew/` |
| `main.py` | Fixed topic `AI LLMs` | Ask for a topic |
| `crew.py` | Two roles, no search integration | Give Brave to the researcher |
| `config/` | Agent and task templates | Same two assignments |

```bash Lecture 108 · creating a separate scaffold with uv installed
uv tool install crewai
crewai create crew research_crew
cd research_crew
crewai install
```

The instructor selected OpenAI and GPT-4o during setup. Provider menus and model availability vary. The supplied projects specify Python 3.10 through 3.13. You can inspect them directly without creating a new project.

## Code walkthrough

### Lecture 109 · Describe a worker, then register it

```yaml config/agents.yaml · condensed from the course
researcher:
  role: "{topic} Senior Data Researcher"
  goal: "Uncover cutting-edge developments in {topic}"
  backstory: "Find relevant information and present it clearly."
reporting_analyst:
  role: "{topic} Reporting Analyst"
  goal: "Create a detailed report from research findings."
  backstory: "Turn complex data into clear sections."
```

A decorator is a Python annotation that lets the framework register a class or method. Here `@CrewBase` prepares the crew, and `@agent` identifies methods that construct agents. Compare the method names with the keys in [agents.yaml](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/04-third-party/research_crew-start/src/research_crew/config/agents.yaml).

```python crew.py · starter, condensed
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class ResearchCrew:
    @agent
    def researcher(self):
        return Agent(config=self.agents_config["researcher"], verbose=True)

    @agent
    def reporting_analyst(self):
        return Agent(config=self.agents_config["reporting_analyst"], verbose=True)
```

The researcher now has a role, goal and backstory. It still has no search tool. A request for recent information in a prompt cannot establish that the agent retrieved it.

### Lecture 110 · Assign work and connect the results

```yaml config/tasks.yaml · shortened descriptions, original keys
research_task:
  description: "Research {topic} for the current year {current_year}."
  expected_output: "A list with 10 bullet points about {topic}."
  agent: researcher
reporting_task:
  description: "Expand each topic in the context into a report section."
  expected_output: "Markdown with full sections and no code fences."
  agent: reporting_analyst
```

```python crew.py · continue inside ResearchCrew
    @task
    def research_task(self):
        return Task(config=self.tasks_config["research_task"])

    @task
    def reporting_task(self):
        return Task(config=self.tasks_config["reporting_task"],
                    output_file="report.md")

    @crew
    def crew(self):
        return Crew(agents=self.agents, tasks=self.tasks,
                    process=Process.sequential, verbose=True)
```

Read `agent: researcher` as the assignment. Read `Process.sequential` as the ordering rule. Read `output_file` as the persistence choice. Each has a different job. The course requests ten bullet points through natural language. There is no count validator in this [task definition](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/04-third-party/research-crew-finished/research_crew/config/tasks.yaml).

## In practice

### Check the wiring before spending API credits

In the finished project root with Python and PyYAML available, run this companion check. The next tab includes a full offline example and isolated setup.

```bash Inspect the actual agent and task names
python - <<'PY'
from pathlib import Path
import yaml
folder = Path("research_crew/config")
agents = yaml.safe_load((folder / "agents.yaml").read_text())
tasks = yaml.safe_load((folder / "tasks.yaml").read_text())
for name, task in tasks.items():
    owner = task["agent"]
    print(name, owner, owner in agents)
PY
```

```text Expected output
research_task researcher True
reporting_task reporting_analyst True
```

A `False` points to a mismatch between the task’s `agent` value and the keys in `agents.yaml`. If the folder is missing, check the starter’s extra `src/` directory.

## Keep this

A role gives the worker a perspective. A task states the deliverable. The process decides who receives it next. The next tab adds the missing way to collect evidence.

```lectures
107 | Video | [Onwards To CrewAI](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/57425585#content) | Switch from the file-discovered support agent to an earlier Python research example.
108 | Video | [Getting Started With CrewAI](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112795#content) | Create a crew with uv or locate the supplied starter and its provider configuration.
109 | Video | [Understanding CrewAI Agents](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112799#content) | Connect role, goal and backstory to two decorated agent methods.
110 | Video | [Using CrewAI Tasks](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112805#content) | Assign work through YAML, pass results sequentially and save the final Markdown.
```

# Tab: Brave & the report

## The big idea

Lecture 112 uses **recent developments in generative AI**. Follow that input backwards from the report. The analyst needs findings. The researcher needs a search capability. The crew needs the topic and year before either task can start.

```flow
One run, two different kinds of output | A search result is evidence. A report interprets it.
main.py | Read the topic and derive the year
researcher | Choose a query and request Brave Search
* research_task | Select ten relevant findings from the results
reporting_task | Expand the findings into Markdown
report.md | Review whether the claims match the sources
```

## How it works

```layers
Diagnose a weak report | Work backwards until you find the first missing piece.
Report | Is the claim traceable to a finding?
Handoff | Did the finding retain its link?
* Search result | Was there a relevant returned match?
Tool setup | Did the researcher have access to search?
```

The Section 5 application explicitly generated terms and called Brave in a Python loop. In this example, the researcher decides when to request a search. CrewAI exposes the tool description, runs the requested operation and returns the observation to the researcher. The analyst receives the research task’s output, which can omit details from the raw results.

| Layer | What to inspect |
| --- | --- |
| Registration | Only `researcher` has `BraveSearchTool()` |
| Execution | A search action and returned results in the run log |
| Handoff | The findings that the reporting task receives |
| Publication | Whether the saved report preserves source links and dates |

## Code walkthrough

### Lecture 111 · Change one agent

The recording installs `uv add "crewai[tools]"`. Both supplied `pyproject.toml` files already include `crewai[tools]>=1.15.11,<2.0.0`. Use the existing declaration when following the download.

```python crew.py · replace the starter researcher method and add this import
from crewai_tools import BraveSearchTool

# Inside ResearchCrew
@agent
def researcher(self) -> Agent:
    return Agent(
        config=self.agents_config["researcher"],
        verbose=True,
        tools=[BraveSearchTool()]
    )
```

The [finished class](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/04-third-party/research-crew-finished/research_crew/crew.py#L23-L37) leaves the analyst unchanged. [Brave Search tool documentation](https://docs.crewai.com/en/tools/search-research/bravesearchtool) describes the integration. The OpenAI key pays for model calls. The Brave key authenticates searches. Keep both in private configuration.

```text Illustrative data path · simplified, not a captured API response
Researcher proposes  → recent generative AI developments this year
Search returns       → title, link and description for each match
Researcher selects   → a finding grounded in a relevant result
Analyst expands      → one Markdown section using that finding
```

The example does not require citations in its YAML. A useful extension is to require one source URL and publication date per finding and ask the analyst to retain both. This changes the quality criteria without giving the analyst another tool.

### Lecture 112 · Replace the constant and start the crew

```python Starter main.py · inputs in run()
inputs = {
    "topic": "AI LLMs",
    "current_year": str(datetime.now().year)
}
```

```python Finished main.py · condensed run, error wrapper omitted
from datetime import datetime
from research_crew.crew import ResearchCrew

def run():
    research_topic = input("Enter the research topic: ")
    inputs = {
        "topic": research_topic,
        "current_year": str(datetime.now().year)
    }
    ResearchCrew().crew().kickoff(inputs=inputs)
```

The dictionary keys match `{topic}` and `{current_year}` in the templates. [main.py](https://github.com/mschwarzmueller/ai-agents-workflows-course/blob/64ee640ba00d05ec168408b251da4aad9c35b859/code/04-third-party/research-crew-finished/research_crew/main.py#L16-L28) starts the crew once. The date comes from the machine running the code, so repeating the recorded prompt in another year changes the brief.

### Build a small offline preview from the real YAML

This companion program reproduces the substitution and illustrates the handoff with one clearly labeled fixture. It reads the course files using PyYAML. It never contacts a model or search provider.

```python+ preview.py 1 · Read both templates
from pathlib import Path
from datetime import datetime
import yaml

folder = Path("research_crew/config")
agents = yaml.safe_load((folder / "agents.yaml").read_text())
tasks = yaml.safe_load((folder / "tasks.yaml").read_text())
inputs = {
    "topic": input("Enter the research topic: ").strip(),
    "current_year": str(datetime.now().year),
}
```

```python+ preview.py 2 · Resolve each assignment and render its instructions
for name in ("research_task", "reporting_task"):
    task = tasks[name]
    owner = agents[task["agent"]]
    print(name, "->", owner["role"].format(**inputs).strip())
    print(task["description"].format(**inputs).strip())
    print(task["expected_output"].format(**inputs).strip())
```

The final step deliberately saves a separate file so you can compare it with a real report. Its single fixture makes the gap between a requested output and a validated output visible.

```python+ preview.py 3 · Simulate one handoff without inventing research
findings = ["Demo only. No search was performed."]
sections = [f"## Finding {i}\n\n{item}" for i, item in enumerate(findings, 1)]
report = "# " + inputs["topic"] + "\n\n" + "\n\n".join(sections)
Path("preview.md").write_text(report + "\n", encoding="utf-8")
print("Findings:", len(findings), "of 10 requested")
print("Saved preview.md")
```

## In practice

### Run the assembled preview

Start in `code/04-third-party/research-crew-finished/` with uv and Python 3.10–3.13. Save this file as `preview.py`. The command can download PyYAML on first use and writes `preview.md` in the current folder.

```complete preview.py
```

```bash Isolated run without installing CrewAI
uv run --no-project --with pyyaml python preview.py
```

Enter `recent developments in generative AI`. Among the rendered prompts you should see these lines.

```text Selected console lines
research_task -> recent developments in generative AI Senior Data Researcher
reporting_task -> recent developments in generative AI Reporting Analyst
Findings: 1 of 10 requested
Saved preview.md
```

Open `preview.md`. It contains one demo section. Change the input to `battery recycling` and run again. Both role names and the title change, while the assignments stay fixed. A missing `current_year` key fails while rendering the research description.

### Run the actual course project

With the CrewAI CLI installed and a fresh private environment, set `OPENAI_API_KEY`, `MODEL` for an available model and `BRAVE_API_KEY` using your own credentials. Use the finished project root. Live requests send the topic externally, may incur charges and may overwrite `report.md`.

```bash Instructor workflow
crewai install
crewai run
```

Enter the same topic. Look for an actual search result, the researcher’s findings, the reporting task and finally `report.md`. Exact content varies. If no prompt appears, check which `main.py` the project runs. If search fails, inspect the Brave credentials and tool installation before changing the analyst prompt.

## Keep this

A file on disk confirms the writer ran. To evaluate the research, compare a claim in the file with a finding and its original source. When the evidence is missing, improve the handoff before polishing the prose.

```lectures
111 | Video | [Adding Tools To Agents](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112811#content) | Add Brave Search to the researcher and distinguish tool availability from observed execution.
112 | Video | [Running The Crew](https://www.udemy.com/course/ai-agents-workflows-the-practical-guide/learn/lecture/51112817#content) | Replace the fixed topic with input, start the crew and inspect the saved report.
```
