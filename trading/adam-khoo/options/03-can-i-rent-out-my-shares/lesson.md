# Can I rent out my shares?
Summary: With a covered call you sell your right to a big rise for a small payment today. In quiet times it is a nice extra. Over many years it cost a lot, because most of the profit from shares comes from a few strong periods.
Source: Adam Khoo's public videos Generate Monthly Income with Covered Call Options, [part 1](https://youtu.be/p8B20X7LbDs) and [part 2](https://youtu.be/zWykPL45i-8), read as transcripts. Real results: the Cboe S&P 500 BuyWrite Index, [data from Cboe](https://cdn.cboe.com/api/global/us_indices/daily_prices/BXM_History.csv). Share prices: Yahoo Finance to 30 December 2026
Kind: video
Learned: 2027-01-01
Level: Intermediate
Tags: trading, Adam Khoo, options, covered call, income, BuyWrite index
Series: Adam Khoo: Options
Part: 3

## The big idea
You own a flat. A developer gives you 183 today. In return, he may buy your flat at a fixed price, a little above today's price, in the next six weeks.

Most of the time he does not come, and the 183 are a nice present. But one day the city builds a park next door, and the price jumps. On exactly **that** day he comes.

This is a **covered call**: you own 100 shares, and you sell somebody the right to buy them.

```drawing
A covered call on Intel | Adam's example: the share stands at 47.08. He sells the right to buy at 48 and receives 1.83.
step | This is the share alone. It rises and falls with the market.
step | With the call you are always 1.83 better off, as long as the share stays below 48.
step | Above 48 your line becomes flat. You earn 2.75 at most, and everything above belongs to somebody else.
<svg viewBox="0 0 740 320">
  <path class="line" d="M50 190H690"/><text class="sub start" x="52" y="182">no gain, no loss</text>
  <path class="line dashed" d="M90 300L610 40"/><text class="start" x="616" y="40">share alone</text>
  <g data-step="2"><path class="line accent" d="M90 263L347 135"/></g>
  <g data-step="3"><path class="line accent" d="M347 135H650"/><circle class="dot accent" cx="347" cy="135" r="7"/><text class="strong" x="347" y="114">48</text><text class="strong start" x="470" y="162">with the call: +2.75</text></g>
  <text class="sub" x="370" y="314">share price on the last day</text>
</svg>
```

