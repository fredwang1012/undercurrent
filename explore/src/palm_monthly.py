"""Palm oil (USD) at monthly resolution: forecast next months' AVERAGE price.

Design (fixed before any test score was computed):

* Origin: the last Friday of each month m (as-of weekly data, so only what was public then).
* Target, k = 1, 2, 3: y_k = log(average weekly price in calendar month m+k) - log(price at
  the origin). Measured against TODAY's price, not against this month's average: comparing two
  averages makes a pure random walk look predictable (Working 1960), because this month's
  average lags today's price.
* Baselines: ``rw`` (centre 0 = "next months' average equals today's price", spread = empirical
  quantiles of past y_k, re-centred) and ``naive_avg`` (centre = this month's average, what a
  model fitted on monthly averages alone would say).
* Models: monthly regressions (expanding window from 2008, only targets resolved by the
  origin), Chronos-2 on the monthly-average series (with/without soybean oil's monthly average
  as a past covariate), and quantile averages.
* Validation = origins to 2020-12, test = from 2021-01. Primary model = lowest mean validation
  CRPS relative to ``rw`` over k = 1, 2, 3. Reading: palm is beaten at k if the primary model's
  test gain over ``rw`` has a 95% moving-block bootstrap interval (block max(4, 2k)) above 0.
"""

import os
import sys
import warnings

import numpy as np
import pandas as pd

from undercurrent.backtest.evaluate import block_bootstrap_ci
from undercurrent.backtest.metrics import crps_from_quantiles, pit
from undercurrent.data.weekly import load_weekly
from undercurrent.paths import RESULTS_DIR

warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")
LEVELS = np.round(np.arange(0.01, 1.0, 0.01), 2)
KS = [1, 2, 3]
FIRST_ORIGIN, VAL_END = pd.Period("2017-12", "M"), pd.Period("2020-12", "M")
SEL_END = pd.Period("2015-12", "M")
REV = "29ec3766d36d6f73f0696f85560a422f50e8498c"
OUT = RESULTS_DIR / "palm_monthly"

palm = load_weekly("palm_oil_usd")["value"].dropna()
cal = palm.index
soy = load_weekly("soybean_oil", weeks=cal)["value"]
exp_ = load_weekly("palm_oil_exports", weeks=cal)["value"]
mon = cal.to_period("M")

A = palm.groupby(mon).mean()  # monthly average price
S = soy.groupby(mon).mean()
P = palm.groupby(mon).last()  # price at the origin (last Friday of the month)
E = exp_.groupby(mon).last()  # latest released exports at the origin
M4 = np.log(palm).diff(4).groupby(mon).last()
months = A.index[A.index < A.index[-1]]  # drop the running month at the data end
lA, lP = np.log(A), np.log(P)

Y = pd.DataFrame({k: lA.shift(-k) - lP for k in KS})  # targets, indexed by origin month
F = pd.DataFrame(
    {
        "gap": lP - lA,  # today vs this month's average
        "mavg1": lA.diff(),  # last change of the monthly average
        "mom4w": M4,  # last 4-week price change
        "soy1": np.log(S).diff(),
        "exp_chg": np.log(E).diff(),
    }
)


def resolved(m, k):
    """Origins whose k-month target is fully known at origin m."""
    return Y.index[(Y.index + k) <= m]


def rw_q(m, k):
    y = Y[k].loc[resolved(m, k)].dropna()
    return np.quantile(y - np.median(y), LEVELS)


def ols_centre(m, k, cols, season=False):
    idx = resolved(m, k)
    d = pd.concat([Y[k].rename("y"), F[cols]], axis=1).loc[idx].loc["2008-03":].dropna()
    X = d[cols].to_numpy()
    if season:  # seasonal mean of the target for this calendar month, past years only
        X = np.column_stack([X, d.index.month == m.month])
    mu = X.mean(0)
    b = np.linalg.lstsq(np.column_stack([np.ones(len(X)), X - mu]), d.y.to_numpy(), rcond=None)[0]
    x = F.loc[m, cols].to_numpy()
    if season:
        x = np.append(x, 1.0)
    return float((x - mu) @ b[1:])


def screen():
    print("=== Monthly series, 2008-2015")
    r = lA.diff().loc[:SEL_END].dropna()
    print(
        "autocorrelation of monthly-average changes, lags 1-3:",
        [round(r.autocorr(i), 3) for i in (1, 2, 3)],
        "(a pure random walk gives about +0.25 at lag 1 from averaging alone)",
    )
    rp = lP.diff().loc[:SEL_END].dropna()
    print(
        "autocorrelation of month-end price changes, lags 1-3:",
        [round(rp.autocorr(i), 3) for i in (1, 2, 3)],
    )
    print(
        "std of y_1 (next month avg vs today):",
        round(Y[1].loc[:SEL_END].std(), 4),
        "| std of 4-week end-price change:",
        round(lP.diff().loc[:SEL_END].std(), 4),
    )
    print("\ncorrelation of each feature with y_k, 2008-2015 (n about 90):")
    d = pd.concat([Y, F], axis=1).loc[:SEL_END].dropna()
    print(d.corr().loc[list(F.columns), KS].round(3).to_string())
    print("\nseasonal: mean y_1 by origin month, 2008-15 vs 2016-20")
    a = Y[1].loc[:SEL_END].groupby(Y[1].loc[:SEL_END].index.month).mean()
    b = Y[1].loc["2016-01":VAL_END].groupby(Y[1].loc["2016-01":VAL_END].index.month).mean()
    print(
        pd.DataFrame({"2008-15": a, "2016-20": b}).mul(100).round(1).T.to_string(),
        "\n corr:",
        round(a.corr(b), 2),
    )


