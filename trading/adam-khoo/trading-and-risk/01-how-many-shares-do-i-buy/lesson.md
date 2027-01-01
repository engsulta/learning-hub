# How many shares do I buy?
Summary: Decide first how much money a wrong trade may cost, and only then how many shares that allows. The size of the position is not the risk. But one bad night can make the risk much bigger than you planned.
Source: Adam Khoo's public videos [Position Sizing & Stock Trading Strategies](https://youtu.be/pFHTccTf3QM), [10 Golden Rules of Winning Traders, part 2](https://youtu.be/1vpA9RAeZPg), [How I Scan for High Momentum Stock Trades, part 2](https://youtu.be/PdBCysxYLIQ) and [Stock Trades Review for October 2017](https://youtu.be/9umAnJXhWO8), read as transcripts. I tested the rules with daily prices of 27 large US companies, 2000 to 30 December 2026 (Yahoo Finance)
Kind: video
Learned: 2027-01-01
Level: Beginner
Tags: trading, Adam Khoo, position size, risk, stop, leverage
Series: Adam Khoo: Trading and risk
Part: 1

## The big idea
You rent a car worth 30,000. Are you afraid of losing 30,000? No. Your contract says: in an accident you pay 300 at most. The car is large, your risk is small, because a limit was agreed **before** you drove off.

A trade works the same way. You agree with yourself on a price where you get out, the **stop**. The distance to that price is your risk.

```drawing
Position and risk are two different things | You buy for 1,500, but the plan only risks 100.
step | You have 10,000. You buy 50 shares at 30. That is your position: 1,500.
step | Your stop is at 28. If you are wrong, you lose 2 on each share: 100 in total. That is 1% of your money.
<svg viewBox="0 0 740 250">
  <rect class="box ghost" x="40" y="60" width="660" height="110" rx="8"/><text class="strong" x="520" y="122">your account: 10,000</text>
  <rect class="box blue" x="40" y="60" width="99" height="110" rx="8"/><text class="strong" x="90" y="108">position</text><text x="90" y="134">1,500</text>
  <g data-step="2"><rect class="box warm" x="40" y="176" width="7" height="34" rx="2"/><text class="strong start" x="58" y="199">risk: 100</text></g>
  <text class="sub start" x="40" y="44">widths to scale</text>
</svg>
```

