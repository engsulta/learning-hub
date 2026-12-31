# Profit, cash and what you own: three views of one business
Summary: A business needs three pictures: what it earned, how its cash moved, and what it has and owes. Each one can look healthy while another is in trouble, so read all three.
Source: My study notes on business terms, compared with the SEC's [Beginners' Guide to Financial Statements](https://www.sec.gov/about/reports-publications/investorpubsbegfinstmtguide). All stand numbers are invented and recalculated
Kind: note
Learned: 2026-12-26
Level: Beginner
Tags: trading, investing, profit, cash flow, balance sheet, margins, EBITDA
Series: Trading foundations
Part: 1
Tab: Sales to profit

## The big idea
You own a small lemonade stand. This year you sold 100 cups at 1 dollar each. You feel 100 dollars richer. You are not.

Watch the 100 dollars fall. At each stop, someone takes a part.

```drawing
Where 100 dollars go | Profit is what is left at the end, not what comes in at the top.
step | 100 cups at 1 dollar: sales are 100.
step | Lemons, sugar and cups cost 50. The equipment also wears out a little, which costs 10.
step | What is left now is 40, the gross profit. It has only paid for making the lemonade.
step | Rent and advertising take another 10.
step | 30 is yours. That is the net profit, or net income.
<svg viewBox="0 0 740 310">
  <path class="line" d="M20 260H720"/>
  <rect class="box blue" x="30" y="60" width="110" height="200" rx="6"/><text class="strong" x="85" y="165">100</text><text x="85" y="284">Sales</text>
  <g data-step="2"><path class="line dashed" d="M140 60H170"/><rect class="box warm" x="170" y="60" width="110" height="100" rx="6"/><text class="strong" x="225" y="115">−50</text><text x="225" y="284">Ingredients</text>
  <path class="line dashed" d="M280 160H310"/><rect class="box warm" x="310" y="160" width="110" height="20" rx="4"/><text class="strong" x="365" y="150">−10</text><text x="365" y="284">Wear</text></g>
  <g data-step="3"><path class="line accent dashed" d="M420 180H720"/><text class="sub end" x="716" y="170">gross profit: 40 left</text></g>
  <g data-step="4"><rect class="box warm" x="450" y="180" width="110" height="20" rx="4"/><text class="strong" x="505" y="222">−10</text><text x="505" y="284">Rent, adverts</text></g>
  <g data-step="5"><path class="line dashed" d="M560 200H590"/><rect class="box accent" x="590" y="200" width="110" height="60" rx="6"/><text class="strong" x="645" y="236">30</text><text x="645" y="284">Net profit</text></g>
</svg>
```

There are no taxes in this story, and your uncle lent you money without interest. A real company pays both before it reaches net profit.

## How it works
### Turn the amounts into shares of each dollar
An amount alone is hard to judge. Is a profit of 30 good? A **margin** answers that: it is the part of each dollar of sales that is left.

```flow
One dollar of sales | Two margins tell you where the money gets lost.
Sales | 1 dollar comes in
Gross margin 40% | 40 cents left after making the lemonade
* Net margin 30% | 30 cents left after everything
```

If the gross margin is low, the product is expensive to make. If the gross margin is fine but the net margin is low, look at rent, advertising and interest.

### Why profit moves more than sales
Some costs follow the cups: sell more, buy more lemons. Others do not care: the rent is the same on a rainy day. These fixed costs make profit swing.

```drawing
Rent does not care about the weather | Sales change a little, profit changes a lot, because the middle block stays the same.
step | Last year: 80 cups. Ingredients take 40, wear and rent take 20, and 20 is left.
step | This year: 100 cups, 25% more. The fixed block is still 20, so profit jumps by 50% to 30.
step | A bad year: 70 cups, 30% fewer than now. The fixed block is still 20, so profit is cut in half to 15.
<svg viewBox="0 0 720 320">
  <path class="line" d="M140 270H690"/>
  <text class="end" x="126" y="246">Ingredients</text>
  <rect class="box ghost" x="170" y="190" width="120" height="80"/><text class="strong" x="230" y="236">40</text>
  <rect class="box warm" x="170" y="150" width="120" height="40"/><text class="strong" x="230" y="176">20</text>
  <rect class="box accent" x="170" y="110" width="120" height="40"/><text class="strong" x="230" y="136">20</text>
  <text class="end" x="126" y="175">Wear and rent</text><text class="end" x="126" y="135">Profit</text>
  <text x="230" y="294">Last year</text><text class="sub" x="230" y="312">80 cups</text>
  <g data-step="2"><rect class="box ghost" x="350" y="170" width="120" height="100"/><text class="strong" x="410" y="226">50</text>
  <rect class="box warm" x="350" y="130" width="120" height="40"/><text class="strong" x="410" y="156">20</text>
  <rect class="box accent" x="350" y="70" width="120" height="60"/><text class="strong" x="410" y="106">30</text>
  <text class="sub" x="410" y="58">profit +50%</text><text x="410" y="294">This year</text><text class="sub" x="410" y="312">100 cups</text></g>
  <g data-step="3"><rect class="box ghost" x="530" y="200" width="120" height="70"/><text class="strong" x="590" y="241">35</text>
  <rect class="box warm" x="530" y="160" width="120" height="40"/><text class="strong" x="590" y="186">20</text>
  <rect class="box accent" x="530" y="130" width="120" height="30"/><text class="strong" x="590" y="151">15</text>
  <text class="sub" x="590" y="118">profit −50%</text><text x="590" y="294">A bad year</text><text class="sub" x="590" y="312">70 cups</text></g>
</svg>
```

This is why shares of companies with high fixed costs can fall so hard in a recession.

### Two more numbers you will meet everywhere
**EBITDA** is profit before interest, taxes and the wear of equipment and rights. Take the profit of 30 and add back the 10 of wear: 40. It lets you compare companies with different debts, taxes and age of equipment.

**Earnings per share** is your slice. The stand is split into 10 shares, so each share earned `30 / 10 = 3` dollars. You buy shares, not whole companies, so this is the number that meets the share price in [part 2](https://engsulta.github.io/learning-hub/#/trading/valuation).

## In practice
Lemons, sugar and cups get 20% more expensive. Work out the profit before you read the table.

| | Now | Costs +20% | And you raise the price by 10% |
| --- | --- | --- | --- |
| Sales | 100 | 100 | 110 |
| Ingredients | 50 | 60 | 60 |
| Wear and rent | 20 | 20 | 20 |
| **Profit** | **30** | **20** | **30** |

Costs rose by 10 dollars and a third of the profit disappeared. The last column works only if customers stay. A company that can do this has **pricing power**, and it is worth looking for.

## Watch out
- **High sales are not success.** A company can sell more every year and still lose money on every cup.
- **One year can lie.** Selling a building makes a bad year look good. After a terrible year, a normal one looks like huge growth. Look at several years.
- **Compare margins only between similar businesses.** Software and supermarkets live in different worlds.
- **EBITDA is not cash.** It ignores that the equipment must be replaced one day.

## Check yourself
```quiz
Sales rise by 25% and profit by 50%, but you did not raise prices. How? | Rent and wear stayed the same. Only the ingredients grew with the cups, so more of each extra dollar was left.
Two stands have the same gross margin, but one has a much lower net margin. Where do you look? | Below the gross profit: rent, advertising, interest and taxes. Making the product costs both the same.
Why add wear back when calculating EBITDA, if it is a real cost? | To compare companies whose equipment has a different age. For judging the business itself you still have to count the replacement.
Rain cuts the cups by 30%. Why is profit cut by half? | Ingredients fall with the cups, but the 20 for wear and rent must still be paid out of smaller sales.
```

## Keep this
| Term | Arabic | Meaning | Stand |
| --- | --- | --- | --- |
| Revenue | الإيرادات | All money from sales | 100 |
| Cost of goods sold | تكلفة البضاعة المباعة | Cost of making what you sold | 60 |
| Gross profit | مجمل الربح | Revenue − cost of goods sold | 40 |
| Gross margin | هامش الربح الإجمالي | Gross profit / revenue | 40% |
| Operating expenses | المصاريف التشغيلية | Running the business, apart from making the product | 10 |
| Depreciation | الإهلاك | Price of equipment spread over its years of use | 10 |
| Net profit | صافي الربح | What is left after all costs | 30 |
| Net margin | هامش صافي الربح | Net profit / revenue | 30% |
| EBITDA | الأرباح قبل الفوائد والضرائب والإهلاك والاستهلاك | Net profit + interest + taxes + depreciation + amortization | 40 |
| Revenue growth | نمو الإيرادات | Revenue now / last year − 1 | 25% |
| Net profit growth | نمو صافي الربح | Profit now / last year − 1 | 50% |
| Return on equity | العائد على حقوق الملكية | Net profit / equity, explained in the third tab | 50% |
| Earnings per share | ربحية السهم | Net profit / number of shares | 3 |

# Tab: Cash

## The big idea
The notebook says you earned 30. You open the cash box and find 15 more than at the start of the year. Did somebody steal the rest?

No. Profit is what the notebook says. Cash is what is in the box. They follow different rules.

```drawing
From 35 to 50 in the cash box | Only the 30 is profit. The other three moves explain the gap.
step | The year starts with 35 in the box.
step | The profit of 30 arrives.
step | Wear lowered the profit by 10, but nobody was paid for it. That 10 is still in the box.
step | You buy an ice cooler for 5. The cash is gone today.
step | The owners take out 20. The box ends at 50.
<svg viewBox="0 0 730 320">
  <path class="line" d="M14 270H716"/>
  <rect class="box blue" x="20" y="165" width="90" height="105" rx="5"/><text class="strong" x="65" y="222">35</text><text x="65" y="294">Start</text>
  <g data-step="2"><path class="line dashed" d="M110 165H138"/><rect class="box accent" x="138" y="75" width="90" height="90" rx="5"/><text class="strong" x="183" y="125">+30</text><text x="183" y="294">Profit</text></g>
  <g data-step="3"><path class="line dashed" d="M228 75H256"/><rect class="box accent" x="256" y="45" width="90" height="30" rx="5"/><text class="strong" x="301" y="66">+10</text><text x="301" y="294">Wear</text><text class="sub" x="301" y="311">no cash left</text></g>
  <g data-step="4"><path class="line dashed" d="M346 45H374"/><rect class="box warm" x="374" y="45" width="90" height="15" rx="4"/><text class="strong" x="419" y="84">−5</text><text x="419" y="294">Ice cooler</text></g>
  <g data-step="5"><path class="line dashed" d="M464 60H492"/><rect class="box warm" x="492" y="60" width="90" height="60" rx="5"/><text class="strong" x="537" y="96">−20</text><text x="537" y="294">To the owners</text>
  <path class="line dashed" d="M582 120H610"/><rect class="box blue" x="610" y="120" width="90" height="150" rx="5"/><text class="strong" x="655" y="200">50</text><text x="655" y="294">End</text></g>
</svg>
```

## How it works
### Three stops on the way to your pocket
```flow
What the cash can do | Only the cash after equipment is free to use.
Operating cash flow 40 | Profit 30 + wear 10
* Free cash flow 35 | After the cooler for 5
Dividend 20 | Paid to the owners
Left in the box 15 | Cash rises from 35 to 50
```

**Free cash flow** is the number to remember. Only this cash can pay owners, pay back debt or buy something new. Here the owners take 20 of 35, which the stand can afford.

### Where did the cooler go?
The cooler cost 5, yet the profit did not fall by 5. Buying things the business uses for years is called **capital expenditure**. The cash leaves at once, and the cost follows slowly.

```timeline
A cooler in the notebook and in the box | Cash feels it once. Profit feels it a little every year.
* Today | 5 dollars leave the box. In the notebook, cash has turned into equipment.
Each year of use | The notebook counts a part of the 5 as wear. No cash moves.
When it breaks | You need cash again for a new one.
```

## In practice
Suppose 20 of your 100 cups went to an office that pays next month. Fill in the last column yourself first.

| | Everyone pays now | The office pays later |
| --- | --- | --- |
| Net profit | 30 | 30 |
| + wear | 10 | 10 |
| − not paid yet | 0 | 20 |
| **Operating cash flow** | **40** | **20** |
| − ice cooler | 5 | 5 |
| **Free cash flow** | **35** | **15** |

The profit is the same, but the owners' 20 is now more than the free cash. Profit that grows for years without cash behind it is a warning sign.

Choose what you want to know, and see which number answers it:

```advisor
Which number answers my question? | Profit, free cash flow and EBITDA answer different questions.
place Net profit | What the owners earned in the books, after every cost.
place Free cash flow | The cash left after running the business and buying equipment.
place EBITDA | Profit before interest, taxes and wear.
need Can it afford its dividend? | ~ Profit may not be paid in cash yet. | + Dividends are paid from this cash. | - It leaves out equipment, interest and taxes.
need What did one share earn? | + Divide it by the number of shares. | - Earnings per share uses profit, not cash. | - Interest and taxes are not taken off yet.
need Compare companies with different debt | - Interest has already lowered it. | ~ Interest usually lowers it too. | + It is measured before interest.
none | No single number answers all of these. That is why you read more than one.
```

## Watch out
- **One low year of free cash flow can be good news.** The company may be building something useful. Ask what it bought.
- **A dividend above free cash flow cannot last.** The money must come from savings or new debt.
- **Check which free cash flow is used.** Sources sometimes mix it with operating cash flow. Here that would be 40 instead of 35.

## Check yourself
```quiz
The stand earned 30 but the cash rose by only 15. Name everything that explains the gap. | Wear adds 10 because no cash left. The cooler takes 5 and the owners take 20: 30 + 10 − 5 − 20 = 15.
You could wait a year before buying the cooler. What changes this year? | Free cash flow rises from 35 to 40. The profit stays almost the same, because a cooler reaches the profit slowly, as wear.
A company reports record profit, but customers pay later and later. What do you check? | Operating cash flow. If it does not follow the profit, the sales are still promises.
```

## Keep this
| Term | Arabic | Meaning | Stand |
| --- | --- | --- | --- |
| Operating cash flow | التدفق النقدي التشغيلي | Net profit + depreciation ± changes in stock and unpaid bills | 40 |
| Capital expenditure | الإنفاق الرأسمالي | Money for things used for years | 5 |
| Free cash flow | التدفق النقدي الحر | Operating cash flow − capital expenditure | 35 |
| Free cash flow margin | هامش التدفق النقدي الحر | Free cash flow / revenue | 35% |
| Dividend | توزيعات الأرباح | Profit paid out to the owners | 20, or 2 per share |

# Tab: Owns and owes

## The big idea
Put everything the stand has on a table: cash, lemons, equipment. Now give your uncle what you owe him. What is still on the table is yours.

```drawing
What is left on the table is yours | Assets are always equal to debts plus the owners' part.
step | Everything the stand has: cash 50, stock 15 and equipment 145. Together 210.
step | Your uncle lent you 150. That part belongs to him.
step | The rest, 60, is the owners' part. It is called equity.
<svg viewBox="0 0 700 320">
  <text class="strong" x="250" y="34">What it has: 210</text>
  <rect class="box blue" x="180" y="50" width="140" height="58" rx="5"/><text class="strong" x="250" y="84">50</text><text class="end" x="166" y="84">Cash</text>
  <rect class="box blue" x="180" y="108" width="140" height="24" rx="4"/><text class="strong" x="250" y="126">15</text><text class="end" x="166" y="126">Stock</text>
  <rect class="box blue" x="180" y="132" width="140" height="160" rx="5"/><text class="strong" x="250" y="217">145</text><text class="end" x="166" y="217">Equipment</text>
  <g data-step="2"><text class="strong" x="450" y="34">Who it belongs to</text><rect class="box warm" x="380" y="50" width="140" height="173" rx="5"/><text class="strong" x="450" y="142">150</text><text class="start" x="534" y="142">Your uncle</text></g>
  <g data-step="3"><rect class="box accent" x="380" y="223" width="140" height="69" rx="5"/><text class="strong" x="450" y="263">60</text><text class="start" x="534" y="263">You: equity</text></g>
</svg>
```

## How it works
### How your part grows
At the start of the year your part was 50. Now it is 60. Nothing magical happened: some of the profit stayed in the business.

```flow
Profit that stays | Equity grows because profit was kept, not because you bought something.
Net profit 30 | Earned this year
Dividend 20 | Taken out by the owners
* Kept profit 10 | Stays in the stand
Equity 60 | 50 at the start + 10
```

Buying the cooler did not change your part. It turned 5 of cash into 5 of equipment.

### Debt makes a return look better
**Return on equity** asks how much profit the business makes with the owners' money. Yours is `30 / 60 = 50%`. That sounds brilliant, until you see who paid for most of the stand.

```compare
The same stand with and without the loan | Always look at the debt before you admire a high return on equity.
* With the loan | Your part: 60 | Profit: 30 | Return on equity: 50% | Your uncle paid for most of it
Without a loan | Your part: 210 | Profit: 30 | Return on equity: 14.3% | You paid for everything
```

### A loan is less scary beside a full cash box
**Net debt** is the debt left if all cash were used to pay it back: `150 − 50 = 100`. Two companies with the same loan are not equally risky if one of them has much more cash. Below zero is possible: then the company has more cash than debt.

## In practice
Open the yearly report of any listed company. You now know where to look.

```tree
Three statements, three questions | Every term in this lesson lives in one of them.
Yearly report
  Income statement | What did it earn? Revenue, margins, net profit
  Cash flow statement | How did the cash move? Operating cash, capital expenditure, dividends
  Balance sheet | What does it have and owe? Assets, liabilities, equity
```

Then ask three things. Does the cash follow the profit? Has debt grown faster than sales for several years? Is a high return on equity made with debt?

This year the stand's debt went from 120 to 150, up 25%. Sales also grew by 25%, so the debt did not run ahead.

## Watch out
- **Equity is not cash in the bank.** Most of the stand's 60 sits in equipment.
- **Equity is not the price of the company.** Buyers may pay far more or less. That is [part 2](https://engsulta.github.io/learning-hub/#/trading/valuation).
- **The books show cost minus wear**, not what a buyer would pay today. A famous brand built by the company itself is usually missing.
- **Liabilities are more than loans.** Unpaid bills, wages and taxes count too.

## Check yourself
```quiz
You buy a mixer for 5 in cash. What happens to equity? | Nothing. Cash falls by 5 and equipment rises by 5. What you have in total and what you owe are unchanged.
The owners take the full profit of 30 instead of 20. What is equity at the end? | 50, the same as at the start. No profit was kept.
A company doubles its return on equity in one year. Which number do you check before you are impressed? | Its debt. Replacing the owners' money with loans lifts the return without a better business.
Two companies each owe 150. Why can one be safer? | It may hold much more cash. Compare net debt, not only debt.
```

## Keep this
| Term | Arabic | Meaning | Stand |
| --- | --- | --- | --- |
| Assets | الأصول | Everything it has that is worth something | 210 |
| Liabilities | الالتزامات | Everything it owes to others | 150 |
| Equity | حقوق الملكية | Assets − liabilities | 60 |
| Kept profit | الأرباح المحتجزة | Net profit − dividends | 10 |
| Debt growth | نمو الدين | Debt now / last year − 1 | 25% |
| Net debt | صافي الدين | Debt − cash | 100 |

Next: [what a share of this stand is worth](https://engsulta.github.io/learning-hub/#/trading/valuation).
