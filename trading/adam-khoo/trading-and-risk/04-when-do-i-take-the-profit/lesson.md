# When do I take the profit?
Summary: How often you win says nothing alone. It only counts together with how much you win. A far target wins rarely, a near one often, and the market sets this exchange rate. A better target does not repair a method that has no edge.
Source: Adam Khoo's public videos [10 Golden Rules of Winning Traders, part 1](https://youtu.be/MOgMQjFKirc) and [part 2](https://youtu.be/1vpA9RAeZPg), [Stock Trades Review for September 2017](https://youtu.be/NWotICzfqSg) and [Trading November & December Reviews](https://youtu.be/say1vSppXh4), read as transcripts. I tested targets with daily prices of 27 large US companies, 2000 to 30 December 2026 (Yahoo Finance)
Kind: video
Learned: 2027-01-01
Level: Intermediate
Tags: trading, Adam Khoo, profit target, win rate, expectancy, risk reward
Series: Adam Khoo: Trading and risk
Part: 4

## The big idea
Two bakers. The first sells 90 of his 100 rolls every day and earns a little on each. The second bakes wedding cakes. Most people who ask him do not order, but one order pays for the week.

Who earns more? You cannot say. "90 out of 100" is only half of the answer. The other half is: **how much per sale?**

In trading the first half is called the win rate. The second half is measured in R, the money you risk.

```drawing
100 trades with a target of twice the risk | Half of them are wrong, and still there is a profit.
step | 50 trades lose. Each one costs 1R. Together: −50R.
step | 50 trades win. Each one brings 2R. Together: +100R.
step | The difference is +50R for 100 trades, or +0.5R per trade. Traders call it the expectancy.
<svg viewBox="0 0 740 250">
  <text class="start" x="30" y="62">50 losses × 1R</text><rect class="box warm" x="200" y="36" width="225" height="42" rx="4"/><text class="strong" x="312" y="62">−50R</text>
  <g data-step="2"><text class="start" x="30" y="132">50 wins × 2R</text><rect class="box accent" x="200" y="106" width="450" height="42" rx="4"/><text class="strong" x="425" y="132">+100R</text></g>
  <g data-step="3"><text class="start" x="30" y="202">what remains</text><rect class="box blue" x="425" y="176" width="225" height="42" rx="4"/><text class="strong" x="537" y="202">+50R</text><path class="line dashed" d="M425 80V104M425 150V174"/></g>
</svg>
```

## How it works
### The formula behind everything
This is Adam's second golden rule ([17:38](https://youtu.be/MOgMQjFKirc?t=1058)):

**Expectancy = (wins in % × average win) − (losses in % × average loss)**

