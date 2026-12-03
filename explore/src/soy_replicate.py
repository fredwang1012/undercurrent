"""Replication of the palm recipe on soybean oil, rules fixed before running (2026-11-26).

Nothing here was tuned on soybean oil. The palm recipe is transferred one-to-one:
    spread  rwv (EWMA half-life 26, FHS). Soybean oil has only weekly prices, so the daily-vol
            spread of palm (rvd) is replaced by its weekly counterpart.
    centre  Campbell-Thompson regression, identical rules: features soybean oil 1- and 4-week
            momentum (vol-scaled, expected +), palm oil's return this week and last week
            (vol-scaled, expected +, the sister oil); a wrong-sign coefficient is dropped; centre
            = 0.5 x fit, truncated at +-0.5 sigma sqrt(h); expanding fit from 2008-06 on resolved
            targets only. -> ct_rwv
    Chronos-2 with palm oil and diesel (ULSD) as past covariates (mirror of palm's soybean oil
            + POGO) -> c2_palm_diesel (results/soy_ref1)
    recipe  equal quantile average of rwv, ct_rwv and c2_palm_diesel
Reading fixed in advance, on origins 2021-01-01 onward (weekly), against M0:
    "replicates"  recipe's CRPS gain > 0 at h = 1, 2 and 4
    "strong"      and at least one of those three intervals (block max(13, 2h)) above zero
Also reported, not part of the reading: 2018-2020, h = 8 and 13, the parts alone, coverage.
"""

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
QC = [f"q{x:g}" for x in LEVELS]
HS = [1, 2, 4, 8, 13]

soy = load_weekly("soybean_oil")["value"].dropna()
cal = soy.index
lp = np.log(soy)
palm = np.log(load_weekly("palm_oil_usd", weeks=cal)["value"])
r1, rp = lp.diff(), palm.diff()
sig = np.sqrt((r1**2).ewm(halflife=26, min_periods=26).mean())
sp = np.sqrt((rp**2).ewm(halflife=26, min_periods=26).mean())
F = pd.DataFrame(
    {"m1": r1 / sig, "m4": lp.diff(4) / (2 * sig), "s0": rp / sp, "s1": rp.shift(1) / sp}
)
COLS = ["m1", "m4", "s0", "s1"]


def rwv_q(o, h):
    l, s = lp.loc[:o], sig.loc[:o]
    z = ((l.shift(-h) - l) / (s * np.sqrt(h))).dropna().to_numpy()
    return np.quantile(z - np.median(z), LEVELS) * s.iloc[-1] * np.sqrt(h)


def ct_centre(o, h):
    cols = list(COLS)
    y = ((lp.shift(-h) - lp) / (sig * np.sqrt(h))).rename("y")
    d = pd.concat([y, F[cols]], axis=1).loc["2008-06":].dropna()
    tr = d.loc[: o - pd.Timedelta(weeks=h)]
    x_o = F.loc[o, cols]
    if x_o.isna().any():
        return 0.0
    while cols:
        X = tr[cols].to_numpy()
        mu = X.mean(0)
        b = np.linalg.lstsq(
            np.column_stack([np.ones(len(X)), X - mu]), tr.y.to_numpy(), rcond=None
        )[0][1:]
        if (b > 0).all():
            z = float((x_o[cols].to_numpy() - mu) @ b)
            return float(np.clip(0.5 * z, -0.5, 0.5)) * sig.loc[o] * np.sqrt(h)
        cols = [c for c, bb in zip(cols, b, strict=True) if bb > 0]
    return 0.0


def main():
    f = pd.read_parquet(RESULTS_DIR / "soy_ref1" / "forecasts.parquet")
    f = f[f.scored & (f.series_id == "soybean_oil")]
    rows = []
    for h in HS:
        g = {
            m: f[(f.model == m) & (f.horizon == h)].set_index("origin").sort_index()
            for m in ("m0_random_walk", "m1_chronos2", "c2_palm_diesel")
        }
        idx = g["m0_random_walk"].index
        y = g["m0_random_walk"].y_true.to_numpy()
        Q = {m: np.maximum.accumulate(g[m].reindex(idx)[QC].to_numpy(), axis=1) for m in g}
        Q["rwv"] = np.array([rwv_q(o, h) for o in idx])
        Q["ct_rwv"] = Q["rwv"] + np.array([ct_centre(o, h) for o in idx])[:, None]
        Q["recipe"] = (Q["rwv"] + Q["ct_rwv"] + Q["c2_palm_diesel"]) / 3
        Q["avg_c2_ct"] = (Q["c2_palm_diesel"] + Q["ct_rwv"]) / 2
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
    pd.set_option("display.width", 220)
    verdict = None
    for lab, (a, b) in {
        "2021-2026 (replication period)": ("2021-01-01", "2026-12-31"),
        "2018-2020": ("2017-12-01", "2020-12-31"),
    }.items():
        res, gains = {}, {}
        for m in ["recipe", "avg_c2_ct", "ct_rwv", "rwv", "c2_palm_diesel", "m1_chronos2"]:
            cells = []
            for h in HS:
                gg = S[(S.horizon == h) & (S.origin >= a) & (S.origin <= b)]
                bb = gg[gg.model == "m0_random_walk"].set_index("origin").crps
                cc = gg[gg.model == m].set_index("origin").crps.reindex(bb.index)
                d = ((bb - cc) / bb.mean()).to_numpy()
                lo, hi = block_bootstrap_ci(d, block=max(13, 2 * h))
                cells.append(f"{100 * d.mean():+.1f} [{100 * lo:+.1f},{100 * hi:+.1f}]")
                gains[(m, h)] = (d.mean(), lo)
            res[m] = cells
        print(f"\n=== soybean oil, {lab}: CRPS gain over M0 (%) [95% CI], n per h = {len(bb)}")
        print(pd.DataFrame(res, index=[f"h{h}" for h in HS]).T.to_string())
        if verdict is None:
            pos = all(gains[("recipe", h)][0] > 0 for h in (1, 2, 4))
            strong = pos and any(gains[("recipe", h)][1] > 0 for h in (1, 2, 4))
            verdict = (
                "strong replication" if strong else ("replicates" if pos else "does not replicate")
            )
    print("\nREADING (fixed in advance):", verdict)
    cov = S[S.origin >= "2021-01-01"].groupby(["model", "horizon"]).cov90.mean().unstack()
    print("\n2021-2026 90% coverage:\n", cov.round(2).to_string())


if __name__ == "__main__":
    main()
