# He wins 78 of 100 trades. Where is the catch?
Summary: You can build almost any win rate you like with options, but you pay for it with bigger losses. If you then stop early to keep the losses small, the win rate falls. You cannot have both numbers from the same trade.
Source: Adam Khoo's public videos [Trading for a Living, part 3](https://youtu.be/Jan3WRZxoTM) and [How Pros Trade Options, part 1](https://youtu.be/yOvWCttVYhg), read as transcripts. Share prices from Yahoo Finance and volatility indexes from Cboe, 1990 to December 2026. The option prices in my test are calculated, not real quotes
Kind: video
Learned: 2027-01-01
Level: Advanced
Tags: trading, Adam Khoo, options, credit spread, bull put spread, win rate, delta
Series: Adam Khoo: Options
Part: 4

## The big idea
I offer you a game. You win 1 in 90 of 100 rounds. In the other 10 rounds you lose 10. Do you want to play?

90 × 1 − 10 × 10 = **−10**. You win almost always, and you slowly go broke. After the first 15 wins you will tell your friends that you have found a secret.

Options are the perfect material for such games. You can choose the win rate like the size of a shirt. The only question is: **what does it cost when it goes wrong?**

```drawing
Adam's trade on JPMorgan, November 2021 | Two puts together. One pays you, the other protects you.
step | The share stands at 161. He sells a put at 150 and receives 2.43. So he carries the fall below 150.
step | He buys a put at 145 for about 1.60. Below 145 somebody else carries the fall. What remains is 0.82, or 82 per contract.
step | Above 150 he wins 82. Below 145 he loses 418. Between them it slides from one to the other.
<svg viewBox="0 0 740 320">
  <path class="line" d="M50 120H700"/>
  <path class="line dashed" d="M669 60V270"/><text x="669" y="292">161 today</text>
  <circle class="dot warm" cx="400" cy="120" r="8"/><text class="strong" x="400" y="54">sell 150</text><path class="line" d="M400 62V108"/>
  <g data-step="2"><circle class="dot blue" cx="280" cy="120" r="8"/><text class="strong" x="280" y="54">buy 145</text><path class="line" d="M280 62V108"/></g>
  <g data-step="3"><path class="line warm" d="M70 250H280L380 120"/><path class="line accent" d="M380 120L400 96H690"/><text class="strong" x="540" y="84">+82</text><text class="strong" x="150" y="240">−418</text></g>
</svg>
```

This is a **bull put spread**. Adam likes it for small accounts, because you do not need the money for 100 shares.

## How it works
### Where the 78% come from
He chooses the strike with a number from the broker's table, the **delta**. The put at 150 has a delta of 22. He reads it like this: the chance to end below 150 is 22%, so I win 78 of 100 ([12:26](https://youtu.be/Jan3WRZxoTM?t=746)).

That is a fair rule of thumb. In my test it was even better: the price ended below such a strike in only 10 to 16 of 100 cases.

