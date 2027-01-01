# What do I buy when I buy an option?
Summary: An option is a right with an end date. The buyer pays for it every day, even when nothing happens. So it is not enough to be right about the direction: you must be right enough, and in time.
Source: Adam Khoo's public videos [Stock Options Trading Course for Beginners](https://youtu.be/4ww868B1ZdU), [How Pros Trade Options, part 1](https://youtu.be/yOvWCttVYhg) and [How to Buy 100 Shares at 1/4 the Cost](https://youtu.be/JN-7zclnmMg), read as transcripts. Statistics: [Options Industry Council, hosted by Fidelity](https://www.fidelity.com/bin-public/060_www_fidelity_com/documents/learning-center/Transcript_OIC%20What%20to%20consider_v2.pdf). My tests use index and share prices from Yahoo Finance and the volatility indexes of the exchange Cboe, 1990 to December 2026. The option prices in these tests are calculated, not real quotes
Kind: video
Learned: 2027-01-01
Level: Beginner
Tags: trading, Adam Khoo, options, call, put, premium, time value
Series: Adam Khoo: Options
Part: 1

## The big idea
You find a flat for 200,000 and you are not sure yet. The owner makes you an offer: "Pay me 800. For the next two months you may buy it for 200,000, whatever happens to the prices."

- A new train station is announced, and the flat is now worth 250,000. You buy for 200,000. Your 800 were brilliant.
- Nothing happens. You do not buy. The 800 are gone.

That contract is an **option**. You did not buy the flat. You bought the **right** to buy it, at a fixed price, until a fixed date.

```drawing
A right to buy at 200 | Adam's example: a call on Microsoft for 8 per share.
step | The share costs 200 and you pay 8 for the right. If the share ends at 200 or below, the right is worth nothing. You lose the 8, never more.
step | At 208 you only have your 8 back. The share rose 4%, and you earned nothing.
step | Above 208 you earn. At 250 the right is worth 50, so your gain is 42.
<svg viewBox="0 0 740 310">
  <path class="line" d="M60 180H700"/><text class="sub start" x="62" y="170">no gain, no loss</text>
  <path class="line warm" d="M60 212H300"/><text class="strong" x="180" y="238">−8</text>
  <text x="300" y="290">200</text><path class="line dashed" d="M300 180V272"/>
  <g data-step="2"><path class="line warm" d="M300 212L364 180"/><circle class="dot" cx="364" cy="180" r="7"/><text class="strong" x="364" y="160">208</text></g>
  <g data-step="3"><path class="line accent arrow" d="M364 180L680 22"/><text class="strong" x="560" y="122">+42 at 250</text></g>
  <text class="sub" x="560" y="290">share price on the last day</text>
</svg>
```

