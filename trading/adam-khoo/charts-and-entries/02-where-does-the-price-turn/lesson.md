# Where does the price turn?
Summary: Prices often seem to bounce at the same place. Support levels are useful, because they give you a plan. But in my test they were no stronger than a line drawn at random.
Source: Adam Khoo's public videos [Trading Range Stocks](https://youtu.be/A2ag-7moF48), [The Power of Confluence](https://youtu.be/adOETTJoj_k), [Bullish Reversal Pattern](https://youtu.be/LxphA0Ly9Oc) and [Everything Is Crashing At Once](https://youtu.be/HRNPlxkSAhA), read as transcripts. I tested his claims with daily prices of 27 large US companies from 2000 to 30 December 2026 (Yahoo Finance)
Kind: video
Learned: 2027-01-01
Level: Beginner
Tags: trading, Adam Khoo, charts, support, resistance, Fibonacci, bear trap, stop loss
Series: Adam Khoo: Charts and entries
Part: 2

## The big idea
Your neighbour wants to buy a flat in your street. Two years ago one was sold for 200,000 and they have regretted it ever since. If one is offered at 200,000 again, they will call at once. If ten people think like this, the price will hardly go below 200,000.

That is **support**: a price where many buyers are waiting. **Resistance** is the opposite, a price where many sellers are waiting.

```drawing
A floor and a ceiling | Buyers wait below, sellers wait above. Nobody has signed a contract.
step | The price falls to the same area three times and turns. People remember it and call it support.
step | Above, it turns down three times. That is resistance.
step | One day it breaks through the ceiling, comes back, and turns there. The old ceiling has become the new floor.
<svg viewBox="0 0 740 300">
  <path class="line blue" d="M40 130L80 230L135 105L190 232L250 103L310 229L370 104L410 170"/>
  <path class="line dashed" d="M40 236H420"/><text class="strong start" x="40" y="262">Support</text><text class="sub start" x="110" y="262">buyers wait here</text>
  <g data-step="2"><path class="line dashed warm" d="M40 98H640"/><text class="strong start" x="40" y="84">Resistance</text><text class="sub start" x="130" y="84">sellers wait here</text></g>
  <g data-step="3"><path class="line accent" d="M410 170L480 50L545 92L660 24"/><circle class="dot accent" cx="545" cy="92" r="7"/><text class="strong" x="560" y="126">now a floor</text></g>
</svg>
```