### And the loss of 418?
82 to win, 418 to lose. Somebody in his class would call that crazy, and he says so himself. His answer: you never let it come to that. When the share reaches 150, you get out. Then you lose only about 114, or 1.40 for every 1 you can win ([17:52](https://youtu.be/Jan3WRZxoTM?t=1072)).

Then he calculates: 75 wins × 1 − 25 losses × 1.5 = **+37.50** for 100 trades ([19:37](https://youtu.be/Jan3WRZxoTM?t=1177)).

### The catch
Read the two rules again, slowly:

1. "I win 78 of 100" is the chance to be above 150 **on the last day**.
2. "I get out when it touches 150" counts **every day** on the way.

These are two different questions. Many shares touch 150, turn around and end at 160. With rule 1 they are wins. With rule 2 you have already sold with a loss.

```drawing
Ending below and touching on the way | The same strike, two very different chances.
step | Ends below the strike on the last day: about 15 of 100 for the three companies in my test.
step | Touches it at some time before: about 37 of 100. That is more than twice as often.
<svg viewBox="0 0 740 260">
  <path class="line dashed warm" d="M60 170H680"/><text class="strong start" x="62" y="194">150</text>
  <path class="line blue" d="M60 60L130 80L190 64L260 110L330 96L400 130L470 176L520 214L580 200L660 226"/><text class="start" x="530" y="246">ends below: about 15</text>
  <g data-step="2"><path class="line accent" d="M60 60L120 50L180 104L240 140L300 184L350 156L420 110L500 124L580 76L660 58"/><circle class="dot warm" cx="284" cy="170" r="8"/><text class="start" x="430" y="44">only touches: about 22 more</text></g>
</svg>
```

His own example shows how close it can be. On 20 December JPMorgan fell to **151.84**, less than 2 above his exit. On 7 January it closed at 167.16, and the trade won.

### So is the strategy bad?
I calculated it for the S&P 500 since 1990, and for Apple, Amazon and Google since 2011. I used three different assumptions for the option prices.

| | Wins | Average loss, if 1 is the gain | Result per trade, before costs |
| --- | --- | --- | --- |
| **Adam's calculation** | 75% | 1.50 | +0.38 |
| S&P 500, out at the strike | 67 to 73% | 1.4 to 1.5 | +0.17 to +0.35 |
| Three companies, out at the strike | 59 to 67% | 1.2 to 1.4 | +0.04 to +0.28 |
| Three companies, held to the last day | 86 to 88% | 3.4 to 4.1 | +0.29 to +0.48 |

> **Teacher's note.** I expected a worse result, so let me say it clearly: in my calculation the strategy was positive, and his 75% are not far away from the S&P 500 number. But look at the size. In his example, 0.04 to 0.28 is 3 to 23 dollars per contract and trade. You buy and sell **two** options, so you pay the spread and the fee four times. Ten or fifteen dollars are quickly gone, and then little or nothing is left. And my prices are calculated. Real prices can be worse, mostly in the moment when everybody wants to get out.

### One more real number
The exchange has an index that sells such spreads on both sides of the S&P 500 every month, the "iron condor". It is not Adam's trade, because it also bets against rising prices. But it shows what can happen to a strategy with a high win rate: since January 2010 it has brought **0.3% a year**.

## In practice
### Three numbers, always from the same rule
Before you believe any win rate, ask for these three numbers. All of them must belong to the **same** way of getting out.

| | Out at the strike | Held to the end |
| --- | --- | --- |
| How often do I win? | 59 to 73% | 86 to 91% |
| What do I win? | 82 | 82 |
| What do I lose? | about 114, rarely up to 400 | up to 418 |
| How many wins do I need? | 114 ÷ (114 + 82) = **58%** | 418 ÷ 500 = **84%** |

The last line is the formula from module 4, part 4: loss ÷ (loss + gain).

### How big?
Calculate with the **whole** loss, not with the planned one. In my test the worst exit at the strike cost about 5 times the gain, because the share opened far below it in the morning.

| Example with an account of 20,000 | |
| --- | --- |
| Risk per trade, 1% | 200 |
| Possible loss of one contract | 418 |
| Contracts | **0**. This trade is too big for the account |

That is also an answer. Many small accounts use spreads because one contract looks cheap.

## Watch out
- **Never sell only one side.** Without the bought put, the loss is not 418 but up to 15,000. Adam repeats this warning in almost every video ([6:47](https://youtu.be/yOvWCttVYhg?t=407)).
- **Many spreads are one bet.** Ten of them on ten companies lose together in a bad week.
- **A long row of wins is normal here.** With 88% wins, 15 wins in a row come easily. It tells you nothing about the loss that is waiting.
- **Returns per month sound great.** He shows accounts with 6 to 9% a month ([27:40](https://youtu.be/Jan3WRZxoTM?t=1660)). That was 2021, a strong year, and students who lost money are not on the slide.

## Check yourself
```quiz
A trade wins 50 and can lose 450. How many wins in 100 do you need? | 450 ÷ 500 = 90. And that is before costs.
Why does a stop at the strike lower the win rate? | Because many shares touch the strike and come back. Without the stop they would be wins.
Somebody shows you 20 wins in a row with spreads. What do you ask? | How large is the possible loss, and how often should it come? With 88% wins, 20 in a row happen in about 8 of 100 tries by pure chance.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Spread | Two options together. One pays for a part of the other |
| Credit spread | A spread where you receive money at the start |
| Delta | How strongly the option follows the share. Also a rough guess for the chance to end beyond the strike |
| Iron condor | Two spreads, one above and one below the price |

**One line:** ask for the win rate, the gain and the loss, all three from the same exit rule.

Next: a trade that costs "nothing", and an insurance that costs a lot.