Adam calls this the one idea that will make and save you the most money ([3:06](https://youtu.be/pFHTccTf3QM?t=186)). I agree with the second half without any doubt.

## How it works
### The formula
He risks the same share of his money on every trade: 1% to start, never more than 3% ([2:19](https://youtu.be/pFHTccTf3QM?t=139)). Then the number of shares is simple arithmetic ([3:04](https://youtu.be/1vpA9RAeZPg?t=184)):

**Number of shares = money you may lose ÷ (buy price − stop)**

Here are three of his own examples, all calculated for an account of 10,000 and a risk of 1%:

| | Bank of America | Ulta | H&R Block |
| --- | --- | --- | --- |
| Buy price | 30.00 | 373.80 | 42.85 |
| Stop | 28.00 | 354.80 | 41.03 |
| Risk per share | 2.00 | 19.00 | 1.82 |
| 100 ÷ risk per share | 50 | 5.2 | 54.9 |
| Shares to buy | 50 | 5 | 54 |
| Position | 1,500 | 1,869 | 2,314 |
| Loss at the stop | 100 | 95 | 98 |

Three very different share prices, and the planned loss is almost the same. That is the whole purpose.

Always round **down**. In his video he rounds 54.95 up to 55 and lands slightly above his own limit ([20:40](https://youtu.be/PdBCysxYLIQ?t=1240)). It is a tiny amount here, but a limit that gives way is no limit.

After a win, 1% is a bit more money. After a loss, it is a bit less. So you slow down by yourself when things go badly ([13:23](https://youtu.be/pFHTccTf3QM?t=803)).

### What the 1% rule does not show you
Look again at the formula. The **closer** the stop, the **more** shares you buy. For my 27 companies a typical stop was 2.9% below the buy price. With 1% risk, that means you put 34% of your whole account into one share.

```drawing
One position with 1% risk | A close stop makes the position big.
step | Stop 6% away: the position takes 17% of your account.
step | Stop 3% away: it takes 33%. After three such trades your money is used up.
step | Stop 1% away: it takes 100%. Everything is in one share, and your plan still says "only 1% risk".
<svg viewBox="0 0 740 260">
  <text class="start" x="30" y="62">Stop 6% away</text><rect class="box ghost" x="170" y="40" width="500" height="34" rx="4"/><rect class="box accent" x="170" y="40" width="85" height="34" rx="4"/><text class="strong start" x="268" y="62">17% of the account</text>
  <g data-step="2"><text class="start" x="30" y="132">Stop 3% away</text><rect class="box ghost" x="170" y="110" width="500" height="34" rx="4"/><rect class="box accent" x="170" y="110" width="165" height="34" rx="4"/><text class="strong start" x="348" y="132">33%</text></g>
  <g data-step="3"><text class="start" x="30" y="202">Stop 1% away</text><rect class="box warm" x="170" y="180" width="500" height="34" rx="4"/><text class="strong" x="420" y="202">100%</text></g>
</svg>
```

Adam knows this. After four or five trades the cash is gone ([18:46](https://youtu.be/pFHTccTf3QM?t=1126)). His answer is the CFD, a contract where you put down only a small part of the price: 10% in his example ([8:38](https://youtu.be/pFHTccTf3QM?t=518)).

> **Teacher's note.** I would not follow him here. A CFD is borrowed money with another name. The EU's market regulator found that 74 to 89% of private CFD accounts lose money, and in 2018 it limited borrowing on single shares to 5:1 ([ESMA](https://www.esma.europa.eu/sites/default/files/library/esma71-98-128_press_release_product_intervention.pdf)). His 10% deposit would be 10:1. In his lessons about investing, Adam himself says to avoid borrowed money as much as possible ([16:32](https://youtu.be/r9EZNTbVjzc?t=992)).

### The stop can be jumped over
A stop is an order: "sell when the price gets here". It is not a promise. If bad news comes at night, the share opens lower, and you get the **opening** price.

```drawing
Honeywell, October 2016 | The plan said: lose 1.89 per share. The night said: 8.39.
step | 6 October: a trade by the rules. Buy at 109.78, stop at 107.89.
step | 7 October: the share opens at 101.39. It never traded at 107.89 on the way. You sell 4.4 times worse than planned.
<svg viewBox="0 0 740 300">
  <path class="line" d="M40 270H520"/>
  <g><path class="line" d="M70 64V85"/><rect class="box blue" x="61" y="68" width="18" height="9"/><text class="sub" x="70" y="290">27</text></g>
  <g><path class="line" d="M120 48V73"/><rect class="box blue" x="111" y="50" width="18" height="12"/><text class="sub" x="120" y="290">28</text></g>
  <g><path class="line" d="M170 41V69"/><rect class="box warm" x="161" y="41" width="18" height="27"/><text class="sub" x="170" y="290">29</text></g>
  <g><path class="line" d="M220 52V69"/><rect class="box blue" x="211" y="60" width="18" height="4"/><text class="sub" x="220" y="290">30</text></g>
  <g><path class="line" d="M270 54V69"/><rect class="box blue" x="261" y="60" width="18" height="4"/><text class="sub" x="270" y="290">3</text></g>
  <g><path class="line" d="M320 60V85"/><rect class="box warm" x="311" y="60" width="18" height="21"/><text class="sub" x="320" y="290">4</text></g>
  <g><path class="line" d="M370 64V77"/><rect class="box blue" x="361" y="73" width="18" height="4"/><text class="sub" x="370" y="290">5</text></g>
  <g><path class="line" d="M420 62V77"/><rect class="box blue" x="411" y="68" width="18" height="4"/><text class="sub" x="420" y="290">6</text></g>
  <g data-step="2"><path class="line" d="M470 212V254"/><rect class="box warm" x="461" y="221" width="18" height="4"/><text class="sub" x="470" y="290">7</text></g>
  <path class="line dashed" d="M400 62H540"/><text class="strong start" x="550" y="64">buy 109.78</text>
  <path class="line dashed warm" d="M400 98H540"/><text class="strong start" x="550" y="106">stop 107.89</text>
  <g data-step="2"><path class="line dashed" d="M484 222H540"/><text class="strong start" x="550" y="227">sold at 101.39</text><path class="line arrow warm" d="M500 106V210"/></g>
</svg>
```

With 1% risk, the position here was 58% of the account. One night cost 4.4% instead of 1%.

How often does this happen? Adam says about 95 of 100 losses stay near the plan, and a loss of three times the plan is very rare ([7:20](https://youtu.be/9umAnJXhWO8?t=440)). My data says he is about right. Of 1,896 losing trades:

| The loss was | How often |
| --- | --- |
| Near the plan (up to 1.1 times) | 90% |
| More than 1.5 times the plan | 3% |
| More than twice the plan | 1.3% |
| More than three times the plan | 2 trades |

But these are some of the largest companies in the world. Small companies jump more. Adam avoids the days when a company reports its results ([5:12](https://youtu.be/9umAnJXhWO8?t=312)), and that is a good rule.

### Ten small risks can become one big risk
His limit for all open trades together is 10%, with at most two in the same industry ([22:35](https://youtu.be/pFHTccTf3QM?t=1355)). Is ten times 1% safe? I bought ten random companies on the same day, 1,353 times, and counted how many hit their stop within a month.

| Of ten trades, stopped out | If shares were independent | In reality |
| --- | --- | --- |
| None or one | 0.4% | 9% |
| Eight, nine or all ten | 11% | 28% |

Shares fall together. Every one of the 27 companies was stopped out after 21 February 2020, before the virus crash. So count ten open trades as **one** bet of 10%, not as ten bets of 1%.

## In practice
### Two brakes instead of one
Adam's formula has one brake. I add a second one, for the nights when the first one fails:

| Step | Example with 10,000 |
| --- | --- |
| 1. What may this trade cost? 1% | 100 |
| 2. Buy price minus stop | 50 − 49 = 1 |
| 3. Shares by risk | 100 ÷ 1 = 100 shares, which is 5,000 |
| 4. **Second brake:** no position above 20% | 2,000 ÷ 50 = 40 shares |
| 5. Take the smaller number | 40 shares. Planned loss: 40 |
| 6. Is a report coming before you sell? | If yes, skip the trade |

The 20% is my number, not his. Choose your own, but write it down before the first trade.

### And for long-term investments?
There you have no stop, so this formula does not work. The brake is the **size** of the position. Ask it like this: if this company falls by half, what does that do to my whole portfolio?

| Part of the portfolio | The company falls by half | It goes to zero |
| --- | --- | --- |
| 5% | −2.5% | −5% |
| 10% | −5% | −10% |
| 30% | −15% | −30% |

## Watch out
- **First the stop, then the size.** If you first decide to buy 100 shares and then move the stop until the risk looks right, you have turned the rule upside down.
- **Use the same percentage every time.** He is strict about it: you never know which trade will win ([25:43](https://youtu.be/COchbYM8MN0?t=1543)).
- **Use the trading account only.** 1% of the money you set aside for trading. Not 1% of everything you own.

## Check yourself
```quiz
Account 20,000, risk 1%, buy at 80, stop at 75. How many shares? | 200 ÷ 5 = 40 shares. The position is 3,200, the planned loss is 200.
You move the stop from 75 to 79 to "risk less". What happens to the number of shares? | 200 ÷ 1 = 200 shares, a position of 16,000. The planned loss is the same, but now 80% of your money is in one share.
You have eight open trades with 1% risk each, all in technology. What is your real risk? | Close to one bet of 8%, because they tend to fall on the same day. And a jump at night can make it more.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Stop | The price at which you get out of a wrong trade, chosen before you buy |
| Risk per share | Buy price minus stop |
| 1R | The money you lose when the plan goes wrong once. "+2R" means you earned twice your risk |
| Position size | What you paid for all the shares together |
| Gap | The price jumps over a level, usually overnight |
| CFD | A contract on a share, bought mostly with borrowed money |

**One line:** money you may lose ÷ distance to the stop = number of shares, and never more than your second brake allows.

Next: even with the right size, losses come in rows. How long a row must you survive?
