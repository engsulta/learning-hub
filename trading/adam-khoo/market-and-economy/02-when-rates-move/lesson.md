# Who gets hurt when interest rates move?
Summary: Rates hit a share twice, through its debt and through the value of its future profit. Before you worry about the number, ask two questions: why does it move, and does my company need borrowed money?
Source: Adam Khoo's public videos [Will Rising Long Term Rates Crash Stocks?](https://youtu.be/t9P3BKPndnI), [Fed Cutting Rates: Crash or Boom?](https://youtu.be/F0ptF3aw3QA) and [Fed Cuts Rates 0.5%](https://youtu.be/WzsEPo2s7kY), read as transcripts. I tested his claims with data from FRED and Yahoo Finance up to December 2026
Kind: video
Learned: 2026-12-31
Level: Intermediate
Tags: trading, Adam Khoo, interest rates, Fed, treasury yield, rate cuts, discount rate, sectors
Series: Adam Khoo: Market and economy
Part: 2

## The big idea
Think of the economy as a car. Too fast, and the engine overheats: that is inflation. Too slow, and it stalls: that is a recession. The central bank has the pedals. Raising rates is the brake, cutting them is the gas ([3:08](https://youtu.be/F0ptF3aw3QA?t=188)).

The brake does not hurt everyone equally. In business it hurts the one with the most debt.

```drawing
The same rate rise, two companies | Both earn 100 before interest. Only one of them lives on loans.
step | At a rate of 4%, the company with a loan of 100 pays 4. The one with a loan of 1,000 pays 40.
step | The rate climbs to 7% and the loans are renewed. The first profit falls from 96 to 93. Nobody notices.
step | The second falls from 60 to 30. Half of the profit is gone, although it did nothing wrong.
<svg viewBox="0 0 740 300">
  <path class="line" d="M40 230H700"/>
  <text class="strong" x="195" y="30">Small loan: 100</text><text class="strong" x="545" y="30">Big loan: 1,000</text>
  <rect class="box accent" x="90" y="60" width="90" height="170" rx="4"/><text class="strong" x="135" y="150">96</text><text x="135" y="256">at 4%</text>
  <rect class="box accent" x="440" y="124" width="90" height="106" rx="4"/><text class="strong" x="485" y="182">60</text><text x="485" y="256">at 4%</text>
  <g data-step="2"><rect class="box blue" x="210" y="65" width="90" height="165" rx="4"/><text class="strong" x="255" y="152">93</text><text x="255" y="256">at 7%</text></g>
  <g data-step="3"><rect class="box warm" x="560" y="177" width="90" height="53" rx="4"/><text class="strong" x="605" y="209">30</text><text x="605" y="256">at 7%</text></g>
  <text class="sub" x="370" y="286">Profit after interest. Invented numbers, taxes left out.</text>
</svg>
```

## How it works
### The second hit: money that comes later
A share is worth its future cash in today's money ([lesson 4 of module 1](https://engsulta.github.io/learning-hub/#/trading/adam-khoo/fundamental-analysis/04-intrinsic-value)). When safe bonds pay more, people demand more from shares too, and distant cash loses the most.

| Company | Its cash | Worth at 8% | Worth at 10% | Loss |
| --- | --- | --- | --- | --- |
| Earns today | 10 a year for 20 years | 98 | 85 | −13% |
| Earns later | Nothing for 10 years, then 40 a year for 10 years | 124 | 95 | −24% |

That is why young companies without profit fall hardest when rates rise, even without any debt.

### Who feels it, and how?
This is Adam's sorting from September 2026 ([15:29](https://youtu.be/t9P3BKPndnI?t=929)):

```compare
When long-term rates rise | Debt and distant profits suffer, cash and lending gain.
Usually hurt | Young tech without profit | Property companies and REITs | Utilities | Airlines, telecoms, builders with big loans
Barely touched | Companies with more cash than debt | Steady businesses that earn well today
* Often helped | Insurers: they invest their customers' money at better rates | Banks, if they earn more on loans than they pay savers
```

> **Teacher's note.** "Banks like higher rates" needs care. A bank that bought long bonds cheaply loses money on them when rates jump. In March 2023 this broke Silicon Valley Bank. Check what a bank owns, not only what it lends.

### Two rates, two bosses
```compare
Which rate is in the news? | The Fed moves the first one. Nobody fully controls the second.
Short-term rate | Set by the Fed | Savings accounts, short loans | 3.88% in November 2026
* Long-term rate, 10 years | Set by buyers and sellers of bonds | Mortgages, company loans, share values | 4.97% in November 2026
```

Is 5% high? It feels high, because in 2020 it was under 1%. The average since 1953 is 5.52%, exactly the number Adam gives ([6:57](https://youtu.be/t9P3BKPndnI?t=417)).

He explains the long rate as inflation plus real growth. In 2026 that fitted well: 3.4 + 1.5 = 4.9. I tested it for every year since 1954. The average gap is more than 2 points, and in 2021 the formula said about 11% while the real yield was 1.4%. Use it as an idea of what pulls on the rate, not as a calculator.

## In practice
### A rising rate: ask why
```decision
The 10-year yield jumps. Is it bad for shares? | The reason matters more than the number.
Are company profits growing faster than the pressure from rates?
Yes, the economy is strong | Shares can rise together with rates.
No, only inflation is rising | Careful. Costs and rates go up, profits do not. 2022 came close to this.
```

The 1980s prove the first case: the 10-year yield averaged 10.6%, and the S&P 500 still gained 12.6% a year before dividends. The 2000s show the opposite: rates of only 4.5% on average, and the index lost 2.7% a year.

### A falling rate: ask why too
Some headlines say "rate cuts are good for shares", others say "shares crash after rate cuts". Adam says both are right, because there are two kinds of cuts ([2:16](https://youtu.be/WzsEPo2s7kY?t=136)). My check agrees:

```drawing
Two years after the first cut | A cut in calm times is fuel. A cut in an emergency is an ambulance.
step | Cuts while the economy kept growing: 1984, 1989, 1995, 1998 and 2024. After two years the market was 20 to 63% higher.
step | Cuts just before a recession: 2001 and 2007. After two years it was about 30% lower. The cut did not cause the fall, it came because of the trouble.
<svg viewBox="0 0 740 320">
  <path class="line" d="M40 190H710"/>
  <rect class="box accent" x="60" y="104" width="62" height="86"/><text class="strong" x="91" y="94">+43%</text><text x="91" y="212">1984</text>
  <rect class="box accent" x="150" y="150" width="62" height="40"/><text class="strong" x="181" y="140">+20%</text><text x="181" y="212">1989</text>
  <rect class="box accent" x="240" y="64" width="62" height="126"/><text class="strong" x="271" y="54">+63%</text><text x="271" y="212">1995</text>
  <rect class="box accent" x="330" y="118" width="62" height="72"/><text class="strong" x="361" y="108">+36%</text><text x="361" y="212">1998</text>
  <rect class="box accent" x="420" y="116" width="62" height="74"/><text class="strong" x="451" y="106">+37%</text><text x="451" y="212">2024</text>
  <g data-step="2"><rect class="box warm" x="550" y="190" width="62" height="62"/><text class="strong" x="581" y="272">−31%</text><text x="581" y="180">2001</text><rect class="box warm" x="640" y="190" width="62" height="60"/><text class="strong" x="671" y="272">−30%</text><text x="671" y="180">2007</text></g>
  <text class="sub start" x="40" y="306">S&amp;P 500 without dividends. 2019 is left out: the pandemic came in between.</text>
</svg>
```

The hard part: on the day of the cut, nobody knows which kind it is. In 1989 a recession came 14 months later.

### Check your own list
Write one line for each company you own:

| Question | Calm | Look closer |
| --- | --- | --- |
| Debt/EBITDA | Below 3 | Above 3 |
| Cash against debt | More cash | Much more debt |
| Profit today | Yes, and steady | Not yet |
| When must loans be renewed? | Spread over many years | A lot in the next two years |

If every line says "look closer", one rate move can hit the whole list at once. That is his main advice: build a mix that survives both directions, instead of guessing the next move ([24:01](https://youtu.be/t9P3BKPndnI?t=1441)).

## Watch out
- **Nobody can forecast rates.** At the start of 2026 people expected three or four cuts. By autumn they were talking about rises.
- **Interest often rises late.** Many companies have fixed loans. The pain comes when they are renewed, one or two years later.
- **Two emergency cuts are not a statistic.** The pattern makes sense, but it rests on very few cases.
- **Do not buy a bad company because "rates will fall".** That is a bet on the weather, not on the shop.

## Check yourself
```quiz
Two companies have no debt. One earns well today, one will earn in ten years. Rates rise. Which falls more? | The second. Its cash lies far away, and a higher discount rate takes the most from distant money.
The Fed cuts by half a point and shares jump. Why should you not relax yet? | You do not know which kind of cut it is. In 2001 and 2007 the cuts came because trouble had already started.
Rates rise from 3% to 5% while profits grow 25%. What would you expect? | Shares can still rise. Stronger profits can outweigh the higher rate. The reason for the rise matters.
A property company has cheap loans that end next year. What happens when rates are higher then? | It must renew them at the new rate. The interest rises and the profit falls, even if its buildings are full.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Fed funds rate | The short-term rate the Fed steers |
| 10-year yield | The long-term rate, made by the bond market |
| Normal cut | Rates come down while the economy grows |
| Emergency cut | Rates come down because something broke |
| REIT | A company that owns property and passes on the rent |
| Net cash | More cash than debt |

**Two questions:** why does the rate move, and does my company live on loans?

How rates move bonds is in [Trading foundations, part 3](https://engsulta.github.io/learning-hub/#/trading/economy-and-markets).
