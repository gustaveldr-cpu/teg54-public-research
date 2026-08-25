# Is the match real?

[← back to the README](README.md)

Short answer: the structure and the timing are established. The point-by-point
match is good but not perfect, and we separate what we can prove from what we
only believe — because the profitability result does not depend on the second
part.

---

## What his screenshot looks like

This is the source. Untouched, as he posted it on 8 September 2015:

![teg54's original screenshot](images/teg54-screenshot-2015-09-08.png)

The indicator pane is the lower half. Everything below comes out of those pixels.

## The curves, side by side

![Side by side](images/side-by-side.png)

Panel ① is his original screenshot. Panel ② is its indicator pane. Panel ③ is
our market data. Panel ④ is our reconstruction. All four share one time axis, so
any vertical slice is the same minute in all four. Panels ② and ④ are drawn to
the same value scale.

Zoomed in on the buy curve:

![His curve against ours](images/his-curve-vs-ours.png)

## Correlation, per session and per side

Three of his screenshots have a legible indicator pane. One of them was **held
out completely** — no fitting of any kind ever saw it.

| Session | Buy | Sell | Status |
|---|---|---|---|
| 2015-08-25 | **+0.73** | **+0.74** | fitted |
| 2015-09-08 | **+0.77** | **+0.59** | fitted |
| 2015-08-03 | **+0.71** | **+0.68** | **held out** |

Mean across the fitted sessions: **+0.71**. On the held-out session: **+0.69**.

That ratio — **0.98** of the in-sample figure — is the number worth pausing on.
A fitted formula normally degrades when it meets data it has never seen. This
one barely moves.

![Second fitted session](images/overlay-2015-08-25.png)

## The signals, which matter more than the shape

Correlation says whether two lines look alike. What matters is whether the
indicator *fires* when his fired.

| | His fires | Ours | Matched | False |
|---|---|---|---|---|
| Two fitted sessions | 8 | 6 | **4** | 2 |
| Held-out session | 2 | 3 | **2** | 1 |
| **Total** | **10** | **9** | **6** | **3** |

On the held-out session the sell side is exact: he fired once, we fired once, on
the same event, one of the two matches landing to the minute.

![The held-out session](images/held-out-session.png)

### Is that luck?

A circular-shift null test slides our fires around the session 841 times and
counts how often chance does as well. It does not, at **p = 0.012**.

On the fitted sessions, a permutation test on fire timing gives **p < 0.0001**.

Re-running everything from a different warm-up start date produces **identical
events**, so this is not an artefact of where the calculation began.

### When it fires, it fires on his bar

Across matched excursions, the median timing error is **1.0 minute**.

We checked whether our scoring was being generous about arms versus fires. It is
not — the correction turned out to be inert, because our curve emits exactly one
fire per arm. **The defect is which excursions exist, never when.**

## The alignment, proved without the indicator

This matters more than it sounds. Compare two curves an hour out of register and
you can manufacture agreement or disagreement at will. The alignment is
established twice, and neither method uses the indicator.

**Session hours.** The DAX future trades 08:00–22:00 Paris time. Our feed spans
exactly 08:00–22:00 on these dates.

**Price-path correlation.** We extracted the price line from his screenshot's
pixels and slid it against our price series. It peaks at **zero offset
(r = 0.861)** and falls away symmetrically:

```
  offset   −60min   −30min     0     +30min   +60min
      r     0.725    0.801   0.861   0.725    0.516
```

The day itself was confirmed the same way: correlating that extracted price path
against every trading day of 2015 ranks **2015-09-08 first**.

The value scale is checked independently too. His right-axis labels are drawn at
the height of the value they report — his red label reads 0.75, and our pixel
calibration puts it at **0.77**.

For the held-out chart, the price-path alignment against 3 August 2015 reaches
**r = 0.970**.

## The black bars, recovered from pixels

On the testable March-2014 charts, the independently extracted curves cross 2
eight times, and **exactly one crossing falls inside each bar grouping** — his
post #1136 gate, recovered from pixels, discarding five of eight raw signals. A
pooled circular-shift null ranks the true alignment **1 of 79**.

The bars are amplitude, not direction: all four amplitude proxies are
interchangeable and all four beat both directional ones.

**Honest limit.** Held-out transfer between charts is positive in all three
folds but weak in two. The family is identified; the exact cell is not.

Here is the fitted session of 8 September with the regime term drawn in. The
pale line is teg54's own recovered curve, the thin line is the equation without
the regime term, and the darker line is the equation with it:

![The regime term, on the fitted session](images/compare-2015-09-08.png)

The regime term is what lets the curve reach his selectivity at a sensible
number of fires. Without it the champion needs 11 fires to land its 6 hits; with
it, 9 — and 7 once the one-signal-per-episode rule he documented is applied.

## A hypothesis we killed by counting

His 2014 chart has two-colour signal dots, and we thought they marked which
signals the black-bar gate accepted and which it rejected. Counting says that
rule predicts colour **at chance (0.409)**.

They are the **open and close of a single excursion (0.909)** — his arm and his
fire, drawn on his own chart, with the mark on the completion. Which
independently confirms the arm/fire rule from post #1087.

---

## What is proven, and what we only believe

We keep these apart deliberately.

### What the evidence establishes

- **The structure**, found three independent ways.
- **The timing** — median 1.0 minute error on matched events, p = 0.012 on a
  held-out session, p < 0.0001 in sample.
- **The scale** — rest at 1 and excess at 2 fall out of the arithmetic with no
  calibration constant anywhere.
- **The economics** (see [BACKTEST.md](BACKTEST.md)), which hold for every
  formula family tested, not just this one.

### What we believe but cannot prove

That the remaining gap between his line and ours is his **data feed**, not our
maths.

The case is decent. The pixel extraction is clean — noise is about 1.5% of the
variance, so the data would support a correlation up to **0.993** if the maths
were exact. Yet a 300-tree learner given 90 features plateaus at the same
**0.66** that five linear terms reach. The leftover is simply not expressible in
that feature space, which is what a *data* difference looks like and not what a
wrong *formula* looks like.

His broker quoted an IT-Finance CFD on the DAX. Our bars are histdata
aggregates. Different products, different prints. That would blur point-by-point
correlation while leaving event timing intact — and event timing is exactly what
survives.

We think this is right. We cannot demonstrate it, because we do not have his
feed, and we mark it as interpretation everywhere it appears.

### Where that argument runs out

It does not explain everything, and we are not going to pretend it does.

- We reproduce **6 of his 10** entries. That ceiling has stood since the fitting
  round began.
- Round 8 tested directly whether the four misses were a volatility-regime
  effect. **They were not.**
- His curve is more selective than any smooth product of powers: his events sit
  at the **96th percentile** of his own line, ours at the **57th**. Least squares
  assigns the right structure an exponent about 2.5× too small.

Something about *which* excursions he acted on is still not in our equation. So
we are not claiming a perfect one-to-one reconstruction. We are claiming the
family is right, the timing is right, and part of the residual is honestly still
open.

## A correction this produced

Worth stating plainly rather than quietly fixing.

Our fingerprint tool assumed the market feed ran an hour behind the Paris clock
on his charts. It does not — the feed sits at a fixed UTC+2, matching Paris in
September and running an hour ahead in March.

| Measure | As previously reported | Corrected |
|---|---|---|
| DAX readout error | 0.048 | **0.877** |
| CAC readout error | 0.123 | **0.227** |
| Shape features matched | 1 of 5 | **4 of 5** |

The endpoint readouts were being measured an hour from the chart's right edge,
so the earlier claim of *"matches his readouts to within 0.05"* is withdrawn.
The shape features moved the other way, and by more — one had been tested at
07:00, before the feed's first bar of the day, so it could never have passed.

The full-curve comparison supersedes the endpoint test anyway. It weighs about
1,900 minutes of his line against ours, instead of a single instant.

## Confidence

**80%** that the formula family is right. Not higher, because he never published
his code and the evidence base is three sessions from August and September 2015.
The parameter values are much less certain than the structure.

And none of this touches profitability. A perfect reconstruction of an indicator
that loses money is still an indicator that loses money —
**[BACKTEST.md](BACKTEST.md)**.

## Check it yourself

```bash
python3 elasticiteg.py --csv DAT_ASCII_GRXEUR_M1_2015.csv --date 2015-08-03 \
                       --compare data/teg54_curve_2015-08-03.csv
```

`data/teg54_curve_2015-08-03.csv` is his own curve for the held-out session,
recovered minute by minute from his screenshot. The command prints the
correlation, his fire events, ours, and how many match.
