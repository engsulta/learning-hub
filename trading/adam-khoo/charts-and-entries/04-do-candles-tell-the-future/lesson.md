# Do candles tell the future?
Summary: A candle shows who won the day, buyers or sellers. That is worth reading. But I tested five of Adam's favourite patterns on 27 companies, and none clearly beat an ordinary day.
Source: Adam Khoo's public videos [Five Power Candlestick Patterns](https://youtu.be/hoGkfzJeR6A) and [The Power of Confluence](https://youtu.be/adOETTJoj_k), read as transcripts. I tested the patterns with daily prices of 27 large US companies from 2000 to 30 December 2026 (Yahoo Finance)
Kind: video
Learned: 2027-01-01
Level: Intermediate
Tags: trading, Adam Khoo, charts, candlestick, pin bar, engulfing, confluence, probability
Series: Adam Khoo: Charts and entries
Part: 4

## The big idea
Think of a football match. The final score is 1:1. That says little. But if one team was 0:1 down until the last minute and then pushed the other into its own half, you know who feels strong at the end.

The closing price is the final score. A **candle** also tells you how the match went.

```drawing
One day in one picture | Four prices: open, high, low and close.
step | A day that went up. It opens at 10, falls to 9, climbs to 15 and closes at 12. The thick part is the body, the thin lines are the shadows.
step | A day that went down. It opens at 10 and closes at 8. The body looks the same, only the start and the end are swapped.
step | A pin bar. Sellers pushed the price far down, but buyers brought it all the way back. Who was stronger at the end?
<svg viewBox="0 0 740 330">
  <path class="line" d="M130 50V260"/><rect class="box accent" x="105" y="155" width="50" height="70"/>
  <text class="start" x="166" y="56">high 15</text><text class="start" x="166" y="161">close 12</text><text class="start" x="166" y="230">open 10</text><text class="start" x="166" y="264">low 9</text><text class="strong" x="130" y="306">Up day</text>
  <g data-step="2"><path class="line" d="M360 115V275"/><rect class="box warm" x="335" y="155" width="50" height="80"/><text class="start" x="396" y="126">high 11</text><text class="start" x="396" y="161">open 10</text><text class="start" x="396" y="240">close 8</text><text class="start" x="396" y="280">low 7</text><text class="strong" x="360" y="306">Down day</text></g>
  <g data-step="3"><path class="line" d="M590 70V270"/><rect class="box accent" x="565" y="80" width="50" height="34"/><text class="start" x="626" y="102">small body</text><text class="start" x="604" y="190">long lower</text><text class="start" x="604" y="212">shadow</text><text class="strong" x="590" y="306">Pin bar</text></g>
</svg>
```

## How it works
### The five patterns
Each pattern comes after some days of falling prices and should say: the buyers are back.

```drawing
Five ways to say "the buyers are back" | ▼ is a day that fell, ▲ is a day that rose.
step | Pin bar: the lower shadow is at least two thirds of the whole candle.
step | Tweezer: a strong fall, and the next day wins back exactly the same.
step | Adam's "white soldier": the next day opens above the last close and ends above the last open.
step | Morning star: a big fall, a small day that cannot decide, then a strong rise.
step | Engulfing: a large rising body that covers the small falling one before it.
<svg viewBox="0 0 760 270">
  <path class="line" d="M70 50V210"/><rect class="box accent" x="56" y="56" width="28" height="30"/><text x="70" y="232">▲</text><text class="strong" x="70" y="260">Pin bar</text>
  <g data-step="2"><path class="line" d="M185 60V200M221 60V200"/><rect class="box warm" x="171" y="75" width="28" height="110"/><rect class="box accent" x="207" y="75" width="28" height="110"/><text x="185" y="232">▼</text><text x="221" y="232">▲</text><text class="strong" x="203" y="260">Tweezer</text></g>
  <g data-step="3"><path class="line" d="M325 85V205M361 45V180"/><rect class="box warm" x="311" y="100" width="28" height="90"/><rect class="box accent" x="347" y="60" width="28" height="105"/><text x="325" y="232">▼</text><text x="361" y="232">▲</text><text class="strong" x="343" y="260">White soldier</text></g>
  <g data-step="4"><path class="line" d="M460 45V165M498 160V215M536 60V175"/><rect class="box warm" x="446" y="55" width="28" height="100"/><rect class="box" x="484" y="178" width="28" height="18"/><rect class="box accent" x="522" y="75" width="28" height="85"/><text x="460" y="232">▼</text><text x="536" y="232">▲</text><text class="strong" x="498" y="260">Morning star</text></g>
  <g data-step="5"><path class="line" d="M645 95V175M683 50V205"/><rect class="box warm" x="631" y="110" width="28" height="50"/><rect class="box accent" x="669" y="65" width="28" height="125"/><text x="645" y="232">▼</text><text x="683" y="232">▲</text><text class="strong" x="664" y="260">Engulfing</text></g>
</svg>
```

