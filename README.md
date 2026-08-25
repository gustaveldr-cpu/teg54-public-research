# L'élasticité — rebuilding teg54's indicator, and checking whether it paid

Between 2012 and 2018, a French trader posting as **teg54** kept a public
journal on the [andlil.com](https://www.andlil.com/forum/) forum. Across 1,743
posts he described an indicator he had written himself — *l'élasticité*, later
*ElasticiTeg*. He said it earned him **50 to 200 points a day on the DAX**. He
posted screenshots for six years, answered questions patiently, and never
published the formula. In November 2014 he sold the algorithm to the highest
bidder and stopped explaining how it worked.

This repository rebuilds that indicator from the journal alone, and then tests
honestly whether it makes money.

We think we found the equation. **It does not make money.**

---

## His curve, and ours

teg54 published a screenshot of his indicator running on 8 September 2015. We
recovered his curve from the pixels of that image, computed ours from our
equation on the same day's prices, and put them on the same axes.

![His curve against ours](images/his-curve-vs-ours.png)

The peaks land on the same minutes and reach the same heights. Our line was
never fitted to this picture. The two charts were aligned before the indicator
was involved at all — session hours, plus a price-path correlation that peaks at
exactly zero offset — so the curves are not being nudged into agreement.

---

## The two findings

### 1. The equation is identified

Three independent methods all landed on the same structure: a forward search
over compositional forms, a winners-versus-losers pattern analysis, and a blind
sparse regression in log space. It reaches **r = +0.77** against his own drawn
buy curve, and on a session we never fitted it caught **2 of his 2 entries, one
of them to the exact minute**.

### 2. It does not make money

Swept across 432 configurations and 13 years of minute data: **0 profitable
configurations out of 87** in his own era, **0 out of 96** outside it. Average
gross result **−0.02 points per trade**. His full documented money-management
stack lifts that to 0.905 points per lot, against a spread of 1.0 — still a
loss.

The claim that this was *mechanically profitable as described* is **rejected at
≥97% confidence**.

---

## Why the journal looked so convincing

This is the most useful thing in the study, and it has nothing to do with the
indicator.

teg54 added lots to losing positions and took profits at round numbers. We
simulated exactly that money management, then replaced his indicator with a
**coin flip**:

| | His indicator | A coin flip |
|---|---|---|
| Median day | +21.8 pts | +20 pts |
| Winning days | 66% | 64% |
| Winning trades | 77.7% | 70% |
| **Average per day, after costs** | **−0.73 pts** | **~0 pts** |

The first three rows are what a journal shows you. The last row is what your
account does. Averaging down manufactures a high win rate out of nothing, and
the losses collect in **5 catastrophic sessions out of 759** — the sessions
nobody screenshots.

---

## So was he telling the truth?

Probably not, at least not about the part that matters. It is worth being
careful about which part.

The numbers in his journal are almost certainly real. A 66% winning-day rate and
a 77% win rate are exactly what his money management produces, and a coin flip
running the same rules produces them too. Those numbers are true, and they are
not evidence of an edge.

What the evidence does not support is the step from those numbers to 50–200
points a day. At his cadence, with his rules, at his spread, the measured
mechanical edge explains **roughly zero** of it. Set costs to zero and pick his
best year, and we can still only account for about **+7 gross points a day**.
Between 43 and 193 points a day have no explanation in the indicator. He also
said in the journal that he did not count the spread, which quietly turns a
break-even system into a losing one.

Three explanations remain and we cannot fully separate them: discretion that
leaves no trace in the code, selective reporting, or spread-free accounting.
Most likely a mix. The firm conclusion is the narrow one:

> **There is no way to get his results from his indicator, mechanically, the way
> he described it.** Anyone who bought that algorithm in November 2014 bought a
> coin flip with good manners.

Around 92 posts were also deleted from the journal, 60 to 75 of them from the
window just before the sale.

---

## The four pages

| Page | What is in it |
|---|---|
| **[INDICATOR.md](INDICATOR.md)** | The equation, explained from scratch, and the code |
| **[PROCESS.md](PROCESS.md)** | How we found it — what worked, what failed |
| **[CONFIRMATION.md](CONFIRMATION.md)** | The numbers that say the match is real, and the ones that say it is not perfect |
| **[BACKTEST.md](BACKTEST.md)** | Every profitability test, and why it cannot be improved |

## Run it yourself

[`elasticiteg.py`](elasticiteg.py) is the whole thing in one file. It needs only
`numpy` and `pandas`.

```bash
python3 elasticiteg.py --selftest
```

That checks the indicator's behaviour without needing any market data — that it
rests at 1, that a one-sided burst drives it to 2, that the arm/fire rule works,
and that `sh_p(dn)` really is `1 − RSI_p/100`.

With minute bars from [histdata.com](https://www.histdata.com/), you can rerun
the held-out comparison:

```bash
python3 elasticiteg.py --csv DAT_ASCII_GRXEUR_M1_2015.csv --date 2015-08-03 \
                       --compare data/teg54_curve_2015-08-03.csv
```

`data/teg54_curve_2015-08-03.csv` is teg54's own curve for that session,
recovered minute by minute from the pixels of his screenshot.

---

## Honest limits

- **The reconstruction is confident, not certain.** He never published his code.
  If our family is wrong, finding 1 falls — but finding 2 does not, because it
  holds for every family we tested.
- **We reproduce 6 of his 10 entries, not 10 of 10.** See
  [CONFIRMATION.md](CONFIRMATION.md) for what we think the gap is, and for the
  part of that argument we cannot prove.
- **Two configurations looked profitable at first.** Both died under
  multiple-testing correction. They are reported, not hidden.
- **Discretion cannot be tested.** If his real edge was judgement applied on top
  of the indicator, no backtest can confirm or refute that.

## Provenance

Code and writing here are MIT licensed ([LICENSE](LICENSE)). Quoted forum
material belongs to its authors and to andlil.com; it is quoted for research and
commentary, and the harvested corpus is deliberately not redistributed. Market
data is not included — it comes from [histdata.com](https://www.histdata.com/)
under their terms. See [NOTICE.md](NOTICE.md).

This study discusses public posts and public claims. It does not allege fraud
and makes no claim about anyone's intent. If you are a rights holder and want
something removed, open an issue and it will be.

*Research conducted with [Claude](https://claude.ai) (Anthropic).*
