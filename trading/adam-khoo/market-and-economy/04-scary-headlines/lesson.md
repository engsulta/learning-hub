# Which scary headline matters?
Summary: War, debt, tariffs, recession: every year brings a new reason to sell. Ask one thing: will the companies I own earn less because of it, and for how long? Most headlines fail that test. A few do not.
Source: Adam Khoo's public videos [US Debt Time Bomb?](https://youtu.be/r103gwT0aeg), [Tariffs Hit Stock Markets!](https://youtu.be/qKGPbK00JMY), [US Recession is Here?](https://youtu.be/vUEpTd2EeQA) and [Yield Curve Inversion!](https://youtu.be/iyBcrqB4TOY), read as transcripts. What the market did afterwards is my own check with S&P 500 closing prices (Yahoo Finance) and recession dates (FRED)
Kind: video
Learned: 2026-12-31
Level: Intermediate
Tags: trading, Adam Khoo, news, recession, tariffs, national debt, GDP, war, pricing power
Series: Adam Khoo: Market and economy
Part: 4

## The big idea
Your street has a lemonade stand and a newspaper. The newspaper writes: "City in debt!", "War far away!", "Tax on lemons!". All three sound terrible. Only the third one changes what a cup costs.

News is written to be read, not to help you decide. So send every headline through the same filter.

```drawing
Three headlines, one filter | A headline reaches your shares only through profits.
step | Three headlines arrive. All of them are equally loud.
step | The filter asks: will my companies sell less, pay more, or lose customers?
step | Two stop here. One goes through, and only for companies that must pay the tax.
<svg viewBox="0 0 740 300">
  <rect class="box" x="30" y="40" width="170" height="50" rx="8"/><text class="strong" x="115" y="70">City in debt</text>
  <rect class="box" x="30" y="125" width="170" height="50" rx="8"/><text class="strong" x="115" y="155">War far away</text>
  <rect class="box warm" x="30" y="210" width="170" height="50" rx="8"/><text class="strong" x="115" y="240">Tax on lemons</text>
  <g data-step="2"><rect class="box blue" x="292" y="30" width="166" height="240" rx="10"/><text class="strong" x="375" y="135">Does it change</text><text class="strong" x="375" y="157">what my</text><text class="strong" x="375" y="179">company earns?</text></g>
  <g data-step="3"><path class="line dashed" d="M204 65H284"/><path class="line dashed" d="M204 150H284"/><path class="line warm arrow" d="M204 235H286"/><path class="line warm arrow" d="M462 235H514"/><rect class="box warm" x="520" y="205" width="200" height="60" rx="8"/><text class="strong" x="620" y="232">Look at profit,</text><text class="strong" x="620" y="252">company by company</text></g>
</svg>
```

## How it works
### What happened after ten famous scares
I took the last close before each event, or the day itself, and looked one year ahead.

| Headline | Lowest point within a year | One year later | US recession around it? |
| --- | --- | --- | --- |
| Oil war, October 1973 | −43% | −43% | Yes |
| Iraq invades Kuwait, August 1990 | −17% | +9% | Yes |
| Attacks of 11 September 2001 | −27% | −18% | Yes |
| US loses its top credit rating, August 2011 | −8% | +16% | No |
| Russia invades Ukraine, February 2022 | −15% | −6% | No, but fast inflation |
| Yield curve below zero, April 2022 | −21% | −10% | No, but fast inflation |
| Second credit rating cut, August 2023 | −10% | +19% | No |
| War in Gaza, October 2023 | −4% | +33% | No |
| New US tariffs, April 2025 | −12% | +17% | No |
| US economy shrinks, April 2025 | 0% | +30% | No |

```compare
What separates the two groups? | Not how frightening the news was, but whether the economy was already in trouble.
* Fell and came back | Profits kept growing | Fear was the only thing that changed | 2011, 2023, 2025
Fell and stayed low | Recession or fast inflation | Profits or rates changed for real | 1973, 2001, 2022
```

> **Teacher's note.** Adam often says that falls caused by war are short. That is true for most, but 1973 is the big exception: the war made oil scarce, oil made everything expensive, and the market lost 43% in a year. A war matters when it changes prices and profits, not when it fills the news.

### Government debt is not company debt
In October 2024 the US owed 35 trillion dollars, about 120% of what the country produces in a year. Adam's answer has two parts ([1:32](https://youtu.be/r103gwT0aeg?t=92)):

1. You own companies, not the government. Many of his companies have more cash than debt.
2. Compare the interest with the income, as you would for a company. Interest took 32% of the tax income, against 45 to 50% in the 1980s, when shares did very well.

A country that prints its own money can always pay. It can still hurt you in a quieter way:

```flow
How government debt could reach you | Not through a default, but through rates and prices.
People trust the bonds less | They want more interest
Long-term rates rise | Loans get more expensive
* Companies with debt suffer | Builders, car makers, small firms
Money loses value | If the state prints to pay
```

So the headline comes back to a question you already know: who lives on loans?

### Tariffs: who really pays?
A tariff is a tax on goods from abroad. The shop that imports pays it, not the foreign country. Then it has three choices:

