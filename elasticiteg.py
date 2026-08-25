#!/usr/bin/env python3
"""
ElasticiTeg — the reconstructed "élasticité" of teg54.

One file, no project. It computes the indicator, produces the buy/sell signals,
and can check itself against teg54's own curve recovered from his screenshot.

    python3 elasticiteg.py --selftest
    python3 elasticiteg.py --csv DAT_ASCII_GRXEUR_M1_2015.csv --date 2015-08-03
    python3 elasticiteg.py --csv DAT_ASCII_GRXEUR_M1_2015.csv --date 2015-08-03 \
                           --compare data/teg54_curve_2015-08-03.csv

Needs numpy and pandas. Market data is not included — see README.md.

---------------------------------------------------------------- the equation

    up(t)   = max(close_t - close_{t-1}, 0)
    dn(t)   = max(close_{t-1} - close_t, 0)
    flow    = up + dn = |delta close|
    W_p(x)  = Wilder smoothing, alpha = 1/p   (pandas ewm, adjust=False)
    S_p(x)  = simple moving average over p

    sh_p(x) = W_p(x) / W_p(flow)          a side's share of the flow.
                                          sh_p(dn) == 1 - RSI_p/100

    E_buy  = [ sh_5(dn) / sh_144(dn) ]            one-sidedness, relative
             * ( W_5(flow) / W_55(flow) ) ** 0.25         fast amplitude
             * max(1, S_275(flow) / S_1000(flow)) ** 0.25 slow regime

    E_sell = the same with up in place of dn

Signal: a curve ARMS when it crosses up through 2, and FIRES when it then
relaxes back down through 1 --

    "T'attends que l'élasticité dépasse 2, et quand elle recoupe 1, tu ouvres"
                                                        -- teg54, post #1087

Buy fires -> long, sell fires -> short. E_buy is fed by DOWN moves, so it
spikes into falling prices and fires at bottoms. It is a contrarian indicator.

The slow-regime term is teg54's "barres noires intégrées dans le code"
(post #1138). It is rectified -- it can only push the curve up, never down --
and it is off by default here because the canonical curve used for every
published correlation in this repository does not include it. Turn it on with
--regime.
"""
from __future__ import annotations

import argparse
import sys

import numpy as np
import pandas as pd

EPS = 1e-12

PARAMS = {
    "a": 5,       # fast direction clock
    "b": 144,     # slow direction baseline
    "m": 5,       # fast amplitude clock
    "s": 55,      # slow amplitude baseline
    "g": 0.25,    # amplitude exponent
    "M": 275,     # slow regime window        (only used with regime=True)
    "S": 1000,    # slow regime baseline      (only used with regime=True)
    "arm": 2.0,   # excess threshold
    "fire": 1.0,  # relaxation threshold
}

# The session teg54 traded, Paris time.
SESSION = ("08:00", "22:00")

# histdata stamps its generic-ASCII files on a US clock. This is the shift the
# study applies to reach Paris time. Note it follows US daylight saving, so it
# is one hour out for roughly four weeks a year -- the sessions used in this
# repository are not affected.
HISTDATA_SHIFT_HOURS = 6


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


def signals(df: pd.DataFrame, params: dict | None = None,
            regime: bool = False, daily_reset: bool = True) -> pd.Series:
    """+1 go long, -1 go short, 0 hold. Stop-and-reverse."""
    p = dict(PARAMS)
    p.update(params or {})
    e_buy, e_sell = curves(df, p, regime=regime)

    reset = None
    if daily_reset:
        day = pd.Series(df.index).dt.normalize().values
        reset = np.concatenate([[True], day[1:] != day[:-1]])

    out = np.zeros(len(df))
    for _, i in events(e_buy, p["arm"], p["fire"], reset):
        out[i] = 1
    for _, i in events(e_sell, p["arm"], p["fire"], reset):
        out[i] = -1
    return pd.Series(out, index=df.index, dtype=float)


# --------------------------------------------------------------------- data

def load_histdata(path: str) -> pd.DataFrame:
    """Read a histdata generic-ASCII M1 file: YYYYMMDD HHMMSS;O;H;L;C;V"""
    df = pd.read_csv(path, sep=";", header=None,
                     names=["ts", "open", "high", "low", "close", "vol"])
    df["ts"] = pd.to_datetime(df["ts"], format="%Y%m%d %H%M%S")
    df["ts"] = df["ts"] + pd.Timedelta(hours=HISTDATA_SHIFT_HOURS)
    df = df.set_index("ts").sort_index()
    df = df[~df.index.duplicated(keep="first")]
    return df[["open", "high", "low", "close"]]


# ------------------------------------------------------------------ selftest

