"""Chronos-2 averaged with the EWMA random walk: the driver-free part of the combination gain.

Protocol: README, "Chronos-2 averaged with the EWMA random walk, no drivers". Reads the M0,
M1 and EWMA random-walk forecast tables saved by ``futures_signal.py`` and ``rate_signal.py``
(none of them uses a driver), averages M1 and the EWMA random walk quantile by quantile, and
scores the result. Public data only.

Usage (from the repository root, after the futures and rate runs)::

    python explore/src/no_driver_average.py
"""

from __future__ import annotations

import pandas as pd
import rate_signal as rs

from undercurrent.backtest.evaluate import block_bootstrap_ci
from undercurrent.backtest.metrics import score

RESULTS = rs.EXPLORE_ROOT / "results"
# (grid label, run folder, horizons, bootstrap block)
SOURCES = [
    ("weekly", "futures_signal_weekly", [1], 13),
    ("4weekly", "futures_signal_4weekly", [1, 2, 4], 4),
    ("4weekly", "rate_signal", [13], 4),
]
BASE = ["m0_random_walk", "m1_chronos2", "ewma_rw"]
AVERAGE = "average_m1_ewma"
PERIODS = {
    "test (from 2021)": ("2021-01-01", "2026-12-31"),
    "all scored": ("2017-12-01", "2026-12-31"),
    "calm 2018-19": ("2017-12-01", "2019-12-31"),
    "shock 2020-22": ("2020-01-01", "2022-12-31"),
    "recent 2023-26": ("2023-01-01", "2026-12-31"),
}


def main() -> None:
    rows = []
    for grid, folder, horizons, block in SOURCES:
        for h in horizons:
            parts = [
                pd.read_parquet(RESULTS / folder / "partial" / f"{m}_h{h}.parquet") for m in BASE
            ]
            table = pd.concat(parts, ignore_index=True)
            average = rs.quantile_average(table, AVERAGE, ["m1_chronos2", "ewma_rw"])
            scored = score(pd.concat([table, average], ignore_index=True), rs.LEVELS)
            scored = scored[scored.scored]
            for series, group in scored.groupby("series_id"):
                for period, (start, end) in PERIODS.items():
                    sub = group[group.origin.between(pd.Timestamp(start), pd.Timestamp(end))]
                    crps = sub.pivot(index="origin", columns="model", values="crps")
                    cover = sub[sub.model == AVERAGE].cover90.mean()
                    for baseline in BASE:
                        diff = (crps[baseline] - crps[AVERAGE]).to_numpy()
                        lo, hi = block_bootstrap_ci(diff, block=block)
                        scale = 100 / crps[baseline].mean()
                        rows.append(
                            {
                                "grid": grid,
                                "horizon": h,
                                "series_id": series,
                                "period": period,
                                "baseline": baseline,
                                "n": len(crps),
                                "gain_pct": diff.mean() * scale,
                                "gain_lo": lo * scale,
                                "gain_hi": hi * scale,
                                "cover90_average": cover,
                                "cover90_m1": sub[sub.model == "m1_chronos2"].cover90.mean(),
                            }
                        )
    out = pd.DataFrame(rows)
    (RESULTS / "no_driver_average").mkdir(parents=True, exist_ok=True)
    out.to_csv(RESULTS / "no_driver_average" / "comparisons.csv", index=False)
    show = out[out.period.isin(["test (from 2021)", "all scored"])].copy()
    show["gain"] = show.apply(
        lambda r: f"{r.gain_pct:+.1f} [{r.gain_lo:+.1f}, {r.gain_hi:+.1f}]", axis=1
    )
    wide = show.pivot(
        index=["grid", "horizon", "series_id", "period"], columns="baseline", values="gain"
    )
    with pd.option_context("display.width", 220):
        print(wide[BASE[1:] + BASE[:1]].to_string())


if __name__ == "__main__":
    main()