They are one idea in five dresses. Put the two tweezer days together and you get a pin bar ([14:54](https://youtu.be/hoGkfzJeR6A?t=894)). Each pattern also exists upside down, for a turn from rising to falling.

### The place matters more than the shape
This is his main warning: a pattern alone is not reliable ([6:16](https://youtu.be/hoGkfzJeR6A?t=376)). He wants it at a support, in an uptrend. And he wants several signs at once. He calls that **confluence**, like rivers that meet: three signs are good, four are excellent ([15:29](https://youtu.be/adOETTJoj_k?t=929)).

He is fair about the single sign. He says it may be right only 52 or 55% of the time ([13:55](https://youtu.be/adOETTJoj_k?t=835)).

### The test
I let a computer search all uptrend days of the 27 companies. It bought the next day if the price went above the candle, with a stop below it and a target of twice the risk, as he teaches. You need 34 winners out of 100 to break even.

```drawing
How many of 100 trades reached the target? | All bars have nearly the same length. That is the result.
step | Any day in an uptrend, without any pattern: 37.
step | One of the five patterns: 37. At a support: 38.
step | Three or more signs together: 38. The rivers meet, and the water is not higher.
<svg viewBox="0 0 740 260">
  <text class="end" x="230" y="52">Any uptrend day</text><rect class="box" x="240" y="30" width="370" height="34" rx="4"/><text class="strong start" x="622" y="53">37</text>
  <g data-step="2"><text class="end" x="230" y="107">With a pattern</text><rect class="box blue" x="240" y="85" width="370" height="34" rx="4"/><text class="strong start" x="622" y="108">37</text><text class="end" x="230" y="162">Pattern at a support</text><rect class="box blue" x="240" y="140" width="380" height="34" rx="4"/><text class="strong start" x="632" y="163">38</text></g>
  <g data-step="3"><text class="end" x="230" y="217">Three signs or more</text><rect class="box accent" x="240" y="195" width="380" height="34" rx="4"/><text class="strong start" x="632" y="218">38</text></g>
</svg>
```

| In an uptrend | Cases | Price after 20 trading days |
| --- | --- | --- |
| Any day | 72,733 | +0.8% |
| Pin bar | 1,903 | +0.8% |
| White soldier | 3,578 | +0.7% |
| Engulfing | 1,319 | +0.7% |
| Morning star | 466 | +0.5% |
| Tweezer | 154 | +2.0% |
| Three signs or more | 4,715 | +0.7% |

The tweezer looks good, but there are only 154 cases, and as a trade with a stop it reached the target in just 35 of 100. One good number among many is often only luck.

> **Teacher's note.** This does not prove that Adam cannot trade. It shows that the patterns themselves are not the secret, at least not on daily charts of large companies. What is left is the rest of his method: a small fixed risk, a target larger than the risk, and patience.

## In practice
Read candles as a **description**, in this order:

| Question | Where you see it | What it can change |
| --- | --- | --- |
| Was the day calm or wild? | Length of the whole candle | A wild day means a wider stop, so fewer shares |
| Who won at the end? | Close near the high or near the low | Nothing by itself |
| Was it an important place? | Your levels from part 2 | Maybe today is the day to look again |
| Is there news? | Earnings, a takeover, a central bank | The news matters more than the shape |

**A small exercise.** Open a daily chart of any large company. Cover the right half. Mark every pin bar you can find on the left, and write "up" or "down" for the next 20 days. Then uncover it. After 30 of them you will trust your own count more than any video, this lesson included.

## Watch out
- **Examples are chosen.** Every video shows the three candles that worked. The thousand others are not in the video.
- **Three signs can be one sign.** After a fall the price is near an average, "oversold", and close to an old low, all for the same reason: it fell. That is not three independent witnesses.
- **More patterns, more false alarms.** One of the five patterns appeared on about every tenth day of an uptrend.
- **My rules are stricter and blinder than an eye.** I also did not test candles of weeks or minutes, or downward patterns. The result is only valid for what I tested.

## Check yourself
```quiz
A candle has a small body at the top and a long lower shadow. What happened that day? | Sellers pushed the price far down, but buyers brought it back before the close.
You see a perfect pin bar in the middle of nowhere. What does Adam say? | Leave it. He wants a pattern at a support level and in an uptrend. Alone it is not reliable.
Trades with a pattern won 37 of 100. Why is that no success, although 34 are enough? | Trades on any uptrend day also won 37 of 100. The gain came from the rising shares, not from the pattern.
Price at the 50-day line, "oversold", and close to an old low. Are these three proofs? | Hardly. All three appear because the price fell. Real proof would come from something different, such as the company's results.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Candle | Open, high, low and close of one period |
| Body | The part between open and close |
| Shadow | The thin line up to the high or down to the low |
| Pin bar | Small body, one very long shadow |
| Confluence | Several signs point the same way |
| Win rate | How many of 100 trades reach the target |

**One sentence:** a candle tells you about yesterday, clearly and honestly. About tomorrow it says nothing you can count on.