## How it works
### Two contracts, four people
There are only two kinds of options ([8:38](https://youtu.be/4ww868B1ZdU?t=518)):

| | The buyer pays and has the **right** | The seller is paid and has the **duty** |
| --- | --- | --- |
| **Call** | to buy the share at the fixed price | to deliver the share at the fixed price |
| **Put** | to sell the share at the fixed price | to buy the share at the fixed price |

The fixed price is called the **strike**. The money is the **premium**. In the US one contract is for 100 shares. So a premium of 8 means that you pay 800.

A put works like insurance on a house. You pay a premium. If the house burns, somebody else carries the damage ([13:22](https://youtu.be/yOvWCttVYhg?t=802)).

### Why the price melts
The price of an option has two parts:

| Part | What it is | Example: the share is at 210, strike 200, the option costs 15 |
| --- | --- | --- |
| Inner value | What the right is worth if you use it now | 210 − 200 = 10 |
| Time value | What people pay for the chance that more will happen | 15 − 10 = 5 |

The time value falls to zero by the last day. It melts like ice: slowly at first, then faster and faster.

```drawing
The time value melts | The share does not move at all, and your option still loses.
step | 45 days to go: you paid for 45 days of chances.
step | 20 days to go: about two thirds are left.
step | The last day: nothing is left. Only the inner value counts.
<svg viewBox="0 0 740 280">
  <path class="line" d="M60 230H690"/><path class="line" d="M60 230V30"/>
  <path class="line accent" d="M80 50C260 75 440 110 550 150C620 176 655 200 670 230"/>
  <circle class="dot accent" cx="80" cy="50" r="8"/><text class="start" x="100" y="46">45 days</text>
  <g data-step="2"><circle class="dot blue" cx="410" cy="107" r="8"/><text class="start" x="424" y="96">20 days</text></g>
  <g data-step="3"><circle class="dot warm" cx="670" cy="230" r="8"/><text class="end" x="690" y="256">last day</text></g>
  <text class="sub start" x="72" y="26">time value</text>
</svg>
```

Adam says you must be right about the direction **and** about the time ([4:37](https://youtu.be/yOvWCttVYhg?t=277)). This is the most important sentence about buying options.

### "If you buy calls, you will always lose in the long run"
He compares buying calls with a lottery ticket ([3:52](https://youtu.be/yOvWCttVYhg?t=232)). Is that true? I let the computer buy an option for 45 days at the current price, once a week, and keep it to the end.

| Bought again and again | Ended with a profit | Lost everything | Average result |
| --- | --- | --- | --- |
| Call on the S&P 500, since 1990 | 42 to 46% | 35 to 36% | −6% to +12% |
| Call on Apple, Amazon, Google, since 2011 | 44 to 49% | 38 to 40% | +23% to +63% |
| **Put** on the S&P 500, since 1990 | 19 to 21% | 65% | −32% to −44% |
| **Put** on the same three companies | 21 to 25% | 60 to 62% | −24% to −43% |

The ranges show how much depends on the price you pay for the option.

> **Teacher's note.** He is right about puts: buying them again and again was a machine for losing money. For calls "always" is too strong. But look closer. More than one in three calls lost **everything**. And when the index **rose**, the call still lost in 29 of 100 cases, because the rise was too small. Take away the best 5 of every 100 calls on the S&P 500, and the average falls below zero. And Apple, Amazon and Google are three of the greatest winners in history. Nobody gave you that list in 2011.

### "80% of options expire worthless"
You will hear this number everywhere, also from him ([9:55](https://youtu.be/yOvWCttVYhg?t=595)). The education body of the US options industry gives other rough numbers:

| What happens to an option | Share |
| --- | --- |
| Sold or bought back before the end | about 70% |
| Ends worthless | about 20% |
| Is used | about 10% |

The big number appears only if you forget the 70%. Nobody knows how many of those were sold with a profit.

## In practice
### Read one line of an option
Here is a real example from Adam's video in June 2021: Starbucks stands at 112.56, and he looks at a call ([9:14](https://youtu.be/JN-7zclnmMg?t=554)).

| What you see | What it means |
| --- | --- |
| Strike 112 | You may buy at 112 |
| 30 July | 46 days later the right ends |
| Price 4.75 | One contract costs 475 |
| Inner value: 112.56 − 112 | 0.56 |
| Time value: 4.75 − 0.56 | 4.19. This part melts |
| Where do I earn? 112 + 4.75 | Above 116.75, so the share must rise by almost 4% |

What happened? On 30 July the share closed at 121.43. The call was worth 9.43, almost double. This time the buyer was right, and in time.

### Three questions before you buy any option
1. How far must the share move before I earn anything? Write down the price.
2. How many days do I have? Does something happen in this time, or do I only hope?
3. Can I lose the whole premium without pain? Because more than one in three times you will.

## Watch out
- **Cheap is not safe.** 475 looks small next to 11,256 for the shares. But the shares will not be worth zero in 46 days. The option can be.
- **News makes options expensive.** Before company results, buyers pay high premiums. After the news the premium falls, even if you were right.
- **The sellers have a different risk.** A buyer can only lose the premium. A seller can lose much more. That is the next lesson.

## Check yourself
```quiz
You buy a call with strike 50 for a premium of 3. The share ends at 52. Profit or loss? | A loss of 1. The right is worth 2, and you paid 3.
Who wants the share to fall: the buyer of a put or the seller of a put? | The buyer. The seller is happy if the share stays or rises.
The share did not move for a month. Your call lost half of its price. Did somebody cheat you? | No. The time value melted. You paid for chances, and the time for them is running out.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Call | The right to buy at a fixed price |
| Put | The right to sell at a fixed price |
| Strike | The fixed price in the contract |
| Premium | The price of the option |
| Inner value | What the option is worth if you use it now |
| Time value | The rest. It is zero on the last day |
| Volatility | How strongly a price swings. More swing means more expensive options |

**One line:** the buyer pays for time, and the seller is paid for risk.

Next: if buyers often lose, should you be the seller?
