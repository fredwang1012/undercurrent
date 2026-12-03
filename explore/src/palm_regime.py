"""Palm oil: a regime-switching forecaster (post hoc design; see the caveat below).

Regime at the origin (known then): today's EWMA (half-life 26) volatility ranked against its own
past 156 weeks; calm = bottom third, otherwise "turbulent" (mid + high).

Design, fixed before the test scores of the new parts were computed:
1. Turbulent weeks: candidate forecasters = {zero centre, half momentum centre} x {spread
   models below}. Choose the one with the best mean validation CRPS gain over M0 on turbulent
   origins, all five horizons.
2. Calm weeks: choose between Chronos-2 + soybean oil (c2_soy) and its average with the half
   momentum model, by mean validation CRPS gain over M0 on calm origins, all horizons.
3. Score the combined forecaster once on the test period against M0 and the EWMA random walk.

Caveat: the calm/turbulent split itself was proposed after seeing test results
(palm_events.py), so the combined result is exploratory until replicated on other data.

Spread models (all use only prices up to the origin; filtered historical simulation):
    v26      EWMA half-life 26 (= rwv)
    v13, v8  faster EWMA
    vmax     sigma = max(half-life 8, half-life 26): widens fast, narrows slowly
    v13loc   half-life 13, standardised returns from the last 156 weeks only (local tails)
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

LEVELS, QC, lp = pm.LEVELS, pm.QC, pm.lp
r1 = lp.diff()
SIG = {hl: np.sqrt((r1**2).ewm(halflife=hl, min_periods=26).mean()) for hl in (8, 13, 26)}
SIG["max"] = np.maximum(SIG[8], SIG[26])
vol_rank = SIG[26].rolling(156, min_periods=104).apply(lambda x: (x[:-1] < x[-1]).mean(),
                                                       raw=True)
SPREADS = {"v26": (26, None), "v13": (13, None), "v8": (8, None), "vmax": ("max", None),
           "v13loc": (13, 156)}


def spread_q(o, h, key, window):
    s = SIG[key].loc[:o]
    l = lp.loc[:o]
    z = ((l.shift(-h) - l) / (s * np.sqrt(h))).dropna()
    if window:
        z = z.iloc[-window:]
    z = z.to_numpy()
    return np.quantile(z - np.median(z), LEVELS) * s.iloc[-1] * np.sqrt(h)


def main():
    allf = pm.build()
    keep = ["m0_random_walk", "rwv", "c2_soy", "avg_c2soy_momsoyhalf", "mom_half", "momsoy_half"]
    allf = allf[allf.model.isin(keep)].copy()
    get = {m: g.set_index(["origin", "horizon"]).sort_index() for m, g in allf.groupby("model")}
    m0 = get["m0_random_walk"]
    # centre of the half-momentum model = its median minus rwv's median
    mom_c = (get["mom_half"]["q0.5"] - get["rwv"]["q0.5"]).reindex(m0.index)
    rows = []
    for (o, h), y in m0.y_true.items():
        for nm, (key, win) in SPREADS.items():
            q = spread_q(o, h, key, win)
            rows.append((f"{nm}_zero", o, h, y, *q))
            rows.append((f"{nm}_mom", o, h, y, *(q + mom_c[(o, h)])))
    new = pd.DataFrame(rows, columns=["model", "origin", "horizon", "y_true"] + QC)
    new["period"] = np.where(new.origin <= pm.VAL_END, "validation", "test")
    allf = pd.concat([allf, new], ignore_index=True)
    allf[QC] = np.maximum.accumulate(allf[QC].to_numpy(), axis=1)
    allf["crps"] = crps_from_quantiles(allf[QC].to_numpy(), LEVELS, allf.y_true.to_numpy())
    p = pit(allf[QC].to_numpy(), LEVELS, allf.y_true.to_numpy())
    allf["cov90"] = (p >= .05) & (p <= .95)
    allf["calm"] = (vol_rank.reindex(allf.origin) < 1 / 3).to_numpy()

    def gain(models, period, mask_calm):
        out = {}
        for m in models:
            gs = []
            for h in pm.HS:
                g = allf[(allf.period == period) & (allf.horizon == h) &
                         (allf.calm == mask_calm)]
                b = g[g.model == "m0_random_walk"].set_index("origin").crps
                c = g[g.model == m].set_index("origin").crps.reindex(b.index)
                gs.append(100 * (b - c).sum() / b.sum())
            out[m] = gs
        return pd.DataFrame(out, index=pm.HS).T

    turb_cands = [f"{s}_{c}" for s in SPREADS for c in ("zero", "mom")] + ["m0_random_walk"]
    vt = gain(turb_cands, "validation", False)
    vt["mean"] = vt.mean(1)
    print("=== validation, TURBULENT origins: CRPS gain over M0 (%) by horizon")
    print(vt.sort_values("mean", ascending=False).round(2).to_string())
    turb = vt["mean"].idxmax()
    vc = gain(["c2_soy", "avg_c2soy_momsoyhalf"], "validation", True)
    vc["mean"] = vc.mean(1)
    print("\n=== validation, CALM origins: CRPS gain over M0 (%)")
    print(vc.round(2).to_string())
    calm = vc["mean"].idxmax()
    print(f"\nchosen: calm -> {calm}, turbulent -> {turb}")

    # combined forecaster
    a = allf[allf.model == calm].set_index(["origin", "horizon"])
    b = allf[allf.model == turb].set_index(["origin", "horizon"]).reindex(a.index)
    comb = b.copy()
    comb.loc[a.calm.to_numpy()] = a.loc[a.calm.to_numpy()]
    comb["model"] = "regime_switch"
    allf = pd.concat([allf, comb.reset_index()], ignore_index=True)

    print("\n=== TEST, all origins: gain over baseline (%) [95% block CI]")
    for base in ("m0_random_walk", "rwv", "c2_soy"):
        line = []
        for m in ("regime_switch", turb, calm, "rwv", "c2_soy"):
            if m == base:
                continue
            cells = []
            for h in pm.HS:
                g = allf[(allf.period == "test") & (allf.horizon == h)]
                bb = g[g.model == base].set_index("origin").crps.sort_index()
                cc = g[g.model == m].drop_duplicates("origin").set_index("origin").crps
                cc = cc.reindex(bb.index)
                d = ((bb - cc) / bb.mean()).to_numpy()
                lo, hi = block_bootstrap_ci(d, block=max(13, 2 * h))
                cells.append(f"{100 * d.mean():+.1f} [{100 * lo:+.1f},{100 * hi:+.1f}]")
            line.append((m, *cells))
        print(f"--- vs {base}")
        print(pd.DataFrame(line, columns=["model"] + [f"h{h}" for h in pm.HS])
              .to_string(index=False))
    print("\n=== TEST, turbulent origins only: gain over M0 (%)")
    print(gain([turb, "rwv", "v8_zero", "vmax_zero", "c2_soy"], "test", False).round(1)
          .to_string())
    t = allf[allf.period == "test"]
    cov = t.groupby(["model", "calm", "horizon"]).cov90.mean().unstack()
    print("\n=== TEST 90% coverage (calm=True / turbulent=False)")
    print(cov.loc[["m0_random_walk", "rwv", turb, calm, "regime_switch"]].round(2).to_string())
    allf.drop(columns=QC).to_parquet(pm.OUT / "regime_scores.parquet")


if __name__ == "__main__":
    main()
