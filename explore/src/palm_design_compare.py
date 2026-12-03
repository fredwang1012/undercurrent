"""Project design M0-M5 (drivers: soybean oil + POGO) against the three-model recipe, palm oil,
same weekly origins. Recipe scores come from palm_select.py (select_scores.parquet)."""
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

f = pd.read_parquet(RESULTS_DIR / "palm_design_soypogo" / "forecasts.parquet")
f = f[f.scored]
q = np.maximum.accumulate(f[QC].to_numpy(), axis=1)
f["crps"] = crps_from_quantiles(q, LEVELS, f.y_true.to_numpy())
p = pit(q, LEVELS, f.y_true.to_numpy())
f["cov90"] = (p >= .05) & (p <= .95)
d = f[["model", "origin", "horizon", "crps", "cov90"]]
sel = pd.read_parquet(RESULTS_DIR / "palm_models" / "select_scores.parquet")
rec = sel[sel.model.isin(["recipe", "rvd", "ct_rvd"])][["model", "origin", "horizon", "crps",
                                                         "cov90"]]
rec["model"] = rec.model.map({"recipe": "RECIPE (rvd + ct_rvd + M2, equal)",
                              "rvd": "  recipe part: rvd", "ct_rvd": "  recipe part: ct_rvd"})
chk = sel[sel.model == "m0_random_walk"].merge(d[d.model == "m0_random_walk"],
                                               on=["origin", "horizon"])
print(f"check: M0 CRPS here vs select run, max diff {np.abs(chk.crps_x - chk.crps_y).max():.1e} "
      f"over {len(chk)}")
S = pd.concat([d, rec])
S = S[S.origin >= "2019-01-01"]
ORDER = ["m1_chronos2", "m2_chronos2_drivers", "m3_driver", "m3_driver_lag", "m4_bps",
         "m5_linear_pool", "RECIPE (rvd + ct_rvd + M2, equal)", "  recipe part: rvd",
         "  recipe part: ct_rvd"]
pd.set_option("display.width", 230)
for lab, (a, b) in {"2021-2026 (test)": ("2021-01-01", "2026-12-31"),
                    "2019-2020 (validation, from 2019)": ("2019-01-01", "2020-12-31")}.items():
    res = {}
    for m in ORDER:
        cells = []
        for h in HS:
            g = S[(S.horizon == h) & (S.origin >= a) & (S.origin <= b)]
            bb = g[g.model == "m0_random_walk"].set_index("origin").crps.sort_index()
            cc = g[g.model == m].set_index("origin").crps.reindex(bb.index)
            dd = ((bb - cc) / bb.mean()).to_numpy()
            lo, hi = block_bootstrap_ci(dd, block=max(13, 2 * h))
            cells.append(f"{100 * dd.mean():+.1f} [{100 * lo:+.1f},{100 * hi:+.1f}]")
        res[m] = cells
    print(f"\n=== {lab}: CRPS gain over M0 random walk (%) [95% CI], n = {len(bb)} per h")
    print(pd.DataFrame(res, index=[f"h{h}" for h in HS]).T.to_string())
cov = S[S.origin >= "2021-01-01"].groupby(["model", "horizon"]).cov90.mean().unstack()
print("\n=== 2021-2026 90% coverage (target 0.90)")
print(cov.loc[["m0_random_walk"] + ORDER].round(2).to_string())
m = S[(S.origin >= "2021-01-01")].groupby(["model", "horizon"]).crps.mean().unstack() * 100
print("\n=== 2021-2026 mean CRPS x100 (lower = better)")
print(m.loc[["m0_random_walk"] + ORDER].round(3).to_string())