With 50% wins and a target of 2R: 0.5 × 2 − 0.5 × 1 = **+0.5R** per trade. With 40% wins: 0.4 × 2 − 0.6 × 1 = **+0.2R**. Still positive ([20:42](https://youtu.be/MOgMQjFKirc?t=1242)). The mathematics is correct and very useful.

Turn it around and you get the question that matters: how often **must** I win to lose nothing?

| Target | You need more wins than |
| --- | --- |
| 1R | 50 in 100 |
| 1.5R | 40 |
| 2R | 33 |
| 3R | 25 |
| 4R | 20 |

### The exchange rate
"Then I simply take a target of 4R!" Adam warns: the further the target, the fewer wins. There is always a trade-off ([22:14](https://youtu.be/MOgMQjFKirc?t=1334)). I measured it with the rules from module 3 and a stop of 1.5 ATR.

```drawing
Wins you need and wins you get | A farther target lowers the wins you need, and also the wins you get.
step | The line is the number of wins you need to lose nothing.
step | The bars are the wins the test really brought. They are only a little above the line, for every target.
<svg viewBox="0 0 740 320">
  <path class="line" d="M40 270H640"/>
  <g data-step="2"><rect class="box accent" x="70" y="62" width="70" height="208"/><text class="strong" x="105" y="52">52</text></g>
  <path class="line warm" d="M58 70H152"/><text class="sub start" x="156" y="75">50</text><text x="105" y="294">target 1R</text>
  <g data-step="2"><rect class="box accent" x="185" y="94" width="70" height="176"/><text class="strong" x="220" y="84">44</text></g>
  <path class="line warm" d="M173 110H267"/><text class="sub start" x="271" y="115">40</text><text x="220" y="294">target 1.5R</text>
  <g data-step="2"><rect class="box accent" x="300" y="122" width="70" height="148"/><text class="strong" x="335" y="112">37</text></g>
  <path class="line warm" d="M288 137H382"/><text class="sub start" x="386" y="142">33</text><text x="335" y="294">target 2R</text>
  <g data-step="2"><rect class="box accent" x="415" y="154" width="70" height="116"/><text class="strong" x="450" y="144">29</text></g>
  <path class="line warm" d="M403 170H497"/><text class="sub start" x="501" y="175">25</text><text x="450" y="294">target 3R</text>
  <g data-step="2"><rect class="box accent" x="530" y="170" width="70" height="100"/><text class="strong" x="565" y="160">25</text></g>
  <path class="line warm" d="M518 190H612"/><text class="sub start" x="616" y="195">20</text><text x="565" y="294">target 4R</text>
</svg>
```

| Target | Wins in the test | Result per trade | After costs of 0.1% |
| --- | --- | --- | --- |
| 1R | 52% | +0.04R | 0.00R |
| 1.5R | 44% | +0.08R | +0.05R |
| 2R | 37% | +0.09R | +0.05R |
| 3R | 29% | +0.14R | +0.10R |
| 4R | 25% | +0.19R | +0.15R |

Two things are interesting here. First, Adam's trade-off is real. Second, far targets were a bit **better**. Part of the reason is simple: with a far target you hold longer, and since 2000 these shares mostly went up.

### The uncomfortable comparison
He says that a realistic win rate with a 2R target is 50 to 60% ([15:52](https://youtu.be/NcZy8J_HUl8?t=952)). My computer got 37%. So I asked one more question. What if I forget all the rules and buy on **any** day?

| Entry, stop 1.5 ATR, target 2R | Wins | Result per trade |
| --- | --- | --- |
| The rules: uptrend, fall to the average, rising day | 37% | +0.09R |
| Uptrend, any day | 36% | +0.06R |
| Any day at all | 36% | +0.08R |

The three are the same within the accuracy of the test. The small profit is the general rise of the market, not the skill of the entry.

> **Teacher's note.** Is Adam's number wrong? I cannot prove that. In January 2018 he showed his own list: 515 trades of one type with +0.65R on average ([17:32](https://youtu.be/say1vSppXh4?t=1052)). He picks his trades by eye from thousands of shares, and my computer does not have his eye. But the list cannot be checked from outside, and it comes from a person who sells trading courses. So plan with 37%, and be happy if you reach 50%.

### Moving the stop to your buy price
When a trade is 1R in profit, Adam often moves the stop up to the buy price. He calls the trade risk-free then ([17:48](https://youtu.be/NWotICzfqSg?t=1068)). It feels wonderful. Does it bring money?

| Target 2R | Wins | Ends at about zero | Losses | Result per trade |
| --- | --- | --- | --- | --- |
| Leave the stop alone | 37% | 0% | 63% | +0.09R |
| Move it to the buy price after 1R | 29% | 23% | 48% | +0.08R |

It makes no real difference to the money. You have fewer losses and also fewer wins. If it helps you to sleep, do it. Just do not believe that it is free.

## In practice
### Check the trade before you buy
Take the trade from part 3: buy at 40, stop at 38, target at 44.

| Step | Example |
| --- | --- |
| 1. Risk per share | 40 − 38 = 2 |
| 2. Possible gain | 44 − 40 = 4 |
| 3. Target in R | 4 ÷ 2 = 2R |
| 4. Wins you need: 1 ÷ (1 + R) | 1 ÷ 3 = 33% |
| 5. Is there an obvious obstacle before 44, such as an old high? | If yes, skip the trade |

Be honest in step 2. The target must be a price the share can reach, not the price that makes the calculation look nice.

### Three ways to get out with a profit
He describes more than one way, and the key is to stay with one ([13:46](https://youtu.be/1vpA9RAeZPg?t=826)).

| Way | How it works | In the test, stop 1.5 ATR |
| --- | --- | --- |
| Fixed target | Sell at 2R | 37% wins, +0.09R |
| Following stop, close | The stop stays 1.5 ATR under the highest price | 38% wins, +0.06R |
| Following stop, wide | The stop stays 3 ATR under the highest price | 33% wins, +0.15R |

For a beginner the fixed target is easiest, because you can give the order and close the screen.

## Watch out
- **A high win rate can hide a bad trade.** Adam says it about options: you can win 70 to 90% of the time, but then you risk 2 to earn 1 ([23:01](https://youtu.be/MOgMQjFKirc?t=1381)). Module 5 is about that.
- **Small profits are a trap.** If you sell at +0.5R out of fear, you need 67 wins in 100.
- **Do not choose the "best" row of my table.** The differences are small, and the next 20 years will look different. Choose the one you can follow.
- **Taxes are missing.** Every sale with a profit can cost tax. Somebody who holds for years pays later.

## Check yourself
```quiz
Method A wins 80% of the time, earns 0.5R and loses 2R. Method B wins 40%, earns 2R and loses 1R. Which is better? | B. A: 0.8 × 0.5 − 0.2 × 2 = 0. B: 0.4 × 2 − 0.6 × 1 = +0.2R.
You take a target of 3R. How often must you win to lose nothing? | 1 ÷ (1 + 3) = 25 times in 100.
Your new entry signal wins 37% with a 2R target. Your friend is impressed. What do you ask? | "How many would I win if I bought on any day?" In my test that was 36%.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Win rate | How many of 100 trades end with a profit |
| Reward to risk | Possible gain divided by possible loss |
| Expectancy | What one trade brings on average, in R |
| Edge | A result that stays better than chance, after costs |
| Trailing stop | A stop that follows the price up, but never goes down |

**One line:** wins needed = 1 ÷ (1 + target in R), and then compare with what you really get.

Next: the last question, and the biggest one. Is all this worth your time?
