"""Three-model recipe with GARCH in place of rvd. Fixed 2026-11-26 before any score of these
combinations (GARCH's own scores were known: palm_stats.py).

Spread base g = garch_d recentred to median 0 (daily GARCH(1,1), the daily counterpart of rvd,
which also has median 0).
  recipe       rvd  + (rvd + ct)  + c2_soy_pogo                 (original, for reference)
  recipe_gd    g    + (g + ct)    + c2_soy_pogo                 PRIMARY: only rvd swapped
  recipe_gw    same with weekly GARCH (garch_w, recentred)      secondary
  clean_gd     g    + (g + ct_soy) + c2_soy                     drivers soybean oil only,
                                                                no MPOB, no POGO
  ct_gd        g + ct (single model)                            secondary
ct = palm_frontier's constrained-regression centre (soy + momentum, MPOB stocks at h = 4);
ct_soy = the same with soybean oil and momentum only. All members equal quantile averages.
Reading (test 2021-2026, h = 1, 2, 4): recipe_gd vs recipe "better" if at least one 95% interval
is above zero and none below, "worse" in the mirror case, else "undecided".
"""

import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, "explore/src")
warnings.filterwarnings("ignore")
import palm_frontier as pf  # noqa: E402

from undercurrent.backtest.evaluate import block_bootstrap_ci  # noqa: E402
from undercurrent.backtest.metrics import crps_from_quantiles, pit  # noqa: E402
from undercurrent.paths import RESULTS_DIR  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
QC, LEVELS, HS = pf.QC, pf.LEVELS, pf.HS

st = pd.read_parquet(RESULTS_DIR / "palm_stats" / "forecasts.parquet")
st = st[st.scored]
c2 = pd.concat(
    [
        pd.read_parquet(RESULTS_DIR / r / "forecasts.parquet")
        for r in ("palm_c2drivers", "palm_c2soy1")
    ]
)
c2 = c2[c2.scored & c2.model.isin(["c2_soy_pogo", "c2_soy"])]
allq = pd.concat([st, c2])[["model", "origin", "horizon", "y_true"] + QC]

rows = []
for h in HS:
    g = {
        m: allq[(allq.model == m) & (allq.horizon == h)].set_index("origin").sort_index()
        for m in [
            "m0_random_walk",
            "m1_chronos2",
            "rvd",
            "garch_d",
            "garch_w",
            "c2_soy_pogo",
            "c2_soy",
        ]
    }
    idx = g["m0_random_walk"].index
    y = g["m0_random_walk"].y_true.to_numpy()
    Q = {m: np.maximum.accumulate(g[m].reindex(idx)[QC].to_numpy(), axis=1) for m in g}
    for m in ("garch_d", "garch_w"):
        Q[m] = Q[m] - Q[m][:, [49]]  # median 0
    cols_default = dict(pf.COLS)
    ct = np.array([pf.ct_centre(o, h) for o in idx])[:, None]
    pf.COLS = {k: ["m1", "m4", "s0", "s1"] for k in HS}
    ct_soy = np.array([pf.ct_centre(o, h) for o in idx])[:, None]
    pf.COLS = cols_default
    Q["recipe"] = (Q["rvd"] + (Q["rvd"] + ct) + Q["c2_soy_pogo"]) / 3
    Q["recipe_gd"] = (Q["garch_d"] + (Q["garch_d"] + ct) + Q["c2_soy_pogo"]) / 3
    Q["recipe_gw"] = (Q["garch_w"] + (Q["garch_w"] + ct) + Q["c2_soy_pogo"]) / 3
    Q["clean_gd"] = (Q["garch_d"] + (Q["garch_d"] + ct_soy) + Q["c2_soy"]) / 3
    Q["ct_gd"] = Q["garch_d"] + ct
    Q["ct_rvd"] = Q["rvd"] + ct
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
S = pd.concat(rows)
S.to_parquet(RESULTS_DIR / "palm_stats" / "recipe_garch_scores.parquet")


def gain(base, m, h, a, b):
    g = S[(S.horizon == h) & (S.origin >= a) & (S.origin <= b)]
    x = g[g.model == base].set_index("origin").crps.sort_index()
    yy = g[g.model == m].set_index("origin").crps.reindex(x.index)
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


M = [
    "recipe",
    "recipe_gd",
    "recipe_gw",
    "clean_gd",
    "ct_gd",
    "ct_rvd",
    "garch_d",
    "rvd",
    "c2_soy_pogo",
    "m1_chronos2",
]
P = {
    "TEST 2021-2026": ("2021-01-01", "2026-12-31"),
    "VALIDATION 2018-2020": ("2017-12-01", "2020-12-31"),
    "ALL 2018-2026": ("2017-12-01", "2026-12-31"),
}
pd.set_option("display.width", 230)
for lab, (a, b) in P.items():
    print(f"\n=== {lab}: CRPS gain over M0 (%) [95% CI]")
    print(table("m0_random_walk", M, a, b).to_string())
for lab, (a, b) in P.items():
    print(f"\n=== {lab}: gain over the original recipe (%)")
    print(table("recipe", ["recipe_gd", "recipe_gw", "clean_gd", "ct_gd"], a, b).to_string())
r = [gain("recipe", "recipe_gd", h, *P["TEST 2021-2026"]) for h in (1, 2, 4)]
up, down = any(t[1] > 0 for t in r), any(t[2] < 0 for t in r)
print(
    "\nREADING recipe_gd vs recipe (test, h = 1, 2, 4):",
    "better" if up and not down else "worse" if down and not up else "undecided",
)
cov = S[S.origin >= "2021-01-01"].groupby(["model", "horizon"]).cov90.mean().unstack()
print("\n=== TEST 90% coverage")
print(cov.loc[["m0_random_walk"] + M].round(2).to_string())
