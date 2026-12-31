# What is a share worth? Price against profit and future cash
Summary: The price of one share says nothing by itself. Compare it with the profit behind it, then ask what all the future cash is worth today, and remember that most of that answer is a guess.
Source: My study notes on valuation, with every example recalculated. For more depth: [Aswath Damodaran, NYU Stern](https://pages.stern.nyu.edu/~adamodar/)
Kind: note
Learned: 2026-12-26
Level: Intermediate
Tags: trading, investing, valuation, P/E, DCF, enterprise value, discount rate
Series: Trading foundations
Part: 2
Tab: Is the share cheap?

## The big idea
One share costs 18 dollars, another costs 400. Which is cheaper? You cannot know yet.

A company is a cake cut into slices. The business decides how good the cake is. The market decides what people pay for a slice. To judge the price, look at what one slice earns.

```drawing
How many years of profit does a slice cost? | Price only gets a meaning beside profit.
step | The lemonade stand is cut into 10 shares. A friend offers 18 dollars for each, so all of them together cost 180.
step | The stand earned 30 this year. That is 3 dollars for each share.
step | Put the 3 beside the 18. You pay for six years of today's profit. That is a P/E of 6.
<svg viewBox="0 0 720 300">
  <text class="strong start" x="30" y="36">10 shares at 18 dollars = 180</text>
  <rect class="box accent" x="30" y="54" width="58" height="58" rx="6"/><text class="strong" x="59" y="89">18</text>
  <rect class="box blue" x="96" y="54" width="58" height="58" rx="6"/><text x="125" y="89">18</text>
  <rect class="box blue" x="162" y="54" width="58" height="58" rx="6"/><text x="191" y="89">18</text>
  <rect class="box blue" x="228" y="54" width="58" height="58" rx="6"/><text x="257" y="89">18</text>
  <rect class="box blue" x="294" y="54" width="58" height="58" rx="6"/><text x="323" y="89">18</text>
  <rect class="box blue" x="360" y="54" width="58" height="58" rx="6"/><text x="389" y="89">18</text>
  <rect class="box blue" x="426" y="54" width="58" height="58" rx="6"/><text x="455" y="89">18</text>
  <rect class="box blue" x="492" y="54" width="58" height="58" rx="6"/><text x="521" y="89">18</text>
  <rect class="box blue" x="558" y="54" width="58" height="58" rx="6"/><text x="587" y="89">18</text>
  <rect class="box blue" x="624" y="54" width="58" height="58" rx="6"/><text x="653" y="89">18</text>
  <g data-step="2"><path class="line accent arrow" d="M59 116V166"/><rect class="box accent" x="30" y="172" width="58" height="40" rx="6"/><text class="strong" x="59" y="198">3</text><text class="sub start" x="30" y="232">profit of one share</text><text class="sub start" x="30" y="250">in one year</text></g>
  <g data-step="3"><rect class="box accent" x="210" y="172" width="70" height="40"/><text class="strong" x="245" y="198">3</text><rect class="box accent" x="280" y="172" width="70" height="40"/><text class="strong" x="315" y="198">3</text><rect class="box accent" x="350" y="172" width="70" height="40"/><text class="strong" x="385" y="198">3</text><rect class="box accent" x="420" y="172" width="70" height="40"/><text class="strong" x="455" y="198">3</text><rect class="box accent" x="490" y="172" width="70" height="40"/><text class="strong" x="525" y="198">3</text><rect class="box accent" x="560" y="172" width="70" height="40"/><text class="strong" x="595" y="198">3</text>
  <path class="line both" d="M210 232H630"/><text class="strong" x="420" y="262">6 years of profit = the price of 18</text></g>
</svg>
```

The price of all shares together, 180, is the **market capitalization**. It is the real size of a company on the market. The price of one share only tells you how thin the slices are.

## How it works
### Past profit or expected profit?
The **trailing P/E** uses the profit of the last 12 months. The **forward P/E** uses the profit expected next year. You buy the future, but only the past is known.

```compare
One price, two answers | The forward P/E is lower here only because somebody expects more profit.
* Trailing P/E | Profit this year: 30 | 180 / 30 = 6 | Based on real numbers
Forward P/E | Expected profit: 36 | 180 / 36 = 5 | Based on a guess, often a hopeful one
```

### A high P/E can be fair
Fast growth is worth paying for. The **PEG ratio** puts growth beside the P/E. The stand's profit should grow by 20%, so `6 / 20 = 0.3`. A P/E of 30 may be fair for fast growth and expensive for none.

### And without profit?
```decision
Which comparison can I use first? | Without profit the P/E has no meaning.
Does the company make a profit?
Yes | P/E, then look at growth, debt and cash
No | Price-to-sales, then ask when profit will come
```

**Price-to-sales** is `180 / 100 = 1.8`: you pay 1.80 for each dollar of sales. It still works for a young company, but it cannot tell you whether those sales will ever earn money.

## In practice
Nothing about the stand changes. Only the price your friend offers does.

| Price of one share | 9 | 18 | 36 |
| --- | --- | --- | --- |
| Market capitalization | 90 | 180 | 360 |
| Trailing P/E | 3 | 6 | 12 |
| PEG, at 20% growth | 0.15 | 0.3 | 0.6 |
| Price-to-sales | 0.9 | 1.8 | 3.6 |
| Price-to-book | 1.5 | 3 | 6 |
| Dividend yield | 22.2% | 11.1% | 5.6% |

Look at the last row. The **dividend yield** doubled when the price halved, and the owners get exactly the same 2 dollars per share. A very high yield often means the price fell, not that the company became generous.

## Watch out
- **A low P/E is not always cheap.** Profit may be about to fall, and the market may already know.
- **Do not trust a PEG built on one good year.** Use the growth expected over several years.
- **Price far above book value is normal** for a good business. A price below it can be a bargain or a warning.
- **Market capitalization ignores debt and cash.** The next tab repairs that.

## Check yourself
```quiz
Share A costs 400 and share B costs 18. Which company is bigger? | You cannot tell. You need the number of shares: market capitalization is price × shares.
A share's P/E drops from 20 to 8 in a month, and no new report came out. What happened? | The price fell. The profit in the calculation is still the old one, so ask whether people expect it to drop.
The trailing P/E is 6 and the forward P/E is 9. What does the market expect? | Lower profit next year. The price is the same, so a higher ratio means a smaller profit below it.
A dividend yield jumps to 11%. Why not celebrate? | The yield also rises when the price falls. People may expect the dividend to be cut.
```

## Keep this
| Term | Arabic | How | Stand |
| --- | --- | --- | --- |
| Market capitalization | القيمة السوقية | Price per share × shares | 180 |
| Book value and market value | القيمة الدفترية والقيمة السوقية | Market value / equity = price-to-book | 3 |
| Trailing P/E | مكرر الربحية | Price / earnings per share, last 12 months | 6 |
| Forward P/E | مكرر الربحية المتوقع | Price / expected earnings per share | 5 |
| PEG ratio | نسبة مكرر الربحية إلى النمو | P/E / yearly profit growth in percent | 0.3 |
| Price-to-sales | مضاعف المبيعات | Market capitalization / revenue | 1.8 |
| Dividend yield | عائد التوزيعات | Dividend per share / price | 11.1% |

# Tab: What is it worth?

## The big idea
Somebody promises you 100 dollars. Today you would take it at once. For "in three years" you would pay less, because you must wait and because it may never come.

How much less? Say you want 10% a year for waiting. Walk the 100 back to today, one year at a time.

```drawing
100 dollars walk back to today | Each year of waiting takes a part of the value.
step | In three years you will receive 100.
step | With one year less to wait, it is 90.91. Grow that by 10% and you are back at 100.
step | Another year back: 82.64.
step | Today it is worth 75.13. That is its present value.
<svg viewBox="0 0 700 290">
  <path class="line" d="M30 230H670"/>
  <rect class="box blue" x="530" y="50" width="120" height="180" rx="6"/><text class="strong" x="590" y="146">100</text><text x="590" y="254">Year 3</text><text class="sub" x="590" y="272">you receive it</text>
  <g data-step="2"><path class="line arrow" d="M526 100H492"/><rect class="box" x="368" y="66" width="120" height="164" rx="6"/><text class="strong" x="428" y="153">90.91</text><text x="428" y="254">Year 2</text></g>
  <g data-step="3"><path class="line arrow" d="M364 110H330"/><rect class="box" x="206" y="81" width="120" height="149" rx="6"/><text class="strong" x="266" y="161">82.64</text><text x="266" y="254">Year 1</text></g>
  <g data-step="4"><path class="line accent arrow" d="M202 120H168"/><rect class="box accent" x="44" y="95" width="120" height="135" rx="6"/><text class="strong" x="104" y="168">75.13</text><text x="104" y="254">Today</text><text class="sub" x="104" y="272">present value</text></g>
</svg>
```

The 10% is the **discount rate**: the yearly return you ask for because you wait and take a risk. A riskier business needs a higher one.

A business is a long list of such promises, one for each year. Its value is all of them added up in today's money.

## How it works
### Add up every future year
You expect the stand to bring in free cash of 35, 40 and 45 in the next three years. After that you guess that everything still to come is worth 500 in year 3. Turning all of it into today's money is a **discounted cash flow**, or DCF.

```drawing
Most of the value sits in the guess | 79% of the result comes from the years nobody planned.
step | Three planned years. In today's money: 31.82, 33.06 and 33.81.
step | Everything after year 3, guessed at 500, is worth 375.66 today. The whole business: 474.34.
step | Take off the net debt of 100. The owners' part is 374.34, or 37.43 for each of 10 shares.
<svg viewBox="0 0 740 270">
  <rect class="box accent" x="36" y="60" width="45" height="70"/><text class="sub" x="58" y="100">31.82</text>
  <rect class="box accent" x="81" y="60" width="46" height="70"/><text class="sub" x="104" y="100">33.06</text>
  <rect class="box accent" x="127" y="60" width="47" height="70"/><text class="sub" x="150" y="100">33.81</text>
  <text x="105" y="42">Years 1 to 3</text>
  <g data-step="2"><rect class="box warm" x="174" y="60" width="526" height="70"/><text class="strong" x="437" y="101">375.66</text><text x="437" y="42">Everything later: the terminal value</text></g>
  <g data-only="2"><path class="line both" d="M36 158H700"/><text class="strong" x="368" y="186">Whole business: 474.34</text></g>
  <g data-step="3"><rect class="box ghost" x="36" y="160" width="140" height="50"/><text x="106" y="190">Net debt 100</text><rect class="box accent" x="176" y="160" width="524" height="50"/><text class="strong" x="438" y="191">Owners: 374.34</text><text class="strong" x="438" y="240">374.34 / 10 shares = 37.43 per share</text></g>
</svg>
```

Your friend pays only 18. Either the share is a bargain, or our guesses are too hopeful. The calculation cannot tell you which.

### Two ways to guess the terminal value
```compare
Where does the 500 come from? | Always say how you got this number, because it decides the result.
Gordon growth | It grows slowly for ever | 45 × 1.03 / (0.10 − 0.03) = 662 | Suits calm, mature businesses | Growth must stay below the discount rate
Exit multiple | You sell it at the end | EBITDA 60 × 8 = 480 | Uses prices others really got | Too hopeful when the market is
```

### Small changes, big differences
| Change one assumption | Result |
| --- | --- |
| Discount rate 8%, 10%, 12% | Whole business 499, 474, 451 |
| Gordon growth 2%, 3%, 4% | Terminal value 574, 662, 780 |

This is also how the economy reaches a share price. When interest rates rise, people ask for a higher return, and the same future cash is worth less today.

### The price including the debt
To buy the whole stand you pay the shareholders 180, pay back your uncle 150, and find 50 in the cash box. That is the **enterprise value**.

```flow
What the whole stand really costs | A buyer takes over the loan together with the business.
Market capitalization 180 | All the shares
Plus debt 150 | Your uncle wants it back
Minus cash 50 | It is yours now
* Enterprise value 280 | 7 times the EBITDA of 40
```

## In practice
Change the assumptions and watch the result move.

```python dcf.py
cash = [35, 40, 45]      # free cash flow in years 1 to 3
terminal = 500           # everything later, seen from year 3
net_debt, shares = 100, 10

def value(rate):
    planned = sum(c / (1 + rate) ** year for year, c in enumerate(cash, 1))
    return planned + terminal / (1 + rate) ** len(cash)

for rate in (0.08, 0.10, 0.12):
    business = value(rate)
    print(f"{rate:.0%}: business {business:.2f}, per share {(business - net_debt) / shares:.2f}")
```

```text Output
8%: business 499.34, per share 39.93
10%: business 474.34, per share 37.43
12%: business 451.06, per share 35.11
```

Then pick a method for a real company:

```advisor
Which method fits this company? | Use two methods. If they disagree, find out why.
place P/E of similar companies | Quick, and it uses today's prices.
place Price-to-sales | It works before there is any profit.
place Discounted cash flow | It looks at the business itself and the long term.
place Precedent transactions | Prices that somebody really paid for whole companies.
need It has no profit yet | - No profit, no P/E. | + It only needs sales. | ~ Possible, but nearly all of it is a guess. | ~ Works if similar young companies were bought.
need Its cash is steady and easy to plan | ~ Fine as a check. | ~ It ignores the good profit. | + Your plan is likely to hold. | ~ Fine as a check.
need There are no similar companies | - Nothing to compare with. | - You cannot tell which ratio is normal. | + It needs only the company itself. | - There are no similar deals either.
need Someone wants to buy the whole company | ~ Market prices leave out what a buyer pays for control. | - Too rough for a purchase. | + It gives your own upper limit. | + It shows what others paid, control included.
none | No single method is safe here. Compare several, and treat the result as a wide range.
```

## Watch out
- **Do not mix the partners.** Compare EBITDA with enterprise value, and net profit with market capitalization.
- **474 is not the share value.** Take off the net debt before you divide by the shares.
- **No company can outgrow the whole economy for ever.** With growth at or above the discount rate, the Gordon formula breaks.
- **Old deals come from another market.** Similar companies can also be too expensive all together.
- **Two decimals are not precision.** 37.43 rests on guesses, so think in ranges.

## Check yourself
```quiz
Interest rates rise and the stand sells as many cups as before. Why can its value still fall? | People ask for a higher return, so the discount rate rises and the same future cash is worth less today.
A report says a company is worth exactly 37.43 a share. What do you ask first? | How the terminal value was chosen, because most of the result usually sits there. Then the discount rate.
Company X has a market capitalization of 180 and no debt. The stand also has 180 but owes 150 and holds 50. Which is cheaper to buy whole, if X has no cash? | X, for 180. The stand costs 280 because you take over its debt and get its cash.
Why does raising growth from 3% to 4% move the terminal value from 662 to 780? | Growth is subtracted from the discount rate below the line. 7% becomes 6%, and dividing by a smaller number gives a larger result.
```

## Keep this
| Term | Arabic | How | Stand |
| --- | --- | --- | --- |
| Present value | القيمة الحالية | Future money / (1 + rate)^years | 40 in year 2 = 33.06 |
| Discount rate | معدل الخصم | Yearly return you ask for | 10% |
| Terminal value | القيمة النهائية | Everything after the planned years | 500 |
| Gordon growth model | نموذج جوردون للنمو | Last cash × (1 + growth) / (rate − growth) | 662 |
| Exit multiple | مضاعف التخارج | EBITDA of the last year × multiple | 480 |
| Discounted cash flow | التدفقات النقدية المخصومة | All future free cash in today's money | 474.34 |
| Enterprise value | قيمة المنشأة | Market capitalization + debt − cash | 280 |
| Comparable companies | الشركات المماثلة | Your profit × the P/E of similar companies | 30 × 8 = 240 |
| Precedent transactions | الصفقات السابقة | Your EBITDA × the multiple others paid | 40 × 7 = 280 |

Before you believe a terminal value, ask: how much can sales still grow, do customers come back, who are the competitors, and how long will the advantage last?

Next: [how the economy moves prices](https://engsulta.github.io/learning-hub/#/trading/economy-and-markets).
