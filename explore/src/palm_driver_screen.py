"""Every local series as a palm oil (USD) driver: lead correlations, 2008-2015, then validation.

Features at Friday t (as-of): log change over 1 and 4 weeks, log level vs its 52-week mean
(plain change / level for series that can be zero or negative). Target: next h-week palm log
return. Selection-window slope t (Newey-West) and validation out-of-sample R^2 of an expanding
fit. A placebo (each feature shifted forward by 104 weeks) gives the number of |t| > 2 expected
by chance.
"""
import sys
import warnings

import numpy as np
import pandas as pd

from undercurrent.data.weekly import load_registry, load_weekly

warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")
SEL, VAL = ("2008-03-01", "2015-12-31"), ("2017-12-29", "2020-12-31")
SKIP = {"palm_oil_usd", "nino34_lag26", "nino34_lag52", "usd_broad", "soyoil_iowa", "usd_goods"}
reg = load_registry()
palm = load_weekly("palm_oil_usd")["value"].dropna()
cal = palm.index
lp = np.log(palm)

feats = {}
for s, spec in reg.items():
    if s in SKIP:
        continue
    x = load_weekly(s, weeks=cal)["value"]
    pos = spec.get("positive", True)
    lx = np.log(x) if pos else x
    feats[f"{s}|chg1"] = lx.diff()
    feats[f"{s}|chg4"] = lx.diff(4)
    feats[f"{s}|dev52"] = lx - lx.rolling(52, min_periods=40).mean()
F = pd.DataFrame(feats)


def nw_t(y, x, lags):
    X = np.column_stack([np.ones_like(x), x])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ b
    xe = X * e[:, None]
    S = xe.T @ xe
    for L in range(1, lags + 1):
        g = xe[L:].T @ xe[:-L]
        S += (1 - L / (lags + 1)) * (g + g.T)
    V = np.linalg.inv(X.T @ X) @ S @ np.linalg.inv(X.T @ X)
    return b[1] / np.sqrt(V[1, 1])


rows = []
for h in (1, 4, 13):
    y = (lp.shift(-h) - lp).rename("y")
    for f in F.columns:
        for placebo in (False, True):
            x = F[f].shift(104) if placebo else F[f]
            d = pd.concat([y, x.rename("x")], axis=1).dropna()
            sel = d.loc[SEL[0]:SEL[1]]
            if len(sel) < 200 or sel.x.std() == 0:
                continue
            t = nw_t(sel.y.to_numpy(), ((sel.x - sel.x.mean()) / sel.x.std()).to_numpy(),
                     max(h, 4))
            r2 = np.nan
            if not placebo:
                pred, act = [], []
                for o in d.loc[VAL[0]:VAL[1]].index:
                    k = d.loc[SEL[0]:o - pd.Timedelta(weeks=h)]
                    b = np.polyfit(k.x, k.y, 1)
                    pred.append(np.polyval(b, d.x[o]))
                    act.append(d.y[o])
                pred, act = np.array(pred), np.array(act)
                r2 = 100 * (1 - ((act - pred) ** 2).sum() / (act**2).sum())
            rows.append((h, f, placebo, t, r2))
T = pd.DataFrame(rows, columns=["h", "feature", "placebo", "t", "val_oosR2"])
real, plac = T[~T.placebo], T[T.placebo]
print(f"{real.feature.nunique()} features from {len(F.columns) // 3} series")
for h in (1, 4, 13):
    print(f"h={h:2d}: |t|>2 real {int((real[real.h == h].t.abs() > 2).sum())}, "
          f"placebo {int((plac[plac.h == h].t.abs() > 2).sum())}; "
          f"|t|>2 AND validation R2 > 0: {int(((real.h == h) & (real.t.abs() > 2) & (real.val_oosR2 > 0)).sum())}")
pd.set_option("display.width", 200)
print("\nfeatures with |t| > 2 in 2008-2015, and their validation out-of-sample R^2 (%):")
print(real[real.t.abs() > 2].sort_values(["h", "t"]).round(2).to_string(index=False))
