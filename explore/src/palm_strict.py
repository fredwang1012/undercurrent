"""Strict Path A vs Path B on palm oil with ONE driver (soybean oil), project code for M4/M5.

Fixed 2026-11-26 before any result of this run:
  Path A  M2  = Chronos-2 + soybean oil as past covariate (results/palm_c2soy1, model c2_soy)
  Path B  M3' = constrained regression ("ct_soy"): vol-scaled expanding OLS of the h-week palm
                return on palm 1- and 4-week momentum and soybean oil's return this week and
                last week; wrong-sign coefficients dropped, centre x 0.5, truncated at
                +-0.5 sigma sqrt(h); spread = daily-EWMA FHS (rvd). No MPOB stocks, no POGO.
          M4' = BPS(M1, M3')          project BPS class, design settings (beta .99, delta .95)
          M5' = linear pool(M1, M3')  project LinearPool class, design defaults
          EQ' = equal quantile average of M1 and M3' (reference combination)
  Grid: palm_ref1 (weekly origins from 2016-01-01, 104 warm-up), so combiners learn from the same
  history as the design runs. M1 = palm_ref1 m1_chronos2.
Usage: python explore/src/palm_strict.py build            (M3' forecasts for every origin)
       python explore/src/palm_strict.py combine 4 1      (M4', M5' for the listed horizons)
Each (model, horizon) table is written to results/palm_strict/ as soon as it is done.
"""
import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, "explore/src")
warnings.filterwarnings("ignore")
import palm_frontier as pf  # noqa: E402
from undercurrent.backtest.runner import make_origins, run_combination  # noqa: E402
from undercurrent.data.weekly import load_weekly  # noqa: E402
from undercurrent.models.bps import BPS  # noqa: E402
from undercurrent.models.combination import LinearPool  # noqa: E402
from undercurrent.paths import RESULTS_DIR  # noqa: E402

OUT = RESULTS_DIR / "palm_strict"
SID = "palm_oil_usd"
QC, LEVELS = pf.QC, pf.LEVELS
pf.COLS = {h: ["m1", "m4", "s0", "s1"] for h in pf.HS}  # soybean oil only, no stocks


def ref():
    f = pd.read_parquet(RESULTS_DIR / "palm_ref1" / "forecasts.parquet")
    return f[f.series_id == SID]


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    m1 = ref()
    m1 = m1[m1.model == "m1_chronos2"]
    rows = []
    for o, h in m1[["origin", "horizon"]].itertuples(index=False):
        q = pf.fhs_q(o, h, pf.sig_d.loc[o], pf.sig_d) + pf.ct_centre(o, h)
        rows.append((SID, "m3p_ct_soy", o, h, *np.maximum.accumulate(q)))
    t = pd.DataFrame(rows, columns=["series_id", "model", "origin", "horizon"] + QC)
    t.to_parquet(OUT / "m3p_ct_soy.parquet", index=False)
    print("M3' rows:", len(t))


def combine(horizons):
    f = ref()
    agents = pd.concat([f[f.model == "m1_chronos2"][["series_id", "model", "origin", "horizon"]
                                                    + QC],
                        pd.read_parquet(OUT / "m3p_ct_soy.parquet")])
    weekly = {SID: load_weekly(SID)["value"]}
    origins = make_origins("2016-01-01", weekly[SID].index.max(), 1)
    levels = np.round(np.arange(0.01, 0.99 + 0.005, 0.01), 4)
    for h in horizons:
        tab = agents[agents.horizon == h]
        for model in (LinearPool(name="m5p_pool", agents=["m1_chronos2", "m3p_ct_soy"]),
                      BPS(name="m4p_bps", agents=["m1_chronos2", "m3p_ct_soy"], beta=0.99,
                          delta=0.95)):
            path = OUT / f"{model.name}_h{h}.parquet"
            if path.exists():
                print(f"  {model.name} h={h}: already done")
                continue
            out = run_combination(model, tab, weekly, origins, h, levels, 104)
            out.to_parquet(path, index=False)
            print(f"  {model.name} h={h}: done, {int(out.scored.sum())} scored", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build()
    else:
        combine([int(x) for x in sys.argv[2:]])