## How it works
### Which levels does he use?
| Level | How to find it | Where he explains it |
| --- | --- | --- |
| An old low | The price turned up there before. He wants three touches | [0:46](https://youtu.be/A2ag-7moF48?t=46) |
| An old high | The ceiling that was broken | [4:37](https://youtu.be/adOETTJoj_k?t=277) |
| A moving average | The 50-, 150- or 200-day line in an uptrend | [16:17](https://youtu.be/adOETTJoj_k?t=977) |
| A Fibonacci level | 38.2%, 50% or 61.8% of the last rise is given back | [10:48](https://youtu.be/adOETTJoj_k?t=648) |

Fibonacci sounds like magic but is simple arithmetic. A share rises from 100 to 200. If it falls to 138.20, it has given back 61.8 of the 100 it gained. Adam trusts this level most.

### Do the levels hold?
I marked old lows of 27 companies since 2000. Each time the price came back to one, I checked what happened first: 5% up from the level, or 5% down. Then I did the same with **invented lines**, moved up or down by chance.

```drawing
Which came first, 5% up or 5% down? | Real support and random lines gave the same answer.
step | At a real old low the price went up first in 62 of 100 cases. That sounds strong.
step | At an invented line it was 61 of 100. Large companies rise over time, so "up first" wins almost anywhere.
<svg viewBox="0 0 740 230">
  <text class="end" x="190" y="67">Real old lows</text><rect class="box accent" x="200" y="40" width="310" height="42" rx="4"/><rect class="box" x="510" y="40" width="190" height="42" rx="4"/><text class="strong" x="355" y="67">62 up first</text><text x="605" y="67">38 down first</text>
  <text class="sub start" x="200" y="104">2,618 cases</text>
  <g data-step="2"><text class="end" x="190" y="161">Invented lines</text><rect class="box blue" x="200" y="134" width="305" height="42" rx="4"/><rect class="box" x="505" y="134" width="195" height="42" rx="4"/><text class="strong" x="352" y="161">61 up first</text><text x="602" y="161">39 down first</text><text class="sub start" x="200" y="198">2,635 cases</text></g>
</svg>
```

Three touches did not help either: 62 of 100 after one touch, 60 after two, 62 after three or more.

### And the magic number?
If 61.8% were special, many falls would end there. I measured 2,247 falls after a rise of 16% or more:

```drawing
How much of the rise was given back? | No peak at 61.8%. The falls end everywhere.
step | About half of the falls gave back between 30 and 70% of the rise. That is a wide field, not a level.
step | 61.8% lies here. Slightly fewer falls ended in this group than in the one before it.
step | In 20 of 100 cases the whole rise was lost, and more.
<svg viewBox="0 0 740 310">
  <path class="line" d="M40 250H710"/>
  <rect class="box blue" x="60" y="222" width="62" height="28"/><text class="strong" x="91" y="214">3%</text><text class="sub" x="91" y="272">20–30</text>
  <rect class="box blue" x="140" y="161" width="62" height="89"/><text class="strong" x="171" y="153">9%</text><text class="sub" x="171" y="272">30–40</text>
  <rect class="box blue" x="220" y="117" width="62" height="133"/><text class="strong" x="251" y="109">13%</text><text class="sub" x="251" y="272">40–50</text>
  <rect class="box blue" x="300" y="88" width="62" height="162"/><text class="strong" x="331" y="80">16%</text><text class="sub" x="331" y="272">50–60</text>
  <rect class="box blue" x="380" y="122" width="62" height="128"/><text class="strong" x="419" y="150">13%</text><text class="sub" x="411" y="272">60–70</text>
  <rect class="box blue" x="460" y="141" width="62" height="109"/><text class="strong" x="491" y="133">11%</text><text class="sub" x="491" y="272">70–80</text>
  <rect class="box blue" x="540" y="104" width="62" height="146"/><text class="strong" x="571" y="96">15%</text><text class="sub" x="571" y="272">80–100</text>
  <g data-step="2"><path class="line warm" d="M394 250V60"/><text class="strong" x="394" y="48">61.8%</text></g>
  <g data-step="3"><rect class="box warm" x="630" y="50" width="62" height="200"/><text class="strong" x="661" y="42">20%</text><text class="sub" x="661" y="272">over 100</text></g>
  <text class="sub" x="375" y="298">Part of the rise that was lost, in percent</text>
</svg>
```

> **Teacher's note.** Adam's reason is that everybody watches the same numbers, so they come true ([1:33](https://youtu.be/adOETTJoj_k?t=93)). It is a good idea, but the data of these large companies does not show it. Treat Fibonacci as one way to choose a level, not as a law of nature.

## In practice
So why learn support at all? Because a level answers two questions **before** emotions start: where do I buy, and when was I wrong?

In November 2026 he published his levels for SPY, a fund that follows the S&P 500, while it was falling ([20:18](https://youtu.be/HRNPlxkSAhA?t=1218)):

| Level | Why he chose it | What happened by 30 December |
| --- | --- | --- |
| 716 | An old low | Already broken |
| 689 | The next level, and close to 61.8% | The fall ended at 687. The fund then rose to 741 |
| 651 and 628 | If 689 breaks | Not reached |

This one held so far, although the price already stood near 689 when he showed it. Look at what made it a good plan: he did not know which level would hold, so he named several, and would buy a part at each.

### The trap below the floor
Many traders put a stop order just below a clear low: "sell if it falls to here". Sometimes the price dips below it, sets off all these orders, and turns up again. Adam calls it a **bear trap**, or double bottom that takes out the stops ([2:20](https://youtu.be/LxphA0Ly9Oc?t=140)).

I found 1,412 such dips that closed back above the old low. Three months later the average gain was 4.0%, against 2.9% from any day. A small plus. But in 74 of 100 cases the price went **below that trap low again** within these three months. The trap is no proof that the bottom is in.

The useful lesson is another one: never put a stop exactly where everybody else has it. He leaves extra space, about the size of one normal day's movement ([4:37](https://youtu.be/A2ag-7moF48?t=277)).

## Watch out
- **You always find a line afterwards.** An old chart is full of lows, highs and averages. Some line is near every turning point. Write your levels down first, as he did with SPY.
- **Support is an area.** 689 held at 687. If you insist on the exact number, you will miss it or sell too early.
- **"Market makers hunt your stops" is a story.** It may happen, but he gives no proof in these videos. Prices dip below old lows for many reasons.
- **My test has a limit.** My levels came from a computer, his from an experienced eye. Nobody can measure the eye, and that is a problem for both sides.

## Check yourself
```quiz
Support held in 62 of 100 cases. Why is that no proof that support works? | You need something to compare it with. Random lines held in 61 of 100, because large companies rise most of the time anyway.
A share rises from 50 to 90 and then falls. Where is the 61.8% level? | The rise was 40. 61.8% of it is 24.72, so the level is at about 65.28.
The price falls below an old low and closes above it again. Can you buy everything now? | Better not. In three out of four cases it went below that low again within three months. Buy a part, if the business is worth it.
What is a level good for if it does not predict? | It gives you a plan: a price to buy at, and a price where you admit you were wrong.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Support | A price area where buyers waited before |
| Resistance | A price area where sellers waited before |
| Retracement | The part of a rise that is given back |
| Fibonacci level | 38.2%, 50% or 61.8% of the rise |
| Bear trap | A short dip below an old low, then back above |
| Stop loss | An order to sell when the price falls to a limit |

**One sentence:** a level is a place to keep your promise to yourself, not a wall.
