"""Strict Path A vs Path B, palm oil, soybean oil as the only driver. Readings fixed before the
combiner results existed (2026-11-26).

Scored origins: palm_ref1 grid; test = origins from 2021-01-01, validation = to 2020-12-31.
Paired CRPS difference, 95% moving-block bootstrap (block max(13, 2h)).

Q1 Path A vs Path B:  M4' (BPS of M1 and M3') against M2 (Chronos-2 + soybean oil), test,
    h = 1, 2, 4. "B better" if at least one interval is above zero and none is below;
    "A better" in the mirror case; otherwise "undecided". Same reading for M5' vs M2.
Q2 BPS vs simple average: M4' against EQ' (equal average of M1 and M3'), same rule.
Q3 Does anything beat the random walk: every model against M0, reported per horizon.
Reported beside them: the earlier design run with soybean oil + POGO (old M3), the three-model
recipe, and 8 and 13 weeks (no reading).
"""
import sys
import warnings

import numpy as np
import pandas as pd

from undercurrent.backtest.evaluate import block_bootstrap_ci
from undercurrent.backtest.metrics import crps_from_quantiles, pit
from undercurrent.paths import RESULTS_DIR

warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")
LEVELS = np.round(np.arange(0.01, 1.0, 0.01), 2)
QC = [f"q{x:g}" for x in LEVELS]
HS = [1, 2, 4, 8, 13]
OUT = RESULTS_DIR / "palm_strict"


def scored(df):
    df = df[df.scored].copy() if "scored" in df else df.copy()
    q = np.maximum.accumulate(df[QC].to_numpy(), axis=1)
    df["crps"] = crps_from_quantiles(q, LEVELS, df.y_true.to_numpy())
    p = pit(q, LEVELS, df.y_true.to_numpy())
    df["cov90"] = (p >= .05) & (p <= .95)
    return df


ref = pd.read_parquet(RESULTS_DIR / "palm_ref1" / "forecasts.parquet")
yt = ref[ref.model == "m0_random_walk"][["origin", "horizon", "y_true", "scored"]]
m3p = pd.read_parquet(OUT / "m3p_ct_soy.parquet").merge(yt, on=["origin", "horizon"])
c2 = pd.read_parquet(RESULTS_DIR / "palm_c2soy1" / "forecasts.parquet")
comb = pd.concat([pd.read_parquet(p) for p in OUT.glob("m[45]p_*_h*.parquet")])
old = pd.read_parquet(RESULTS_DIR / "palm_design_soypogo" / "forecasts.parquet")
old = old[old.model.isin(["m4_bps", "m5_linear_pool", "m3_driver"])].copy()
old["model"] = old.model + " (old M3, soy+POGO)"
A = pd.concat([scored(ref[ref.model.isin(["m0_random_walk", "m1_chronos2"])]),
               scored(c2[c2.model == "c2_soy"]), scored(m3p), scored(comb), scored(old)])
# EQ' = equal average of M1 and M3'
m1 = ref[ref.model == "m1_chronos2"].set_index(["origin", "horizon"]).sort_index()
mm = m3p.set_index(["origin", "horizon"]).reindex(m1.index)
eq = m1.copy()
eq[QC] = (m1[QC].to_numpy() + mm[QC].to_numpy()) / 2
eq["model"] = "EQ' avg(M1, M3')"
A = pd.concat([A, scored(eq.reset_index())])
S = A[["model", "origin", "horizon", "crps", "cov90"]]
rec = pd.read_parquet(RESULTS_DIR / "palm_models" / "select_scores.parquet")
rec = rec[rec.model == "recipe"][["model", "origin", "horizon", "crps", "cov90"]]
rec["model"] = "three-model recipe (reference)"
S = pd.concat([S, rec])
NAMES = {"m1_chronos2": "M1 Chronos-2", "c2_soy": "M2 Chronos-2 + soy (PATH A)",
         "m3p_ct_soy": "M3' constrained regression", "m4p_bps": "M4' BPS(M1,M3') (PATH B)",
         "m5p_pool": "M5' pool(M1,M3') (PATH B)"}
S["model"] = S.model.replace(NAMES)


def pair(a, b, h, lo_d, hi_d):
    g = S[(S.horizon == h) & (S.origin >= lo_d) & (S.origin <= hi_d)]
    x = g[g.model == a].set_index("origin").crps
    y = g[g.model == b].set_index("origin").crps
    idx = x.index.intersection(y.index).sort_values()
    d = ((x[idx] - y[idx]) / x[idx].mean()).to_numpy()  # + = b better than a
    lo, hi = block_bootstrap_ci(d, block=max(13, 2 * h))
    return 100 * d.mean(), 100 * lo, 100 * hi, len(idx)


def cell(t):
    return f"{t[0]:+.1f} [{t[1]:+.1f},{t[2]:+.1f}]"


def reading(base, other):
    r = [pair(base, other, h, "2021-01-01", "2026-12-31") for h in (1, 2, 4)]
    up, down = any(x[1] > 0 for x in r), any(x[2] < 0 for x in r)
    if up and not down:
        return f"{other} better"
    if down and not up:
        return f"{base} better"
    return "undecided"


pd.set_option("display.width", 240)
order = list(NAMES.values()) + ["EQ' avg(M1, M3')"] + \
    [m for m in S.model.unique() if "old M3" in m] + ["three-model recipe (reference)"]
for lab, (a, b) in {"TEST 2021-2026": ("2021-01-01", "2026-12-31"),
                    "VALIDATION 2018-2020": ("2017-12-01", "2020-12-31")}.items():
    t = {m: [cell(pair("m0_random_walk", m, h, a, b)) for h in HS] for m in order}
    n = pair("m0_random_walk", order[0], 4, a, b)[3]
    print(f"=== {lab}: CRPS gain over M0 random walk (%) [95% CI], n = {n} at h=4")
    print(pd.DataFrame(t, index=[f"h{h}" for h in HS]).T.to_string(), "\n")

print("=== Head-to-head, TEST (+ = second model better)")
pairs = [("M2 Chronos-2 + soy (PATH A)", "M4' BPS(M1,M3') (PATH B)"),
         ("M2 Chronos-2 + soy (PATH A)", "M5' pool(M1,M3') (PATH B)"),
         ("EQ' avg(M1, M3')", "M4' BPS(M1,M3') (PATH B)"),
         ("m4_bps (old M3, soy+POGO)", "M4' BPS(M1,M3') (PATH B)")]
t = {f"{b}  vs  {a}": [cell(pair(a, b, h, "2021-01-01", "2026-12-31")) for h in HS]
     for a, b in pairs}
print(pd.DataFrame(t, index=[f"h{h}" for h in HS]).T.to_string(), "\n")
print("READINGS (fixed in advance, test, h = 1, 2, 4):")
print("  Q1 Path A vs Path B (BPS):  ", reading("M2 Chronos-2 + soy (PATH A)",
                                                "M4' BPS(M1,M3') (PATH B)"))
print("  Q1 Path A vs Path B (pool): ", reading("M2 Chronos-2 + soy (PATH A)",
                                                "M5' pool(M1,M3') (PATH B)"))
print("  Q2 BPS vs simple average:   ", reading("EQ' avg(M1, M3')", "M4' BPS(M1,M3') (PATH B)"))
cov = S[S.origin >= "2021-01-01"].groupby(["model", "horizon"]).cov90.mean().unstack()
print("\n=== TEST 90% coverage")
print(cov.loc[["m0_random_walk"] + order].round(2).to_string())
