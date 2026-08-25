# How we found it

[← back to the README](README.md)

The honest version of this story has a turn in the middle. For a long time we
tried to build the indicator out of what he *said*. That produced something
plausible and wrong. What worked was fitting against what he *drew*.

---

## 1. Collect everything

The main journal first: **1,743 posts and 192 images**, andlil.com thread
t=1246, September 2012 to February 2018, kept as raw HTML as well as parsed text
so any parsing decision could be re-checked later.

A second sweep found **1,556 more posts** he had written elsewhere on the same
forum — about 930 of them outside the journal — plus the journals of the traders
working alongside him and another **268 images**.

That second sweep mattered more than expected. It contained his own alert-code
template, and it turned up the threads where he answered technical questions he
never answered in his own journal.

## 2. Read all of it

Not skimmed. Every post was processed and summarised, hunting for anything that
constrained what the formula could be: a number legible in a screenshot, a
remark about what the indicator does on a quiet day, an answer to somebody
else's question.

That produced **9 hard constraints** — things the real formula had to satisfy:

- it rests at 1 when nothing is happening
- 2 means excess
- the buy and sell curves are **not** mirror images of each other
- it uses price and time only
- the same parameters work on DAX, CAC and EUR/USD, from M1 to M30
- the two curves widen with volatility *"comme des bandes de Bollinger"*
- there is a volatility component "integrated into the code"
- his published live readouts multiply to values on both sides of 1
- entries are placed near the extreme of the preceding move

## 3. Five candidate families

Each one formally specified and runnable: directional flow ratio, RS ratio of
the RSI, displacement, stagnation-and-acceleration, RSI divergence.

Every one was swept over 13 years of minute data. The directional-flow family
survived best on the constraints. **None of them made money**, which was the
first sign that the economic answer would not depend on which formula was right.

## 4. The first reconstruction — plausible, and wrong

Assembling the surviving family against all 9 constraints gave:

```
E_sell = 2 · [W_3(up)/W_3(flow)] · √( W_10(flow) / W_120(flow) )
```

fired on the crossing up through 2. It satisfied 8 of the 9 constraints, and we
published it at 80% confidence.

It was wrong. Not absurdly — the same family, the same idea — but wrong in both
the terms and the trigger. We had matched his *descriptions*, and descriptions
are loose enough that several formulas fit them.

## 5. The turn: fit against his drawn curves

Three of his screenshots have an indicator pane legible enough to extract. So
instead of matching prose, we recovered **his actual plotted curves from the
pixels**, minute by minute — about 1,900 minutes of his own line.

For each image the value scale is read from that image's own gridlines,
identified by colour. The time axis is calibrated by extracting the price line
from the chart and grid-searching the mapping that best correlates it against
real market data. **Nothing about the indicator is used to align anything** —
that check has to stay independent, or the whole comparison is circular.

Then roughly **120,000 candidate equations** were scored against those curves on
four criteria: does it rest at 1, does it reach 2–4, does it track his line, and
does it fire when he fires.

Fitting on *signals* rather than on correlation was the second important choice.
A curve can correlate well and still fire in the wrong places, and the firing is
what he actually traded.

## 6. Three methods, one answer

The structure was found three independent ways:

1. **Forward compositional search** — build candidate forms from primitives and
   score them.
2. **Winners versus losers** — take the equations that scored well, take the
   ones that scored badly, and ask what separates them.
3. **Blind sparse regression in log space** — no candidate list at all; let a
   sparse fit pick its own terms.

All three landed on a ratio of directional shares at two clocks, times an
amplitude term. That convergence is the main reason we believe it, more than any
single correlation.

It also explained something we had not been looking for: `sh_p(dn)` is exactly
`1 − RSI_p/100`, so the recovered form is a ratio of RSI loss-shares — and all
three of his 2015 charts are labelled ELENA, his RSI-based evolution. The fit
and the label agreed without being asked to.

## 7. The chart we nearly threw away

One screenshot had been set aside for months as unusable. It extracted cleanly,
its time mapping agreed with its own axis labels, and yet nothing could align it:
correlation about 0.00 against the DAX on 10 August 2015, the day it was posted,
while the same code reached +0.6 to +0.8 on the other two.

Then we read the post around it. teg54 wrote that it was *"le screenshot de la
journée du 03/08 avec ELENA"*. He posted it on 10 August; it shows the session of
**3 August**. Against that day it aligns at **r = 0.970**.

Because it had never been part of any fit, that session became the held-out
test — and it is now the strongest single piece of evidence in the study. A
chart that could not be matched turned out to be a chart matched to the wrong
day.

![The held-out session](images/held-out-session.png)

## 8. The black bars

Six March-2014 screenshots carry a strip of black bars below the price, which he
described only as *"barres noires … intégrées dans le code"*.

We extracted them and searched for what turns them on. The answer:
**three-hour average bar amplitude at least ~7% above its own three-day
baseline**, the threshold being the 60th percentile of the ratio's own
distribution — so it transports to other charts without being refitted.

Then the check that mattered: the window pair fitted to his *entry timing* lands
on 275 minutes over 1000, which is the same pair read off the *geometry* of those
2014 screenshots. Two unrelated measurements, one answer. It is the only hidden
parameter in this study where that happened.

## 9. What we tried that failed

Worth stating, because a list of successes is not a method.

- **Volatility-referenced state** — gates, ratchets, stagnation-plus-acceleration.
  33,000 configurations. Nothing honest beat the stateless form.
- **Multi-fast-period composites** — a wash.
- **Sum-type cross-side coupling** — turned out to be algebraically already
  present, since `sh(dn) + sh(up) = 1`.
- **A time-of-day window for the black bars** — wins on one chart when fitted to
  that chart's own answer, and does not transfer. Rejected.
- **mammon's charts as validation.** We cited his 2016 chart as independent
  confirmation, and then withdrew it. He said plainly that he wrote his own code
  and did not know teg54's — *"mon code n'a aucun rapport avec le sien (que je ne
  connais pas!)"*. His curves are evidence about his own implementation, not
  about teg54's formula. He is no longer used as validation anywhere.

## 10. Trying to break it

Four independent adversarial passes, whose job was to attack the conclusions
rather than support them. They produced two corrections worth more than any
confirmation:

**A timezone bug.** The fingerprint tool assumed the market feed ran an hour
behind the Paris clock. It does not. The endpoint readouts had been measured an
hour away from the chart's right edge, so the widely-quoted *"matches his
readouts to within 0.05"* was wrong and has been withdrawn. Corrected, the shape
match improved and the endpoint match got worse.

**Two profitable configurations that were not.** Both survivors from the first
round died once we corrected for having tested 432 of them (White's reality
check, p = 0.85 and 0.98).

---

Where this leaves the reconstruction — the numbers, and what they do and do not
prove — is in **[CONFIRMATION.md](CONFIRMATION.md)**.