def chronos_forecasts(origins):
    import torch
    from chronos import Chronos2Pipeline

    torch.manual_seed(0)
    pipe = Chronos2Pipeline.from_pretrained("amazon/chronos-2", revision=REV, device_map="cuda")
    out = {}
    for name, cov in (("c2m", False), ("c2m_soy", True)):
        ctx = []
        for m in origins:
            tgt = A.loc[:m].to_numpy(np.float64)
            if cov:
                s = np.log(S.loc[:m].to_numpy(np.float64))
                ctx.append({"target": tgt, "past_covariates": {"soy": s}})
            else:
                ctx.append(tgt)
        q, _ = pipe.predict_quantiles(
            ctx, prediction_length=3, quantile_levels=[float(x) for x in LEVELS], batch_size=64
        )
        for m, qq in zip(origins, q, strict=True):
            arr = qq[0].float().cpu().numpy()  # (3, levels): monthly averages m+1..m+3
            for k in KS:
                out[(name, m, k)] = np.log(np.clip(arr[k - 1], 1e-9, None)) - lP[m]
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    screen()
    origins = [m for m in months if m >= FIRST_ORIGIN]
    c2 = chronos_forecasts(origins)
    rows = []
    for m in origins:
        for k in KS:
            y = Y.loc[m, k]
            if np.isnan(y):
                continue
            base = rw_q(m, k)
            per = "validation" if m <= VAL_END else "test"
            fc = {"rw": base, "naive_avg": base - F.loc[m, "gap"]}
            for nm, cols, sea in (
                ("reg_mom", ["gap", "mavg1", "mom4w"], False),
                ("reg_all", ["gap", "mavg1", "mom4w", "soy1", "exp_chg"], True),
            ):
                c = ols_centre(m, k, cols, sea)
                fc[nm] = base + c
                fc[nm + "_half"] = base + 0.5 * c
            fc["c2m"], fc["c2m_soy"] = c2[("c2m", m, k)], c2[("c2m_soy", m, k)]
            fc["avg_c2m_rw"] = (fc["c2m"] + base) / 2
            fc["avg_c2msoy_regmomhalf"] = (fc["c2m_soy"] + fc["reg_mom_half"]) / 2
            for nm, q in fc.items():
                q = np.maximum.accumulate(np.asarray(q, float))
                rows.append(
                    (
                        nm,
                        m,
                        k,
                        per,
                        y,
                        crps_from_quantiles(q[None], LEVELS, np.array([y]))[0],
                        pit(q[None], LEVELS, np.array([y]))[0],
                        q[49],
                    )
                )
    df = pd.DataFrame(
        rows, columns=["model", "origin", "k", "period", "y", "crps", "pit", "median"]
    )
    df.to_parquet(OUT / "scores.parquet")

    def gains(period, baseline="rw"):
        res = []
        for k in KS:
            g = df[(df.k == k) & (df.period == period)]
            b = g[g.model == baseline].set_index("origin").crps
            for nm, gm in g.groupby("model"):
                if nm == baseline:
                    continue
                d = ((b - gm.set_index("origin").crps.reindex(b.index)) / b.mean()).to_numpy()
                lo, hi = block_bootstrap_ci(d, block=max(4, 2 * k))
                r2 = 1 - ((gm.y - gm["median"]) ** 2).sum() / (gm.y**2).sum()
                cov = ((gm.pit >= 0.05) & (gm.pit <= 0.95)).mean()
                res.append((k, nm, len(d), 100 * d.mean(), 100 * lo, 100 * hi, 100 * r2, cov))
        return pd.DataFrame(res, columns=["k", "model", "n", "gain", "lo", "hi", "oosR2", "cov90"])

    val = gains("validation")
    rank = val.groupby("model").gain.mean().sort_values(ascending=False)
    print("\n=== validation: mean CRPS gain over rw, k = 1-3 (%)")
    print(rank.round(2).to_string())
    chosen = rank.index[0]
    print("primary model:", chosen)
    pd.set_option("display.width", 200)
    print("\nvalidation by k (gain %, oos R2 %):")
    print(
        val.pivot_table(index="model", columns="k", values=["gain", "oosR2"]).round(1).to_string()
    )
    test = gains("test")
    test["cell"] = test.apply(lambda r: f"{r.gain:+.1f} [{r.lo:+.1f},{r.hi:+.1f}]", axis=1)
    print(f"\n=== TEST (n = {test.n.max()} monthly origins): gain over rw, % [95% CI]")
    print(test.pivot_table(index="model", columns="k", values="cell", aggfunc="first").to_string())
    print("\nTEST out-of-sample R2 of the median (%) and 90% coverage:")
    print(
        test.pivot_table(index="model", columns="k", values=["oosR2", "cov90"]).round(2).to_string()
    )
    pd.concat([val.assign(period="validation"), test.assign(period="test")]).to_csv(
        OUT / "gains.csv", index=False
    )


if __name__ == "__main__":
    main()
