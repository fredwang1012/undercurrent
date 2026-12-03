"""Lag (distributed-lag) and error-correction models for palm oil, against the random walk.

Design, fixed before scoring (new models; the test period has been seen for other models):
* Features at Friday t, each divided by its own EWMA vol (half-life 26):
    lag:  palm return weeks t, t-1; soybean oil return weeks t, t-1, t-2
          (soybean oil's Friday value is a US close, after Malaysia's: a head start of about a day)
    ecm:  spread e_t = log palm - a_t - b_t log soybean oil, with a_t, b_t fitted by OLS on
          2008..t only (expanding), so every e_t is known at t
* Centre = expanding vol-scaled regression on resolved targets (palm_models.centre); spread =
  EWMA random walk (rwv). Variants: lag, ecm, lag_ecm, each full and x0.5; quantile averages
  of each with Chronos-2 (soybean oil + POGO).
* Selection: best mean validation CRPS gain over M0 over the five horizons; test read once.
"""

import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, "explore/src")
warnings.filterwarnings("ignore")
import palm_models as pm  # noqa: E402

from undercurrent.backtest.evaluate import block_bootstrap_ci  # noqa: E402
from undercurrent.backtest.metrics import crps_from_quantiles, pit  # noqa: E402
from undercurrent.data.weekly import load_weekly  # noqa: E402
from undercurrent.paths import RESULTS_DIR  # noqa: E402

QC, LEVELS, cal = pm.QC, pm.LEVELS, pm.cal
lsoy = np.log(load_weekly("soybean_oil", weeks=cal)["value"] * 22.0462)
lpal = pm.lp
rp, rs = lpal.diff(), lsoy.diff()
vp = np.sqrt((rp**2).ewm(halflife=26, min_periods=26).mean())
vs = np.sqrt((rs**2).ewm(halflife=26, min_periods=26).mean())

# expanding cointegration fit, causal
x, y = lsoy.loc["2008":], lpal.loc["2008":]
n = np.arange(1, len(x) + 1)
mx, my = x.cumsum() / n, y.cumsum() / n
cov = (x * y).cumsum() / n - mx * my
var = (x * x).cumsum() / n - mx**2
beta_x = (cov / var).where(n >= 52)
a = my - beta_x * mx
ecm = y - a - beta_x * x

pm.feat["p0"], pm.feat["p1"] = rp / vp, rp.shift(1) / vp
pm.feat["s0"], pm.feat["s1"], pm.feat["s2"] = rs / vs, rs.shift(1) / vs, rs.shift(2) / vs
pm.feat["ecm"] = ecm / ecm.rolling(156, min_periods=52).std()
SETS = {
    "lag": ["p0", "p1", "s0", "s1", "s2"],
    "ecm": ["ecm"],
    "lag_ecm": ["p0", "p1", "s0", "s1", "s2", "ecm"],
}


def load(run, model):
    f = pd.read_parquet(RESULTS_DIR / run / "forecasts.parquet")
    return f[f.scored & (f.model == model)][["model", "origin", "horizon", "y_true"] + QC]


def main():
    base = pd.concat([load("palm_ref1", "m0_random_walk"), load("palm_c2drivers", "c2_soy_pogo")])
    m0 = base[base.model == "m0_random_walk"]
    rows = []
    for o, h, yv in m0[["origin", "horizon", "y_true"]].itertuples(index=False):
        qv = pm.rwv_q(o, h)
        for nm, cols in SETS.items():
            c = pm.centre(o, h, cols)
            rows += [(nm, o, h, yv, *(qv + c)), (nm + "_half", o, h, yv, *(qv + 0.5 * c))]
    own = pd.DataFrame(rows, columns=["model", "origin", "horizon", "y_true"] + QC)
    allf = pd.concat([base, own], ignore_index=True)
    C = allf[allf.model == "c2_soy_pogo"].set_index(["origin", "horizon"]).sort_index()
    ext = []
    for nm in [f"{s}{v}" for s in SETS for v in ("", "_half")]:
        B = allf[allf.model == nm].set_index(["origin", "horizon"]).reindex(C.index)
        X = C.copy()
        X[QC] = (C[QC].to_numpy() + B[QC].to_numpy()) / 2
        X["model"] = f"avg_c2_{nm}"
        ext.append(X.reset_index())
    allf = pd.concat([allf] + ext, ignore_index=True)
    allf[QC] = np.maximum.accumulate(allf[QC].to_numpy(), axis=1)
    allf["crps"] = crps_from_quantiles(allf[QC].to_numpy(), LEVELS, allf.y_true.to_numpy())
    p = pit(allf[QC].to_numpy(), LEVELS, allf.y_true.to_numpy())
    allf["cov90"] = (p >= 0.05) & (p <= 0.95)
    allf["period"] = np.where(allf.origin <= pm.VAL_END, "validation", "test")

    def table(period):
        out = {}
        for m in allf.model.unique():
            if m == "m0_random_walk":
                continue
            cells, vals = [], []
            for h in pm.HS:
                g = allf[(allf.period == period) & (allf.horizon == h)]
                bb = g[g.model == "m0_random_walk"].set_index("origin").crps.sort_index()
                cc = g[g.model == m].set_index("origin").crps.reindex(bb.index)
                d = ((bb - cc) / bb.mean()).to_numpy()
                lo, hi = block_bootstrap_ci(d, block=max(13, 2 * h))
                vals.append(100 * d.mean())
                cells.append(f"{100 * d.mean():+.1f} [{100 * lo:+.1f},{100 * hi:+.1f}]")
            out[m] = cells + [np.mean(vals)]
        t = pd.DataFrame(out, index=[f"h{h}" for h in pm.HS] + ["mean"]).T
        return t.sort_values("mean", ascending=False)

    pd.set_option("display.width", 220)
    v = table("validation")
    print("=== validation: gain over M0 (%) [95% CI]")
    print(v.drop(columns="mean").to_string())
    chosen = v.index[0]
    print("chosen:", chosen)
    t = table("test")
    t.index = [("* " if m == chosen else "  ") + m for m in t.index]
    print("\n=== TEST: gain over M0 (%) [95% CI]")
    print(t.drop(columns="mean").to_string())
    print(
        "\nexpanding soybean-oil beta at 2017-12-29 / 2021-01-01 / end:",
        [
            round(float(beta_x.asof(pd.Timestamp(d))), 2)
            for d in ("2017-12-29", "2021-01-01", "2026-10-30")
        ],
    )


if __name__ == "__main__":
    main()
