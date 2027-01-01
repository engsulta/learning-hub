# Which way is it going?
Summary: A chart shows steps, not a line. If the steps go up, the trend is up. Two averages help you see it without guessing. They make the ride calmer, but in my test they did not make you richer.
Source: Adam Khoo's public videos [How to Decode New Uptrends, part 1](https://youtu.be/GwNx9bU5sUE), [Stock Market Correction! What Happens Next?](https://youtu.be/OBmcK8pTdFU) and [US Stocks Crash?](https://youtu.be/oq3B28tS6c4), read as transcripts. I tested his rules with daily prices of 27 large US companies and the S&P 500 up to 30 December 2026 (Yahoo Finance)
Kind: video
Learned: 2027-01-01
Level: Beginner
Tags: trading, Adam Khoo, charts, trend, moving average, uptrend, downtrend
Series: Adam Khoo: Charts and entries
Part: 1

## The big idea
Watch the sea for one minute and you cannot tell if the tide is rising. Every wave comes in and goes out again. Put a stick in the sand where each wave ends. If the next stick is always a little higher, the tide is coming in.

Share prices move the same way: up, back, up, back. The direction is in the steps.

```drawing
How to read the steps | Look at the turning points, not at the last day.
step | An uptrend: every high is higher than the last one, and every low is higher too.
step | A downtrend: lower highs and lower lows. The jumps in between feel like good news, but each one ends lower.
<svg viewBox="0 0 740 300">
  <path class="line accent" d="M40 250L95 170L130 205L190 115L225 160L290 60"/>
  <circle class="dot accent" cx="95" cy="170" r="6"/><circle class="dot accent" cx="190" cy="115" r="6"/><circle class="dot blue" cx="130" cy="205" r="6"/><circle class="dot blue" cx="225" cy="160" r="6"/>
  <text class="end" x="86" y="156">high</text><text class="end" x="181" y="101">higher high</text><text class="start" x="138" y="228">low</text><text class="start" x="234" y="182">higher low</text><text class="strong" x="170" y="284">Uptrend</text>
  <g data-step="2"><path class="line warm" d="M430 60L485 150L525 105L580 200L620 155L690 250"/><circle class="dot warm" cx="485" cy="150" r="6"/><circle class="dot warm" cx="580" cy="200" r="6"/><circle class="dot blue" cx="525" cy="105" r="6"/><circle class="dot blue" cx="620" cy="155" r="6"/><text class="start" x="533" y="98">high</text><text class="start" x="629" y="148">lower high</text><text class="end" x="478" y="174">low</text><text class="end" x="573" y="222">lower low</text><text class="strong" x="560" y="284">Downtrend</text></g>
</svg>
```

## How it works
### A moving average takes out the waves
Our lemonade stand earns 12 on Monday, 3 on Tuesday, 15 on Wednesday. Is business growing? One day says nothing. The average of the last 50 days does, and every evening you calculate it again. That is a **moving average**: one calm line instead of nervous days.

