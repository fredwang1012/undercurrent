"""Palm oil with every other series allowed as a driver: choose on validation, score test once.

Candidates:
* Chronos-2 + soybean oil + one more driver (20 runs) and + all 21 (``palm_c2drivers``),
  Chronos-2 + soybean oil (``palm_c2soy1``), zero-shot M1 (``palm_ref1``).
* ``reg_drv``: rwv spread, centre from a vol-scaled expanding-window regression on the features
  that passed BOTH the 2008-2015 screen (|t| > 2) and validation (out-of-sample R^2 > 0) in
  ``palm_driver_screen.py``: palm momentum (1 and 4 weeks) and Nino 3.4 vs its 52-week mean;
  at 8 and 13 weeks also palm exports vs their 52-week mean and the 4-week freight PPI change.
  ``reg_drv_half``: centre x 0.5.
* Quantile averages of the best Chronos-2 variant (by validation) with reg_drv_half and rwv.
* Regime switch: the chosen model when the origin is calm (EWMA vol in the bottom third of
  its past 3 years), M0 otherwise.
Selection: highest mean validation CRPS gain over M0 over all five horizons. Test read once.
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


def dev52(x, log=True):
    lx = np.log(x) if log else x
    return lx - lx.rolling(52, min_periods=40).mean()


nino = load_weekly("nino34", weeks=cal)["value"]
exp_ = load_weekly("palm_oil_exports", weeks=cal)["value"]
frt = load_weekly("freight_ppi", weeks=cal)["value"]
pm.feat["nino"] = dev52(nino, log=False)
pm.feat["exp"] = dev52(exp_)
pm.feat["frt"] = np.log(frt).diff(4)
COLS = {h: ["m1", "m4", "nino"] + (["exp", "frt"] if h >= 8 else []) for h in pm.HS}
r1 = pm.lp.diff()
sig = np.sqrt((r1**2).ewm(halflife=26, min_periods=26).mean())
vol_rank = sig.rolling(156, min_periods=104).apply(lambda x: (x[:-1] < x[-1]).mean(), raw=True)


def load(run):
    f = pd.read_parquet(RESULTS_DIR / run / "forecasts.parquet")
    return f[f.scored][["model", "origin", "horizon", "y_true"] + QC]


def main():
    allf = pd.concat([load("palm_ref1"), load("palm_c2soy1"), load("palm_c2drivers")])
    m0 = allf[allf.model == "m0_random_walk"]
    rows = []
    for o, h, y in m0[["origin", "horizon", "y_true"]].itertuples(index=False):
        qv = pm.rwv_q(o, h)
        c = pm.centre(o, h, COLS[h])
        rows += [
            ("rwv", o, h, y, *qv),
            ("reg_drv", o, h, y, *(qv + c)),
            ("reg_drv_half", o, h, y, *(qv + 0.5 * c)),
        ]
    allf = pd.concat(
        [allf, pd.DataFrame(rows, columns=["model", "origin", "horizon", "y_true"] + QC)],
        ignore_index=True,
    )
    allf["period"] = np.where(allf.origin <= pm.VAL_END, "validation", "test")

    def score(df):
        df[QC] = np.maximum.accumulate(df[QC].to_numpy(), axis=1)
        df["crps"] = crps_from_quantiles(df[QC].to_numpy(), LEVELS, df.y_true.to_numpy())
        p = pit(df[QC].to_numpy(), LEVELS, df.y_true.to_numpy())
        df["cov90"] = (p >= 0.05) & (p <= 0.95)
        return df

    allf = score(allf)

    def vgain(df, models):
        g = df[df.period == "validation"]
        b = g[g.model == "m0_random_walk"].set_index(["origin", "horizon"]).crps
        out = {}
        for m in models:
            c = g[g.model == m].set_index(["origin", "horizon"]).crps.reindex(b.index)
            out[m] = [
                100 * (b.xs(h, level=1) - c.xs(h, level=1)).sum() / b.xs(h, level=1).sum()
                for h in pm.HS
            ]
        t = pd.DataFrame(out, index=pm.HS).T
        t["mean"] = t.mean(1)
        return t.sort_values("mean", ascending=False)

    c2s = [m for m in allf.model.unique() if m.startswith("c2_") or m == "m1_chronos2"]
    v = vgain(allf, c2s + ["rwv", "reg_drv", "reg_drv_half"])
    print("=== validation: CRPS gain over M0 (%), by horizon")
    pd.set_option("display.width", 200)
    print(v.round(2).to_string())
    best_c2 = [m for m in v.index if m in c2s][0]

    # combinations with the best Chronos-2 variant, and regime switches
    def get(m):
        return allf[allf.model == m].set_index(["origin", "horizon"]).sort_index()

    A = get(best_c2)
    extra = []
    for other in ("reg_drv_half", "rwv"):
        B = get(other).reindex(A.index)
        X = A.copy()
        X[QC] = (A[QC].to_numpy() + B[QC].to_numpy()) / 2
        X["model"] = f"avg_{best_c2}_{other}"
        extra.append(X.reset_index())
    allf = pd.concat([allf] + extra, ignore_index=True)
    M0 = get("m0_random_walk")
    calm = (vol_rank.reindex(M0.index.get_level_values(0)) < 1 / 3).to_numpy()
    for m in (best_c2, f"avg_{best_c2}_reg_drv_half"):
        S = get(m).reindex(M0.index)
        X = M0.copy()
        X.loc[calm, QC] = S.loc[calm, QC].to_numpy()
        X["model"] = f"switch_{m}"
        allf = pd.concat([allf, X.reset_index()], ignore_index=True)
    allf = score(allf)
    cands = [
        best_c2,
        "c2_soy",
        "reg_drv",
        "reg_drv_half",
        f"avg_{best_c2}_reg_drv_half",
        f"avg_{best_c2}_rwv",
        f"switch_{best_c2}",
        f"switch_avg_{best_c2}_reg_drv_half",
    ]
    cands = list(dict.fromkeys(cands))
    v2 = vgain(allf, cands)
    print("\n=== validation, final candidates")
    print(v2.round(2).to_string())
    chosen = v2.index[0]
    print("chosen:", chosen)

    print("\n=== TEST: gain over M0 (%) [95% block CI]")
    rows = []
    for m in cands + ["m1_chronos2", "c2_soy_all", "rwv"]:
        cells = []
        for h in pm.HS:
            g = allf[(allf.period == "test") & (allf.horizon == h)]
            b = g[g.model == "m0_random_walk"].set_index("origin").crps.sort_index()
            c = g[g.model == m].drop_duplicates("origin").set_index("origin").crps.reindex(b.index)
            d = ((b - c) / b.mean()).to_numpy()
            lo, hi = block_bootstrap_ci(d, block=max(13, 2 * h))
            cells.append(f"{100 * d.mean():+.1f} [{100 * lo:+.1f},{100 * hi:+.1f}]")
        rows.append(("* " if m == chosen else "  ") + m)
        rows[-1] = (rows[-1], *cells)
    print(
        pd.DataFrame(rows, columns=["model"] + [f"h{h}" for h in pm.HS])
        .drop_duplicates()
        .to_string(index=False)
    )
    cov = allf[allf.period == "test"].groupby(["model", "horizon"]).cov90.mean().unstack()
    print("\ntest 90% coverage:")
    print(cov.loc[[c for c in cands if c in cov.index] + ["m0_random_walk"]].round(2).to_string())
    allf.drop(columns=QC).to_parquet(RESULTS_DIR / "palm_models" / "drivers_scores.parquet")


if __name__ == "__main__":
    main()
