# The indicator

[← back to the README](README.md)

This page builds the equation up from nothing, then gives the code.

---

## What he said it was

He was consistent about this for years:

> *"2 variables sont prises en compte : le Prix et le Temps, c'est tout !!!!"*
> — post #771

And about the scale:

> *"à la valeur 1, l'élasticité est considérée comme nulle … phases limitées à
> la valeur 2 et +"* — post #771

So: a number that sits at **1** when nothing is happening, rises past **2** when
something is, and is computed from price movement alone. He named it after
elasticity by analogy with a rubber band — stretch it far enough and it snaps
back.

## The one question it asks

Everything follows from a single question, asked every minute:

> **How one-sided is the market's movement right now, compared to how one-sided
> it normally is?**

Take the last few minutes. Add up all the downward movement, add up all the
movement of any kind, divide. That is the *down share* — the fraction of recent
activity that went down. Half and half gives 0.5. A pure sell-off gives 1.0.

Now do the same over a much longer window, several hours, to find out what this
market's normal balance looks like.

Then divide the first by the second. That division is the heart of it:

- As one-sided as usual → **1**. Rest.
- One side owns everything, while the long-run balance is even → **2**. Excess.
- Above 2 → one-sided *and* moving harder than usual.

Nobody had to choose 1 and 2. They are what the division produces. There is no
calibration constant anywhere in this equation, and that is the strongest single
reason to believe the family is right.

## The two amplitude terms

The ratio is then multiplied by two measures of how hard the market is moving.

**Fast** — the last five minutes against the last hour. This is what makes the
curve spike.

**Slow** — the last three hours against the last three trading days. This one
can only push the number *up*, never down: it is off in a calm market and on in
an awake one.

Both are damped by a fourth root, so they shade the curve rather than dominate it.

