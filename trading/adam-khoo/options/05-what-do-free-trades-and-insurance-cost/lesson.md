# What do a "free" trade and insurance really cost?
Summary: A trade without a price still has a risk, and insurance against a crash costs you a part of every good year. Before you add options, ask whether a smaller position would do the same job. Most of the time it does.
Source: Adam Khoo's public videos [How to Buy 100 Shares at 1/4 the Cost](https://youtu.be/JN-7zclnmMg), [Trading for a Living, part 3](https://youtu.be/Jan3WRZxoTM), [Is the Stock Market Really Crashing? Protect with Put Options](https://youtu.be/M23vg1xvuAk) and [Stock Market September Bear?](https://youtu.be/bTw4CIUqUMc), read as transcripts. Real results: the Cboe S&P 500 5% Put Protection Index, [data from Cboe](https://cdn.cboe.com/api/global/us_indices/daily_prices/PPUT_History.csv). Prices: Yahoo Finance to 30 December 2026
Kind: video
Learned: 2027-01-01
Level: Advanced
Tags: trading, Adam Khoo, options, synthetic, leverage, hedge, protective put, insurance
Series: Adam Khoo: Options
Part: 5

## The big idea
A shop offers you a television for 0 today. You take it home, happy. Was it free? Read the contract: you pay later, and how much depends on something you do not control.

The opposite exists too: an insurance you pay every month, although the house never burns.

Both are in the options toolbox. Let us see what they cost.

```compare
Two prices that mislead you | Look at what you can lose, not at what you pay today.
The "free" trade | You pay 0 today | You can lose thousands, as if you owned 100 shares
* The insurance | You pay a little every month | You can lose every premium, year after year
```

