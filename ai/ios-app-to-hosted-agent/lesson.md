# Your iOS App and a Hosted Agent: Route, Ask, Pay
Summary: Your app should know your backend's contract, not who does the thinking behind it. Start on the phone, ask before data leaves it, and enforce money and permissions on the server.
Source: Architecture study with tested Swift code, checked against [Apple's App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), [n8n](https://docs.n8n.io/) and provider documentation in December 2026
Kind: practice
Learned: 2026-12-30
Tab: Connect the app
Level: Advanced
Tags: swift, urlsession, ai agents, architecture, backend, n8n, privacy, consent, app store, in-app purchase
Series: AI agents for mobile apps
Part: 2

## The big idea
[Part 1](https://engsulta.github.io/learning-hub/#/ai/n8n-agents-in-production) ended with an agent on a server. Now an iPhone wants to use it. The tempting shortcut is to put the agent's URL and key into the app. Then your app knows about n8n, and anyone who opens the app file can find the key.

You solved this problem before. A view model doesn't know whether data comes from Core Data or the network, because a repository hides it. Your **backend** plays that role here. The app says *what* it wants. Who does it, a model, Python code or n8n, is a private detail.

```drawing
One request from the phone to an agent and back | The app talks to one address. Everything behind it can be replaced without an App Store release.
step | The app sends the text, an ID it made itself, and the user's sign-in token. No provider key.
step | Your backend checks who this is and what they may spend. Then it answers at once: "accepted".
step | It hands the work to an agent. Today that is n8n. Tomorrow it could be Python.
step | The agent asks a model and uses tools. This can take a minute.
step | The result is stored. The app asks for it by ID, or a notification tells the user it is ready.
<svg viewBox="0 0 800 320">
  <rect class="box" x="16" y="70" width="140" height="170" rx="22"/><text class="strong" x="86" y="104">iPhone</text><text class="sub" x="86" y="130">text, run ID,</text><text class="sub" x="86" y="150">user token</text>
  <path class="line accent arrow" d="M160 122H232" data-step="1"/>
  <g data-step="2"><rect class="box accent" x="240" y="70" width="170" height="170" rx="16"/><text class="strong" x="325" y="104">Your backend</text><text class="sub" x="325" y="132">who is this?</text><text class="sub" x="325" y="152">within the limit?</text><text class="sub" x="325" y="172">save the run</text></g>
  <g data-only="2"><path class="line dashed arrow" d="M234 160H162"/><text class="sub" x="198" y="180">accepted</text></g>
  <g data-step="3"><path class="line arrow" d="M414 140H478"/><rect class="box blue" x="486" y="98" width="126" height="88" rx="14"/><text class="strong" x="549" y="134">Agent</text><text class="sub" x="549" y="158">n8n or code</text></g>
  <g data-step="4"><path class="line arrow" d="M616 126L664 84"/><rect class="box" x="670" y="50" width="116" height="60" rx="11"/><text x="728" y="85">Model</text><path class="line arrow" d="M616 160L664 206"/><rect class="box" x="670" y="180" width="116" height="60" rx="11"/><text x="728" y="215">Tools</text></g>
  <g data-step="5"><path class="line dashed accent arrow" d="M486 200C460 226 440 220 416 212"/><path class="line dashed accent arrow" d="M234 206H162"/><text class="sub" x="198" y="226">result</text><text class="strong" x="325" y="280">Result stored under the run ID</text></g>
</svg>
```

## How it works
### Five ways to build it
```compare
From simplest to most flexible | Take the first one that can do the job.
* 1. On the phone | App → Apple's model | No server, works offline
2. One cloud call | App → your backend → provider | A stronger model, still no agent
3. Hosted workflow | App → your backend → n8n → services | Many outside services
4. Hosted code agent | App → your backend → agent framework → tools | The agent is your product
```

The fifth, **hybrid**, puts a small router in the app. It picks one of the four for each request. The [second tab](#t2) builds it.

| | 1 Phone | 2 Cloud call | 3 n8n | 4 Code agent | 5 Hybrid |
| --- | --- | --- | --- | --- | --- |
| Logic runs | In the app | In your backend | In n8n | In your backend | Both |
| Prompts are in | The app | Your backend | The workflow | Your code | Both |
| Keys are in | None needed | Your backend | n8n's encrypted store | Your server's secret store | Server only |
| Leaves the phone | Nothing | What you send | What you send, plus what tools fetch | The same | Only what the user allows |
| Who picks the next step | Your code, or the phone's model | Your code | The workflow, or the agent in it | The agent, within your limits | The router first |
| Waiting time | Shortest, no network | Seconds | Seconds to minutes | Seconds to minutes | Depends on the route |
| Cost to you | None per request | Per token | Tokens and a server | Tokens and a server | Lowest for its power |
| Works offline | Yes | No | No | No | The simple part does |
| Growing | Every user brings a phone | Easy | Add workers | Add servers | Phones take the small jobs |
| Change a prompt | App release | Deploy the backend | Publish the workflow | Deploy the backend | Depends on where it is |

### Can the app call n8n directly?
Technically yes. A webhook is just a URL. Even so, put your backend in between:

| Without a backend | With one |
| --- | --- |
| The webhook's secret ships in the app, where it can be extracted | The secret stays on the server |
| n8n can't easily tell which customer is calling | The backend knows the signed-in user |
| Anyone can start runs that you pay for | Limits are checked first |
| A new workflow address needs an app release | The app never sees the address |

Two exceptions are fine: a prototype on your own phone, and a public form where every caller is equal and calls are limited. n8n's newer [API channel for agents](https://docs.n8n.io/build/build-and-manage-agents/api/set-up-the-api-channel.md) also expects a server as the caller. It is in Preview and needs version 2.49 or later, while the course project uses 2.32.5.

### Long jobs: never keep the line open
A phone goes into a tunnel, or the user locks it. If the answer only exists in that open connection, it is lost. So split the job: start it, get a receipt, collect the result later.

```sequence
A run that takes a minute | The connection may drop at any time. The run ID survives.
App | Backend | PUT /runs/ID with the text
Backend | App | < 202, running
Backend | Agent | do the work
App | Backend | GET /runs/ID
Backend | App | < still running
Agent | Backend | < result
Backend | App | push: your result is ready
App | Backend | GET /runs/ID
Backend | App | < done, with the answer
```

**The app creates the ID.** This is the trick that makes retries safe. If the first request got through but its reply was lost, the app sends the same ID again, and the server sees a run it already knows.

| How to learn it is done | Use it when |
| --- | --- |
| Ask every few seconds | The user is watching, and it takes under a minute |
| Stream the text | You want words to appear as they are written |
| A visible push notification | It takes minutes and the user has left |

A *silent* push is not enough. Apple treats it as low priority and [does not guarantee delivery](https://developer.apple.com/documentation/usernotifications/pushing-background-updates-to-your-app). Use it only to refresh early, and always check again when the app opens.

## In practice
### The app's side, complete
```swift HostedAgent.swift
import Foundation

struct AgentRun: Codable, Sendable {
    enum Status: String, Codable, Sendable { case running, done, failed }
    let id: UUID
    let status: Status
    let answer: String?
}

enum HostedAgentError: Error { case signInNeeded, busy, failed }

struct HostedAgent: Sendable {
    let baseURL: URL                               // your backend, never n8n or a provider
    let token: @Sendable () async throws -> String // the user's login token
    var session = URLSession.shared
    var pause = Duration.seconds(2)

    func run(_ text: String, id: UUID = UUID()) async throws -> String {
        var run = try await send("PUT", id, body: ["text": text])
        while run.status == .running {
            try await Task.sleep(for: pause)       // throws at once if the user cancels
            run = try await send("GET", id)
        }
        guard run.status == .done, let answer = run.answer else { throw HostedAgentError.failed }
        return answer
    }

    private func send(_ method: String, _ id: UUID, body: [String: String]? = nil) async throws -> AgentRun {
        var request = URLRequest(url: baseURL.appending(path: "runs/\(id.uuidString)"))
        request.httpMethod = method
        request.httpBody = try body.map { try JSONEncoder().encode($0) }
        request.setValue("application/json", forHTTPHeaderField: "Content-Type")
        request.setValue("Bearer \(try await token())", forHTTPHeaderField: "Authorization")

        let (data, response) = try await session.data(for: request)
        switch (response as? HTTPURLResponse)?.statusCode ?? 0 {
        case 200..<300: return try JSONDecoder().decode(AgentRun.self, from: data)
        case 401: throw HostedAgentError.signInNeeded
        case 429, 503: throw HostedAgentError.busy
        default: throw HostedAgentError.failed
        }
    }
}
```

Save the ID before you send, and pass the same one after a restart. The app then picks up the running job instead of paying for a second one.

Cancelling stops the *waiting*, not the server. If a run is expensive, add a `DELETE /runs/ID` that tells the backend to stop too.

### The answer should have a shape
For anything more than text, return fields, not a paragraph your app must take apart:

```swift Itinerary.swift
struct Itinerary: Codable, Sendable {
    struct Option: Codable, Sendable, Identifiable {
        let id: String            // the server's offer ID, used when booking
        let title: String
        let priceInCents: Int
        let expiresAt: Date
    }
    let summary: String           // written by the model
    let options: [Option]         // copied from the search service, never from the model
}
```

Prices come from the service that found them. The model may describe them, but it must not be the one that types them. For `expiresAt`, set the decoder's `dateDecodingStrategy` to the format your server sends.

### Three stand-ins while you develop
| Stand-in | What it proves | Cost |
| --- | --- | --- |
| A fake provider in Swift | Screens and routing | Free |
| Your backend on the Mac with a fake agent | Networking, errors, cancelling | Free |
| Your backend on the Mac with Ollama | The whole path with a real model | Free |

Tested this way: the Swift client above ran against a small local Python server with a fake agent. A normal run, a cancelled one and a rejected sign-in all behaved. That server is in [Part 3](https://engsulta.github.io/learning-hub/#/ai/building-custom-agents).

## Watch out
- **A key in the app is a public key.** Hiding it in a file, in code or behind a "secret" name only slows people down a little.
- **Don't trust an ID from the chat.** "Show order 4711" must still pass the check "does 4711 belong to this user?" on your server.
- **`localhost` on a real iPhone is the iPhone.** The simulator can reach your Mac that way. A device needs the Mac's network address.
- **One request can cost far more than another.** An agent may make eight model calls for one question. Limit rounds and money, not only requests.
- **Show what is happening.** "Searching flights…" makes twenty seconds bearable. A spinner doesn't.

## Check yourself
```quiz
Can your iOS app safely contain a commercial API key? | No. Whatever is in the app can be read by its users. The key belongs on your server, and the app sends only the user's own token.
The user taps Send, the train enters a tunnel, and no reply arrives. How do you avoid a second run? | Send the same run ID again. The server recognizes it and returns the existing run.
You replace n8n with Python behind the backend. What changes in the app? | Nothing, if the contract stays the same. That is the reason for the backend.
Can Apple Foundation Models replace a whole hosted workflow? | Sometimes, when the tools are on the phone too and the app is open. Not when the work must continue while the app is closed, or needs secrets of other systems.
Why return an offer ID and price from the search service instead of letting the model write them? | The model can mistype or invent a number. An ID from the service can be checked again when booking.
```

## Keep this
| Rule | Why |
| --- | --- |
| The app knows one address: yours | Everything behind it can change |
| The app makes the run ID | Retries are safe |
| Start, receipt, collect | Phones lose connections |
| Fields from services, words from the model | Facts stay facts |
| Take the simplest of the five | Each step adds cost and waiting |

**Next:** [who chooses the route, who agrees, and who pays](#t2).

# Tab: Route, ask, pay

## The big idea
This is the app you want to build: small jobs stay on the phone, hard ones may go to a provider, big ones go to an agent. The user agrees first and stays in control of the money.

It sounds like one feature. It is really four questions, asked in this order:

```flow
Four questions before anything leaves the phone | The first "no" ends the trip, and the phone's own model answers instead.
Can the phone do it? | Then stop here: free and private
* May the data leave? | Ask, and name the receiver
May it cost this much? | Estimate, compare with the limit
Is it really allowed? | The server checks sign-in and budget again
```

The first three run in the app, for speed and honesty. The last one runs on the server, because an app can be changed by whoever owns the phone.

## How it works
### Who is responsible for what
```drawing
The router and its helpers | The app asks and explains. The server decides and counts.
<svg viewBox="0 0 800 350">
  <rect class="box ghost" x="14" y="14" width="490" height="322" rx="18"/><text class="start strong" x="34" y="42">In the app</text>
  <rect class="box accent" x="180" y="120" width="150" height="74" rx="13"/><text class="strong" x="255" y="152">AIRouter</text><text class="sub" x="255" y="174">picks one</text>
  <rect class="box" x="34" y="66" width="122" height="46" rx="9"/><text x="95" y="94">Your screens</text><path class="line arrow" d="M126 116L176 142"/>
  <rect class="box" x="34" y="232" width="138" height="52" rx="9"/><text x="103" y="263">ConsentManager</text>
  <rect class="box" x="184" y="232" width="138" height="52" rx="9"/><text x="253" y="263">CostEstimator</text>
  <rect class="box" x="334" y="232" width="138" height="52" rx="9"/><text x="403" y="263">UsageTracker</text>
  <path class="line both" d="M200 198L130 228"/><path class="line both" d="M255 200V226"/><path class="line both" d="M310 198L380 228"/>
  <path class="line accent arrow" d="M334 140L372 98"/><rect class="box accent" x="350" y="48" width="138" height="46" rx="9"/><text x="419" y="76">On-device</text>
  <path class="line arrow" d="M334 162H526"/><text class="sub" x="426" y="152">with consent</text>
  <rect class="box ghost" x="526" y="14" width="260" height="322" rx="18"/><text class="start strong" x="546" y="42">On your server</text>
  <rect class="box blue" x="546" y="66" width="220" height="46" rx="9"/><text x="656" y="94">Sign-in, real budget</text>
  <rect class="box blue" x="546" y="136" width="220" height="46" rx="9"/><text x="656" y="164">Provider keys</text>
  <rect class="box blue" x="546" y="206" width="220" height="46" rx="9"/><text x="656" y="234">Agents and tools</text>
  <rect class="box blue" x="546" y="276" width="220" height="46" rx="9"/><text x="656" y="304">Payment records</text>
</svg>
```

| Concern | In the app | On the server |
| --- | --- | --- |
| Which route | Yes, it knows about offline and the phone's model | May refuse or choose a cheaper model |
| Consent | Shows the sheet, remembers the choice | Records it, refuses without it |
| Price | Shows an estimate | Knows the real cost afterwards |
| Limit | Shows what is left | **Enforces it** |
| Keys, prompts for paid models | Never | Yes |
| Dangerous actions | Shows the exact action and asks | Checks that the approval matches the action |

### Didn't the first lesson say "don't write your own provider protocol"?
It did: [Apple's `LanguageModel`](https://engsulta.github.io/learning-hub/#/ai/apple-foundation-models) already is that protocol, *for models*. But a hosted agent is not a model. It is a whole service that takes a task and returns a result minutes later. So this lesson's `AIProvider` sits one level higher and means "anything that can finish this task". Inside an on-device or direct provider, keep using Apple's types.

### Which route fits which request?
```advisor
Choose an architecture for a feature | Select everything that is true for your feature. The simplest route that fits wins.
place On the phone | Apple Foundation Models in your app. Free, private, limited.
place Your backend and one model call | Your server adds the key, limits usage and calls a provider once.
place Your backend and a hosted agent | Your server passes the task to n8n or a code agent with tools.
place Hybrid with consent | The phone does the private part and sends only a small, approved part out.
need Simple text change | + Short rewriting and summaries are what this model is for. | ~ Works, but adds a network and a bill. | ~ Far more machinery than you need. | ~ The phone alone is enough.
need Complex reasoning | - The phone's model is too small for this. | + Pick a strong model for this one call. | + It can use a strong model and check its own steps. | + The router sends only the hard requests out.
need Several outside services | - Their secrets can't live in an app. | - One call can't act in several systems. | + This is what agents and workflows are for. | + The app hands this part to the agent.
need Sensitive personal data | + Nothing leaves the phone. | ~ Needs clear permission, and you become responsible for the data. | ~ Every connected service may see it. | + It stays on the phone, and only what the user approves leaves.
need Must work offline | + The model is already there. | - No network, no answer. | - No network, no answer. | ~ Only the simple part works offline.
need User refuses paid cloud use | + It costs nothing per request. | - Every request costs money. | - Every request costs money. | ~ Falls back to the phone when the user says no.
none | These requirements pull in opposite directions. For example, no app can reach outside services while offline. Split the feature: do the offline part now, and queue the rest until there is a network and a yes.
```

## In practice
### The router
```swift AIRouter.swift · iOS 26
import FoundationModels

struct AITask: Sendable {
    var prompt: String
    var needsServices = false      // orders, flights, a CRM…
    var isHard = false             // more reasoning than the phone's model manages
    var isPersonal = false         // the consent sheet says so clearly
}

/// Anything that can finish a task: a model, or a whole agent on a server.
protocol AIProvider: Sendable {
    var name: String { get }
    var leavesDevice: Bool { get }
    func run(_ task: AITask) async throws -> String
}

struct AIRouter: Sendable {
    let onDevice: any AIProvider
    let cloud: any AIProvider           // one model call, through your backend
    let hosted: any AIProvider          // an agent with tools, on your backend
    let consent: ConsentManager
    let costs: CostEstimator
    let usage: UsageTracker

    func run(_ task: AITask) async throws -> (answer: String, by: String) {
        let choice = task.needsServices ? hosted : task.isHard ? cloud : onDevice
        guard choice.leavesDevice else { return (try await choice.run(task), choice.name) }

        let cents = costs.cents(for: task)
        guard await consent.allows(choice.name, task: task, cents: cents),
              await usage.reserve(cents: cents)
        else { return (try await onDevice.run(task), onDevice.name) }

        do {
            return (try await choice.run(task), choice.name)
        } catch is CancellationError {
            throw CancellationError()
        } catch where !task.needsServices {
            return (try await onDevice.run(task), onDevice.name)
        }
    }
}
```

Look at the last `catch`. A failed *question* may fall back to the phone's model. A failed task that *needs services* must not, because the phone's model would invent flights. There, the error is the honest answer.

The router returns *who* answered, so the screen can say "Answered on this iPhone".

### The helpers
```swift Providers and helpers
struct OnDeviceProvider: AIProvider {
    let name = "On this iPhone", leavesDevice = false
    func run(_ task: AITask) async throws -> String {
        try await LanguageModelSession().respond(to: task.prompt).content
    }
}

struct RemoteProvider: AIProvider {
    let name: String, leavesDevice = true
    let agent: HostedAgent              // the client from the first tab
    func run(_ task: AITask) async throws -> String { try await agent.run(task.prompt) }
}

struct MockProvider: AIProvider {
    let name: String
    var leavesDevice = false
    var reply: Result<String, any Error> = .success("ok")
    func run(_ task: AITask) async throws -> String { try reply.get() }
}

struct ConsentManager: Sendable {
    /// Shows a sheet with the provider's name, what is sent and the price.
    let ask: @Sendable (_ provider: String, _ task: AITask, _ cents: Double) async -> Bool
    func allows(_ provider: String, task: AITask, cents: Double) async -> Bool {
        await ask(provider, task, cents)
    }
}

struct CostEstimator: Sendable {
    var centsPerThousandCharacters: Double      // sent by your backend, not written here
    func cents(for task: AITask) -> Double {
        Double(task.prompt.count) / 1_000 * centsPerThousandCharacters
    }
}

actor UsageTracker {
    let monthlyLimit: Double
    private(set) var spent = 0.0
    init(monthlyLimit: Double) { self.monthlyLimit = monthlyLimit }

    func reserve(cents: Double) -> Bool {
        guard spent + cents <= monthlyLimit else { return false }
        spent += cents
        return true
    }
}
```

`UsageTracker` is an actor, so two requests at the same moment can't both use the last cent. Its number is only what the app *shows*. The server keeps the real one, and corrects this estimate after each run. The estimate also ignores the length of the answer, which often costs more than the question. Ask your backend for a better one before you show prices.

### Test the promises, not the models
```swift RouterTests.swift
func router(yes: Bool, limit: Double = 100, cloud: Result<String, any Error> = .success("cloud")) -> AIRouter {
    AIRouter(
        onDevice: MockProvider(name: "phone", reply: .success("phone")),
        cloud: MockProvider(name: "c", leavesDevice: true, reply: cloud),
        hosted: MockProvider(name: "h", leavesDevice: true, reply: cloud),
        consent: ConsentManager { _, _, _ in yes },
        costs: CostEstimator(centsPerThousandCharacters: 1000),
        usage: UsageTracker(monthlyLimit: limit))
}

@Test func routes() async throws {
    let hard = AITask(prompt: "Plan", isHard: true)
    #expect(try await router(yes: true).run(hard).answer == "cloud")
    #expect(try await router(yes: false).run(hard).answer == "phone")            // a no is respected
    #expect(try await router(yes: true, limit: 3).run(hard).answer == "phone")   // so is the limit
}
```

These checks, and four more for failures and cancelling, passed on Xcode 27.1. No provider was called.

### Change the provider without touching the screens
During development, your backend uses Ollama. In production, it uses a paid provider. The app can't tell. On the backend, a move to another service that speaks OpenAI's format is often three settings: address, key and model name.

**But the same format is not the same behavior.** This is what the vendors themselves say:

| What differs | Example, checked December 2026 |
| --- | --- |
| Remembering the conversation | Ollama [supports only the stateless kind](https://docs.ollama.com/api/openai-compatibility) of OpenAI's Responses API. You resend the history |
| Guaranteed tool arguments | Claude's OpenAI-compatible endpoint [ignores `strict`](https://platform.claude.com/docs/en/api/openai-sdk), so arguments may not match your schema |
| Purpose | Anthropic describes that endpoint as meant for testing and comparing, not as a long-term production solution for most uses |
| How much fits | Ollama's [default context is 4,096 tokens](https://docs.ollama.com/faq). Cloud models read far more |
| Choosing tools | A smaller model may skip a tool, or call the wrong one, with exactly the same prompt |

So keep the app's contract stable, check every tool argument yourself, and run your test questions again after every change.

### Who pays?
```compare
Three ways to pay for AI | Decide this early. It changes your backend, your screens and your App Store review.
You pay | Simplest for users | Needs hard limits per user | One viral week can hurt | Good for small features
* The user pays you | Subscription or credits | In the app this normally means in-app purchase | Your server counts what is used | Good for a real product
The user brings a key | They pay the provider | You must store a secret of theirs | Few people have a key | Good for developer tools
```

What Apple's [guidelines](https://developer.apple.com/app-store/review/guidelines/) say:

- **3.1.1:** unlocking features in the app, including subscriptions and credits, must use in-app purchase. Bought credits may not expire.
- **3.1.1(a):** links to other ways of paying depend on the country's store. The United States store has its own rules.
- **3.1.3(b):** what users bought on your website may work in the app, if it is also offered as an in-app purchase.
- **5.1.2:** say clearly when personal data goes to third-party AI, and get explicit permission first.

**Bring your own key** isn't mentioned by name. Guideline 3.1.1 does forbid unlocking features with your own mechanisms "such as license keys". A provider key pays for a service outside your app, which is different, but it is a gray area. Ask App Review before you build a business on it. If you do it: keep the key in the Keychain, send it only to that provider, let the user delete it, and suggest a key with a spending limit.

### A consent sheet that is honest
| It should say | Example |
| --- | --- |
| Who receives it | "Claude, by Anthropic, through our server" |
| What exactly | "This note, 412 words. Not your other notes" |
| Why | "The iPhone's model can't plan this" |
| Price or allowance | "About 2 of your 100 credits" |
| A real alternative | "Use the simpler answer on this iPhone" |

Remember a yes per provider and per kind of data. Let the user take it back in Settings.

## Watch out
- **A limit in the app is a display.** Someone can remove it. The server must refuse.
- **Silent fallback confuses people.** If the phone answered instead of the cloud, say so.
- **Consent for Claude is not consent for Gemini.** If the server can switch provider, the sheet must name all of them.
- **Prices change.** Load them from your server. A price written in the app is wrong after the first update.
- **Reserve before, correct after.** If you only count when the answer arrives, twenty requests at once can all pass the limit.

## Check yourself
```quiz
Why must the server check the budget if the app already did? | The app runs on someone else's device and can be changed. The app's number is for display.
The cloud is down and the user asked for flight options. Why not fall back to the phone's model? | It has no access to flights and would make them up. An honest error is better than an invented flight.
You change the backend from Ollama to a paid provider. The API format is the same. What can still break? | Tool choice, argument format, the length of text it can read, and writing style. Run your test questions again.
A user pays for AI credits in your app. What does Apple require? | Normally in-app purchase, and bought credits may not expire. Rules for external payment links differ by country.
Two hard requests start at the same moment, with budget for one. What does the actor change? | It handles one `reserve` at a time. The second sees the reduced budget and stays on the phone.
```

## Keep this
| Piece | One sentence |
| --- | --- |
| `AIProvider` | Anything that can finish a task |
| `AIRouter` | Phone first, then ask, then send |
| `ConsentManager` | Names the receiver and the data |
| `CostEstimator` | A guess, shown before |
| `UsageTracker` | A display in the app, the truth on the server |

**Build in this order:** router with mocks → on-device provider → consent sheet → backend with a fake agent → Ollama behind the backend → a paid provider with a spending cap → payment.

**Continue:** Part 3, [Building custom AI agents](https://engsulta.github.io/learning-hub/#/ai/building-custom-agents), opens the box marked "agent" and asks where its loop should run.