## How it works
### His calculation
He sells calls with about 30 days to go, at a strike a little above the price, when he thinks the share will go sideways ([1:43](https://youtu.be/p8B20X7LbDs?t=103)). For Intel: 1.83 on 47.08 is 3.9% for 43 days. Nine times a year makes 34.9% ([14:55](https://youtu.be/p8B20X7LbDs?t=895)).

For Microsoft he adds it up: 10% growth, 2% dividend and 15% premium, together 27% a year ([7:12](https://youtu.be/zWykPL45i-8?t=432)).

Do you see the mistake in the second sum? You cannot have **all** of it. If Microsoft grows strongly, your shares are sold and you do not get the growth. If it falls, you keep the premium and the fall. The three numbers never come fully at the same time.

### What happened to the two examples?
| | Intel, January 2019 | Microsoft, February 2019 |
| --- | --- | --- |
| Share price | 47.08 | 110.97 |
| He sells the right to buy at | 48, for 1.83 | 115, for 1.68 |
| Price on the last day | 51.66 | 123.37 |
| Result with the call | **+2.75** | **+5.71** |
| Result without the call | +4.58 | +12.40 |

Dividends are not included. Nobody lost money. But in both cases doing **nothing** was better. With Microsoft his order was not yet filled when the video ended, so that one is a calculation.

He calls it a strategy with which you cannot lose ([9:29](https://youtu.be/zWykPL45i-8?t=569)), if you own good companies. That depends on what you call losing. If you sell at 115 and the share costs 123 afterwards, your account shows a profit. You still have fewer shares than before for the same money.

### Twenty years of covered calls
The exchange publishes an index for this too: own the S&P 500 and sell a call on it every month.

| Per year, with all income | With covered calls | Just owning the S&P 500 |
| --- | --- | --- |
| March 2004 to December 2026 | 6.3% | 10.7% |
| January 2010 to December 2026 | 7.2% | 13.7% |
| Deepest fall since 2004 | −40% | −55% |

```drawing
From January 2010 to December 2026 | 1.00 in the same 500 companies.
step | With a call sold every month, 1.00 became 3.26.
step | Without doing anything it became 8.83.
<svg viewBox="0 0 740 200">
  <text class="start" x="30" y="64">Covered calls</text><rect class="box warm" x="190" y="40" width="163" height="38" rx="4"/><text class="strong" x="271" y="64">3.26</text>
  <g data-step="2"><text class="start" x="30" y="134">Shares only</text><rect class="box accent" x="190" y="110" width="441" height="38" rx="4"/><text class="strong" x="410" y="134">8.83</text></g>
</svg>
```

Why such a big difference? Because you sell the strong months. I checked my 27 companies: a strike 3.6% above the price, as in his Microsoft example, 55 days ahead. The share ended above it in **39 of 100** cases, and then by 7% on average.

> **Teacher's note.** The index sells at the current price, so it gives away every rise. Adam sells a bit higher and keeps a part of the rise. A second index from the same exchange sells higher strikes, and it came much closer to the market: 10.8% against 11.3% a year since 1988. So the distance matters a lot. But it also did not **beat** the market, and nobody has to do anything for the 11.3%.

### A surprise: lessons 2 and 3 are the same
Compare the two pictures: a small fixed gain on top, and almost the whole fall below. Owning a share and selling a call at 48 gives nearly the same result as selling a put at 48 and keeping the cash.

| | Sell a put | Own the share and sell a call |
| --- | --- | --- |
| Best case | You keep the premium | You keep the premium and the way to the strike |
| The share falls by half | You carry it | You carry it |
| The share doubles | Not for you | Not for you |

So if you do both, you do not have two sources of income. You have the same bet twice.

## In practice
### When a covered call makes sense
| Situation | Covered call? |
| --- | --- |
| You want to sell the share soon anyway, at 48 | Yes. You are paid for an order you wanted to give |
| The share is far above your value, and you would like to sell a part | Yes, on that part |
| Your best company, which you want to keep for 10 years | No. You sell the years that matter |
| A share that has fallen, "to earn something meanwhile" | Careful. If it jumps back, you are not there |

### A test with one sentence
Say it aloud before you sell: **"I am happy to sell my shares at this price, even if they cost 30% more next month."** If you cannot say that, do not sell the call.

### Count the whole result
After each call, write down two numbers:

| | Example Intel |
| --- | --- |
| What I have with the call | +2.75 |
| What I would have without it | +4.58 |
| Difference | **−1.83** |

If you only write down the premium, every month looks like a success.

## Watch out
- **Selling can cost tax.** If your shares are called away, this is a sale. With an old position and a large profit, the tax can be bigger than the premium. The rules are different in each country.
- **You need 100 shares.** For a share at 400 that is 40,000 in one company. Do not buy more than your plan allows, only to reach 100.
- **Never sell a call without the shares.** A share has no upper limit, and so your loss has none.
- **Funds that do this for you** often advertise high monthly payments. Compare the **total** result with the index, not the payment.

## Check yourself
```quiz
You own 100 shares at 60 and sell a call with strike 65 for 1. The share ends at 80. What is your result? | 5 + 1 = 6 per share. Without the call it would be 20.
In which market does a covered call help most? | In a quiet one, where the share goes nowhere for months. In a falling market it helps a little, and in a strong market it costs.
Your account shows "options income: 1,680 this year". Was it a good year? | You cannot know yet. Compare with what the same shares would have brought without the calls.
```

## Keep this
| Term | Meaning |
| --- | --- |
| Covered call | You own the shares and sell somebody the right to buy them |
| Called away | The buyer uses the right, and your shares are sold |
| Capped | Your gain has an upper limit, your loss does not |

**One line:** sell a call only on shares you want to sell.

Next: a strategy that wins 78 times in 100. Where is the catch?
