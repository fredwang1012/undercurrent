"""Palm oil (USD), weekly origins: can anything beat the random walk?

Design, fixed before any test-period score was computed:

* Origins: every Friday scored by main's harness (``results/palm_ref1``: start 2016-01-01,
  step 1, 104 warm-up origins, so scoring starts 2017-12-29). Validation = origins up to
  2020-12-31, test = from 2021. Horizons 1, 2, 4, 8, 13 weeks.
* Baseline M0 and Chronos-2 zero-shot (M1) come from main's harness (``palm_ref1``); the
  Chronos-2 variants with covariates come from ``palm_c2soy1`` and ``palm_c2x1``.
* Models built here (all centres use only outcomes resolved by the origin):
    rwv          random walk, spread scaled by EWMA volatility (half-life 26), as explore's
                 ``random_walk_ewma`` (filtered historical simulation)
    mom          rwv spread, centre from an expanding-window regression of the vol-scaled
                 h-week return on the vol-scaled last 1- and 4-week palm returns
                 (momentum found in the 2008-2015 screen, ``palm_screen.py``)
    momsoy       as mom, plus soybean oil's last 1- and 4-week returns
    *_half       the same centre multiplied by 0.5 (shrinkage toward no change)
    c2med_rwv    Chronos-2's median with the rwv spread
    avg_a_b      quantile average (Vincentisation) of two models
* Selection: the model with the lowest mean validation CRPS relative to M0 over h = 1, 2, 4
  (where the screen found signal) is the primary model. Its test result is read once.
* Reading fixed in advance: palm oil is beaten at horizon h if the primary model's test CRPS
  gain over M0 has a 95% moving-block bootstrap interval (block max(13, 2h)) above zero.
  Everything else is reported as secondary.
"""

import os
import sys

import numpy as np
import pandas as pd

from undercurrent.backtest.evaluate import block_bootstrap_ci
from undercurrent.backtest.metrics import crps_from_quantiles, pit
from undercurrent.data.weekly import load_weekly
from undercurrent.paths import RESULTS_DIR

sys.stdout.reconfigure(encoding="utf-8")
LEVELS = np.round(np.arange(0.01, 1.0, 0.01), 2)
QC = [f"q{x:g}" for x in LEVELS]
HS = [1, 2, 4, 8, 13]
VAL_END = pd.Timestamp("2020-12-31")
FIT_START = pd.Timestamp("2008-06-01")
OUT = RESULTS_DIR / "palm_models"
SID = "palm_oil_usd"


def load_run(run):
    f = pd.read_parquet(RESULTS_DIR / run / "forecasts.parquet")
    f = f[f.scored & (f.series_id == SID)]
    if "q0.01" not in f.columns:
        raise KeyError("unexpected quantile columns")
    return f


ref = load_run("palm_ref1")
ext = [
    load_run(r)
    for r in ("palm_c2soy1", "palm_c2x1")
    if (RESULTS_DIR / r / "forecasts.parquet").exists()
]
base = pd.concat([ref] + ext)
base = base[["model", "origin", "horizon", "y_true"] + QC]

palm = load_weekly(SID)["value"]
cal = palm.index
lp = np.log(palm)
soy = np.log(load_weekly("soybean_oil", weeks=cal)["value"])
r1 = lp.diff()
sigma = np.sqrt((r1**2).ewm(halflife=26, min_periods=26).mean())  # known at t


def rwv_q(o, h):
    """EWMA-scaled random walk quantiles at origin o (uses prices up to o only)."""
    l = lp.loc[:o]
    s = sigma.loc[:o]
    hr = l.shift(-h) - l
    z = (hr / (s * np.sqrt(h))).dropna().to_numpy()
    return np.quantile(z - np.median(z), LEVELS) * s.iloc[-1] * np.sqrt(h)


def rw_q(o, h):
    l = lp.loc[:o].to_numpy()
    r = l[h:] - l[:-h]
    return np.quantile(r - np.median(r), LEVELS)


feat = pd.DataFrame(
    {
        "m1": r1 / sigma,
        "m4": lp.diff(4) / (sigma * 2),
        "s1": soy.diff() / soy.diff().pow(2).ewm(halflife=26, min_periods=26).mean().pow(0.5),
        "s4": soy.diff(4)
        / (2 * soy.diff().pow(2).ewm(halflife=26, min_periods=26).mean().pow(0.5)),
    }
)
SETS = {"mom": ["m1", "m4"], "momsoy": ["m1", "m4", "s1", "s4"]}


def centre(o, h, cols):
    """Vol-scaled regression; returns the predicted h-week log return (intercept dropped)."""
    y = ((lp.shift(-h) - lp) / (sigma * np.sqrt(h))).rename("y")
    d = pd.concat([y, feat[cols]], axis=1).loc[FIT_START:].dropna()
    tr = d.loc[: o - pd.Timedelta(weeks=h)]  # outcomes resolved by the origin
    X = tr[cols].to_numpy()
    mu = X.mean(0)
    Xc = np.column_stack([np.ones(len(X)), X - mu])
    b = np.linalg.lstsq(Xc, tr.y.to_numpy(), rcond=None)[0]
    x_o = feat.loc[o, cols].to_numpy()
    return float((x_o - mu) @ b[1:]) * sigma.loc[o] * np.sqrt(h)


