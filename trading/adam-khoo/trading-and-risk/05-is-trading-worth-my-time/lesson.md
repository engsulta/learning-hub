# Is trading worth my time?
Summary: On paper, a 50% win rate brings 60% a year. In my test of the rules it was about 5%, with a lot of work and large swings. Before you risk money, collect 100 trades on paper. They can show you whether you have an edge.
Source: Adam Khoo's public videos [Trading for a Living, part 1](https://youtu.be/w45SbcfLKFY), [Stock Trades Review for October 2017](https://youtu.be/9umAnJXhWO8), [10 Golden Rules of Winning Traders, part 2](https://youtu.be/1vpA9RAeZPg) and [Are You a Trader or a Gambler? part 2](https://youtu.be/rtuoPxkYtyY), read as transcripts. Studies: [ESMA 2018](https://www.esma.europa.eu/sites/default/files/library/esma71-98-128_press_release_product_intervention.pdf), [Chague, De-Losso and Giovannetti](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101), [Barber, Lee, Liu and Odean](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=529063). Prices: Yahoo Finance, 2000 to 30 December 2026
Kind: video
Learned: 2027-01-01
Level: Intermediate
Tags: trading, Adam Khoo, edge, expectancy, journal, paper trading, investing
Series: Adam Khoo: Trading and risk
Part: 5

## The big idea
A friend offers you a second job in the evening. Your first question is: "What does it pay per hour?" The second is: "Do other people really get that money?"

Ask trading the same two questions. Adam answers the first one with a calculation, and it is a very attractive one.

```drawing
What 120 trades a year bring, with 1% risk each | The same formula, with different numbers for the skill.
step | Adam's calculation: 50% wins at 2R. That is 60% a year.
step | My test of the rules: 37% wins. That is about 11% a year before costs.
step | After costs of 0.1% per trade: about 5% in the middle case. In 4 of 10 simulated years it was a loss.
step | For comparison: a fund on the S&P 500 brought 8% a year since 2000, with dividends and without any work.
<svg viewBox="0 0 740 320">
  <text class="start" x="30" y="58">Adam's calculation</text><rect class="box accent" x="240" y="34" width="420" height="38" rx="4"/><text class="strong" x="450" y="58">60%</text>
  <g data-step="2"><text class="start" x="30" y="128">My test, no costs</text><rect class="box blue" x="240" y="104" width="77" height="38" rx="4"/><text class="strong start" x="330" y="128">11%</text></g>
  <g data-step="3"><text class="start" x="30" y="198">My test, with costs</text><rect class="box warm" x="240" y="174" width="35" height="38" rx="4"/><text class="strong start" x="288" y="198">5%</text></g>
  <g data-step="4"><text class="start" x="30" y="268">Index fund, no work</text><rect class="box" x="240" y="244" width="56" height="38" rx="4"/><text class="strong start" x="309" y="268">8%</text></g>
</svg>
```

All numbers are before tax.

