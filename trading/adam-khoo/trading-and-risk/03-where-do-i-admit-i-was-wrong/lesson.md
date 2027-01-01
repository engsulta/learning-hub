# Where do I admit that I was wrong?
Summary: The stop is a decision you make while you are still calm. Put it where your idea is wrong, outside the normal daily noise. Moving it down usually feels right, often works, and one day costs a third of the account.
Source: Adam Khoo's public videos [10 Golden Rules of Winning Traders, part 1](https://youtu.be/MOgMQjFKirc) and [part 2](https://youtu.be/1vpA9RAeZPg), [How I Scan for High Momentum Stock Trades, part 2](https://youtu.be/PdBCysxYLIQ), [Trading for a Living, part 2](https://youtu.be/COchbYM8MN0) and [Are You a Trader or a Gambler? part 1](https://youtu.be/NcZy8J_HUl8), read as transcripts. I tested stops with daily prices of 27 large US companies, 2000 to 30 December 2026 (Yahoo Finance)
Kind: video
Learned: 2027-01-01
Level: Intermediate
Tags: trading, Adam Khoo, stop loss, ATR, discipline, exit
Series: Adam Khoo: Trading and risk
Part: 3

## The big idea
Good mountain climbers agree on a turning time before they leave the tent: "At two o'clock we turn back, wherever we are." Why before? Because at two o'clock the summit looks so close that nobody can think clearly.

The stop is your turning time. You set it in the valley, and you obey it on the mountain.

```drawing
Three prices, decided before you buy | Where you get in, where you were wrong, where you are paid.
step | The share fell to a low and turns up. You want to buy at 40.
step | Your idea is: "the low holds". So the idea is wrong when the low breaks. The stop goes a little below it, at 38.
step | You risk 2. Adam wants at least double in return, so the target is 44.
<svg viewBox="0 0 740 310">
  <path class="line" d="M60 70L110 110L150 90L210 170L250 150L310 226L350 190L380 170"/>
  <circle class="dot blue" cx="380" cy="170" r="8"/><path class="line dashed" d="M380 170H620"/><text class="strong start" x="630" y="175">buy 40</text>
  <text class="sub" x="310" y="290">the low</text><path class="line dashed" d="M310 232V272"/>
  <g data-step="2"><path class="line dashed warm" d="M290 240H620"/><text class="strong start" x="630" y="245">stop 38</text></g>
  <g data-step="3"><path class="line dashed accent" d="M380 30H620"/><text class="strong start" x="630" y="35">target 44</text><path class="line both warm" d="M480 176V234"/><text class="start" x="494" y="210">risk 2</text><path class="line both accent" d="M480 36V164"/><text class="start" x="494" y="104">gain 4</text></g>
</svg>
```

