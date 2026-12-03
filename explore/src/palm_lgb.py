"""LightGBM quantile regression for palm oil, weekly origins. Fixed 2026-11-26 before any
LightGBM forecast existed; hyperparameters are set once below and never tuned.

Target: z = (h-week palm log return) / (sig_d * sqrt(h)), sig_d = rvd's weekly vol from daily
EWMA (known at the week's Friday). Forecast = predicted quantile of z x sig_d(origin) x sqrt(h),
so the model learns shape and scale relative to rvd.
Features at week t (all known at t):
  log sig_d; log realised variance over the last 1, 4, 13 weeks (daily data, as palm_frontier);
  log(sig_d / mean sig_d over the past 156 weeks) (vol relative to its own past);
  palm 1-, 4-, 13-week momentum (vol-scaled); soybean oil return this week and last week
  (vol-scaled); week of year as sin/cos.
Training at origin o: weeks t from 2008-06 with t + h <= o (outcomes known), refit every 4
origins (predictions in between use the latest fit with the current week's features).
One booster per level in L13 = .02 .05 .1 ... .9 .95 .98 and per horizon; sorted; linear
interpolation to the 99-level grid, the outer slope extended to 0.01 / 0.99.
Booster: num_leaves 7, max_depth 3, learning_rate 0.03, 300 rounds, min_data_in_leaf 40,
feature_fraction 0.8, bagging 0.8 every round, lambda_l2 1, seed 0.
Readings (test 2021-2026, h = 1, 2, 4, rule as before):
  R1 lgb vs rvd (its own scale base)    R2 clean + lgb (4 members) vs clean
Packages, installed only into explore/.packages (native lightgbm API; scikit-learn not needed):
    pip install --no-deps --target explore/.packages lightgbm==4.7.0 scipy==1.18.1
Usage: python explore/src/palm_lgb.py build | score
"""

import sys

sys.path[:0] = ["explore/.packages", "explore/src"]
import time  # noqa: E402
import warnings  # noqa: E402

import lightgbm as lgb  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

warnings.filterwarnings("ignore")
import palm_frontier as pf  # noqa: E402

from undercurrent.backtest.evaluate import block_bootstrap_ci  # noqa: E402
from undercurrent.backtest.metrics import crps_from_quantiles, pit  # noqa: E402
from undercurrent.paths import RESULTS_DIR  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
QC, LEVELS, HS, cal, lp = pf.QC, pf.LEVELS, pf.HS, pf.cal, pf.lp
L13 = np.array([0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98])
OUT = RESULTS_DIR / "palm_lgb"
PARAMS = dict(
    objective="quantile",
    num_leaves=7,
    max_depth=3,
    learning_rate=0.03,
    min_data_in_leaf=40,
    feature_fraction=0.8,
    bagging_fraction=0.8,
    bagging_freq=1,
    lambda_l2=1.0,
    seed=0,
    verbose=-1,
    num_threads=4,
    deterministic=True,
)
ROUNDS, REFIT = 300, 4

sd = pf.sig_d
wk = np.array([d.isocalendar().week for d in cal])
X = pd.DataFrame(
    {
        "lsig": np.log(sd),
        "rv1": pf.HAR.d,
        "rv4": pf.HAR.w,
        "rv13": pf.HAR.q,
        "vrel": np.log(sd / sd.rolling(156, min_periods=52).mean()),
        "m1": pf.F.m1,
        "m4": pf.F.m4,
        "m13": lp.diff(13) / (np.sqrt(13) * pf.v26),
        "s0": pf.F.s0,
        "s1": pf.F.s1,
        "wsin": np.sin(2 * np.pi * wk / 52.18),
        "wcos": np.cos(2 * np.pi * wk / 52.18),
    },
    index=cal,
)


def to_grid(q):
    q = np.sort(q, axis=1)
    out = np.empty((len(q), len(LEVELS)))
    for i in range(len(q)):
        out[i] = np.interp(LEVELS, L13, q[i])
    lo = (q[:, 1] - q[:, 0]) / (L13[1] - L13[0])
    hi = (q[:, -1] - q[:, -2]) / (L13[-1] - L13[-2])
    out[:, 0] = q[:, 0] - (L13[0] - LEVELS[0]) * lo
    out[:, -1] = q[:, -1] + (LEVELS[-1] - L13[-1]) * hi
    return np.maximum.accumulate(out, axis=1)


def build():
    ref = pd.read_parquet(RESULTS_DIR / "palm_ref1" / "forecasts.parquet")
    ref = ref[(ref.series_id == "palm_oil_usd") & (ref.model == "m0_random_walk")]
    origins = sorted(ref.origin.unique())
    pos = np.array([cal.get_loc(o) for o in origins])
    rows, t0 = [], time.time()
    for h in HS:
        z = (lp.shift(-h) - lp) / (sd * np.sqrt(h))
        D = pd.concat([X, z.rename("z")], axis=1).loc["2008-06":]
        boosters = None
        preds = np.empty((len(origins), len(L13)))
        for n, (o, i) in enumerate(zip(origins, pos, strict=True)):
            if n % REFIT == 0:
                tr = D[D.index <= cal[i - h]].dropna()
                ds = lgb.Dataset(tr[X.columns].to_numpy(), tr.z.to_numpy(), free_raw_data=False)
                boosters = [
                    lgb.train({**PARAMS, "alpha": float(a)}, ds, num_boost_round=ROUNDS)
                    for a in L13
                ]
            x = X.loc[[o]].to_numpy()
            preds[n] = [b.predict(x)[0] for b in boosters]
        scale = (sd.loc[origins].to_numpy() * np.sqrt(h))[:, None]
        q = to_grid(preds) * scale
        for o, qq in zip(origins, q, strict=True):
            rows.append(("lgb", o, h, *qq))
        print(f"  h={h} done {time.time() - t0:.0f}s", flush=True)
    t = pd.DataFrame(rows, columns=["model", "origin", "horizon"] + QC)
    OUT.mkdir(parents=True, exist_ok=True)
    t.to_parquet(OUT / "forecasts.parquet", index=False)


