"""Online model selection for palm oil: no human choice on the scored period.

Written 2026-11-26, after the test period had been looked at for other models; the point here is
that the *selection* is done by a fixed rule from past forecast errors only, at every origin.

Candidate pool (fixed): rwv, rvd, rvhar, ct_rvd (palm_frontier.py), m1_chronos2, c2_soy,
c2_soy_pogo, avg = quantile average of c2_soy_pogo and ct_rvd.
Selectors, per horizon, at origin i using only forecasts resolved by i (made at <= i - h):
    best156   the candidate with the lowest mean CRPS on the last 156 resolved origins
    bestexp   the same on all resolved origins (expanding)
    top3      equal quantile average of the three best on the last 156
    equal_all equal quantile average of all 8 candidates (no selection)
    recipe    equal quantile average of rvd, ct_rvd and c2_soy_pogo (fixed recipe)
Selectors start once 52 resolved origins exist; before that they use the equal average.
Scored: every origin from 2019-01-04 (so every selector has history), split 2019-20 / 2021-26.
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

QC, LEVELS, HS = pf.QC, pf.LEVELS, pf.HS
POOL = ["rwv", "rvd", "rvhar", "ct_rvd", "m1_chronos2", "c2_soy", "c2_soy_pogo", "avg"]


def build():
    def load(run, model):
        f = pd.read_parquet(RESULTS_DIR / run / "forecasts.parquet")
        return f[f.scored & (f.model == model)][["model", "origin", "horizon", "y_true"] + QC]

    base = pd.concat(
        [
            load("palm_ref1", "m0_random_walk"),
            load("palm_ref1", "m1_chronos2"),
            load("palm_c2soy1", "c2_soy"),
            load("palm_c2drivers", "c2_soy_pogo"),
        ]
    )
    m0 = base[base.model == "m0_random_walk"]
    rows = []
    for o, h, yv in m0[["origin", "horizon", "y_true"]].itertuples(index=False):
        q_rvd = pf.fhs_q(o, h, pf.sig_d.loc[o], pf.sig_d)
        rows += [
            ("rwv", o, h, yv, *pf.pm.rwv_q(o, h)),
            ("rvd", o, h, yv, *q_rvd),
            ("rvhar", o, h, yv, *pf.fhs_q(o, h, pf.har_sigma(o, h), pf.sig_d)),
            ("ct_rvd", o, h, yv, *(q_rvd + pf.ct_centre(o, h))),
        ]
    allf = pd.concat(
        [base, pd.DataFrame(rows, columns=["model", "origin", "horizon", "y_true"] + QC)],
        ignore_index=True,
    )
    allf[QC] = np.maximum.accumulate(allf[QC].to_numpy(), axis=1)
    return allf


def main():
    allf = build()
    out = []
    for h in HS:
        g = allf[allf.horizon == h]
        piv = {
            m: g[g.model == m].set_index("origin").sort_index()
            for m in [
                "m0_random_walk",
                "rwv",
                "rvd",
                "rvhar",
                "ct_rvd",
                "m1_chronos2",
                "c2_soy",
                "c2_soy_pogo",
            ]
        }
        idx = piv["m0_random_walk"].index
        Q = {m: piv[m].reindex(idx)[QC].to_numpy() for m in piv}
        Q["avg"] = (Q["c2_soy_pogo"] + Q["ct_rvd"]) / 2
        y = piv["m0_random_walk"].y_true.to_numpy()
        C = {m: crps_from_quantiles(Q[m], LEVELS, y) for m in Q}
        P = np.stack([Q[m] for m in POOL])
        Cp = np.stack([C[m] for m in POOL])
        n = len(y)
        sel = {k: np.empty((n, 99)) for k in ("best156", "bestexp", "top3", "equal_all", "recipe")}
        pick = []
        for i in range(n):
            j1 = i - h + 1
            eq = P[:, i].mean(0)
            sel["equal_all"][i] = eq
            sel["recipe"][i] = (Q["rvd"][i] + Q["ct_rvd"][i] + Q["c2_soy_pogo"][i]) / 3
            if j1 < 52:
                for k in ("best156", "bestexp", "top3"):
                    sel[k][i] = eq
                pick.append(None)
                continue
            m156 = Cp[:, max(0, j1 - 156) : j1].mean(1)
            mexp = Cp[:, :j1].mean(1)
            sel["best156"][i] = P[m156.argmin(), i]
            sel["bestexp"][i] = P[mexp.argmin(), i]
            sel["top3"][i] = P[np.argsort(m156)[:3], i].mean(0)
            pick.append(POOL[m156.argmin()])
        for k, q in list(sel.items()) + [(m, Q[m]) for m in POOL + ["m0_random_walk"]]:
            c = crps_from_quantiles(q, LEVELS, y)
            p = pit(q, LEVELS, y)
            out.append(
                pd.DataFrame(
                    {
                        "model": k,
                        "origin": idx,
                        "horizon": h,
                        "crps": c,
                        "cov90": (p >= 0.05) & (p <= 0.95),
                    }
                )
            )
        if h == 4:
            pk = pd.Series(pick, index=idx).dropna()
            print("best156 picks at h=4, share of weeks by year:")
            print(pd.crosstab(pk.index.year, pk, normalize="index").round(2).to_string())
    S = pd.concat(out)
    S = S[S.origin >= "2019-01-01"]
    pd.set_option("display.width", 230)

    def table(a, b):
        res = {}
        for m in ["recipe", "equal_all", "top3", "best156", "bestexp"] + POOL:
            cells = []
            for h in HS:
                g = S[(S.horizon == h) & (S.origin >= a) & (S.origin <= b)]
                bb = g[g.model == "m0_random_walk"].set_index("origin").crps
                cc = g[g.model == m].set_index("origin").crps.reindex(bb.index)
                d = ((bb - cc) / bb.mean()).to_numpy()
                lo, hi = block_bootstrap_ci(d, block=max(13, 2 * h))
                cells.append(f"{100 * d.mean():+.1f} [{100 * lo:+.1f},{100 * hi:+.1f}]")
            res[m] = cells
        return pd.DataFrame(res, index=[f"h{h}" for h in HS]).T

    for lab, (a, b) in {
        "2019-2026 (all)": ("2019-01-01", "2026-12-31"),
        "2019-2020": ("2019-01-01", "2020-12-31"),
        "2021-2026": ("2021-01-01", "2026-12-31"),
    }.items():
        print(f"\n=== {lab}: CRPS gain over M0 (%) [95% CI]")
        print(table(a, b).to_string())
    cov = S[S.origin >= "2021-01-01"].groupby(["model", "horizon"]).cov90.mean().unstack()
    print("\n=== 2021-2026 90% coverage")
    print(
        cov.loc[["recipe", "equal_all", "top3", "best156", "m0_random_walk"]].round(2).to_string()
    )
    S.to_parquet(RESULTS_DIR / "palm_models" / "select_scores.parquet")


if __name__ == "__main__":
    main()
