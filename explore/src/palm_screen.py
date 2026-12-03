"""Palm oil (USD): what in the price itself and in public drivers predicts the next h-week return?

Selection window 2008-2015 (the project's rule); validation 2018-2020 is checked out of sample
with an expanding-window fit; the test period (2021+) is NOT looked at here.

Every feature is built from the as-of weekly series (``load_weekly``), so the value at Friday t
is what was public by t.
"""

import sys

import numpy as np
import pandas as pd

from undercurrent.data.weekly import load_weekly

sys.stdout.reconfigure(encoding="utf-8")
SEL = ("2008-01-01", "2015-12-31")
VAL = ("2017-12-29", "2020-12-31")
HS = [1, 4, 13]

palm = load_weekly("palm_oil_usd")["value"]
cal = palm.index
lp = np.log(palm)


def w(sid):
    return load_weekly(sid, weeks=cal)["value"]


soy = w("soybean_oil") * 22.0462  # US cents/lb -> USD/t
pogo, exp_, brent, myr, palm_myr = (
    w(s) for s in ("pogo", "palm_oil_exports", "brent", "usdmyr_bnm", "palm_oil")
)
r1 = lp.diff()


def dev52(x):
    lx = np.log(x)
    return lx - lx.rolling(52, min_periods=40).mean()


feat = pd.DataFrame(
    {
        "mom1": r1,
        "mom4": lp.diff(4),
        "mom13": lp.diff(13),
        "dev52_palm": dev52(palm),  # price vs its 1-year mean (mean reversion)
        "soy1": np.log(soy).diff(),  # sister oil, last week
        "soy4": np.log(soy).diff(4),
        "spread_soy": dev52(palm / soy),  # palm/soy ratio vs its 1-year mean
        "pogo_dev": dev52(pogo),  # palm/gasoil ratio vs its 1-year mean
        "brent4": np.log(brent).diff(4),
        "myr1": np.log(myr).diff(),
        "myr4": np.log(myr).diff(4),
        "exports_yoy": np.log(exp_).diff(52),  # latest released month vs a year earlier
        "exports_chg": np.log(exp_).diff(4),  # newest release vs the previous one
        "palm_myr_mom1": np.log(palm_myr).diff(),
    }
)


def nw_t(y, x, lags):
    """OLS slope and Newey-West t (x standardised)."""
    X = np.column_stack([np.ones_like(x), x])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ b
    xe = X * e[:, None]
    S = xe.T @ xe
    for L in range(1, lags + 1):
        g = xe[L:].T @ xe[:-L]
        S += (1 - L / (lags + 1)) * (g + g.T)
    XtX = np.linalg.inv(X.T @ X)
    V = XtX @ S @ XtX
    return b[1], b[1] / np.sqrt(V[1, 1])


print("=== 1. Price itself, selection window 2008-2015")
s = r1.loc[SEL[0] : SEL[1]].dropna()
for k in (1, 2, 3, 4, 8, 13, 26, 52):
    print(f"  acf lag {k:2d}: {s.autocorr(k):+.3f}", end="")
print(f"\n  +-2SE {2 / np.sqrt(len(s)):.3f}")
print(
    f"  weekly vol {s.std() * np.sqrt(52):.1%} a year; kurtosis {s.kurt():.1f}; "
    f"acf |r| lag1 {s.abs().autocorr(1):+.2f}"
)
for h in HS:
    fut = lp.shift(-h) - lp
    print(
        f"  h={h:2d}: corr(past h-wk return, next h-wk return) "
        f"{lp.diff(h).loc[SEL[0] : SEL[1]].corr(fut.loc[SEL[0] : SEL[1]]):+.3f}"
    )

print("\n=== 2. Feature screen: next h-week palm return on each feature (standardised)")
print(
    "    selection 2008-2015: slope (% per SD) and Newey-West t | validation 2018-2020: "
    "out-of-sample R^2 of an expanding fit (%)"
)
rows = []
for h in HS:
    fut = lp.shift(-h) - lp
    for f in feat.columns:
        d = pd.concat([fut.rename("y"), feat[f].rename("x")], axis=1).dropna()
        sel = d.loc[SEL[0] : SEL[1]]
        mu, sd = sel.x.mean(), sel.x.std()
        b, t = nw_t(sel.y.to_numpy(), ((sel.x - mu) / sd).to_numpy(), lags=max(h, 4))
        # expanding-window OOS on validation origins; only outcomes known at the origin
        pred, act = [], []
        for o in d.loc[VAL[0] : VAL[1]].index:
            known = d.loc[: o - pd.Timedelta(weeks=h)].loc[SEL[0] :]
            X = np.column_stack([np.ones(len(known)), known.x])
            beta = np.linalg.lstsq(X, known.y, rcond=None)[0]
            pred.append(beta[0] + beta[1] * d.x[o])
            act.append(d.y[o])
        pred, act = np.array(pred), np.array(act)
        r2 = 1 - ((act - pred) ** 2).sum() / (act**2).sum()
        rows.append((h, f, 100 * b, t, 100 * r2, len(sel)))
tab = pd.DataFrame(rows, columns=["h", "feature", "slope_%perSD", "t_NW", "val_oosR2_%", "n"])
pd.set_option("display.width", 160)
print(tab.round(2).to_string(index=False))

print("\n=== 3. Seasonality: month-of-year mean 4-week return, selection vs validation")
r4 = (lp.shift(-4) - lp).dropna()
prof = (
    pd.DataFrame(
        {
            "sel_2008_15": r4.loc[SEL[0] : SEL[1]]
            .groupby(r4.loc[SEL[0] : SEL[1]].index.month)
            .mean(),
            "2016_17": r4.loc["2016":"2017"].groupby(r4.loc["2016":"2017"].index.month).mean(),
            "val_2018_20": r4.loc[VAL[0] : VAL[1]]
            .groupby(r4.loc[VAL[0] : VAL[1]].index.month)
            .mean(),
        }
    )
    * 100
)
print(prof.round(1).T.to_string())
print("  corr sel vs val:", round(prof.sel_2008_15.corr(prof.val_2018_20), 2))

print("\n=== 4. Same-week co-movement (weekly returns, 2008-2015)")
same = (
    pd.DataFrame(
        {
            "palm": r1,
            "soy": np.log(soy).diff(),
            "brent": np.log(brent).diff(),
            "myr": np.log(myr).diff(),
            "palm_myr": np.log(palm_myr).diff(),
        }
    )
    .loc[SEL[0] : SEL[1]]
    .dropna()
)
print(same.corr().round(2).to_string())