The slow term is almost certainly his *"barres noires … intégrées dans le code"*
(post #1138) — a volatility component drawn as a strip of black bars under his
chart. We recovered those bars from six March-2014 screenshots and identified
them as exactly this: a three-hour amplitude window against a roughly three-day
baseline, on for about 40% of the session in episodes averaging a bit over two
hours. A "market is awake" gate, not a spike detector.

The detail that convinced us: the window pair read off the *geometry* of those
2014 screenshots and the window pair recovered independently from his *entry
timing* agree with each other. Two unrelated measurements, one answer.

## How a signal is produced

The curve does not fire when it crosses 2. It **arms**.

> *"T'attends que l'élasticité dépasse 2, et quand elle recoupe 1, tu ouvres."*
> — post #1087

So a buy signal has two parts: the buy curve pushes above 2, then comes back
down through 1. The band stretches, then releases, and you enter on the release.
A buy fire goes long, a sell fire goes short.

One wrinkle. His later indicator, EL-NA, has its entry arrows sitting on the
**first bar above 2** (32 of 35 within one bar) — it enters on the stretch. He
changed the rule between 2014 and 2015, so the two eras are not the same
indicator. Telling them apart mattered for scoring our results honestly.

---

## The equation

```
Δc(t)   = close_t − close_{t−1}
up      = max(Δc, 0)        dn = max(−Δc, 0)        flow = up + dn = |Δc|

W_p     = Wilder smoothing over p periods   (ewm, alpha = 1/p, adjust=False)
S_p     = simple moving average over p

sh_p(x) = W_p(x) / W_p(flow)          a side's share of the flow


E_buy (t) = [ sh_5(dn) / sh_144(dn) ]                          one-sidedness, relative
              · ( W_5(flow)  / W_55(flow)  )^0.25              fast amplitude
              · max( 1, S_275(flow) / S_1000(flow) )^0.25      slow regime, rectified

E_sell(t) = the same, with up in place of dn
```

Every parameter: `a = 5`, `b = 144`, `m = 5`, `s = 55`, `g = 0.25`, `M = 275`,
`S = 1000`, arm at `2`, fire at `1`.

**Signal**

```
arm   when the curve crosses UP through 2
fire  when, while armed, it crosses back DOWN through 1
```

Buy fire → long, sell fire → short, stop-and-reverse, flat at the session close.

## It is RSI, taken apart

Worth noting, because it is not a coincidence:

```
sh_p(dn) = 1 − RSI_p / 100
```

The share is the internals of the RSI. So the equation is a **ratio of RSI
loss-shares at two clocks**. All three of his 2015 target charts show ELENA, the
RSI-based evolution of the indicator — and the form we recovered by fitting is
exactly that. The fit and the label agree without having been asked to.

`elasticiteg.py --selftest` checks this identity directly and reports a maximum
difference around 2e-12.

## Why rest lands on 1 by itself

Take a market doing nothing in particular. Its recent down-share equals its
long-run down-share, so the first term is 1. Recent amplitude matches hourly
amplitude, so the second is 1. The slow regime is off, so the rectifier holds
the third at 1.

`1 × 1 × 1 = 1`.

## Why 2 means excess

Suppose the last five minutes went entirely one way: `sh_5(dn) = 1.0`. Suppose
the market's long-run balance is roughly even, which is what a long window on an
index gives: `sh_144(dn) ≈ 0.5`.

`1.0 / 0.5 = 2`.

So 2 is the exact point where one side owns *all* the recent movement while the
market's own history says it should own half. That is a real definition of
excess, and it explains why he treated 2 as the level that mattered.

The self-test measures this rather than asserting it. Six bars of pure selling
after a balanced history gives **E_buy = 2.06**.

## And why it self-normalises

Keep selling and the 144-bar baseline follows you up, so the reading falls back.
The same self-test shows a 60-bar sell-off reading **1.38**, well below the 2.06
of the six-bar burst.

That is the property that makes it an *excess* detector rather than a trend
detector, and it is why a fitted constant was never needed.

---

## The code

The whole indicator, from [`elasticiteg.py`](elasticiteg.py):

```python
def wilder(x: pd.Series, n: int) -> pd.Series:
    """Wilder smoothing. Identical to an EWM with alpha = 1/n."""
    return x.ewm(alpha=1.0 / max(int(n), 1), adjust=False).mean()

def curves(df: pd.DataFrame, params: dict | None = None, regime: bool = False):
    """Compute (E_buy, E_sell) from a frame with a 'close' column.

    Returns two Series aligned to df.index, NaN through the warm-up.
    """
    p = dict(PARAMS)
    p.update(params or {})

    d = df["close"].diff()
    up = d.clip(lower=0)
    dn = (-d).clip(lower=0)
    flow = up + dn

    def side(x: pd.Series) -> pd.Series:
        fast = wilder(x, p["a"]) / (wilder(flow, p["a"]) + EPS)
        slow = wilder(x, p["b"]) / (wilder(flow, p["b"]) + EPS)
        return fast / (slow + EPS)

    amp = np.power(
        (wilder(flow, p["m"]) / (wilder(flow, p["s"]) + EPS)).clip(lower=1e-9),
        p["g"],
    )

    e_buy = side(dn) * amp
    e_sell = side(up) * amp

    warm = max(int(p["b"]), int(p["s"]))

    if regime:
        ratio = (flow.rolling(int(p["M"])).mean()
                 / (flow.rolling(int(p["S"])).mean() + EPS))
        reg = np.power(ratio.clip(lower=1.0).fillna(1.0), p["g"])
        e_buy = e_buy * reg
        e_sell = e_sell * reg
        warm = max(warm, int(p["S"]))

    warm = min(len(df), warm)
    e_buy.iloc[:warm] = np.nan
    e_sell.iloc[:warm] = np.nan
    return e_buy, e_sell
```

And the signal rule:

```python
def events(v, arm: float = 2.0, fire: float = 1.0, reset=None):
    """Arm on the cross up through `arm`; fire on the next cross below `fire`.

    Returns (arm_index, fire_index) pairs, one per completed excursion.
    `reset` is an optional boolean array that disarms (e.g. at a session start).
    """
    a = np.asarray(v, dtype=float)
    out = []
    armed_at = None
    for i in range(1, len(a)):
        if reset is not None and reset[i]:
            armed_at = None
        if not np.isfinite(a[i]) or not np.isfinite(a[i - 1]):
            continue
        if a[i] >= arm and a[i - 1] < arm:
            armed_at = i
        elif armed_at is not None and a[i] <= fire and a[i - 1] > fire:
            out.append((armed_at, i))
            armed_at = None
    return out
```

### Notes for anyone implementing it

- **Warm-up matters.** The 144-bar baseline and the 1000-bar regime need history.
  Feed the calculation everything up to the session you want, then display only
  that session. Starting at the open gives you nonsense for the first hours.
- **Bar 0 has no previous close.** Its flows are undefined — use NaN, not 0.
  Seeding the Wilder average on a zero biases the whole series.
- **The regime term is rectified.** `max(1, ...)`, not the raw ratio. Only the
  rectified form works; without it the term hurts.
- **The regime term is off by default** in this file, because the canonical
  curve behind every correlation quoted in this repository does not include it.
  Turn it on with `--regime`.
- **E_buy is fed by DOWN moves.** It spikes into falling prices and fires at
  bottoms. This is a contrarian indicator.

## Earlier versions, which were wrong

An earlier round of this study published a different formula:

```
E_sell = 2 · [W_3(up)/W_3(flow)] · √( W_10(flow) / W_120(flow) )
```

with a signal that fired *on* the crossing of 2. Both the equation and the
firing rule were replaced once we stopped matching descriptions and started
fitting against his own plotted curves. It is mentioned here so that anyone who
saw the earlier version knows it is superseded, and why.
