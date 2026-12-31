# Why good companies fall too: rates, inflation and crashes
Summary: Interest rates and inflation reach every share, even when the company did nothing wrong. Ask which kind of crash it is, and treat warning signs as questions, never as a date.
Source: My study notes on the economy, compared with FRED, Federal Reserve, New York Fed, CBOT and SEC data on 26 December 2026. S&P 500 figures before 2017 come from secondary sites that agree
Kind: note
Learned: 2026-12-26
Level: Intermediate
Tags: trading, economy, interest rates, bonds, inflation, recession, yield curve
Series: Trading foundations
Part: 3
Tab: Interest rates

## The big idea
A bond is a promise note. The lemonade stand borrows 100 dollars from your uncle for ten years, pays him 5 every year, and gives the 100 back at the end. The 5 never changes. So how can the note's price change?

Because others compare it. One year later, nine years are left. What would someone pay for your uncle's note today?

```drawing
A seesaw between rates and old bonds | When new bonds pay less, everyone wants the old one.
step | New notes also pay 5. Your uncle's note is worth 100.
step | New notes pay only 2. Everyone wants his, so its price rises to 124.49.
step | New notes pay 8. Nobody wants his 5, so its price falls to 81.26.
<svg viewBox="0 0 700 320">
  <path class="box" d="M350 178L390 280H310Z"/>
  <g data-only="1"><path class="line accent" d="M130 170H570"/><circle class="dot" cx="130" cy="170" r="9"/><circle class="dot blue" cx="570" cy="170" r="9"/><text class="strong" x="130" y="144">Old bond: 100</text><text class="strong" x="570" y="144">New rate: 5%</text></g>
  <g data-only="2"><path class="line accent" d="M130 90L570 250"/><circle class="dot" cx="130" cy="90" r="9"/><circle class="dot blue" cx="570" cy="250" r="9"/><text class="strong" x="130" y="64">Old bond: 124.49</text><text class="strong" x="570" y="224">New rate: 2%</text></g>
  <g data-only="3"><path class="line warm" d="M130 250L570 90"/><circle class="dot warm" cx="130" cy="250" r="9"/><circle class="dot blue" cx="570" cy="90" r="9"/><text class="strong" x="130" y="224">Old bond: 81.26</text><text class="strong" x="570" y="64">New rate: 8%</text></g>
  <text class="sub" x="350" y="304">A note over 100 that pays 5 a year, with nine years left</text>
</svg>
```

## How it works
### Long bonds swing more
If the note ends in two years, waiting for your 100 is easy. If it ends in twenty, you are stuck with the old rate for a long time. **Duration** measures how strongly a bond's price reacts to rates.

```drawing
Three notes that all pay 5 | The longer the note, the bigger the swing in both directions.
step | Rates fall to 2%. All three notes gain, and the 20-year note gains most.
step | Rates rise to 8% instead. The 20-year note loses almost 30%.
<svg viewBox="0 0 720 340">
  <path class="line dashed" d="M110 170H690"/><text class="end" x="98" y="175">100</text>
  <text x="200" y="332">2 years</text><text x="400" y="332">9 years</text><text x="600" y="332">20 years</text>
  <rect class="box accent" x="140" y="155" width="56" height="15"/><text class="strong" x="168" y="146">105.82</text>
  <rect class="box accent" x="340" y="109" width="56" height="61"/><text class="strong" x="368" y="99">124.49</text>
  <rect class="box accent" x="540" y="47" width="56" height="123"/><text class="strong" x="568" y="37">149.05</text>
  <g data-step="2"><rect class="box warm" x="204" y="170" width="56" height="13"/><text class="strong" x="232" y="203">94.65</text>
  <rect class="box warm" x="404" y="170" width="56" height="47"/><text class="strong" x="432" y="237">81.26</text>
  <rect class="box warm" x="604" y="170" width="56" height="74"/><text class="strong" x="632" y="264">70.55</text></g>
  <text class="sub start" x="110" y="300">left bars: rates at 2%</text><g data-step="2"><text class="sub start" x="260" y="300">right bars: rates at 8%</text></g>
</svg>
```

So "bonds are safe" is only half true. Short ones barely move. Long ones can fall like shares.

### From one overnight rate to your share
The US central bank, the Fed, steers one rate: what banks charge each other overnight. It does not set the ten-year rate or a mortgage. But it pulls on almost everything.

```flow
How a rate rise reaches a share | It hits twice: once through profit, once through value.
The Fed raises rates | Overnight money costs more
Loans get expensive | At 5% on 150, the stand's profit falls from 30 to 22.50
People ask for more return | A safe bond now pays well
* The share is worth less | Less profit, and a higher discount rate
```