## How it works
### His calculation is right. Is the input right?
He takes 10 trades a month, half of them win, each win brings 2%, each loss costs 1%. So 60 wins and 60 losses make +60% in a year, or 5% a month ([24:40](https://youtu.be/w45SbcfLKFY?t=1480)).

Nothing is wrong with this arithmetic. The result stands on **one** number: 50% wins. You saw in part 4 that my computer got 37%, and that buying on any day gave 36%.

To double the income, he offers three ways: risk 2% instead of 1%, win more often, or trade more ([30:05](https://youtu.be/w45SbcfLKFY?t=1805)). The first and the third only help if the method already has an edge. Without one, they make you lose faster.

### "It is impossible to lose money"
He says this sentence to his students: if you have 50% wins and your wins are bigger than your losses, and if you keep going, it is impossible to lose ([14:21](https://youtu.be/9umAnJXhWO8?t=861)).

The first part is true. But look at the small word **if**. It is like saying: "If you are faster than the others, you will win the race."

### What did other people get?
| Study | Who | Result |
| --- | --- | --- |
| EU regulator, 2018 | Private accounts with CFDs | 74 to 89% lose money |
| Brazil, 2013 to 2015 | 1,551 people who day-traded an index future on at least 300 days | 97% lost money |
| Taiwan | About 450,000 day traders per year | Less than 1% beat the market reliably after costs |

These people traded faster than Adam teaches. He holds for days to weeks, which costs less. So the numbers do not prove anything about his method. They show how crowded and how hard this job is. I read the two studies in summary, not in full.

> **Teacher's note.** Adam earns money with trading **and** with teaching it. In many of these videos he offers his courses. This does not make him wrong, and much of his risk advice is excellent. But "you can live from this" is also advertising. Treat it like the baker telling you that bread is healthy.

### A few good trades prove nothing
Imagine a method with no skill at all: a target of 2R, and 33 wins in 100. How often does it look good?

| After | The method without skill is in profit |
| --- | --- |
| 10 trades | 44% of cases |
| 20 trades | 53% |
| 100 trades | 48% |

About half the time, even after 100 trades. So "I am in profit" is not proof. But there is a better test: **count the wins**.

```drawing
100 trades with a 2R target | Where your number of wins falls tells you more than your profit.
step | Around 33 wins: this is what luck brings. You have not found anything.
step | 40 to 44 wins: interesting. Luck alone gets to 40 or more in 10 of 100 cases. Collect another 100.
step | 45 or more: luck alone does this in 1 of 100 cases. You may have a real edge.
<svg viewBox="0 0 740 240">
  <path class="line" d="M40 130H700"/>
  <rect class="box warm" x="60" y="80" width="330" height="50" rx="4"/><text class="strong" x="225" y="111">up to 39: luck</text>
  <g data-step="2"><rect class="box blue" x="396" y="80" width="110" height="50" rx="4"/><text class="strong" x="451" y="111">maybe</text></g>
  <g data-step="3"><rect class="box accent" x="512" y="80" width="170" height="50" rx="4"/><text class="strong" x="597" y="111">45 up: an edge?</text></g>
  <text x="60" y="156">20</text><text x="256" y="156">33</text><text x="393" y="156">40</text><text x="509" y="156">45</text><text x="682" y="156">55</text>
  <text class="sub" x="370" y="200">number of wins in 100 trades</text>
</svg>
```

And if you really have Adam's 50%? Then you reach at least 40 wins in 98 of 100 cases. So 100 trades give you a fair answer, and they cost nothing on paper.

## In practice
### The 100-trade test
1. Write **one** method on one page: when you buy, where the stop is, where the target is, how much you risk. He asks for exactly these rules ([5:16](https://youtu.be/MOgMQjFKirc?t=316)).
2. Trade it on paper. Most brokers offer a practice account.
3. Write down every trade **before** you know the result.
4. Do not change any rule before number 100.
5. Count the wins. Subtract the costs. Then decide.

### The journal
Adam writes down every trade and learns from the list ([13:02](https://youtu.be/rtuoPxkYtyY?t=782)). This is enough:

| Column | Example |
| --- | --- |
| Date and share | 4 May, company X |
| Why: which rule? | Uptrend, fall to the average, rising day |
| Buy, stop, target | 40, 38, 44 |
| Shares | 50 |
| Result in R | −1R |
| Did I follow the rules? | Yes |

The last column is the most important one. Adam says: a good trade can lose, and a bad trade can win ([15:19](https://youtu.be/1vpA9RAeZPg?t=919)).

| | It won | It lost |
| --- | --- | --- |
| **You followed the rules** | Good | Good. This is the normal cost |
| **You broke the rules** | Dangerous, because you will do it again | A cheap lesson, if it was small |

### Your decision
```decision
Should I trade with real money? | Be honest, nobody is watching.
Do you have 100 trades on paper, with written rules?
No | Start there. It is free, and the market will still be open next year.
Yes, with fewer than 45 wins at 2R | Stay on paper, or leave it. An index fund needs no evenings.
Yes, with 45 or more | Start small: 0.5% risk, only with money set aside for it. Keep the journal.
```

## Watch out
- **Trading money is separate money.** Use a separate account and a small part of your savings. Your long-term investments are not a reserve for bad weeks.
- **Paper is easier than reality.** On paper you get every price, and you feel nothing. Expect your real result to be worse.
- **My test has limits.** 27 large companies, daily prices, simple rules, costs of 0.1% per trade. A skilled person can be better than this computer, and a tired person can be worse.
- **The first 5% are not free either.** In the simulated years, the account was typically 14% below its highest point at some time.

## Check yourself
```quiz
You have 12 trades with 9 wins. Should you raise the risk? | No. In September 2017 Adam won 9 of 10, in October 4 of 14, with the same method. Twelve trades tell you almost nothing.
Why does "trade more often" not always bring more money? | Every trade brings the average result of the method. If that is zero or below, more trades only add costs.
What is the better evidence after 100 trades with a 2R target: a profit, or 47 wins? | 47 wins. Luck alone is in profit about half the time, but it reaches 45 wins or more only in 1 of 100 cases.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Paper trading | Trading with invented money, but with real prices |
| Trading journal | A list of all trades, with the reason and the result |
| Sample | The number of trades you have. Small samples lie |
| Process | What you control: rules, size, discipline. The single result is not in your hands |

**The module in five lines**
1. First decide what a mistake may cost, then how many shares.
2. Choose the bet so that ten losses in a row are not the end.
3. The stop stands where your idea is wrong. It never moves down.
4. Wins needed = 1 ÷ (1 + target in R). Compare with what you really get.
5. Collect 100 trades on paper before the first real one.

Next comes module 5: options, where you can win 9 times in 10 and still lose.