Adam uses two of them ([7:00](https://youtu.be/GwNx9bU5sUE?t=420)). The 50-day average shows the last ten weeks, the 150-day average about seven months.

```compare
Two lines, two conditions | Both must be true. The crossing alone is not enough.
* The trend turned up | The 50-day line is above the 150-day line | The 50-day line rises | The 150-day line rises or has gone flat
The trend turned down | The 50-day line is below the 150-day line | The 50-day line falls | The 150-day line falls or has gone flat
Nothing decided yet | The lines crossed, but the slow one still goes the other way
```

The second condition is his important point ([8:33](https://youtu.be/GwNx9bU5sUE?t=513)). Many people only look at the crossing and get fooled by short jumps.

### A real chart
```drawing
Microsoft, October 2021 to December 2023 | The signal comes late in both directions. That is how an average works.
step | The closing price. Exciting, but hard to read while it happens.
step | The two averages on top. The faster one follows the price, the slow one hardly moves.
step | 3 March 2022: both conditions for down are true, at 296. The high was months ago.
step | 31 March 2023: both conditions for up are true, at 288. The low of 214 was five months ago.
<svg viewBox="0 0 800 340">
  <path class="line" d="M50 306H730"/>
  <path class="line" d="M60 178L64 172L68 171L70 158L75 150L77 149L81 129L85 120L87 109L91 110L94 109L98 106L102 104L105 119L109 119L113 124L116 114L120 121L122 128L126 114L131 102L133 110L137 138L141 142L144 155L149 157L153 168L155 162L159 150L162 154L166 146L170 170L172 176L177 191L181 164L183 168L187 197L190 191L194 170L198 163L200 156L204 140L207 149L211 163L215 184L217 191L222 182L226 190L228 177L232 189L235 199L239 219L243 218L245 230L249 221L252 201L257 199L261 202L263 230L267 232L272 229L274 209L278 220L283 216L286 209L290 231L294 229L296 213L300 232L303 190L307 188L311 191L313 181L317 173L319 182L324 197L328 213L330 220L335 223L339 211L341 241L345 246L348 252L352 248L356 248L358 239L362 270L365 266L369 254L373 239L375 268L379 266L382 276L386 272L390 247L392 247L396 242L401 247L403 228L407 242L410 241L414 224L418 249L420 252L425 257L430 250L432 271L436 255L441 249L444 249L448 248L452 245L454 214L458 209L461 216L465 207L469 231L472 236L476 240L480 225L482 231L486 219L489 192L493 202L497 196L499 185L503 181L508 178L510 177L515 179L517 183L521 169L525 154L527 154L531 152L534 149L538 142L542 132L544 125L549 121L553 110L556 126L560 113L562 101L567 105L571 112L573 103L578 102L582 115L585 97L589 82L593 97L595 118L599 110L602 122L606 130L610 127L612 138L616 130L618 129L622 121L627 114L630 113L634 110L638 120L640 134L644 145L647 139L651 135L655 119L657 117L661 116L664 124L668 103L672 108L674 92L678 74L681 61L685 61L689 50L692 50L696 48L700 62L702 59L706 54L709 60L713 60L718 54L720 52"/>
  <text class="sub" x="134" y="326">Jan 2022</text>
  <text class="sub" x="280" y="326">Jul 2022</text>
  <text class="sub" x="428" y="326">Jan 2023</text>
  <text class="sub" x="574" y="326">Jul 2023</text>
  <g data-step="2"><path class="line accent" d="M60 170L66 170L71 168L77 165L83 161L88 157L94 152L99 146L108 141L113 137L119 129L124 124L131 119L137 115L142 115L149 119L154 125L160 129L166 134L171 138L178 145L183 150L189 157L195 164L200 166L206 166L212 164L217 167L224 171L229 173L235 174L241 179L246 183L252 186L260 191L265 198L272 207L278 210L284 213L290 216L295 220L301 220L307 217L312 214L318 211L324 208L329 205L336 206L341 206L347 209L353 212L358 215L364 222L369 229L375 236L381 244L386 250L392 252L398 253L404 252L410 251L415 250L421 248L430 248L436 250L442 248L448 247L453 246L459 243L465 241L471 239L477 240L482 238L488 234L494 227L499 221L505 214L511 209L517 205L523 201L528 194L534 185L539 177L545 168L553 160L559 152L565 145L571 138L577 131L583 124L589 118L594 113L600 110L606 110L611 111L617 112L622 114L629 115L635 115L640 117L646 122L652 126L657 126L663 126L668 124L674 122L680 117L685 111L692 105L697 97L703 89L709 81L714 75"/><path class="line warm" d="M60 210L66 207L71 204L77 200L83 196L88 192L94 188L99 184L108 180L113 177L119 172L124 168L131 164L137 160L142 157L149 154L154 153L160 151L166 150L171 149L178 148L183 148L189 148L195 148L200 148L206 147L212 147L217 148L224 149L229 149L235 150L241 151L246 153L252 155L260 158L265 161L272 165L278 169L284 173L290 176L295 180L301 183L307 186L312 188L318 189L324 191L329 192L336 194L341 197L347 200L353 202L358 205L364 207L369 210L375 213L381 217L386 220L392 223L398 224L404 226L410 228L415 228L421 229L430 230L436 232L442 233L448 234L453 234L459 234L465 234L471 234L477 235L482 236L488 237L494 238L499 238L505 237L511 235L517 234L523 231L528 228L534 225L539 221L545 217L553 212L559 207L565 202L571 197L577 193L583 189L589 184L594 179L600 175L606 171L611 166L617 162L622 158L629 154L635 150L640 148L646 145L652 141L657 138L663 134L668 132L674 129L680 125L685 121L692 117L697 113L703 110L709 107L714 104"/><text class="sub start" x="728" y="82">50 days</text><text class="sub start" x="728" y="107">150 days</text></g>
  <path class="line dashed" data-step="3" d="M183 158V62"/>
  <g data-step="3"><circle class="dot warm" cx="183" cy="168" r="8"/><text class="strong " x="183" y="52">Down: 296</text></g>
  <g data-step="4"><circle class="dot accent" cx="500" cy="179" r="8"/><text class="strong end" x="490" y="163">Up: 288</text></g>
</svg>
```

If you sold at 296 and bought back at 288, you saved 3%. That is almost nothing. But you were not there for the fall to 214. Both halves of that sentence are true, and the next table shows they are typical.

### Does it pay?
I let a computer follow the rule for 27 large American companies since January 2000: own the share in an uptrend, hold cash in a downtrend.

| From 2000 to 2026 | Fast lines (20 and 40 days) | Adam's lines (50 and 150 days) | Just hold |
| --- | --- | --- | --- |
| Purchases per company and year | 2.8 | 0.7 | One, at the start |
| Purchases that ended with a gain | 37% | 48% | |
| 1 dollar became (middle company) | 1.80 | 3.30 | 7.10 |
| Worst fall (middle company) | not measured | −52% | −69% |

He is right about the lines: the fast ones get thrown out again and again. He compares them to a speedboat, and the slow ones to a cruise ship ([6:13](https://youtu.be/GwNx9bU5sUE?t=373)).

> **Teacher's note.** He also says that prices tend to keep rising in an uptrend ([26:19](https://youtu.be/GwNx9bU5sUE?t=1579)). For these 27 companies I could not see that. Three months later the average share was up 2.8% from an uptrend, and 2.9% from a downtrend. For the whole S&P 500 there was a small difference: up in 70% of cases against 58%. The rule beat plain holding in 6 of 27 companies.

So what is a trend good for? It tells you **what is**, not what comes. Daily moves were about half again as large in downtrends. The line is a weather report for your nerves.

## In practice
Three lines on a daily chart are enough. Any free chart site can draw them: choose "simple moving average" and type 50, 150 and 200.

| What you see | What it means | What a long-term investor does |
| --- | --- | --- |
| All lines rise, the price is above them | Calm uptrend | Nothing special |
| The price falls below the 200-day line, the line still rises | A normal dip. He says this alone is no sell signal ([4:32](https://youtu.be/OBmcK8pTdFU?t=272)) | Look at the business, not at the line |
| The 50 falls below the 150, and both fall | A confirmed downtrend | Ask again if the business is healthy. Buy in parts |
| The lines cross back and forth | No trend | Ignore the lines |

### When the lines are useless
In March 2020 the market fell like a stone. The signal came near the bottom, and selling then was the worst choice. Adam teaches: after a steep, sudden fall, ignore the averages ([18:39](https://youtu.be/GwNx9bU5sUE?t=1119)). They only help when a trend turns slowly.

He also leaves them alone for companies that jump a lot from one day to the next ([22:31](https://youtu.be/GwNx9bU5sUE?t=1351)).

## Watch out
- **The rule has a hidden exit.** "Only when the change is slow" is easy to say afterwards. On the day itself you must decide if this fall is slow or sudden.
- **PayPal shows the other side.** In May 2024 he pointed to its fresh uptrend, and added that it may not last ([26:19](https://youtu.be/GwNx9bU5sUE?t=1579)). It stood near 64. By July the trend had turned down again, and at the end of 2026 the share was at 56.
- **My test favours holding a little.** Cash earned no interest in it, and there were no costs or taxes. Real costs hurt the rule, interest would help it.
- **27 companies are a sample.** They were all in the Dow Jones index in 2000. Three of the 30 are missing, because I could not get their old prices.

## Check yourself
```quiz
A share rose 12% in two weeks, but the last high was lower than the one before. Is this an uptrend? | Not yet. It needs a higher high and a higher low. So far this can be one of the jumps inside a downtrend.
The 50-day line crosses above the 150-day line, while the 150-day line still falls. What does Adam say? | No signal. The slow line must at least go flat. Otherwise many crossings are only short jumps.
Why does the signal always come months after the low? | An average looks back. The low must first be followed by many higher days before the line turns.
Your friend says: "I only buy in uptrends, so I earn more." What did the test show? | Less, in 21 of 27 companies. What they got was smaller falls, and they paid for it with part of the gain.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Uptrend | Higher highs and higher lows |
| Downtrend | Lower highs and lower lows |
| Moving average | The average price of the last days, drawn as a line |
| Crossover | The fast average crosses the slow one |
| Whipsaw | A signal that turns around right after you follow it |
| Lagging | It reacts after the event |

**One sentence:** the trend tells you how the sea is today, not where the ship will be.