## How it works
### Where does he put it?
He uses three versions, and says that the exact place matters less than doing it the same way every time ([3:49](https://youtu.be/1vpA9RAeZPg?t=229)):

| Version | Where | Where he shows it |
| --- | --- | --- |
| Below the last low | A few cents under the lowest price of the last days | [13:30](https://youtu.be/NcZy8J_HUl8?t=810) |
| Below the support | One ATR under the level | [14:31](https://youtu.be/MOgMQjFKirc?t=871) |
| Below the buy price | 1.5 ATR under your price | [12:17](https://youtu.be/PdBCysxYLIQ?t=737) |

**ATR** is the average daily range: how far a share normally swings on one day. If a share moves 2 up and down every day, a stop 1 below your price is no stop. It is a coin toss before lunch.

### Close or wide?
I let the computer trade the rules from module 3: an uptrend, a fall to the 50-day average, a rising day, then buy. I used five different stops, always with a target of twice the risk.

| Stop | Distance | Wins | Account in one trade, at 1% risk | Costs of 0.1% eat |
| --- | --- | --- | --- | --- |
| 0.5 ATR | 0.9% | 27 to 39% | more than all of it | 11% of your risk |
| 1 ATR | 1.9% | 36 to 38% | about a half | 6% |
| 1.5 ATR | 2.9% | 37% | about a third | 4% |
| 2 ATR | 3.9% | 38% | about a quarter | 3% |
| 3 ATR | 6.0% | 40% | about a sixth | 2% |

For very close stops, daily prices do not show what came first during the day, so I can only give a range.

What do we learn? From 1 ATR on, the place of the stop changes the win rate very little. No stop makes a bad entry good. But a close stop makes the position huge, and the costs too.

### "It hit my stop, and then it went up!"
Everybody who trades knows this feeling. Adam says it happens about half the time, and then it is none of your business ([12:16](https://youtu.be/1vpA9RAeZPg?t=736)). I checked 1,896 stops:

| After the stop was hit | |
| --- | --- |
| 20 trading days later the price was above the stop | 55% |
| Within 60 trading days it even reached the old target | 44% |

He is right, it is close to a coin toss. In another video he blames market makers who push the price down to collect the stops ([32:45](https://youtu.be/COchbYM8MN0?t=1965)). Perhaps that happens sometimes. But you do not need a villain to explain 55%.

### The most expensive habit
Now the temptation. The price comes near the stop. "It is a good company. I will give it a little more room." Adam's rule is clear: never move the stop further away ([11:31](https://youtu.be/1vpA9RAeZPg?t=691)).

I tested what happens if you do it anyway.

```drawing
Moving the stop down | You win more and more often. Then comes the one trade.
step | You obey the stop: 37 wins in 100. The worst loss was 4.4 times the plan.
step | You move it once: 54 wins. It feels like talent.
step | You move it twice: 64 wins. The worst loss was 17 times the plan.
step | You always move it: 84 wins in 100! And the worst loss was 35 times the plan. With 1% risk, that is a third of your account in one trade.
<svg viewBox="0 0 740 352">
  <text class="sub start" x="30" y="30">wins in 100 trades</text><text class="sub start" x="30" y="218">worst loss, in times the plan</text>
  <path class="line" d="M30 160H710"/><path class="line" d="M30 232H710"/>
  <text x="110" y="184">never</text><text x="290" y="184">once</text><text x="470" y="184">twice</text><text x="640" y="184">always</text>
  <rect class="box accent" x="80" y="116" width="60" height="44"/><text class="strong" x="110" y="106">37</text><rect class="box warm" x="80" y="232" width="60" height="12"/><text class="strong" x="110" y="266">4</text>
  <g data-step="2"><rect class="box accent" x="260" y="95" width="60" height="65"/><text class="strong" x="290" y="85">54</text><rect class="box warm" x="260" y="232" width="60" height="14"/><text class="strong" x="290" y="268">5</text></g>
  <g data-step="3"><rect class="box accent" x="440" y="83" width="60" height="77"/><text class="strong" x="470" y="73">64</text><rect class="box warm" x="440" y="232" width="60" height="43"/><text class="strong" x="470" y="297">17</text></g>
  <g data-step="4"><rect class="box accent" x="610" y="59" width="60" height="101"/><text class="strong" x="640" y="49">84</text><rect class="box warm" x="610" y="232" width="60" height="88"/><text class="strong" x="640" y="342">35</text></g>
</svg>
```

And now the honest part, because you will find it out yourself: **on average, moving the stop earned more** in this test. The reason is simple. You hold much longer, you have much more money at risk, and these 27 giants survived and mostly went up.

> **Teacher's note.** That is exactly why the habit is so dangerous. It rewards you for years. Adam describes it well: you break the rule, you win, and you learn the wrong lesson ([16:52](https://youtu.be/1vpA9RAeZPg?t=1012)). Then you meet the one company that does not come back, and by then your bets are big.

## In practice
### A trade needs a stop, an investment needs a reason
Adam separates the two clearly. An investment has no stop, a trade always has one ([12:45](https://youtu.be/NcZy8J_HUl8?t=765)). Is he right about the investment? I bought each of the 27 companies every three months and compared two owners over five years.

| | Just holds for 5 years | Sells when it is 20% below the buy price |
| --- | --- | --- |
| Average result | +67% | +39% |
| Ended with a loss | 20% of cases | 57% |
| Lost more than half | 3% of cases | never |

Of the shares sold at −20%, 81 of 100 stood higher at the end of the five years. The stop did its job, because nobody lost half. But it was an expensive insurance. In this test the seller kept the money in cash afterwards, which makes the stop look worse than it has to.

| | Trade | Investment |
| --- | --- | --- |
| Why you buy | The chart | The business and its value |
| When you are wrong | The price is at the stop | The business has changed for good |
| How long | Days to weeks | Years |
| What limits the damage | Stop and number of shares | Size of the position, and many companies |

**Never mix the columns.** The classic accident is a trade that falls and is then called "a long-term investment".

### Before you press the button
1. Write the sentence: "My idea is wrong if the price falls below ___."
2. Is that at least one ATR away from your buy price? If not, the noise will throw you out.
3. Calculate the shares from this distance (part 1).
4. Give the broker the buy order and the stop **together**. He also places all his orders at the same time ([12:00](https://youtu.be/NcZy8J_HUl8?t=720)).
5. You may move the stop up. Never down.

## Watch out
- **The stop comes from the chart, not from your wallet.** "I do not want to lose more than 50" is not a place on the chart. Buy fewer shares instead.
- **27 winners are a friendly test.** All of them were large companies in 2000 and still have a price today. Three of the 30 are missing. For companies that went bankrupt, moving the stop ends at zero.
- **A stop does not help at night.** You saw Honeywell in part 1.

## Check yourself
```quiz
A share swings about 3 per day. You buy at 100 and put the stop at 99. What is wrong? | The stop is inside the daily noise. You will probably be out the same day, even if your idea is right. And the formula gives you a huge position.
You moved your stop down ten times and it worked nine times. Was it a good idea? | The nine wins do not answer that. Look at the size of the tenth loss: in the test it could be 35 times the plan.
Your investment is 25% down and the business is growing as before. Sell? | There is no stop for an investment. Ask the question from module 1, part 5: is the share broken or the business?
```

## Keep this
| Term | Meaning |
| --- | --- |
| ATR | Average true range: the normal daily swing of a share |
| Swing low | The lowest point of the last fall |
| Noise | Movements that say nothing about your idea |
| Whipsaw | You are stopped out, and then the price goes your way |

**One line:** choose the stop in the valley, obey it on the mountain, and never move it down.

Next: if you lose 1 when you are wrong, how much must you win when you are right?
