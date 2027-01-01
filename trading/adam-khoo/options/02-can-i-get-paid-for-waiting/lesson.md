# Can I get paid for waiting?
Summary: If you sell a put, you are paid to promise that you will buy a share at a lower price. It works often. But you keep only a small part when the share rises, and you carry almost the whole fall. The premium is not free money. It is the price of a risk.
Source: Adam Khoo's public videos [How Pros Trade Options, part 1](https://youtu.be/yOvWCttVYhg), [part 2](https://youtu.be/Mhf4ezfl_xI) and [Stock Market September Bear?](https://youtu.be/bTw4CIUqUMc), read as transcripts. Real results of put selling: the [Cboe S&P 500 PutWrite Index](https://cdn.cboe.com/resources/indices/governance/Cboe_SP_500_PutWrite_Indices_Methodology.pdf). Share prices: Yahoo Finance to 30 December 2026
Kind: video
Learned: 2027-01-01
Level: Intermediate
Tags: trading, Adam Khoo, options, cash-secured put, premium, PutWrite index
Series: Adam Khoo: Options
Part: 2

## The big idea
You would like to buy your neighbour's car, but only for 9,600. Today it is worth 10,465. You say: "Pay me 242 now. In return I **must** buy your car for 9,600 in six weeks, if you want me to."

- The car keeps its value: the neighbour keeps it, and you keep the 242.
- The car falls to 9,000: you have to pay 9,600. With the 242 it costs you 9,358.
- The engine explodes: you still have to pay 9,600.

This is Adam's favourite way to use options: the **cash-secured put**. You sell a put on a share you want to own, and you keep the cash ready to buy it.

```drawing
Adam's AMD example, August 2021 | He sold a put at 96 and received 2.42 per share.
step | The share stands at 104.65. His promise: I buy at 96 until 1 October.
step | The share never falls to 96. On 1 October it closes at 102.45, the put is worthless, and he keeps 242 per contract.
step | Then the share climbs to 164 by the end of November. He earned 242. An owner of 100 shares would have earned almost 6,000 at the top.
<svg viewBox="0 0 740 320">
  <path class="line warm dashed" d="M50 260H282"/><text class="strong start" x="292" y="265">promise: buy at 96</text>
  <circle class="dot" cx="60" cy="232" r="7"/><text class="strong start" x="52" y="180">104.65</text><path class="line" d="M60 186V222"/>
  <g data-step="2"><path class="line blue" d="M60 232L76 218L81 222L86 220L92 223L97 209L113 210L118 212L124 214L129 217L134 214L155 217L161 227L166 227L171 230L187 231L192 228L198 229L203 226L208 234L224 242L229 238L235 233L240 227L245 228L261 220L266 242L272 246L277 237L282 239"/><circle class="dot blue" cx="282" cy="239" r="7"/></g>
  <g data-step="3"><path class="line accent" d="M282 239L298 246L304 241L309 235L314 226L319 230L335 232L341 230L346 217L351 207L356 207L372 193L378 193L383 193L388 183L394 182L409 173L415 171L420 173L425 177L431 180L446 164L452 156L457 146L462 123L468 127L484 81L489 86L494 115L499 95L505 89L521 94L526 74L531 78L536 65L542 64L558 74L563 82L568 56L579 66L595 43L600 54"/><text class="strong end" x="560" y="49">164 at the top</text></g>
  <text class="sub" x="64" y="308">20 Aug</text><text class="sub" x="282" y="308">1 Oct</text><text class="sub" x="600" y="308">30 Nov</text>
</svg>
```

