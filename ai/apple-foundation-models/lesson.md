# Apple Foundation Models: start on the phone, move up only when you must
Summary: Your iOS app can use a language model that is already on the phone, with no API key and no bill. Let it understand language, let your own code do the facts, and move to a cloud model only when a test proves you need one.
Source: My study notes, checked against [WWDC26: What's new in Foundation Models](https://developer.apple.com/videos/play/wwdc2026/241/), [WWDC26: Private Cloud Compute](https://developer.apple.com/videos/play/wwdc2026/319/) and Apple's documentation
Kind: note
Learned: 2026-12-30
Tab: The basics
Level: Intermediate
Tags: foundation models, on-device ai, private cloud compute, tool calling, swift, ios 27, claude, gemini, openai, ollama, testing

## The big idea
Adding AI to an app used to mean a server, an API key and a bill that grows with every user. Apple's `FoundationModels` framework removes all three for many features, because the model already sits on the phone.

Think of who you ask for help. A quick question goes to the colleague beside you: instant and free. A hard one goes to a specialist in another building. For something rare, you hire a consultant who sends an invoice. You don't start with the consultant.

```drawing
Three places your request can go | Every step to the right adds power, and also adds conditions. Start at the left.
step | On the phone. Works offline, no request limit, no cost. Best for short, clear jobs.
step | Apple's cloud, called Private Cloud Compute (PCC). Reasons better and reads more, but needs a network and has a daily limit.
step | An outside provider such as Claude or Gemini. Strongest choice for the hardest work, and you pay for every request.
<svg viewBox="0 0 780 300">
  <rect class="box" x="24" y="40" width="190" height="220" rx="24"/><text class="strong" x="119" y="72">iPhone</text>
  <rect class="box" x="44" y="92" width="150" height="44" rx="9"/><text x="119" y="119">Your app</text>
  <path class="line accent arrow" d="M119 140V172"/>
  <rect class="box accent" x="44" y="178" width="150" height="62" rx="9"/><text class="strong" x="119" y="205">On-device</text><text class="sub" x="119" y="226">free, offline</text>
  <g data-step="2"><path class="line blue arrow" d="M198 114H300"/><text class="sub" x="256" y="104">network</text>
  <rect class="box blue" x="308" y="78" width="190" height="130" rx="16"/><text class="strong" x="403" y="116">Apple cloud</text><text class="sub" x="403" y="140">Private Cloud Compute</text><text class="sub" x="403" y="162">no token bill</text><text class="sub" x="403" y="184">daily limit per user</text></g>
  <g data-step="3"><path class="line warm arrow" d="M198 124C250 270 420 282 562 200"/>
  <rect class="box warm" x="570" y="78" width="186" height="130" rx="16"/><text class="strong" x="663" y="116">Provider</text><text class="sub" x="663" y="140">Claude, Gemini, others</text><text class="sub" x="663" y="162">API key and login</text><text class="sub" x="663" y="184">you pay per token</text></g>
</svg>
```

The nice part: your Swift code looks nearly the same in all three cases. You change the model you pass in, not the feature.

Everything below uses one imaginary grocery app, **SmartBasket**. It already has a catalog, search, a cart, order history and prices.

## How it works
### The model turns a sentence into a Swift value
A shopper types: "Something for breakfast, high in protein, no dairy, under €5." Your search API can't read that. The model's job is only to translate it.

```flow
From words to products | The model translates. Your existing API still finds the products.
Sentence | "breakfast, no dairy, under €5"
* Model | Fills in the fields of a Swift struct
Struct | `dietaryNeeds`, `maximumPrice`…
Your search API | Real products, real prices
```

You describe the shape with `@Generable`, and the framework guarantees you get that shape back. This is called **guided generation**: no JSON parsing and no "please answer in JSON".

### The model can call your code
A **tool** is a Swift function you allow the model to use. The model decides *when* to call it. Your code decides what it does, and what it refuses to do.

```sequence
"Find the cheapest organic milk and add two" | The model asks, your app acts, and the user approves before the cart changes.
User | Model | cheapest organic milk, add two
Model | Your tool | search "milk", organic only
Your tool | Search API | query
Search API | Your tool | < names and live prices
Your tool | Model | < 2 results
Model | User | < "€1.49. Add two?"
```

After the user says yes, normal app code calls the cart API. Useful tools here would be search, stock check, promotions, past orders and basket total. The on-device model supports tools too, so you don't need a cloud model for this.

### The difference that shapes your design: how much it can read
A model reads a limited amount at once: your instructions, the conversation, tool results and its own answer together. That space is the **context window**, counted in **tokens** (pieces of words).

```drawing
Context window, drawn to scale | On the phone, send a small summary instead of the full order history.
<svg viewBox="0 0 720 190">
  <text class="start strong" x="30" y="34">On-device</text><rect class="box solid" x="30" y="46" width="80" height="36" rx="6"/><text class="start" x="124" y="70">about 4,000 tokens</text>
  <text class="start strong" x="30" y="122">Apple cloud (PCC)</text><rect class="box blue" x="30" y="134" width="640" height="36" rx="6"/><text x="350" y="158">32,000 tokens</text>
</svg>
```

Newer hardware may differ, so read `contextSize` from the model instead of writing 4,000 in your code.

PCC also adds **reasoning**: the model writes private working notes before it answers. You choose light, moderate or deep. Those notes use up context space and time.

### What arrived when
```timeline
Two years of Foundation Models | iOS 26 gave you the phone model. iOS 27 added eyes, a cloud and other companies' models.
iOS 26 | On-device model, `@Generable`, tools, streaming
iOS 26.4 | Read the context size and count tokens
* iOS 27 | Image input, PCC, a common `LanguageModel` protocol, Dynamic Profiles, the Evaluations framework
```

**Dynamic Profiles** let one conversation switch model, instructions and tools, for example from reading a photo on the phone to planning in the cloud. **Evaluations** measures how often your feature is right. See them at [12:10](https://developer.apple.com/videos/play/wwdc2026/241/?time=730) and [15:58](https://developer.apple.com/videos/play/wwdc2026/241/?time=958).

### Who pays, and who is allowed
| | On-device | Apple cloud (PCC) | Outside provider |
| --- | --- | --- | --- |
| Cost to you | €0 | €0 if you are eligible | Per token |
| API key or login | None | None | Usually both |
| Needs a network | No | Yes | Yes |
| Limit | No request limit | Daily, per user | Set by the provider |
| Device | Apple Intelligence device | Apple Intelligence device | Any, if it goes through your server |
| Who may use it | Any app | Small developers with Apple's approval | Anyone with an account |

**PCC has a gate.** You must be in the App Store Small Business Program, have fewer than 2 million first-time downloads, and hold an entitlement (a permission Apple assigns to your account). If you outgrow it, you get [six months to move](https://developer.apple.com/private-cloud-compute). A personal project probably qualifies. A large marketplace app does not.

**The user's iCloud+ plan can raise the daily limit**, starting with the 27.3 releases:

| Plan | Daily allowance |
| --- | --- |
| Free or 50 GB | Standard |
| 200 GB | Up to 2× |
| 2 TB | Up to 5× |
| 6 TB | Up to 10× |
| 12 TB | Up to 20× |

Apple publishes no exact number of requests. The increase is [not available in the EU, UK, China, Brazil or South Korea](https://support.apple.com/en-us/127901) at the moment. When the limit is reached, requests fail; you never get a surprise bill.

**Why free matters at scale.** 100,000 users × 5 requests × 30 days is 15 million requests a month. These prices are made up to show the size of the effect:

| Price per request | Per month |
| --- | --- |
| On-device | €0 |
| €0.0001 | €1,500 |
| €0.001 | €15,000 |
| €0.01 | €150,000 |

## In practice
### Smart search in about 20 lines
```swift Smart search · iOS 26
import FoundationModels

@Generable
struct ProductSearchIntent {
    @Guide(description: "Words to search the catalog for")
    var keywords: [String]
    @Guide(description: "Dietary needs the user stated, such as dairy-free")
    var dietaryNeeds: [String]
    @Guide(description: "Price limit in euros. Leave empty if the user gave none")
    var maximumPrice: Double?
}

func readIntent(_ text: String) async throws -> ProductSearchIntent? {
    guard case .available = SystemLanguageModel.default.availability else {
        return nil // fall back to normal keyword search
    }
    let session = LanguageModelSession(
        instructions: "Extract grocery search filters. Use only what the user says."
    )
    return try await session.respond(to: text, generating: ProductSearchIntent.self).content
}
```

Tested on a Mac with the on-device model: for "breakfast, high in protein, no dairy, under €5" it returned a `maximumPrice` of 5.0. It also put "high in protein" under `dietaryNeeds`, which is not quite the right place. The shape is guaranteed; the meaning is not.

### A tool that searches your catalog
```swift Tool calling · iOS 26
struct SearchProductsTool: Tool {
    let name = "searchProducts"
    let description = "Search the grocery catalog. Returns names and live prices."
    let catalog: Catalog // your existing API client

    @Generable
    struct Arguments {
        @Guide(description: "What to look for, such as milk")
        var query: String
        var organicOnly: Bool
    }

    func call(arguments: Arguments) async throws -> String {
        let found = try await catalog.search(arguments.query, organic: arguments.organicOnly)
        return found.map { "\($0.name): €\($0.price)" }.joined(separator: "\n")
    }
}

let session = LanguageModelSession(
    tools: [SearchProductsTool(catalog: catalog)],
    instructions: "Help with groceries. Look products up before you answer."
)
```

With a test catalog, "Find me the cheapest organic milk" made the model call the tool with `milk` and `true`, then pick the €1.49 one correctly.

### Moving up to Apple's cloud
Same session, different model. This compiles with Xcode 27.1. Running it also needs Apple's entitlement, so it has not been run here.

```swift Private Cloud Compute · iOS 27
let model = PrivateCloudComputeLanguageModel()

if model.quotaUsage.isLimitReached {
    // Offer a simpler plan made on the device
} else {
    let session = LanguageModelSession(model: model)
    let plan = try await session.respond(
        to: "Plan seven dinners for four people under €80",
        contextOptions: ContextOptions(reasoningLevel: .deep)
    )
}
```

### Six features, and where each one starts
| Feature | Start with | Your code still does |
| --- | --- | --- |
| Search in plain language | On-device | Search, prices |
| Shopping list from a chat message | On-device | Match items to products |
| "What can I cook?" from a fridge photo (iOS 27) | On-device | Let the user correct the ingredients |
| "What did I forget this week?" | On-device | Work out what they buy often |
| Seven dinners for four under €80 | PCC | Prices, stock, the real total |
| Cut my basket from €95 to €75 | PCC | Compare prices, check the result |

The first four each solve one small problem. The last two juggle many rules at once, and may need to try again when a plan breaks the budget. That is the sign you need reasoning.

### One place decides
```layers
SmartBasket, top to bottom | Screens never know which model answered, so you can change it without touching them.
SwiftUI and view model | Show the result, ask for approval
Shopping assistant service | One interface for every AI feature
* Model router | Chooses phone, Apple cloud or provider
Tools | Search, stock, prices, orders
Checks in Swift | Validate before anything is shown or bought
```

```decision
How the router chooses | Most requests should leave through the first two doors.
What does this request need?
Exact numbers | Normal code, no model
* A short, clear task | On-device
Many rules at once | PCC, if eligible and under the limit
More than that, or an older device | Your server and a paid provider
```

Never put a paid provider's key inside the app, where it can be extracted. The [second tab](#t2) shows the safe ways to connect, and how to build and test it for free.

## Watch out
- **Make missing things optional.** The first version of this struct had `var maximumPrice: Double`. When the user gave no price, the model still had to fill it, and returned `0.0` three times out of three. The app would then search for products under €0. With `Double?` it returned nothing, which is right.
- **iOS 27 is not enough.** The phone must support Apple Intelligence: iPhone 15 Pro, iPhone 16 or later. A plain iPhone 15 does not. Region, language and settings count too, so check `availability` and keep the normal search working.
- **Arabic is not on Apple's list of [supported languages](https://support.apple.com/en-us/121115).** For Arabic or mixed Arabic and English, plan on another provider and test it with real sentences.
- **iCloud+ and ChatGPT subscriptions don't pay for your API calls.** Outside providers bill the account behind the key: yours.
- **A photo can't prove food is safe.** Use it to suggest ingredients, never freshness or allergens.

> Never let the model be the source of a fact that costs money or health. Totals, discounts, tax, stock, allergens, payment and placing an order belong to normal code, checked data and a clear "yes" from the user.

"Find the cheapest basket for lasagna" shows the split. The model lists what lasagna needs. An algorithm finds the cheapest combination.

## Check yourself
```quiz
The user writes "protein breakfast" with no price. Why is `var maximumPrice: Double` a bug? | The model must fill every field, so it invents a value such as 0. Make it optional so "not mentioned" can be expressed.
Your app has 5 million downloads. Can meal planning depend on PCC? | No. The limit is 2 million first-time downloads. Use the phone for simple plans and a paid provider for the hard ones.
A user asks what they usually buy. Why not send all their orders to the on-device model? | It reads only about 4,000 tokens, and counting is not its strength. Calculate the frequent items in code, then send a short summary.
The model returned a perfectly valid Swift struct. What do you still not know? | Whether the content is true. Guided generation guarantees the shape, not the facts.
A customer with 2 TB of iCloud+ in Germany hits the PCC limit. What helps? | Not the plan: the increase isn't available in the EU for now. Offer a simpler on-device result or wait for the reset around midnight.
```

## Keep this
| Remember | Because |
| --- | --- |
| Phone, then Apple cloud, then provider | Each step adds power and conditions |
| The model understands, your code decides | Language is its strength, facts are not |
| Optional fields for anything not always said | Otherwise the model invents a value |
| Always check `availability` | Many iPhones on iOS 27 still have no model |
| Measure before moving up | The phone model may already be good enough |

**Learn in this order:** `LanguageModelSession` → `@Generable` and `@Guide` → `Tool` → streaming → context size → PCC → `DynamicProfile` → `LanguageModel` → Evaluations → Instruments.

**Build first, all on the phone:** smart search, list from a message, product search as a tool, recipes from what you have, and a suggested basket the user approves. Then add weekly meal planning with PCC and compare the two using the same test sentences.

**Go deeper:** [Foundation Models docs](https://developer.apple.com/documentation/foundationmodels) · [PCC guide](https://developer.apple.com/documentation/FoundationModels/adding-server-side-intelligence-with-private-cloud-compute) · [handling limits, 7:10](https://developer.apple.com/videos/play/wwdc2026/319/?time=430) · [bring another provider](https://developer.apple.com/videos/play/wwdc2026/339/)

# Tab: Add Claude, Gemini or OpenAI

## The big idea
The first tab ended with a rule: start on the phone, go outside only when you must. This tab is about that last step, and how to build it without paying while you learn.

You might expect to write a layer of your own: a protocol, one adapter per company, a mock. In iOS 27 most of that exists. `LanguageModel` is Apple's protocol, and providers plug into it.

Think of a wall socket. Your lamp doesn't care which power station is behind it. `LanguageModelSession` is the socket, and every model has the same plug.

```drawing
One socket, many plugs | Your feature code stays on the left. Only the plug on the right changes.
step | Your features talk to a session. Behind it is the free on-device model.
step | An outside model fits the same socket: Claude, Gemini, or anything that speaks OpenAI's format.
step | While you develop, plug in a free stand-in: Ollama on your Mac, or a fake model in tests.
<svg viewBox="0 0 780 330">
  <rect class="box" x="20" y="120" width="150" height="84" rx="12"/><text class="strong" x="95" y="156">Your features</text><text class="sub" x="95" y="178">search, meal plan</text>
  <path class="line arrow" d="M174 162H238"/>
  <rect class="box accent" x="246" y="104" width="190" height="116" rx="16"/><text class="strong" x="341" y="150">Session</text><text class="mono" x="341" y="174">LanguageModel</text><text class="sub" x="341" y="196">the socket</text>
  <path class="line accent arrow" d="M440 130C480 130 480 52 526 52"/><rect class="box accent" x="534" y="26" width="226" height="52" rx="10"/><text x="647" y="57">On-device · free</text>
  <g data-step="2"><path class="line blue arrow" d="M440 162H526"/><rect class="box blue" x="534" y="100" width="226" height="124" rx="10"/><text x="647" y="130">Claude</text><text x="647" y="158">Gemini</text><text x="647" y="186">OpenAI format</text><text class="sub" x="647" y="210">you pay per token</text></g>
  <g data-step="3"><path class="line warm dashed arrow" d="M440 196C480 196 480 276 526 276"/><rect class="box warm" x="534" y="246" width="226" height="60" rx="10"/><text x="647" y="272">Ollama or a fake</text><text class="sub" x="647" y="292">development only · free</text></g>
</svg>
```

So don't build a provider layer. Build the three things Apple does not give you: **when** to go outside, **asking** the user, and **limiting** the cost.

## How it works
### Which package plugs in what
| Provider | Package | Status, December 2026 |
| --- | --- | --- |
| Claude | [ClaudeForFoundationModels](https://github.com/anthropics/ClaudeForFoundationModels) from Anthropic | Beta, 0.2 |
| Gemini | [Firebase Apple SDK](https://github.com/firebase/firebase-ios-sdk) from Google, `geminiLanguageModel(name:)` | Public preview |
| OpenAI, Ollama and similar | `ChatCompletionsLanguageModel` in Apple's [Foundation Models utilities](https://github.com/apple/foundation-models-utilities) | 1.1 |

I found no Foundation Models package from OpenAI itself. The third row works because many servers copy OpenAI's **chat completions** format, a common way to send messages over HTTP. All of these need iOS 27. The two previews can still change.

### The path of one hard request
```sequence
"Plan seven dinners under €80" | Nothing leaves the phone before the user says yes.
User | Router | plan my week
Router | User | send this to Claude?
User | Router | < yes
Router | Provider | prompt and tools
Provider | Router | < text, a piece at a time
Router | User | < the plan
```

If the user says no, or the provider is busy, the phone's model gives a simpler answer. The user always gets something.

### Two questions, not one
"May I send your data?" and "May I spend money?" sound alike, but they are separate. Someone may accept the cost and still not want a contract uploaded.

```compare
Ask separately | One yes does not answer the other question.
* Privacy | Name the provider | Say what is sent | Required by Apple's [guideline 5.1.2](https://developer.apple.com/app-store/review/guidelines/#data-use-and-sharing)
Spending | Show an estimate before | Allow a monthly limit | Enforce it on a server, not only in the app
```

Apple's rule is explicit: say clearly when personal data goes to third-party AI, and get permission first.

If you *sell* AI credits or a premium plan inside the app, that is digital content, so [guideline 3.1.1](https://developer.apple.com/app-store/review/guidelines/#in-app-purchase) normally requires in-app purchase. Rules for outside payment links differ by country.

### How the app proves who it is
Paid providers need a **credential**, a secret that says whom to bill. Where it lives is the most important safety decision here.

```decision
Where does the credential live? | Any key inside a shipped app will be found.
What are you building?
Trying it on my Mac | API key in an environment variable, never in the code
* An app without a server | App Attest: Apple vouches that the app is real, no key inside
An app with accounts or budgets | Your own server holds the key and counts usage
```

The Claude package supports all three. **App Attest** needs a real device, not the simulator. For OpenAI's format, use your own server in a shipped app.

## In practice
### Step 1: add the packages
In Xcode choose File, then Add Package Dependencies, and paste:

```text Package URLs
https://github.com/apple/foundation-models-utilities
https://github.com/anthropics/ClaudeForFoundationModels
```

### Step 2: create the models
```swift Models.swift · iOS 27
import Foundation
import FoundationModels
import FoundationModelsUtilities
import ClaudeForFoundationModels

// Claude, with no key in the app
let claude = ClaudeLanguageModel(
    name: .sonnet5,
    auth: .appAttest(clientID: "clid_...")
)

// OpenAI format, through your own server
let viaMyServer = ChatCompletionsLanguageModel(
    name: "your-model",
    url: URL(string: "https://api.example.com/v1")!,
    additionalHeaders: ["Authorization": "Bearer \(userToken)"]
)

// Free, on your Mac, for development
let ollama = ChatCompletionsLanguageModel(
    name: "gpt-oss:20b",
    url: URL(string: "http://localhost:11434/v1")!
)
```

`userToken` is your own user's login token, not a provider key. For Gemini, Firebase gives you `geminiLanguageModel(name:)`. That one was read in the source, not compiled here.

### Step 3: write the part that is yours
This is the whole router. It receives its models from outside, so tests can hand it fakes.

```swift Assistant.swift · iOS 27
import FoundationModels

struct Assistant {
    let onDevice: any LanguageModel
    let cloud: any LanguageModel
    let userAgrees: () async -> Bool   // shows the consent sheet

    func answer(_ prompt: String, isHard: Bool) async throws -> String {
        guard isHard, await userAgrees() else {
            return try await ask(onDevice, prompt)
        }
        do {
            return try await ask(cloud, prompt)
        } catch is CancellationError {
            throw CancellationError()   // the user pressed Stop, so stop
        } catch {
            return try await ask(onDevice, prompt)
        }
    }

    private func ask(_ model: any LanguageModel, _ prompt: String) async throws -> String {
        try await LanguageModelSession(model: model).respond(to: prompt).content
    }
}
```

In a real app, also tell the user when the simpler answer was used. `isHard` starts as a plain rule: which feature it is, and how long the text is. Improve it later with measurements.

### Step 4: test in layers, cheapest first
```layers
Four layers of tests | Most tests sit at the bottom: free, and finished in milliseconds.
Real provider | A few checks before release. Costs money.
Ollama on your Mac | Is the feature usable with a real model? Free.
Fake server | Does the network code cope with errors and streaming? Free.
* Fake model | Does my router decide correctly? Free and always the same.
```

A **fake model** is a small type that follows Apple's protocol and always says the same thing.

```swift StubModel.swift
struct StubModel: LanguageModel {
    let reply: String
    var capabilities: LanguageModelCapabilities { .init([.toolCalling]) }
    var executorConfiguration: Executor.Configuration { .init() }

    struct Executor: LanguageModelExecutor {
        typealias Model = StubModel
        struct Configuration: Hashable {}
        init(configuration: Configuration) {}

        func respond(
            to request: LanguageModelExecutorGenerationRequest, model: StubModel,
            streamingInto channel: LanguageModelExecutorGenerationChannel
        ) async throws {
            await channel.send(.response(entryID: "1", action: .appendText(model.reply, tokenCount: 1)))
        }
    }
}
```

Now the most important promise in the app is one short test:

```swift AssistantTests.swift
@Test func sayingNoNeverReachesTheCloud() async throws {
    let assistant = Assistant(
        onDevice: StubModel(reply: "phone"),
        cloud: StubModel(reply: "cloud"),
        userAgrees: { false }
    )
    #expect(try await assistant.answer("Plan my week", isHard: true) == "phone")
}
```

This code was built with Xcode 27.1 and passed 10 tests: the router with fake models, then text, streaming, a Swift struct, a tool call and error codes against a small fake server. No real provider was called.

### Step 5: try a real model for free
**Ollama** runs open models on your Mac and answers in OpenAI's format. The `gpt-oss:20b` download is 14 GB.

```bash Terminal
ollama pull gpt-oss:20b
ollama run gpt-oss:20b "Plan three cheap dinners"
```

Then pass `ollama` as the `cloud` model. Consent, streaming, tools and Stop all behave as they will later. Speed, answer quality and price do not, so don't judge a paid provider by them.

### What changes from development to release
| | While developing | In the App Store |
| --- | --- | --- |
| On-device | Apple's model | Apple's model |
| Outside model | Ollama or a fake | Claude, Gemini or OpenAI |
| Credential | None, or a key on your Mac | App Attest or your server |
| Consent sheet | The real one | The real one |
| Price shown | Invented numbers | From the provider's price list |
| Payment | StoreKit sandbox | In-app purchase |

## Watch out
- **"Too busy" may not look like you expect.** The framework has a `rateLimited` error, so catching only that seems right. In the fake server test, Apple's chat completions client reported HTTP 429 (too many requests) as its own `httpError` instead. A router that caught only `rateLimited` showed the user an error. Catch every failure except cancellation.
- **Test your `@Generable` types with each provider.** They all receive your struct as a JSON schema, but each accepts slightly different schemas. Optional fields are the first thing to check.
- **A limit in the app is only a reminder.** Anyone can change an app. Set a hard spending cap with the provider, and count per user on your server.
- **`localhost` means the phone on a real phone.** The simulator reaches Ollama on your Mac. A device needs your Mac's network address, and Ollama must be set to accept it.
- **Switching provider changes the answers.** The code stays the same, the behaviour does not. Run the same test sentences again.

> The consent sheet must name the provider that will really be used. If your router can switch from Claude to Gemini, a yes to Claude is not a yes to Gemini.

**Where does n8n fit?** It runs workflows that connect AI with other services, on a server behind your app, not inside it. See [n8n and AI agents in production](https://engsulta.github.io/learning-hub/#/ai/n8n-agents-in-production), then [your iOS app and a hosted agent](https://engsulta.github.io/learning-hub/#/ai/ios-app-to-hosted-agent) and [building custom agents](https://engsulta.github.io/learning-hub/#/ai/building-custom-agents).

## Check yourself
```quiz
Why not write your own `AIProvider` protocol? | On iOS 27 Apple's `LanguageModel` already is that protocol, with packages, streaming and tools. You would need your own only to support older iOS versions.
A user taps "No" on the consent sheet for a hard task. What should happen? | The on-device model gives a simpler answer, and nothing leaves the phone. A dead end would push people to say yes.
All your tests pass with Ollama. Name two things you still don't know. | How good the paid model's answers are, what they cost, how its login behaves, and whether it accepts your schemas. Any two.
Why test the router with a fake model rather than Ollama? | A real model answers differently each time and takes seconds. The router's decision needs an exact, instant answer.
You have no server and want to ship with Claude. Where does the API key go? | Nowhere. App Attest lets Apple confirm the app is genuine, so no key is shipped.
```

## Keep this
| Yours to build | Already built |
| --- | --- |
| Router: when to go outside | `LanguageModel` protocol and sessions |
| Consent and spending screens | Claude and Gemini packages |
| Fallback to the phone | `ChatCompletionsLanguageModel` for OpenAI's format and Ollama |
| Limits per user | Streaming, tools, structs, token counts |

**Build in this order:** router with fake models → consent sheet → Ollama → one real provider with a small spending cap → compare providers with the same sentences → add payment last.

**Go deeper:** [bring a provider, WWDC26](https://developer.apple.com/videos/play/wwdc2026/339/) · [keys and App Attest, 14:32](https://developer.apple.com/videos/play/wwdc2026/339/?time=872) · [Ollama's OpenAI format](https://docs.ollama.com/api/openai-compatibility) · [Evaluations, 15:58](https://developer.apple.com/videos/play/wwdc2026/241/?time=958)
