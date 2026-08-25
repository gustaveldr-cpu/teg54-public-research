# Does it make money?

[← back to the README](README.md)

No. Not in his era, not outside it, not at any spread we could justify, and not
under any version of his own rules. This page is the evidence.

---

## How it was tested

- **In-era sweep** on the DAX, 2013–2015 — his market, his years.
- **Frozen out-of-era validation** on DAX 2016–2019, DAX 2020–2025 and the CAC.
  Frozen means the parameters were fixed in-era and never touched again.
- **Spread 1.0 point**, the CFD cost of his era, with 0.5 / 0.25 / 0 as
  sensitivity.
- **Execution verified look-ahead-free.** Signals act on the next bar, never the
  one that produced them.
- **Multiple-testing corrected.** We ran 432 configurations, so anything that
  looks good gets checked against White's reality check before it is believed.

## The headline

| Test | Result |
|---|---|
| Profitable configurations, his era | **0 out of 87** |
| Profitable configurations, frozen out-of-era | **0 out of 96** |
| Average gross result per round turn | **−0.02 points** |
| Best version including all his money management | **0.905 pts/lot**, against a 1.0 spread |
| Best internally consistent daily result | ~+0.5 pts/day |
| His claimed daily result | **50–200 pts/day** |

Against a random coin flip calibrated on the same trades, his signals score no
better than chance (z −0.75 and −0.20).

Two configurations did look profitable in the first round. Both died under
multiple-testing correction — White's reality check, **p = 0.85 and 0.98**.

## The signals behave exactly like his

This is what makes the result interesting rather than trivial. The
reconstruction is not failing because it is a bad match.

- **~89% of entries** land inside the extreme zone of the trailing hour, against
  his claimed "about 90%".
- **4 to 10 trades a day**, like his.
- Contrary signals arrive within **±30 points**, like his.
- The "100% buy signals day" gating reproduces on his September-2015 anchor chart.
- **And all of this transports** out of era and across instruments.

The behaviour replicates. The money does not.

## His money management is the whole story

teg54 did not just take signals. He added lots to losing positions — up to four —
and took profits at 25-point steps, with a −30/day stop.

That stack is the largest improvement either round produced. It lifts the gross
result to **0.905 points per lot**. The spread was **1.0**. It is still a loss:
**−0.73 points a day**.

And here is what it does to a journal:

| | His indicator | A coin flip, same money management |
|---|---|---|
| Median day | +21.8 pts | +20 pts |
| Winning days | 66% | 64% |
| Winning trades | 77.7% | 70% |
| Mean winning day | +49.8 pts | — |
| **Average per day, after costs** | **−0.73 pts** | **~0 pts** |

A direction-blind null reproduces almost every headline statistic in his
journal. Contrarian averaging with fixed take-profits *looks* like steady daily
income even with no edge at all, because it produces many small wins and rare
large losses.

The losses collect in **5 catastrophic sessions out of 759**. Nobody screenshots
those.

## The catastrophic days cannot be avoided

We spent a whole round on this, because it is the obvious objection: surely you
just skip the disasters?

You cannot, and the reason is structural rather than a failed search.

**They are one position, not one day.** 41 of 41 catastrophic days across four
data blocks are dominated by a single averaged stack that never reaches its
25-point target and exits on the opposite signal or the 17:30 bell. Median
adverse excursion 172 points. A killer position lives 153 minutes with 4 lots; a
winner lives 8 minutes with 1 lot.

**They are invisible beforehand.** Every pre-open feature sits at or below chance
(AUC 0.44–0.53). Catastrophic days open with *smaller* gaps than ordinary ones.
The two catastrophe archetypes — one-way trend days and wide chop days — have
opposite signatures.

**Detecting them in real time works, and acting on it loses money.** Equity at
−60 by noon catches 6 of 8 catastrophes and 0 of 5 best days. But the conditional
expectation of the rest of the day after such a reading is **positive**: +20
points on average, positive 71% of the time. The detector and the profit engine
are the same event. 60% of the five best days crossed −50 points before making
+231.

**Sixteen defenses, one line.** Across 16 unrelated protections, left-tail gain
and right-tail loss lie on a single line at **r = +0.93**, slope **1.21 points
paid elsewhere for every point of tail removed**.

His own documented protections price the same way. The MAE-50 cut from post #636
is significantly *worse* than cutting at random (z −3.4 to −5.7) — the deepest
drawdown is exactly where the 25-point target fills. His −30/day stop costs
**5.78 points a day**, roughly eight times the strategy's entire loss, to buy an
83% tail cut.

**Even a perfect oracle does not save it.** Delete the 10 worst sessions with
hindsight and the out-of-era blocks are still negative (DAX 2016–19: −2.57
points/day). The tail is not what stands between this strategy and profit.

## His one mechanical published record fails replication

He published one fully mechanical track record: 19 positions on the CAC, 78.9%
wins. The odds of that record arising from the process he described are about
**3 in 1,000** (p = 0.003).

## A real edge does exist — just not a usable one

The study is not purely negative, and this is the part we like most.

There *is* a genuine short-horizon mean-reversion effect on the DAX, in exactly
the place he was trading:

- RSBoll-style entries: **+0.27 to +0.43 gross points per trade**
- Significance **z up to 3.4** — real, not noise
- Stable from 2012 through 2025
- A 10-minute contrarian kick worth **+0.86 points** on M5

That is a true market inefficiency. It is also **smaller than the 1.0-point
spread** he was paying. He was looking in precisely the right place; the cost
wins by a hair. Under institutional-grade costs it would be tradeable.

The élasticité-de-fond gate is real too — the gated median flips from −4.18 to
+1.82 points a day in-era — but it is a multi-hour drift filter, not the
indicator. Firing at random in the fond's direction does as well, pure
fond-following with no elasticity does better, and it fails in DAX 2016–2019
where the drift term is zero.

## What is left unexplained

Of the claimed 50–200 points a day:

- The measured mechanical edge explains **approximately zero** after costs.
- At **zero cost**, in his **best year**, we can account for at most **+7 gross
  points a day**.
- **43 to 193 points a day remain unexplained even cost-free.**

"Mechanically profitable as described" is **rejected at ≥97% confidence**.

The residual is discretion that leaves no trace in the indicator, selective
reporting, spread-free accounting — or some mix. We put 85% confidence on that
being the explanation, and we cannot resolve the split between them.

He did say in the journal that he did not count the spread.

## Can the indicator be used at all?

For what it claims to detect — excess, and entries near extremes — it is
genuinely good. As a **timing overlay** on a strategy that already has an
independent edge, nothing here refutes it. We did not test that, because there
was no such strategy to attach it to.

What is refuted is that it makes money on its own at retail costs. Do not trade
it standalone. That specific configuration has been tested about as thoroughly
as anything in this repository, and it loses.

## The lesson

> **A high win rate is not evidence of an edge.**
>
> Averaging down manufactures win rates out of nothing. The only number that
> matters is the average result per trade *after costs* — and that is exactly
> the number a journal of screenshots never shows you.