## How it works
### The trade that costs nothing
He wants to own a share without paying for it. So he **buys a call** and **sells a put** at nearly the same price. The money from the put pays for the call ([15:31](https://youtu.be/JN-7zclnmMg?t=931)).

| Starbucks, June 2021 | 100 shares | Call and put together |
| --- | --- | --- |
| You pay | 11,256 | 0, he even receives 55 |
| The broker blocks as a deposit | nothing | 2,621 |
| The share rises by 8 | +800 | about +800 |
| The share falls by 30 | −3,000 | about **−3,000** |

The last line is the point. It behaves like 100 shares, in both directions. Adam says so too, and he tells you to use it only for short trades with a stop ([0:00](https://youtu.be/JN-7zclnmMg?t=0)). It is **borrowed** exposure. The price of zero says nothing about the risk.

```drawing
An "almost free" trade | Adam's example on ARKF, 29 November 2021: buy a call at 49, sell a put at 46, receive 5.
step | The share stands at 47.49. Between 46 and 49 nothing happens. He calls it a big zone without loss.
step | Two trading days later it closes at 44.08, already below the zone.
step | On 31 December it stands at 40.85. Whoever kept the trade lost 510 per contract. The blocked deposit was 999, so that is half of it.
<svg viewBox="0 0 740 320">
  <rect class="box ghost" x="60" y="59" width="520" height="57"/><text class="start" x="592" y="65">call at 49</text><text class="start" x="592" y="122">put at 46</text><text class="sub" x="400" y="89">zone without loss</text><circle class="dot" cx="70" cy="88" r="7"/>
  <g data-step="2"><path class="line blue" d="M70 88L113 84L127 107L141 152"/><circle class="dot warm" cx="141" cy="152" r="7"/><text class="strong end" x="129" y="170">44.08</text></g>
  <g data-step="3"><path class="line warm" d="M141 152L156 152L170 196L213 191L227 156L241 136L256 167L270 183L313 204L327 217L341 205L356 232L370 223L413 245L427 208L441 207L456 196L513 196L527 215L541 223L556 204L570 214"/><circle class="dot warm" cx="570" cy="214" r="7"/><text class="strong start" x="592" y="220">40.85: −510</text></g>
  <text class="sub" x="70" y="300">26 Nov</text><text class="sub" x="570" y="300">31 Dec</text>
</svg>
```

With a stop he would have lost less, but the zone was gone after two days. One year later the share stood at 14.27.

### The insurance that costs a lot
You own shares and you fear a crash. You buy a put. If the market falls, the put rises. In October 2019 Adam explained three ways to do this ([15:30](https://youtu.be/M23vg1xvuAk?t=930)). He showed real prices:

| October 2019, the fund SPY at about 288 | Price | At the end |
| --- | --- | --- |
| Put at 288, until 24 December | 932 | SPY stood at 321. The put was worth **0** |
| Put spread 288 and 260, until 8 November | 508 | SPY stood at 309. Worth **0** |

That is not a mistake. Most of the time a house does not burn. But what does it cost if you do it always? The exchange has an index for this as well: it owns the S&P 500 and buys a put 5% below the price, every month.

| January 1988 to December 2026 | Per year | 1.00 became | Deepest fall |
| --- | --- | --- | --- |
| S&P 500 | 11.3% | 64 | −55% |
| S&P 500 with insurance | 7.8% | 19 | −42% |
| **70% S&P 500 and 30% government bills** | 9.0% | 29 | −42% |

```drawing
Three ways through 39 years | The same deepest fall, but a very different price for it.
step | The index alone: 1.00 became 64. But once it lost 55% on the way.
step | With a put every month: the deepest fall was 42%, and 1.00 became 19.
step | With 30% in government bills and no options at all: also 42%, but 1.00 became 29.
<svg viewBox="0 0 740 270">
  <text class="start" x="30" y="60">Index alone</text><rect class="box" x="210" y="36" width="384" height="38" rx="4"/><text class="strong" x="402" y="60">64</text><text class="start" x="610" y="60">fall −55%</text>
  <g data-step="2"><text class="start" x="30" y="130">With insurance</text><rect class="box warm" x="210" y="106" width="114" height="38" rx="4"/><text class="strong" x="267" y="130">19</text><text class="start" x="610" y="130">fall −42%</text></g>
  <g data-step="3"><text class="start" x="30" y="200">70% and 30% bills</text><rect class="box accent" x="210" y="176" width="174" height="38" rx="4"/><text class="strong" x="297" y="200">29</text><text class="start" x="610" y="200">fall −42%</text></g>
</svg>
```

The simple mix gave the same protection and cost less. You do not need to understand one option for it.

### When does the insurance pay?
| The fall | S&P 500 | With insurance |
| --- | --- | --- |
| February to March 2020, fast | −34% | **−12%** |
| January to October 2022, slow | −24% | −22% |
| October 2007 to March 2009, long | −55% | −42% |

It helps in a **fast** crash. In a slow fall you buy a new, expensive put every month, and the market falls just a little each time. In 2022 the insurance was almost useless.

> **Teacher's note.** Here Adam deserves respect. In 2019 he taught this protection and called it essential. In 2023 he said openly that he had done it for about twelve years, that it paid only 3 times in 10, and that it was not worth it ([15:37](https://youtu.be/bTw4CIUqUMc?t=937)). He changed his mind because of the results. My data says: his later opinion is the right one.

### His examples, all together
I followed the examples with a date and a price in the videos I used for this module. One more complicated trade from 2019 is missing.

| Date | Trade | End |
| --- | --- | --- |
| Jan 2019 | Covered call on Intel | Gain, but less than without the call |
| Feb 2019 | Covered call on Microsoft | Gain, but less than without the call |
| Feb 2019 | Sold a put on Coca-Cola at 44 | Kept 57 per contract |
| Oct 2019 | Bought a put on SPY | Lost 932 |
| Oct 2019 | Bought a put spread on SPY | Lost 508 |
| Jun 2021 | Call and put on Starbucks | Gain of about 900 |
| Aug 2021 | Sold a put on AMD at 96 | Kept 242, missed a large rise |
| Nov 2021 | Put spread on JPMorgan | Kept 82 |
| Nov 2021 | Call and put on ARKF | Lost about 510, if kept |

Nine examples prove nothing. But they show the character of each tool very well: small steady gains for sellers, large misses, and total losses for buyers of insurance. The results are mine, calculated from the closing price on the last day. He may have closed some of them earlier.

## In practice
### First try it without options
| Your wish | With options | Without options |
| --- | --- | --- |
| "I want to buy cheaper" | Sell a put | Give a normal order at your price |
| "I want some income" | Sell a call | Sell a few shares, or buy a company that pays a dividend |
| "I am afraid of a crash" | Buy a put | Own fewer shares and more cash |
| "I want to earn more with less money" | Call, or call and put together | Accept that this means borrowing |
| "I think it will rise fast" | Buy a call | Buy a small position |

The right column is boring, cheap, and you can explain it to your family.

### Your decision
```decision
Should I use options? | Answer for one trade, not in general.
Can you say in one sentence what you lose in the worst case, in money?
No | Do not trade it. Go back to part 1 and draw the picture.
Yes, and a normal order would do the same | Take the normal order.
Yes, and I want to own or sell 100 shares anyway | A cash-secured put or a covered call can fit. One contract, on paper first.
Yes, it is a bet | Use the rules from module 4: 1% risk, calculated with the whole loss.
```

## Watch out
- **"Only the deposit" is a trap.** The broker blocks 2,621 and you have 11,000. Can you do four of them? Yes, and a fall of 25% takes everything.
- **Options can be used early.** The buyer of an American option can use it on any day. That is rare, but it happens, often just before a dividend.
- **A promise of income for life.** At the end of one video he says that trading is the only skill that guarantees an income ([45:12](https://youtu.be/Jan3WRZxoTM?t=2712)). No skill guarantees that, and the numbers in module 4, part 5 speak against it.
- **Tax and paperwork.** Options have special rules in many countries. Learn yours before the first trade, not after the first year.

## Check yourself
```quiz
You buy a call at 100 and sell a put at 100. You pay nothing. The share falls to 80. What is your result? | −20 per share, or −2,000 per contract. It behaves like 100 shares.
Your portfolio should not fall more than about 40% in a crash like 2008. Options or a mix? | The mix was cheaper in the past: 70% shares and 30% government bills had the same deepest fall as the insured portfolio, and earned more.
In which year did a put every month help more, 2020 or 2022? | 2020. The fall was fast. In 2022 the market fell slowly, and the insurance cost almost as much as it paid.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Synthetic shares | A bought call and a sold put, which together behave like 100 shares |
| Leverage | You move more money than you own |
| Hedge | A second position that gains when the first one loses |
| Protective put | A put you buy as insurance for your shares |

**The module in five lines**
1. The buyer pays for time. He must be right, and in time.
2. A premium is revenue, not profit. About 22% a year became 8%.
3. A covered call sells your best months.
4. Win rate, gain and loss must come from the same exit rule.
5. Before you buy insurance, own less. It was cheaper.

Next comes module 6: your head, your rules, and the whole portfolio.