def score():
    st = pd.read_parquet(RESULTS_DIR / "palm_stats" / "forecasts.parquet")
    yt = st[st.model == "m0_random_walk"][["origin", "horizon", "y_true", "scored"]]
    c2 = pd.read_parquet(RESULTS_DIR / "palm_c2soy1" / "forecasts.parquet")
    c2 = c2[c2.model == "c2_soy"]
    lg = pd.read_parquet(OUT / "forecasts.parquet").merge(yt, on=["origin", "horizon"])
    allq = pd.concat([st, c2, lg])
    allq = allq[allq.scored]
    pf.COLS = {k: ["m1", "m4", "s0", "s1"] for k in HS}
    rows = []
    for h in HS:
        g = {
            m: allq[(allq.model == m) & (allq.horizon == h)].set_index("origin").sort_index()
            for m in ["m0_random_walk", "rvd", "garch_d", "c2_soy", "lgb"]
        }
        idx = g["m0_random_walk"].index
        y = g["m0_random_walk"].y_true.to_numpy()
        Q = {m: np.maximum.accumulate(g[m].reindex(idx)[QC].to_numpy(), axis=1) for m in g}
        G = Q["garch_d"] - Q["garch_d"][:, [49]]
        Q["garch_d"] = G
        ct = np.array([pf.ct_centre(o, h) for o in idx])[:, None]
        L = Q["lgb"]
        Q["lgb_c0"] = L - L[:, [49]]
        Q["clean"] = (G + (G + ct) + Q["c2_soy"]) / 3
        Q["clean + lgb (4)"] = (G + (G + ct) + Q["c2_soy"] + L) / 4
        Q["lgb in place of garch"] = (L + (G + ct) + Q["c2_soy"]) / 3
        for m, q in Q.items():
            p = pit(q, LEVELS, y)
            rows.append(
                pd.DataFrame(
                    {
                        "model": m,
                        "origin": idx,
                        "horizon": h,
                        "crps": crps_from_quantiles(q, LEVELS, y),
                        "cov90": (p >= 0.05) & (p <= 0.95),
                    }
                )
            )
    Sc = pd.concat(rows)

    def gain(base, m, h, a, b):
        s = Sc[(Sc.horizon == h) & (Sc.origin >= a) & (Sc.origin <= b)]
        x = s[s.model == base].set_index("origin").crps.sort_index()
        yy = s[s.model == m].set_index("origin").crps.reindex(x.index)
        d = ((x - yy) / x.mean()).to_numpy()
        lo, hi = block_bootstrap_ci(d, block=max(13, 2 * h))
        return 100 * d.mean(), 100 * lo, 100 * hi

    def table(base, models, a, b):
        return pd.DataFrame(
            {
                m: [
                    f"{t[0]:+.1f} [{t[1]:+.1f},{t[2]:+.1f}]"
                    for t in (gain(base, m, h, a, b) for h in HS)
                ]
                for m in models
            },
            index=[f"h{h}" for h in HS],
        ).T

    def reading(base, m):
        r = [gain(base, m, h, "2021-01-01", "2026-12-31") for h in (1, 2, 4)]
        up, down = any(t[1] > 0 for t in r), any(t[2] < 0 for t in r)
        return (
            f"{m} better"
            if up and not down
            else f"{base} better"
            if down and not up
            else "undecided"
        )

    M = ["lgb", "lgb_c0", "rvd", "garch_d", "clean", "clean + lgb (4)", "lgb in place of garch"]
    P = {
        "TEST 2021-2026": ("2021-01-01", "2026-12-31"),
        "VALIDATION 2018-2020": ("2017-12-01", "2020-12-31"),
        "ALL 2018-2026": ("2017-12-01", "2026-12-31"),
    }
    pd.set_option("display.width", 230)
    for lab, (a, b) in P.items():
        print(f"\n=== {lab}: CRPS gain over M0 (%) [95% CI]")
        print(table("m0_random_walk", M, a, b).to_string())
        print(f"--- {lab}: head-to-head (+ = row better than [base])")
        t = pd.concat(
            [
                table("rvd", ["lgb"], a, b).rename(index=lambda s: s + " [rvd]"),
                table("garch_d", ["lgb_c0"], a, b).rename(index=lambda s: s + " [garch]"),
                table("clean", ["clean + lgb (4)", "lgb in place of garch"], a, b).rename(
                    index=lambda s: s + " [clean]"
                ),
            ]
        )
        print(t.to_string())
    print("\nREADINGS (test, h = 1, 2, 4):")
    print("  R1 lgb vs rvd:              ", reading("rvd", "lgb"))
    print("  R2 clean + lgb vs clean:    ", reading("clean", "clean + lgb (4)"))
    cov = Sc[Sc.origin >= "2021-01-01"].groupby(["model", "horizon"]).cov90.mean().unstack()
    print("\n=== TEST 90% coverage")
    print(cov.loc[["m0_random_walk"] + M].round(2).to_string())


if __name__ == "__main__":
    build() if sys.argv[1] == "build" else score()
