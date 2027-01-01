# Is the fall really over?
Summary: After a long fall, the first jump fools many people. Adam waits for three steps before he believes it. The steps protect you from buying too early in your head, but they do not raise your odds much.
Source: Adam Khoo's public videos [How to Decode New Uptrends, part 2](https://youtu.be/4DhEt4PwV_M), [part 1](https://youtu.be/GwNx9bU5sUE) and [US Stocks & China Stocks Forecast](https://youtu.be/vUEpTd2EeQA), read as transcripts. The method comes from the trader Victor Sperandeo. I tested it with daily prices of 27 large US companies and the S&P 500 up to 30 December 2026 (Yahoo Finance)
Kind: video
Learned: 2027-01-01
Level: Intermediate
Tags: trading, Adam Khoo, charts, trend reversal, trend line, breakout, stop loss, oversold
Series: Adam Khoo: Charts and entries
Part: 3

## The big idea
A friend who was ill for weeks feels good on Monday. Do you plan a mountain tour for Tuesday? You wait. A bad day will come again. If that day is less bad than the last ones, and afterwards your friend feels better than on Monday, then you believe it.

Adam looks at a fallen share in the same way ([6:07](https://youtu.be/4DhEt4PwV_M?t=367)).

```drawing
Three steps out of a downtrend | The entry comes at step 4, not at the first jump.
step | A downtrend. The line connects its highest high with the last high before the low, without cutting through the price.
step | The price breaks through the line and makes a new high. Call it A. Many people buy here. He does not.
step | It falls back to B. This is the test: B must stay above the old low.
step | The price closes above A. Now there is a higher low and a higher high. This is the entry.
<svg viewBox="0 0 740 340">
  <path class="line warm" d="M40 40L90 120L135 78L200 190L250 136L330 285"/>
  <path class="line dashed" d="M40 40L460 240"/><text class="start sub" x="345" y="172">trend line</text>
  <circle class="dot warm" cx="330" cy="285" r="7"/><text class="strong" x="330" y="314">Lowest low</text>
  <g data-step="2"><path class="line blue" d="M330 285L450 150"/><circle class="dot blue" cx="450" cy="150" r="7"/><text class="strong" x="450" y="134">A</text></g>
  <g data-step="3"><path class="line blue" d="M450 150L525 232"/><circle class="dot blue" cx="525" cy="232" r="7"/><text class="strong" x="525" y="260">B</text><path class="line dashed" d="M340 285H640"/><text class="sub start" x="560" y="306">must not break</text></g>
  <g data-step="4"><path class="line accent" d="M525 232L640 90L690 60"/><path class="line dashed" d="M460 150H690"/><circle class="dot accent" cx="591" cy="150" r="8"/><text class="strong start" x="606" y="176">Entry</text></g>
</svg>
```

## How it works
### Why not buy the first jump?
The strongest jumps happen **inside** long falls. People hope, prices race up for some days, and then the fall goes on. Adam calls the first break of the line a fake-out if it fails, and says it is very common ([6:53](https://youtu.be/4DhEt4PwV_M?t=413)).

### Two exits before you enter
For a trade he fixes both ends at once ([8:25](https://youtu.be/4DhEt4PwV_M?t=505)):

| Price | Where | Microsoft, March 2023 |
| --- | --- | --- |
| Entry | The day after the close above A | 277 |
| Stop | Below B. There the idea was wrong | 246, a risk of 31 per share |
| Target | At least twice the risk above the entry | 340, reached on 15 June 2023 |

The risk per share is called **1R**. If you lose 1R when you are wrong and win 2R when you are right, you need only 34 winners out of 100 to come out ahead. Module 4 will build on this.

### How often does it work?
Adam says a good method wins about 60 of 100 times ([8:25](https://youtu.be/4DhEt4PwV_M?t=505)). I built his steps as a computer rule and looked for them since 2000. To be fair, I compared each one with random purchases of the same companies, with the same distance to the stop.

```drawing
Did the price reach 2R before the stop? | His steps and a random day, side by side.
step | Smaller swings of 8%: 280 entries. 38 of 100 reached the target, and 42 of 100 on random days.
step | Larger swings of 12%: 145 entries. 46 of 100, against 43 on random days.
step | 34 are enough to break even. Both got there, because these companies rose over the years.
<svg viewBox="0 0 740 290">
  <path class="line" d="M60 240H690"/>
  <rect class="box accent" x="110" y="88" width="90" height="152" rx="4"/><text class="strong" x="155" y="170">38</text><rect class="box" x="210" y="72" width="90" height="168" rx="4"/><text class="strong" x="255" y="170">42</text>
  <text class="sub" x="155" y="260">his steps</text><text class="sub" x="255" y="260">random</text><text class="strong" x="205" y="284">Swings of 8%</text>
  <g data-step="2"><rect class="box accent" x="430" y="56" width="90" height="184" rx="4"/><text class="strong" x="475" y="170">46</text><rect class="box" x="530" y="68" width="90" height="172" rx="4"/><text class="strong" x="575" y="170">43</text><text class="sub" x="475" y="260">his steps</text><text class="sub" x="575" y="260">random</text><text class="strong" x="525" y="284">Swings of 12%</text></g>
  <g data-step="3"><path class="line dashed warm" d="M60 104H690"/><text class="sub start" x="318" y="95">34: break even</text></g>
</svg>
```

> **Teacher's note.** I found no 60%, and no clear advantage over chance. With 145 cases, a difference of 3 can easily be luck. My rule is also not his eye: he looks at each chart and skips the ugly ones. But "looks better to an expert" is exactly what nobody can check.

## In practice
What should you take from it? Two things that do not need magic.

**1. The steps slow you down.** You cannot buy on day one of a jump. You have to write down A, B and the stop first.

**2. If your plan is long-term, you do not need to wait for A.** Adam himself says so. For his investments he buys much earlier, even near the low, in parts and without a stop ([15:31](https://youtu.be/4DhEt4PwV_M?t=931)). The three steps are for **trades**.

```decision
The share has fallen 40% and now jumps. What now? | First decide what game you are playing.
Do you want to own this business for years?
Yes | Check the business and the value. Then buy in parts. The chart only helps with the pace.
No, it is a trade | Wait for A, B and the close above A. Fix the stop before you buy.
```

### After a steep fall
There is another signal he likes: a fall so steep that it must bounce, like a rubber ball ([18:39](https://youtu.be/GwNx9bU5sUE?t=1119)). I checked two versions of it on the S&P 500.

| What happened | Cases | Higher one year later | Average after one year |
| --- | --- | --- | --- |
| Any day since 1950 | | 74% | +9% |
| A fall of 10% within ten trading days | 17 | 14 of 17 | +19% |
| His double "oversold" signal: Williams %R below −80 on 13 and 52 weeks ([10:52](https://youtu.be/vUEpTd2EeQA?t=652)) | 43, since 1962 | 60% | +8% |

The steep fall was a good time to buy, in the few cases we have. The "oversold" indicator was not. It also lights up in the middle of long, slow bear markets, like 2008. A share that is oversold can stay oversold.

The three failures after a steep fall were 1987, September 2001 and October 2008. In 2008 the worst was still to come.

## Watch out
- **B is only clear afterwards.** While the price falls back, you never know if B is done. That is why the entry is the close above A, and why it always costs more than the low.
- **Gaps jump over your plan.** If the share opens far above A, he does not chase it ([18:40](https://youtu.be/4DhEt4PwV_M?t=1120)). If it opens below your stop, you lose more than 1R.
- **He chose the examples.** Microsoft, Salesforce, ServiceNow and Google all went up afterwards. In the same video PayPal had not confirmed yet, and he said so honestly.
- **17 cases are few.** They happened in very different times. Use them as courage, not as a promise.

## Check yourself
```quiz
A share breaks its downward line with a jump of 9%. Your friend buys at once. What is missing? | The pullback B that stays above the old low, and then a close above A. The first break often fails.
The entry is 50 and the stop is 46. Where is a target of 2R? | The risk is 4 per share. Two times 4 is 8, so the target is 58.
You win 40 of 100 trades. Each win brings 2R, each loss costs 1R. Do you earn money? | Yes, before costs: 80R won, 60R lost, 20R left.
The indicator says "oversold". Why is that not enough to buy? | In my test the market was higher a year later in only 60% of these cases, less than after an ordinary day. In long falls the signal appears far too early.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Trend line | A straight line along the highs of a fall, or the lows of a rise |
| Breakout | The price closes beyond a line or an old high |
| Fake-out | A breakout that turns back |
| 1R | What you lose per share if the stop is reached |
| Oversold | It fell far and fast, compared with the last weeks |

**Three steps:** break the line, hold the higher low, close above A. And for a business you want to keep, look at the business first.