## How it works
### His calculation
He wants a premium of at least 2% of the strike for 30 to 45 days ([4:38](https://youtu.be/Mhf4ezfl_xI?t=278)). Here it is 2.42 ÷ 96 = 2.5% for 41 days. If you repeat this all year, he says, it is about 24% ([5:23](https://youtu.be/Mhf4ezfl_xI?t=323)).

His rules are careful, and I agree with them:

| His rule | Why it is good |
| --- | --- |
| Only companies you really want to own ([0:47](https://youtu.be/Mhf4ezfl_xI?t=47)) | You may have to buy |
| Always have the cash ([19:47](https://youtu.be/bTw4CIUqUMc?t=1187)) | Without it you are selling "naked", and one crash can ruin you |
| Strike below the current price and below your value | You start with a margin of safety |
| 30 to 45 days | The time value melts fast in this period, and now it melts for **you** |

### Three endings, and one that he tells quietly
| On the last day the share is | What happens | You are happy? |
| --- | --- | --- |
| A little higher, the same or a little lower | You keep the premium | Yes |
| A bit below the strike | You buy at 96, and it cost you 93.58 | Yes, if the company is good |
| **Far above** | You keep 2.42 and watch the rise from outside | Hm |
| **Far below** | You pay 96 for something that is worth 60 | No |

"Either way I win", he says ([9:14](https://youtu.be/Mhf4ezfl_xI?t=554)). In the other video he says he never loses money with this, because good companies always come back ([8:33](https://youtu.be/yOvWCttVYhg?t=513)).

```drawing
What you can win and what you can lose | One contract on AMD, strike 96, premium 2.42.
step | You win 242 at most, however high the share climbs.
step | If the share falls to 55, as it did in October 2022, you own shares that are down by about 3,900.
<svg viewBox="0 0 740 270">
  <path class="line" d="M370 30V230"/><text class="sub" x="370" y="22">start</text>
  <text class="end" x="350" y="82">share rises or stays</text><rect class="box accent" x="370" y="60" width="18" height="36" rx="3"/><text class="strong start" x="400" y="83">+242</text>
  <g data-step="2"><text class="start" x="390" y="172">share falls to 55</text><rect class="box warm" x="80" y="150" width="290" height="36" rx="3"/><text class="strong" x="225" y="173">−3,900</text></g>
  <text class="sub" x="370" y="256">widths to scale</text>
</svg>
```

### What did it really bring?
Here we do not need a calculation. The Chicago options exchange publishes an index for exactly this idea: every month it sells a put on the S&P 500 at the current price, and it keeps the cash in government bills.

| Per year, with all income | Selling puts | Just owning the S&P 500 |
| --- | --- | --- |
| August 1996 to December 2026 | 8.4% | 10.2% |
| January 2010 to December 2026 | 8.0% | 13.7% |
| Months with a gain since 1996 | 74 of 100 | 65 of 100 |
| Best month | +9% | +13% |
| Worst month | −18% | −17% |
| Deepest fall | −37% | −55% |

So selling puts wins **more often** and earns **less**. The good months are cut off, the bad months are not.

And the 24% a year? I calculated the premiums of this strategy: about 1.9% per month, or 22% in a year. That part of Adam's number is real. But from these 22%, the losses in bad months must be paid. What was left is 8%. **A premium is revenue, not profit.**

> **Teacher's note.** This does not make it a bad strategy. It fell less than the index. A mix of 60% shares and 40% government bills had the same deepest fall and brought 7.3% since 1996, so selling puts did a little better than that. Since 2004 both were about equal. So think of it as a calmer way to own shares, not as a second salary. The index sells at the current price and holds 500 companies, and Adam sells lower and picks companies. He can do better, or worse.

## In practice
### Check the promise before you make it
| Question | The AMD example |
| --- | --- |
| What may I have to pay? | 96 × 100 = **9,600** |
| Is that a normal position for me? | If your limit is 10% in one company, you need 96,000 in total |
| What does it cost me after the premium? | 96 − 2.42 = 93.58 |
| Would I buy it today at 93.58 with a normal order? | If the answer is no, do not sell the put |
| Does the company report results in this time? | If yes, the risk of a jump is much higher |
| What if it rises 50%? | I must be able to smile |

### How often must I buy?
I took my 27 large companies and a strike 7% below the price, about six weeks ahead, since 2000:

| What happened | How often |
| --- | --- |
| The share ended below the strike, so you must buy | 15% |
| It rose more than 7%, so you missed most of it | 20% |
| When you had to buy: still below the strike one year later | 47% |

The last line matters. "They always come back" was true for only half of the cases within a year, and these were some of the largest companies in America.

### A better comparison than "free money"
You want to buy at 96. You have two ways:

| | A normal order to buy at 96 | Selling the put at 96 |
| --- | --- | --- |
| The share stays above 96 | You get nothing | You get 2.42 |
| It touches 95 and climbs to 130 | You **own** it | You probably do **not** own it, because the buyer does not use the put |
| It falls to 60 | You can change your mind on the way | You have a duty. Getting out early costs money |

## Watch out
- **"Rolling" is not a repair.** If the share falls, Adam may buy the put back and sell a later one ([10:01](https://youtu.be/Mhf4ezfl_xI?t=601)). This moves the loss into the future. Sometimes that helps. But the loss already exists.
- **Do not use the small deposit.** He mentions that the broker blocks only about 20% of the money ([16:59](https://youtu.be/Mhf4ezfl_xI?t=1019)). Whoever uses that to sell five puts instead of one has borrowed money.
- **"Good company" can change.** In 2021 he used Intel at 50 to explain a put. By September 2024 the share was below 19.
- **All your puts fail together.** In a crash every share falls in the same week (module 4, part 1).

## Check yourself
```quiz
You sell a put with strike 40 for a premium of 1. The share ends at 30. What did it cost you? | You buy at 40, minus 1 premium: 39 per share. It is worth 30. So you are down 9 per share, or 900 per contract.
Selling puts had a gain in 74 of 100 months, the index only in 65. Why did the index still earn more? | In strong months the put seller gets only the premium. In very bad months both lose almost the same.
Your friend earns 2% premium every month and says: "That is 24% a year." What is missing? | The months with losses. In the real index, about 22% premium became 8% profit.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Cash-secured put | You sell a put and keep the money for the shares ready |
| Assignment | The moment when you must buy |
| Naked | Selling an option without the cash or the shares behind it |
| Rolling | Buying back an option and selling a later one |

**One line:** sell a put only if you would be glad to buy the share, and calm when it runs away.

Next: you already own the share. Can you rent it out?