def build():
    keys = base[base.model == "m0_random_walk"][["origin", "horizon", "y_true"]]
    rows = []
    for o, h, y in keys.itertuples(index=False):
        q_rw, q_v = rw_q(o, h), rwv_q(o, h)
        rows.append(("rw_check", o, h, y, *q_rw))
        rows.append(("rwv", o, h, y, *q_v))
        for name, cols in SETS.items():
            c = centre(o, h, cols)
            rows.append((name, o, h, y, *(q_v + c)))
            rows.append((f"{name}_half", o, h, y, *(q_v + 0.5 * c)))
    own = pd.DataFrame(rows, columns=["model", "origin", "horizon", "y_true"] + QC)
    allf = pd.concat([base, own], ignore_index=True)

    def get(m):
        return allf[allf.model == m].set_index(["origin", "horizon"]).sort_index()

    def avg(a, b, name):
        A, B = get(a), get(b).loc[get(a).index]
        out = A.copy()
        out[QC] = (A[QC].to_numpy() + B[QC].to_numpy()) / 2
        out["model"] = name
        return out.reset_index()

    extra = [
        avg("m1_chronos2", "rwv", "avg_c2_rwv"),
        avg("m1_chronos2", "mom_half", "avg_c2_momhalf"),
        avg("m1_chronos2", "momsoy_half", "avg_c2_momsoyhalf"),
    ]
    if "c2_soy" in set(allf.model):
        extra.append(avg("c2_soy", "rwv", "avg_c2soy_rwv"))
        extra.append(avg("c2_soy", "momsoy_half", "avg_c2soy_momsoyhalf"))
    # Chronos-2 median with the rwv spread
    C, V = get("m1_chronos2"), get("rwv")
    V = V.loc[C.index]
    cm = V.copy()
    cm[QC] = V[QC].to_numpy() - V[["q0.5"]].to_numpy() + C[["q0.5"]].to_numpy()
    cm["model"] = "c2med_rwv"
    extra.append(cm.reset_index())
    allf = pd.concat([allf] + extra, ignore_index=True)
    allf[QC] = np.maximum.accumulate(allf[QC].to_numpy(), axis=1)
    allf["crps"] = crps_from_quantiles(allf[QC].to_numpy(), LEVELS, allf.y_true.to_numpy())
    allf["period"] = np.where(allf.origin <= VAL_END, "validation", "test")
    p = pit(allf[QC].to_numpy(), LEVELS, allf.y_true.to_numpy())
    allf["cov90"] = (p >= 0.05) & (p <= 0.95)
    return allf


def gains(allf, baseline, period):
    rows = []
    for h in HS:
        g = allf[(allf.horizon == h) & (allf.period == period)]
        b = g[g.model == baseline].set_index("origin").crps.sort_index()
        for m, gm in g.groupby("model"):
            if m in (baseline, "rw_check"):
                continue
            c = gm.set_index("origin").crps.reindex(b.index)
            d = ((b - c) / b.mean()).to_numpy()
            lo, hi = block_bootstrap_ci(d, block=max(13, 2 * h))
            rows.append(
                (
                    period,
                    baseline,
                    h,
                    m,
                    len(d),
                    100 * d.mean(),
                    100 * lo,
                    100 * hi,
                    gm.cov90.mean(),
                )
            )
    return pd.DataFrame(
        rows, columns=["period", "baseline", "h", "model", "n", "gain_%", "lo", "hi", "cov90"]
    )


def main():
    os.makedirs(OUT, exist_ok=True)
    allf = build()
    chk = allf[allf.model.isin(["rw_check", "m0_random_walk"])].pivot_table(
        index=["origin", "horizon"], columns="model", values="crps"
    )
    print(
        f"check: own random walk vs main's M0, max CRPS difference "
        f"{(chk.rw_check - chk.m0_random_walk).abs().max():.1e} over {len(chk)} forecasts"
    )
    allf.drop(columns=QC).to_parquet(OUT / "scores.parquet")

    val = gains(allf, "m0_random_walk", "validation")
    sel = val[val.h.isin([1, 2, 4])].groupby("model")["gain_%"].mean().sort_values(ascending=False)
    print("\nvalidation, mean CRPS gain over M0 at h = 1, 2, 4 (%):")
    print(sel.round(2).to_string())
    chosen = sel.index[0]
    print(f"primary model (chosen on validation): {chosen}")

    test = pd.concat(
        [
            gains(allf, "m0_random_walk", "test"),
            gains(allf, "rwv", "test"),
            gains(allf, "m1_chronos2", "test"),
        ]
    )
    test["chosen"] = test.model == chosen
    pd.concat([val, test]).to_csv(OUT / "gains.csv", index=False)
    pd.set_option("display.width", 200)
    pd.set_option("display.max_rows", 500)
    print("\n=== validation, gain over M0 (%), 95% block CI")
    print(val.pivot_table(index="model", columns="h", values="gain_%").round(1).to_string())
    for bl in ("m0_random_walk", "rwv", "m1_chronos2"):
        t = test[test.baseline == bl]
        print(f"\n=== TEST, gain over {bl} (%)  [lo, hi]")
        t = t.assign(
            cell=t.apply(lambda r: f"{r['gain_%']:+.1f} [{r.lo:+.1f},{r.hi:+.1f}]", axis=1)
        )
        print(t.pivot_table(index="model", columns="h", values="cell", aggfunc="first").to_string())
    cov = allf[allf.period == "test"].pivot_table(index="model", columns="horizon", values="cov90")
    print("\n=== test 90% coverage")
    print(cov.round(2).to_string())


if __name__ == "__main__":
    main()
