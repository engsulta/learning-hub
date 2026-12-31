# What is a business worth?
Summary: A business is worth the cash it will still bring in, counted in today's money. The calculation is easy. The inputs are guesses, so the result is a range, and you only buy well below it.
Source: Adam Khoo's public videos [When to Buy Expensive Stocks](https://youtu.be/FVZIXgPXk7w), [How to value, part 2](https://youtu.be/3DcW4KanvTM), [How to Pick Winning Stocks](https://youtu.be/k_-PAhvvTU8) and [Is a Stock Cheap or Expensive?](https://youtu.be/VNE11qpvVBY), read as transcripts. The recalculations and teacher's notes are mine, not his
Kind: video
Learned: 2026-12-31
Level: Intermediate
Tags: trading, Adam Khoo, fundamental analysis, valuation, DCF, intrinsic value, margin of safety, P/E
Series: Adam Khoo: Fundamental analysis
Part: 4
Tab: The calculation

## The big idea
Somebody offers you a machine that prints 100 dollars once a year, three times, and then breaks. What would you pay? Not 300. The last 100 comes in two years, and until then your money could earn interest somewhere else. That is how Adam introduces the value of a company ([7:01](https://youtu.be/FVZIXgPXk7w?t=421)).

```drawing
What is the money machine worth today? | Money that comes later is worth less today.
step | Three payments of 100: one today, one in a year, one in two years.
step | At 5% interest, 100 in a year is worth 95 today, and 100 in two years only 91.
step | Together: 286. Below 286 the machine is a good deal, above it a bad one. This is its intrinsic value.
<svg viewBox="0 0 740 280">
  <path class="line" d="M40 200H540"/>
  <rect class="box ghost" x="70" y="80" width="90" height="120" rx="6"/><rect class="box ghost" x="240" y="80" width="90" height="120" rx="6"/><rect class="box ghost" x="410" y="80" width="90" height="120" rx="6"/>
  <text x="115" y="226">Today</text><text x="285" y="226">In 1 year</text><text x="455" y="226">In 2 years</text>
  <g data-only="1"><text class="strong" x="115" y="68">100</text><text class="strong" x="285" y="68">100</text><text class="strong" x="455" y="68">100</text></g>
  <g data-step="2"><rect class="box accent" x="70" y="80" width="90" height="120" rx="6"/><rect class="box accent" x="240" y="86" width="90" height="114" rx="6"/><rect class="box accent" x="410" y="91" width="90" height="109" rx="6"/><text class="strong" x="115" y="68">100</text><text class="strong" x="285" y="68">95</text><text class="strong" x="455" y="68">91</text></g>
  <g data-step="3"><rect class="box blue" x="580" y="100" width="130" height="80" rx="10"/><text class="strong" x="645" y="136">286</text><text class="sub" x="645" y="160">worth today</text></g>
  <text class="sub" x="285" y="262">The dashed frame is always 100</text>
</svg>
```

A company is the same machine with more payments. The payments are its **free cash flow**, and nobody knows them in advance.

## How it works
### From cash to a value per share
```flow
Discounted cash flow, step by step | Four guesses go in, one number comes out.
Take the free cash of last year | Averaged if building distorts it
Let it grow for 20 years | Fast, then slower, then very slow
Discount every year to today | Later cash counts less
Add the cash, subtract the debt | They belong to the owners too
* Divide by the number of shares | Value per share
```

He counts 20 years and nothing after that. Most textbooks add a "terminal value" for all later years. Leaving it out is careful, and it partly makes up for the low discount rates he uses.

### A real example, recalculated
In May 2024 he valued Meta in the video ([12:23](https://youtu.be/FVZIXgPXk7w?t=743)). These were his inputs:

| Input | His number |
| --- | --- |
| Free cash flow, last 12 months | 49.5 billion |
| Growth, years 1 to 5 | 15%, half of what analysts expected |
| Growth, years 6 to 10 | 7.5% |
| Growth, years 11 to 20 | 4% |
| Discount rate | 6.6% |
| Cash and debt | 58 billion and 18 billion |
| Result | **532 a share, price 467** |

I calculated it again and also get 532, with about 2.6 billion shares. Half of that value comes from the years 11 to 20, in other words from after 2034. Now change one input at a time:

```drawing
The same company, four answers | The machine is exact. The inputs are not.
step | His inputs give 532. The line is the price on that day, 467. The share looks cheap.
step | Discount at 8% instead of 6.6%: 467. The share is not cheap at all. It is exactly fairly priced.
step | Discount at 10%, a common demand for shares: 393. Now it is expensive.
step | Back to 6.6%, but only half the growth: 356. One guess decides everything.
<svg viewBox="0 0 740 300">
  <path class="line" d="M40 240H710"/>
  <rect class="box accent" x="70" y="80" width="100" height="160" rx="5"/><text class="strong" x="120" y="70">532</text><text x="120" y="264">His inputs</text>
  <g data-step="2"><rect class="box blue" x="235" y="100" width="100" height="140" rx="5"/><text class="strong" x="285" y="90">467</text><text x="285" y="264">8% rate</text></g>
  <g data-step="3"><rect class="box warm" x="400" y="122" width="100" height="118" rx="5"/><text class="strong" x="450" y="116">393</text><text x="450" y="264">10% rate</text></g>
  <g data-step="4"><rect class="box warm" x="565" y="133" width="100" height="107" rx="5"/><text class="strong" x="615" y="127">356</text><text x="615" y="264">Half growth</text></g>
  <path class="line dashed" d="M40 100H710"/><text class="sub end" x="708" y="92">Price 467</text>
</svg>
```

### Where does the discount rate come from?
He takes a base rate and adds more for shares that swing more than the market. That swing is called **beta**. In 2021 a beta above 1.6 gave 8.4% in his table ([22:44](https://youtu.be/K-CQBVZ3dt4?t=1364)).

> **Teacher's note.** This is the point where I disagree most. Rates of 5 to 8% are low for something as uncertain as a share, and a low rate makes almost everything look cheap. The simple fix: ask what return you want, for example 10%, and use that. The result then answers a better question: at which price do I get my 10%?

## In practice
Value the lemonade stand from [Trading foundations](https://engsulta.github.io/learning-hub/#/trading/valuation). It has 35 of free cash a year, 50 in the box, 150 of debt and 10 shares. The code counts 20 years, as he does.

```python value.py
def value(cash_flow, growth, rate, cash, debt, shares):
    total, year = 0, 0
    for years, g in growth:
        for _ in range(years):
            year += 1
            cash_flow *= 1 + g
            total += cash_flow / (1 + rate) ** year
    return (total + cash - debt) / shares

low    = [(5, .03), (5, .02), (10, .02)]
middle = [(5, .06), (5, .04), (10, .02)]
high   = [(5, .10), (5, .06), (10, .02)]

for name, growth in (("low", low), ("middle", middle), ("high", high)):
    print(name, [round(value(35, growth, r, 50, 150, 10), 1) for r in (.08, .10, .12)])
```

| Growth | Rate 8% | Rate 10% | Rate 12% |
| --- | --- | --- | --- |
| Low | 32.2 | 26.2 | 21.4 |
| Middle | 40.3 | 32.9 | 26.9 |
| High | 52.5 | 42.8 | 35.2 |

Do not pick one cell. The honest answer is "somewhere between 21 and 53, probably around 33". At a price of 20 every cell says yes. At 35 it depends on what you believe.

## Watch out
- **An exact number feels true.** 532.40 looks more certain than "about 400 to 550". It is not.
- **Do not turn the inputs until it fits.** Choose growth and rate before you look at the price.
- **Analysts are often too hopeful.** Halving their growth, as he did for Meta, is a good habit.
- **"Impossible to lose money" does not exist.** He sometimes speaks like this about good companies bought cheaply. A value can be wrong, and a business can break.

## Check yourself
```quiz
Interest rates rise and the company does not change. What happens to its value? | It falls. Every future payment is worth less today, and the distant ones lose most.
Why does the discount rate hurt a fast-growing company more? | More of its cash lies far in the future, where discounting bites hardest.
Your value is 100 and the price is 95. Buy? | No. A small change in one input wipes out the 5. You need a clear gap.
Two people value the same share at 60 and 90. Is one of them wrong? | Not necessarily. They may use different growth or rates. Compare the inputs, not the results.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Intrinsic value | All future free cash, in today's money |
| Discount rate | The yearly return you demand |
| Beta | How strongly a share swings compared with the market |
| Normalized | Averaged, so one unusual year does not decide |
| Terminal value | Value of all years after the forecast. He leaves it out |

**Always calculate nine cells**: low, middle and high growth, at three rates.

# Tab: Method and price

## The big idea
You do not weigh a letter on a truck scale. In the same way, one valuation method does not fit every company. Adam uses eight, and says that discounted free cash flow does about 90% of his work ([4:48](https://youtu.be/3DcW4KanvTM?t=288)).

The wrong method gives nonsense without any warning. For a chip maker at the top of its boom, a cash flow model returned 317,000 dollars a share. The method for cyclical companies gave 556.

```advisor
Which method fits this company? | Tick what you see in its yearly figures.
place Discounted free cash flow | The normal case. Discount the free cash of 20 years.
place Free cash flow with average capex | As before, but first smooth the building years.
place Discounted net income | For firms whose cash flow is mixed with customers' money.
place Average price-to-book | Compare with the bank's own five-year average.
place Average P/E or P/S | Compare with its own average over full ups and downs.
place Price-to-sales with growth | A rough guess, for a small amount only.
none | Look at ten years of figures first. The pattern chooses the method.
need Free cash flow rises steadily | + there is a trend to continue | ~ works, but nothing needs smoothing | ~ possible, cash is more honest | - for banks | ~ only as a second look | - too rough
need Heavy building, but operating cash rises | - the low year is carried into all others | + one big plant should not decide | ~ ignores the building costs | - for banks | ~ only as a second look | - too rough
need It is an insurer, asset manager or card lender | - customers' money moves through it | - customers' money moves through it | + profit is steadier than cash here | ~ a second look for insurers | ~ only as a second look | - too rough
need It is a bank | - loans and deposits distort it | - loans and deposits distort it | ~ possible, but profit depends on bad loans | + a bank's product is money, so book value counts | ~ only as a second look | - too rough
need Profit swings with demand and prices | - continues one year for 20 years | - the average hides the swing | - continues one year for 20 years | ~ a second look | + a whole cycle is fairer than one year | ~ too rough
need No profit yet | - there is no cash to discount | - there is no cash to average | - there is no profit | - says little here | ~ only the sales half works | + sales are all there is
```

## How it works
### The low P/E that lies
P/E is the price divided by the yearly profit: how many years of profit you pay. Two mistakes are common.

**Mistake 1: ignoring growth.** Stock A costs 10 times its profit and does not grow. Stock B costs 20 times, and its profit grows by 50% a year. After how many years have you earned your price back? ([6:00](https://youtu.be/cgAVkM1pHnI?t=360))

```drawing
The expensive share pays back first | A price means nothing without the growth behind it.
step | After year 2. Stock A has earned 2 of 10. Stock B has earned 2.5 of 20 and looks hopeless.
step | After year 4. A stands at 4 of 10, B at 8.1 of 20.
step | After year 6. B has earned 20.8 and is paid back. A needs until year 10.
<svg viewBox="0 0 740 230">
  <text class="strong start" x="30" y="50">A: P/E 10, no growth</text><rect class="box ghost" x="250" y="30" width="225" height="34" rx="4"/><text class="sub start" x="484" y="52">Price: 10 years of profit</text>
  <text class="strong start" x="30" y="130">B: P/E 20, grows 50%</text><rect class="box ghost" x="250" y="110" width="450" height="34" rx="4"/><text class="sub start" x="250" y="166">Price: 20 years of today's profit</text>
  <g data-only="1"><rect class="box blue" x="250" y="30" width="45" height="34" rx="4"/><rect class="box accent" x="250" y="110" width="56" height="34" rx="4"/><text class="strong" x="370" y="208">After year 2</text></g>
  <g data-only="2"><rect class="box blue" x="250" y="30" width="90" height="34" rx="4"/><rect class="box accent" x="250" y="110" width="183" height="34" rx="4"/><text class="strong" x="370" y="208">After year 4</text></g>
  <g data-only="3"><rect class="box blue" x="250" y="30" width="135" height="34" rx="4"/><rect class="box accent" x="250" y="110" width="450" height="34" rx="4"/><text class="strong" x="370" y="208">After year 6</text></g>
</svg>
```

> **Teacher's note.** The trick is the word "grows 50% a year". Hardly any company does that for six years. If the growth lasts only two years and then stops, B needs about 10 years as well. A high P/E is a bet that growth lasts.

**Mistake 2: a boom year.** In July 2026 Micron had a forward P/E of only 5.6. It looked like a gift. But the profit was at a peak, and by his cyclical method the price stood more than half above the value ([3:15](https://youtu.be/k_-PAhvvTU8?t=195)).

```compare
A low P/E has two very different causes | For cyclical companies the sign is often reversed.
* Steady company | Profit is normal | The price fell | A low P/E can be a chance
Cyclical company at its peak | Profit is far above normal | The price already expects the fall | A low P/E can be the top
```

### Value moves, price moves more
The value of a good business rises slowly. The price swings around it like a pendulum ([22:25](https://youtu.be/VNE11qpvVBY?t=1345)).

```drawing
Price swings around value | You earn twice: when the gap closes, and while the value grows.
step | The value of a good business rises a little every year.
step | The price swings around it, too low in fear, too high in greed.
step | Buy clearly below the line. The distance is the margin of safety.
<svg viewBox="0 0 740 300">
  <path class="line blue" d="M40 220L700 90"/><text class="strong end" x="700" y="74">Value</text>
  <g data-step="2"><path class="line warm" d="M40 220C110 110 180 120 230 185S330 290 390 190S500 40 560 110S650 180 700 60"/><text class="strong start" x="90" y="122">Price</text></g>
  <g data-step="3"><path class="line accent both" d="M306 172V238"/><circle class="dot accent" cx="306" cy="249" r="8"/><text class="strong" x="306" y="277">Buy here</text><text class="sub" x="306" y="295">The gap is the margin of safety</text></g>
</svg>
```

The **margin of safety** is the distance between price and value. It is not a bonus. It pays for your mistakes. His example: Buffett thinks a share is worth 60, Munger says 40. At a price of 30 they do not need to agree ([19:20](https://youtu.be/VNE11qpvVBY?t=1160)).

## In practice
Write these lines before every purchase. If one is empty, wait.

| Line | Example |
| --- | --- |
| Type of company | Steady grower |
| Method, and why | Discounted free cash flow, it has risen for ten years |
| Low, middle, high value | 21, 33, 53 |
| My discount rate | 10% |
| Price today | 24 |
| Gap to the middle value | `(33 − 24) / 33` = 27% below |
| What must be true? | At least 3% growth, and the uncle does not ask for his money back |

## Watch out
- **Low price is not low value.** A share for 3 cents can be expensive, one for 900 dollars cheap.
- **An average can be out of date.** A five-year average P/E from a time of low interest rates may never return.
- **The value trap.** The price is below the value, but the value itself is falling. Then time works against you, and no margin is big enough.
- **Different tools, different answers.** For the same company his videos show two of his own numbers side by side, once 719 and 561. Both came with two decimal places.

## Check yourself
```quiz
A steel company has its best profit in 15 years and a P/E of 4. Why be careful? | The profit is probably far above normal. When it falls back, the same price is suddenly a high P/E.
Why does discounted cash flow fail for a bank? | Deposits and loans flow through its cash flow. The numbers show customers' money, not what belongs to the owners.
Value 100, price 70, and the value falls 15% a year. Is that a margin of safety? | No. In about two years the value is close to 70 and the gap is gone. A margin only protects you if the value holds.
When does a P/E of 40 make sense? | When profit grows strongly for many years and little can stop it. You pay for years that have not happened yet.
```

## Keep this
| Company | Method |
| --- | --- |
| Steady grower | Discounted free cash flow |
| Steady, but building | The same, with average capex |
| Insurer, asset manager, card lender | Discounted net income |
| Bank | Average price-to-book |
| Cyclical | Average P/E or P/S over the cycle |
| No profit yet | Price-to-sales with growth, small amounts |

First the type, then the method, then the range, then the price. Next: [what to do when the price falls](https://engsulta.github.io/learning-hub/#/trading/adam-khoo/fundamental-analysis/05-when-the-price-falls)