### Read what the market expects
**Fed funds futures** are bets on the Fed rate in a certain month. Read them backwards: 100 minus the price. A price of 96 means people expect `100 − 96 = 4%`. When the price goes *up*, people expect a *lower* rate.

## In practice
This is the whole calculation behind the seesaw. Try your own numbers.

```python bond.py
def price(rate, years, interest=5, amount=100):
    payments = sum(interest / (1 + rate) ** y for y in range(1, years + 1))
    return payments + amount / (1 + rate) ** years

for years in (2, 9, 20):
    print(f"{years:>2} years: {price(0.02, years):6.2f} at 2%, {price(0.08, years):6.2f} at 8%")
```

```text Output
 2 years: 105.82 at 2%,  94.65 at 8%
 9 years: 124.49 at 2%,  81.26 at 8%
20 years: 149.05 at 2%,  70.55 at 8%
```

It is the same present value as in [part 2](https://engsulta.github.io/learning-hub/#/trading/valuation): future money, brought back to today.

## Watch out
- **Fixed interest is not a fixed price.** If you sell before the end, you can lose money.
- **Ask why the ten-year yield rises.** Slowly, with a growing economy, is fine. A jump because of inflation is not.
- **Be careful with rounded promises.** One guide I read said 10,000 dollars in ten-year bonds "may become 11,500" after a cut to 2%. After one year, that example gives about 12,449.

## Check yourself
```quiz
You hold a bond to the end and rates double on the way. What did you lose? | None of the promised payments, if the borrower pays. But you were stuck with the old rate while new bonds paid more, and selling early would have cost you.
You expect rates to rise soon. Which swings less, a 2-year or a 20-year bond? | The 2-year bond. At 8% it falls to 94.65, the 20-year one to 70.55.
Fed funds futures jump from 95 to 96. Are people expecting a rise or a cut? | A cut. The expected rate went from 5% to 4%.
A company has no debt at all. Can a rate rise still hurt its share? | Yes. People ask for a higher return, so its future cash is worth less today. Its customers may also spend less.
```

## Keep this
| Term | Arabic | Meaning |
| --- | --- | --- |
| Fed funds rate | سعر الفائدة الفيدرالي | What banks charge each other overnight, steered by the Fed |
| Bond | السند | A loan you can buy and sell, with fixed interest and an end date |
| Bond price and yield | سعر السند وعائده | Rates down, old bonds up. Rates up, old bonds down |
| Duration | المدة | How strongly a bond's price reacts to rates |
| Treasury yields, 2 and 10 years | عائد السندات الأمريكية | What the US government pays. The 2-year follows Fed expectations, the 10-year is the base for mortgages and shares |
| Fed funds futures | العقود الآجلة للفائدة | Expected Fed rate = 100 − price |

On charts, TLT holds US government bonds of 20 years and more, and IEI those of 3 to 7 years.

# Tab: Two crashes

## The big idea
In one crash, nobody comes to the stand. In the other, people come, but lemons cost a fortune. Both times shares fall. What helps is almost the opposite.

```drawing
Same fall, two causes | The cause decides what the Fed does, and that decides what bonds do.
step | Shares fall a lot. Before you ask what to do, ask why.
step | People buy less: a recession. Inflation is low, so the Fed can help. It cuts rates, and government bonds usually rise.
step | Prices rise too fast: inflation. The Fed must fight prices, so it raises rates. Government bonds usually fall together with shares.
<svg viewBox="0 0 740 300">
  <rect class="box" x="16" y="115" width="130" height="70" rx="10"/><text class="strong" x="81" y="156">Shares fall</text>
  <g data-step="2"><path class="line blue arrow" d="M150 135C185 135 180 70 212 70"/><rect class="box blue" x="218" y="34" width="150" height="72" rx="10"/><text class="strong" x="293" y="66">Recession</text><text class="sub" x="293" y="87">people buy less</text>
  <path class="line blue arrow" d="M372 70H402"/><rect class="box blue" x="408" y="34" width="140" height="72" rx="10"/><text class="strong" x="478" y="76">Fed cuts rates</text>
  <path class="line accent arrow" d="M552 70H582"/><rect class="box accent" x="588" y="34" width="136" height="72" rx="10"/><text class="strong" x="656" y="66">Bonds rise</text><text class="sub" x="656" y="87">usually</text></g>
  <g data-step="3"><path class="line warm arrow" d="M150 165C185 165 180 230 212 230"/><rect class="box warm" x="218" y="194" width="150" height="72" rx="10"/><text class="strong" x="293" y="226">Inflation</text><text class="sub" x="293" y="247">costs rise fast</text>
  <path class="line warm arrow" d="M372 230H402"/><rect class="box warm" x="408" y="194" width="140" height="72" rx="10"/><text class="strong" x="478" y="236">Fed raises rates</text>
  <path class="line warm arrow" d="M552 230H582"/><rect class="box warm" x="588" y="194" width="136" height="72" rx="10"/><text class="strong" x="656" y="226">Bonds fall</text><text class="sub" x="656" y="247">usually</text></g>
</svg>
```

## How it works
### The stand in both crashes
The two crashes hurt different lines of the notebook.

| | Normal | Recession: 30% fewer cups | Inflation: ingredients +20% |
| --- | --- | --- | --- |
| Sales | 100 | 70 | 100 |
| Ingredients | 50 | 35 | 60 |
| Wear and rent | 20 | 20 | 20 |
| **Profit** | **30** | **15** | **20** |

In the inflation crash your uncle also asks for more interest. If the stand can raise its price by 10% and keep its customers, the profit is back at 30.

### What usually happens to everything else
```compare
Two kinds of crash | A safe haven in one crash can fail in the other.
* Recession crash | The Fed cuts rates | Government bonds usually rise | Commodities usually fall | Gold often rises | 2000–2002, 2007–2009, 2020
Inflation crash | The Fed raises rates | Government bonds usually fall | Commodities often rise | Gold is mixed | 1973–1974, 2022
```

**Commodities** are raw materials such as oil, metals and grain. In an inflation crash they are often the reason for it. In a recession the demand for them disappears.

### Five real falls
```drawing
How far the S&P 500 fell | The size of the fall does not tell you whether bonds will help.
<svg viewBox="0 0 740 310">
  <text class="end" x="150" y="47">1990</text><rect class="box warm" x="164" y="24" width="100" height="36" rx="5"/><text class="strong" x="214" y="48">−19.9%</text><text class="start sub" x="274" y="47">Bonds: no help at first</text>
  <text class="end" x="150" y="105">Dot-com</text><rect class="box warm" x="164" y="82" width="246" height="36" rx="5"/><text class="strong" x="287" y="106">−49.1%</text><text class="start sub" x="420" y="105">Bonds helped</text>
  <text class="end" x="150" y="163">Financial crisis</text><rect class="box warm" x="164" y="140" width="284" height="36" rx="5"/><text class="strong" x="306" y="164">−56.8%</text><text class="start sub" x="458" y="163">Bonds helped a lot</text>
  <text class="end" x="150" y="221">COVID, 2020</text><rect class="box warm" x="164" y="198" width="170" height="36" rx="5"/><text class="strong" x="249" y="222">−33.9%</text><text class="start sub" x="344" y="221">Bonds helped at first</text>
  <text class="end" x="150" y="279">Inflation, 2022</text><rect class="box warm" x="164" y="256" width="127" height="36" rx="5"/><text class="strong" x="227" y="280">−25.4%</text><text class="start sub" x="301" y="279">Bonds failed: they fell together with shares</text>
</svg>
```

In 2022 the ten-year yield rose from 1.52% to 4.25%. Rates up, bonds down: the seesaw from the first tab. In the financial crisis it fell from 5.26% to 2.08%, and bonds rose.

## In practice
When you read "markets crash", go through these questions in order.

```decision
Which crash is this? | Look at inflation first, because it decides whether the Fed can help.
Is inflation far above the Fed's 2% goal and not falling?
No | Look for a recession: jobs, spending, company profits. Rate cuts can help.
Yes | An inflation crash is possible. Do not count on bonds to balance your shares.
```

## Watch out
- **Help takes time.** After the Fed began to cut in 2001 and 2007, shares fell for many more months.
- **No haven works every time.** That includes gold.
- **"Usually" is not "always".** In 1990 bond yields first rose while shares fell, after an oil shock.
- **A crash can change its face.** An inflation problem can end in a recession.

## Check yourself
```quiz
Shares fall 20% and the Fed raises rates in the same month. Which crash does this look like? | An inflation crash. In a recession with low inflation, the Fed would cut.
Why did government bonds help in 2008 but not in 2022? | In 2008 rates fell, so old bonds gained. In 2022 rates rose to fight inflation, so old bonds lost.
Which stand suffers less in an inflation crash: one with loyal customers or one beside ten equal stands? | The one with loyal customers. It can raise its price without losing them.
The Fed makes its first cut. Is the fall over? | Not necessarily. In 2001 and 2007 shares fell for many more months. A cut can also mean trouble has started.
```

## Keep this
| Term | Arabic | Meaning |
| --- | --- | --- |
| Recession crash | سوق هابطة بسبب الركود | People and companies spend less. The Fed can cut rates |
| Inflation crash | سوق هابطة بسبب التضخم | Prices rise too fast. The Fed raises rates |
| Safe haven | الملاذ الآمن | Something people buy when they are afraid |
| Commodities | السلع الأولية | Raw materials: oil, gas, metals, grain |

| Crash | S&P 500 high | S&P 500 low | What went wrong |
| --- | --- | --- | --- |
| 1990 | 16 Jul 1990 | 11 Oct 1990 | Oil shock after Iraq invaded Kuwait, weak banks |
| Dot-com | 24 Mar 2000 | 9 Oct 2002 | Prices far above any profit |
| Financial crisis | 9 Oct 2007 | 9 Mar 2009 | Bad home loans, banks failed |
| COVID | 19 Feb 2020 | 23 Mar 2020 | The world closed |
| Inflation 2022 | 3 Jan 2022 | 12 Oct 2022 | Supply problems, war in Ukraine, fast inflation |

# Tab: Warning signs

## The big idea
Your uncle normally asks for more interest on a ten-year loan than on a two-year loan. One day he asks for more on the *short* one. He is worried about the near future.

The market does this too. The **yield curve** is the ten-year yield minus the two-year yield. Below zero it is called inverted, and a recession has often followed. So is it a crash alarm? Look at when the lamp came on.

```drawing
When did the lamp come on? | It came on 21 months before one market high, and 3 months after another.
step | The line on the right is the day the S&P 500 stood at its high, just before each fall.
step | Before the financial crisis, the curve went below zero 21 months earlier. Before 1990 it was 19 months.
step | Before COVID it was 6 months, before the dot-com crash less than 2.
step | In 2022 the lamp came on 3 months after the high. The fall had already begun.
<svg viewBox="0 0 740 340">
  <path class="line accent" d="M610 40V300"/><text class="strong" x="610" y="26">Market high</text>
  <text class="end" x="136" y="75">Financial crisis</text><text class="end" x="136" y="125">1990</text><text class="end" x="136" y="175">COVID</text><text class="end" x="136" y="225">Dot-com</text><text class="end" x="136" y="275">2022</text>
  <g data-step="2"><path class="line" d="M182 70H610"/><circle class="dot warm" cx="182" cy="70" r="9"/><text x="396" y="60">21 months before</text>
  <path class="line" d="M228 120H610"/><circle class="dot warm" cx="228" cy="120" r="9"/><text x="419" y="110">19 months before</text></g>
  <g data-step="3"><path class="line" d="M494 170H610"/><circle class="dot warm" cx="494" cy="170" r="9"/><text class="end" x="474" y="175">6 months before</text>
  <path class="line" d="M576 220H610"/><circle class="dot warm" cx="576" cy="220" r="9"/><text class="end" x="556" y="225">under 2 months before</text></g>
  <g data-step="4"><path class="line warm" d="M610 270H668"/><circle class="dot warm" cx="668" cy="270" r="9"/><text class="end" x="594" y="275">3 months after</text></g>
  <circle class="dot warm" cx="160" cy="322" r="7"/><text class="sub start" x="176" y="327">First day the 10-year yield was below the 2-year yield</text>
</svg>
```

Dark clouds often come before rain. They do not tell you at what time to open the umbrella. One red lamp means "look closer", not "jump out of the car".

## How it works
### Why bad news feeds itself
```cycle
A slowdown that pushes itself | Jobs are watched so closely because they keep this circle turning.
People worry about jobs
They spend less
Companies earn less
* Companies let people go
```

The **Sahm rule** watches this circle. It compares the average unemployment rate of the last three months with its lowest three-month average of the past year. Half a point higher is a warning. **Consumer sentiment** asks people directly how they feel, but people often say they are worried and spend anyway.

### Follow the money
**Inflation** decides whether the Fed can help shares or has to hurt them. The Fed also has a second tool.

```compare
The Fed's balance sheet | More money in the system often helps prices, but it is a tendency and not a law.
Quantitative easing (QE) | The Fed buys bonds | Money goes into the system
Quantitative tightening (QT) | The Fed lets bonds run off | Money leaves the system
```

**Reverse repo** is a place at the Fed where big cash holders, mostly money market funds, park money overnight. A fast fall is no crash signal by itself: the money may simply have moved.

### Follow the price
A **moving average cross** happens when the average price of recent days crosses the average of a longer time, most often 50 and 200 days. Up is called a golden cross, down a death cross. It is always late, and in a sideways market it gives false signals.

## In practice
Look at the lamps together, once in a while. The codes work on TradingView, and the ones starting with FRED also on the [FRED website](https://fred.stlouisfed.org/).

| Lamp | Code | Calm | Look closer |
| --- | --- | --- | --- |
| Fed rate | FRED:FEDFUNDS | Stable or slowly falling | Fast rises, or panic cuts |
| Fed futures | CBOT:ZQ1! | Little change | Sharp jump: fast cuts expected |
| 10-year yield | TVC:US10Y | Slow moves | Sudden jump |
| 2-year yield | TVC:US02Y | Below the 10-year | Above the 10-year |
| Yield curve | FRED:T10Y2Y | Above zero | Below zero, then back above |
| Long bonds | NASDAQ:TLT | Quiet | Strong rise: fear |
| Medium bonds | NASDAQ:IEI | Quiet | Moderate rise |
| Inflation | FRED:PCEPILFE, FRED:CPIAUCSL | Near 2% a year | Clearly higher and not falling |
| Fed balance sheet | FRED:WALCL | Stable or growing | Shrinking fast |
| Reverse repo | FRED:RRPONTSYD | – | Fast fall |
| Unemployment | FRED:UNRATE | Low and flat | Up half a point |
| Sentiment | FRED:UMCSENT | Rising | Falling fast |

The inflation series are index levels, so look at the yearly change.

## Watch out
- **A warning can come far too early.** Shares reached new highs after the curve went below zero in 2000, 2006 and 2019. In 2019 they rose another 18%.
- **"The real fall starts when the curve is back above zero" is wrong.** In 2000 the Nasdaq had already lost 49% while the curve was still below zero. In 2022 the whole fall came first.
- **A warning can fail.** The Sahm rule reached 0.57 in August 2024, and no recession had been declared by April 2026. The curve turned positive in September 2024. The S&P 500 then lost 18.9% from February to April 2025 and recovered. On 23 December 2026 it was 36% higher than on 6 September 2024.
- **Five crashes are far too few for a rule.**

> Your uncle looks worried. It may rain tomorrow, in a year, or not at all. Do not close the stand because of his face. Keep some cash, no big loan, and lemons for a few days.

## Check yourself
```quiz
The yield curve goes below zero today. A friend wants to sell everything tomorrow. What does history say? | It gives no date. The lamp came on anywhere from 21 months before a high to 3 months after one, and shares often rose in between.
Unemployment rises from a low of 3.5% to 4.1%, both three-month averages within one year. What does the Sahm rule say? | It gives a warning, because the rise is 0.6 points. It is not proof: in 2024 it reached 0.57 and no recession had been declared by April 2026.
Why is a moving average cross always late? | An average contains old prices. The price must move for a while before the average follows.
Consumer sentiment falls sharply. What do you check before you believe a slowdown is coming? | What people do: spending and jobs. Many say they are worried and spend anyway.
```

## Keep this
| Term | Arabic | Meaning |
| --- | --- | --- |
| Inflation | التضخم | Prices rise, so the same money buys less. The Fed's 2% goal uses PCE, not CPI. "Core" leaves out food and energy |
| Yield curve | منحنى العائد | 10-year yield − 2-year yield |
| QE and QT | التيسير الكمي والتشديد الكمي | The Fed puts money into the system, or takes it out |
| Reverse repo | إعادة الشراء العكسي | Where big cash holders park money at the Fed overnight |
| Unemployment and the Sahm rule | معدل البطالة وقاعدة سام | Warning when the 3-month average is 0.50 or more above its low of the past year |
| Consumer sentiment | ثقة المستهلك | Monthly survey about money and jobs |
| Moving average cross | تقاطع المتوسطات المتحركة | A short average crosses a long one |

| Crash | Curve first below zero | Above zero again after | S&P 500 high |
| --- | --- | --- | --- |
| 1990 | 13 Dec 1988 | 29 Mar 1990 | 16 Jul 1990 |
| Dot-com | 2 Feb 2000 | 28 Dec 2000 | 24 Mar 2000 |
| Financial crisis | 27 Dec 2005 | 5 Jun 2007 | 9 Oct 2007 |
| COVID | 27 Aug 2019 | 29 Aug 2019 | 19 Feb 2020 |
| Inflation 2022 | 1 Apr 2022 | 5 Sep 2024 | 3 Jan 2022 |

The curve crossed zero more than once in some cases. The table shows the first and the last day below zero.