| | Before | Swallow it | Pass it on |
| --- | --- | --- | --- |
| Buys for | 100 | 100 | 100 |
| Tariff of 10% | 0 | 10 | 10 |
| Sells for | 130 | 130 | 140 |
| **Profit per piece** | **30** | **20** | **30, but fewer people buy** |

The third choice is to share the pain. Which one works depends on **pricing power**, the moat question from [module 1](https://engsulta.github.io/learning-hub/#/trading/adam-khoo/fundamental-analysis/03-moat-and-returns). Adam expects shops, car makers and producers of computers to suffer most ([6:41](https://youtu.be/qKGPbK00JMY?t=401)).

## In practice
### "The economy is shrinking!"
In April 2025 the first number for the US economy was −0.3%, and the papers wrote about recession. Adam looked inside the number ([1:41](https://youtu.be/vUEpTd2EeQA?t=101)). You can copy the way he did it.

GDP adds up what a country makes. Because it counts everything people and companies buy, the part made abroad must be taken out again.

```drawing
A lemon press from abroad | The import does not make the country poorer. It only has to cancel out.
step | A shop buys a press for 10 from abroad. Purchases go up by 10.
step | It was made abroad, so GDP takes 10 away again. Together: zero. That is correct.
step | Before the tariffs, everyone imported early. The minus was counted at once, a part of the plus was not found yet. The first number looked worse than the economy.
<svg viewBox="0 0 740 290">
  <path class="line" d="M40 150H700"/>
  <rect class="box accent" x="80" y="70" width="110" height="80" rx="4"/><text class="strong" x="135" y="116">+10</text><text x="135" y="54">Bought</text>
  <g data-step="2"><rect class="box warm" x="210" y="150" width="110" height="80" rx="4"/><text class="strong" x="265" y="196">−10</text><text x="265" y="254">Made abroad</text><text class="strong" x="200" y="280">Result: 0</text></g>
  <g data-step="3"><rect class="box accent" x="430" y="102" width="110" height="48" rx="4"/><text class="strong" x="485" y="132">+6</text><text x="485" y="86">Counted so far</text><rect class="box warm" x="560" y="150" width="110" height="80" rx="4"/><text class="strong" x="615" y="196">−10</text><text x="615" y="254">Made abroad</text><text class="strong" x="550" y="280">Result: −4, for now</text></g>
</svg>
```

What people spent and what companies invested was still growing. A year later the index was 30% higher.

> **Teacher's note.** Adam says that imports are negative for GDP. Many people do, but it is a shortcut. An import is subtracted only because it was added somewhere else before. His numbers also do not add up in the video: he says imports took away 5 points, yet without them growth would be 3%, not about 4.7%. The direction of his argument is right.

### Your own filter
```decision
Will the companies I own earn less because of this? | Answer it for each company, not for "the market".
Can I name the line that changes: sales, costs, interest, or customers?
No | It is noise for you. Close the app.
Yes, for some months | Hold. Check the next quarterly report.
Yes, and it does not end | Go back to the three cases in module 1, lesson 5.
```

Try it on last week's loudest headline. Write down the company, the line, and how long. Most people cannot fill in the second field.

### And the famous alarm, the yield curve?
In April 2022 Adam counted eight times since 1978 that the curve went below zero, and six recessions afterwards ([5:24](https://youtu.be/iyBcrqB4TOY?t=324)). He warned that eight cases are few, and that a dip of some hours means nothing. He was right to be careful: the curve went below zero again in July 2022 and stayed there for about two years, and no recession has been declared since. The details are in [Trading foundations, part 3](https://engsulta.github.io/learning-hub/#/trading/economy-and-markets).

## Watch out
- **"It is only noise" can become a habit.** 1973 and 2001 were not noise. The filter must be able to say yes.
- **The market looks ahead.** Shares fall before the bad report and rise before the good one. Waiting for good news usually means buying late.
- **"Do the opposite of the experts" is no method either.** Adam jokes about it, but experts are not reliably wrong. They are just not reliably right.
- **Recessions are announced late.** The official date often comes many months after the start.

## Check yourself
```quiz
A tariff of 25% hits shoes from abroad. Which shoe seller suffers less: a famous brand or a discount shop? | The famous brand, if its customers accept a higher price. The discount shop loses customers when it raises prices.
The government's credit rating is cut. Your company has no debt and sells software. What changes? | Very little. It does not borrow. If long-term rates rise, its value may dip, but its business is the same.
GDP was −0.3% and imports jumped by 40% in the same quarter. What do you check? | Whether people and companies still spend more. A sudden jump in imports can distort the first number.
Why did the oil war of 1973 hurt shares for so long, while many other wars did not? | It changed something real: oil became scarce, prices and rates rose, and a recession followed. Profits were hit, not only the mood.
```

## Keep this
| Headline | Real question |
| --- | --- |
| War | Does it make energy or goods scarce? |
| Government debt | Do long-term rates rise, and who has loans? |
| Tariffs | Who imports, and can they raise prices? |
| Recession | Which companies sell things people can postpone? |
| Economy shrinks | What is inside the number? |

| Term | Meaning |
| --- | --- |
| GDP | Everything a country produces in a period |
| Recession | A broad decline of the economy. Two shrinking quarters are a rule of thumb |
| Tariff | A tax on imported goods, paid by the importer |
| Pricing power | Raising prices without losing customers |

**The filter:** which line of which company, and for how long?
