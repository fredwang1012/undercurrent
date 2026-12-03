"""Score TiRex-2 (palm_tirex2.py) against M0, Chronos-2 and inside the clean version.
Readings as fixed in palm_tirex2.py. Clean version = equal average of g (daily GARCH, median 0),
g + ct_soy (constrained regression, soybean oil + palm momentum) and a foundation model."""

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
DEC = np.round(np.arange(0.1, 0.91, 0.1), 1)
DC = [f"q{x:g}" for x in DEC]

st = pd.read_parquet(RESULTS_DIR / "palm_stats" / "forecasts.parquet")
yt = st[st.model == "m0_random_walk"][["origin", "horizon", "y_true", "scored"]]
c2 = pd.read_parquet(RESULTS_DIR / "palm_c2soy1" / "forecasts.parquet")
c2 = c2[c2.model == "c2_soy"]
tx = pd.read_parquet(RESULTS_DIR / "palm_tirex2" / "forecasts.parquet").merge(
    yt, on=["origin", "horizon"]
)
allq = pd.concat([st, c2, tx])
allq = allq[allq.scored]
pf.COLS = {k: ["m1", "m4", "s0", "s1"] for k in HS}

rows = []
for h in HS:
    g = {
        m: allq[(allq.model == m) & (allq.horizon == h)].set_index("origin").sort_index()
        for m in ["m0_random_walk", "m1_chronos2", "c2_soy", "tx2", "tx2_soy", "garch_d"]
    }
    idx = g["m0_random_walk"].index
    y = g["m0_random_walk"].y_true.to_numpy()
    Q = {m: np.maximum.accumulate(g[m].reindex(idx)[QC].to_numpy(), axis=1) for m in g}
    G = Q.pop("garch_d")
    G = G - G[:, [49]]
    ct = np.array([pf.ct_centre(o, h) for o in idx])[:, None]
    base = G + (G + ct)
    Q["clean (Chronos-2+soy)"] = (base + Q["c2_soy"]) / 3
    Q["clean, TiRex-2+soy"] = (base + Q["tx2_soy"]) / 3
    Q["clean, TiRex-2 uni"] = (base + Q["tx2"]) / 3
    Q["clean + both FMs (4)"] = (base + Q["c2_soy"] + Q["tx2_soy"]) / 4
    for m, q in Q.items():
        p = pit(q, LEVELS, y)
        dq = q[:, [list(LEVELS).index(x) for x in DEC]]
        rows.append(
            pd.DataFrame(
                {
                    "model": m,
                    "origin": idx,
                    "horizon": h,
                    "crps": crps_from_quantiles(q, LEVELS, y),
                    "crps9": crps_from_quantiles(dq, DEC, y),
                    "cov80": (p >= 0.1) & (p <= 0.9),
                    "cov90": (p >= 0.05) & (p <= 0.95),
                }
            )
        )
S = pd.concat(rows)


def gain(base, m, h, a, b, col="crps"):
    s = S[(S.horizon == h) & (S.origin >= a) & (S.origin <= b)]
    x = s[s.model == base].set_index("origin")[col].sort_index()
    yy = s[s.model == m].set_index("origin")[col].reindex(x.index)
    d = ((x - yy) / x.mean()).to_numpy()
    lo, hi = block_bootstrap_ci(d, block=max(13, 2 * h))
    return 100 * d.mean(), 100 * lo, 100 * hi


def table(base, models, a, b, col="crps"):
    return pd.DataFrame(
        {
            m: [
                f"{t[0]:+.1f} [{t[1]:+.1f},{t[2]:+.1f}]"
                for t in (gain(base, m, h, a, b, col) for h in HS)
            ]
            for m in models
        },
        index=[f"h{h}" for h in HS],
    ).T


def reading(base, m):
    r = [gain(base, m, h, "2021-01-01", "2026-12-31") for h in (1, 2, 4)]
    up, down = any(t[1] > 0 for t in r), any(t[2] < 0 for t in r)
    return (
        f"{m} better" if up and not down else f"{base} better" if down and not up else "undecided"
    )


SINGLE = ["tx2", "tx2_soy", "m1_chronos2", "c2_soy"]
COMB = ["clean (Chronos-2+soy)", "clean, TiRex-2+soy", "clean, TiRex-2 uni", "clean + both FMs (4)"]
P = {
    "TEST 2021-2026": ("2021-01-01", "2026-12-31"),
    "VALIDATION 2018-2020": ("2017-12-01", "2020-12-31"),
    "ALL 2018-2026": ("2017-12-01", "2026-12-31"),
}
pd.set_option("display.width", 230)
for lab, (a, b) in P.items():
    print(f"\n=== {lab}: CRPS gain over M0 (%) [95% CI]")
    print(table("m0_random_walk", SINGLE + COMB, a, b).to_string())
print("\n=== TEST, deciles only (no tail extrapolation): gain over M0 (%)")
print(table("m0_random_walk", SINGLE, *P["TEST 2021-2026"], col="crps9").to_string())
print("\n=== VALIDATION, deciles only: gain over M0 (%)")
print(table("m0_random_walk", SINGLE, *P["VALIDATION 2018-2020"], col="crps9").to_string())
for lab, (a, b) in P.items():
    print(f"\n=== {lab}: head-to-head (+ = row model better than the base in brackets)")
    t = pd.concat(
        [
            table("m1_chronos2", ["tx2"], a, b).rename(index=lambda s: s + " [M1]"),
            table("c2_soy", ["tx2_soy"], a, b).rename(index=lambda s: s + " [c2_soy]"),
            table("clean (Chronos-2+soy)", COMB[1:], a, b).rename(index=lambda s: s + " [clean]"),
        ]
    )
    print(t.to_string())
print("\nREADINGS (test, h = 1, 2, 4):")
print("  R1 TiRex-2 vs Chronos-2, univariate:", reading("m1_chronos2", "tx2"))
print(
    "  R2 clean with TiRex-2+soy vs clean:  ",
    reading("clean (Chronos-2+soy)", "clean, TiRex-2+soy"),
)
cov = S[S.origin >= "2021-01-01"].groupby(["model", "horizon"])[["cov80", "cov90"]].mean()
print("\n=== TEST coverage 80 / 90")
print(cov.unstack().round(2).loc[["m0_random_walk"] + SINGLE + COMB].to_string())
