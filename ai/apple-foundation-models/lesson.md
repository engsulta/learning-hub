# Apple Foundation Models: start on the phone, move up only when you must
Summary: Your iOS app can use a language model that is already on the phone, with no API key and no bill. Let it understand language, let your own code do the facts, and move to a cloud model only when a test proves you need one.
Source: My study notes, checked against [WWDC26: What's new in Foundation Models](https://developer.apple.com/videos/play/wwdc2026/241/), [WWDC26: Private Cloud Compute](https://developer.apple.com/videos/play/wwdc2026/319/) and Apple's documentation
Kind: note
Learned: 2026-12-29
Level: Intermediate
Tags: foundation models, on-device ai, private cloud compute, tool calling, swift, ios 27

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
Same session, different model. This follows Apple's documentation and has not been run here, because it needs the iOS 27 SDK and the entitlement.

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

Send paid requests through your own server. A key inside an app can be extracted, and a server also lets you control limits and spending.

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