def selftest() -> int:
    """Deterministic checks that do not need market data."""
    ok = True

    def check(name, cond, detail=""):
        nonlocal ok
        ok &= bool(cond)
        print(f"  [{'ok ' if cond else 'FAIL'}] {name}{'  ' + detail if detail else ''}")

    print("elasticiteg selftest")

    # 1. A market with no movement at all has no defined share; a market whose
    #    recent balance equals its long-run balance must rest at 1.
    rng = np.random.default_rng(0)
    n = 4000
    close = pd.Series(10000 + np.cumsum(rng.normal(0, 1.0, n)))
    df = pd.DataFrame({"close": close})
    eb, es = curves(df)
    med_b, med_s = eb.median(), es.median()
    check("buy curve rests near 1", abs(med_b - 1.0) < 0.06, f"median {med_b:.3f}")
    check("sell curve rests near 1", abs(med_s - 1.0) < 0.06, f"median {med_s:.3f}")

    # 2. sh_p(dn) is exactly 1 - RSI_p/100.
    d = df["close"].diff()
    up, dn = d.clip(lower=0), (-d).clip(lower=0)
    flow = up + dn
    sh = wilder(dn, 14) / (wilder(flow, 14) + EPS)
    rs = wilder(up, 14) / (wilder(dn, 14) + EPS)
    rsi = 100 - 100 / (1 + rs)
    diff = (sh - (1 - rsi / 100)).abs().iloc[100:].max()
    check("sh_p(dn) == 1 - RSI_p/100", diff < 1e-9, f"max diff {diff:.2e}")

    # 3. A short burst where one side owns all the flow should approach 2 --
    #    the landmark falls out of the arithmetic, it is not a chosen constant.
    base = 10000 + np.cumsum(rng.normal(0, 1.0, 3000))

    def after_run(k, step):
        c = np.concatenate([base, base[-1] - np.arange(1, k + 1) * step])
        eb_, es_ = curves(pd.DataFrame({"close": pd.Series(c)}))
        return eb_.iloc[-1], es_.iloc[-1]

    b_short, s_short = after_run(6, 2.0)
    check("a short one-way sell-off drives the buy curve to ~2",
          1.8 < b_short < 2.2, f"E_buy {b_short:.2f}")
    check("and drives the sell curve towards 0", s_short < 0.3,
          f"E_sell {s_short:.2f}")

    # 4. Self-normalising: keep selling and the 144-bar baseline follows, so the
    #    reading falls back. The indicator measures excess, not direction.
    b_long, _ = after_run(60, 2.0)
    check("a sustained sell-off reads LOWER than a short one",
          b_long < b_short - 0.3, f"{b_long:.2f} vs {b_short:.2f}")

    # 5. Arm/fire semantics: arm above 2, fire on the return through 1.
    v = np.array([0.9, 1.0, 1.4, 2.1, 2.6, 1.8, 1.2, 0.95, 1.1, 2.3, 1.5, 0.8])
    ev = events(v)
    check("two excursions found", len(ev) == 2, str(ev))
    check("first arms at the cross of 2", ev and ev[0][0] == 3)
    check("first fires on the return through 1", ev and ev[0][1] == 7)
    check("never fires without arming first", all(a < f for a, f in ev))

    # 6. The rectified regime term can only raise the curve.
    dfr = pd.DataFrame({"close": close})
    b0, _ = curves(dfr, regime=False)
    b1, _ = curves(dfr, regime=True)
    m = b0.notna() & b1.notna()
    check("regime term is rectified (never lowers)", bool((b1[m] >= b0[m] - 1e-12).all()))

    print("\n" + ("all checks passed" if ok else "SOME CHECKS FAILED"))
    return 0 if ok else 1


# ---------------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--csv", help="histdata generic-ASCII M1 file")
    ap.add_argument("--date", help="session to report, YYYY-MM-DD")
    ap.add_argument("--compare", help="CSV of teg54's recovered curve to score against")
    ap.add_argument("--regime", action="store_true",
                    help="include the slow 'barres noires' regime term")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest or not args.csv:
        return selftest()

    df = load_histdata(args.csv)
    if args.date:
        end = pd.Timestamp(args.date) + pd.Timedelta(days=1)
        df = df[df.index < end]                 # keep history for warm-up
    e_buy, e_sell = curves(df, regime=args.regime)

    day = df
    if args.date:
        day = df[df.index.normalize() == pd.Timestamp(args.date)]
    day = day.between_time(*SESSION)
    if day.empty:
        print(f"no session bars for {args.date}", file=sys.stderr)
        return 2

    b = e_buy.reindex(day.index)
    s = e_sell.reindex(day.index)

    print(f"session {args.date or 'all'}   {len(day)} bars   "
          f"regime term {'on' if args.regime else 'off'}")
    print(f"  buy   median {b.median():.3f}   p99 {b.quantile(.99):.3f}   max {b.max():.3f}")
    print(f"  sell  median {s.median():.3f}   p99 {s.quantile(.99):.3f}   max {s.max():.3f}")

    for name, series in (("buy", b), ("sell", s)):
        ev = events(series.values)
        print(f"\n  {name} events: {len(ev)}")
        for a, f in ev:
            print(f"    arm {series.index[a]:%H:%M}  ->  fire {series.index[f]:%H:%M}"
                  f"   (peak {series.values[a:f+1].max():.2f})")

    if args.compare:
        his = pd.read_csv(args.compare, parse_dates=["timestamp"]).set_index("timestamp")
        print("\n  against teg54's own recovered curve:")
        for name, series, col in (("buy", b, "his_buy"), ("sell", s, "his_sell")):
            h = his[col].reindex(series.index)
            m = h.notna() & series.notna()
            if m.sum() < 50:
                print(f"    {name}: not enough overlap ({int(m.sum())} bars)")
                continue
            r = float(np.corrcoef(series[m], h[m])[0, 1])
            his_ev = events(h.values)
            our_ev = events(series.values)
            hits = sum(1 for _, hf in his_ev
                       if any(abs(of - hf) <= 5 for _, of in our_ev))
            print(f"    {name}: r = {r:+.3f}   over {int(m.sum())} bars   "
                  f"his fires {len(his_ev)}, ours {len(our_ev)}, matched {hits} (±5 min)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
