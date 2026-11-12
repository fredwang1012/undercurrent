"""Same-day futures signal through both project routes, on two origin grids.

Protocol: README, "Same-day futures signal through both routes" (registered before the run).
The models and the scoring are those of ``rate_signal.py``; only the driver changes: each
oil's own front-month futures (Yahoo Finance, ``futures_data.py``; internal exploration only).

Usage (from the repository root)::

    python explore/src/futures_signal.py --grid 4weekly
    python explore/src/futures_signal.py --grid weekly
    python explore/src/futures_signal.py --grid weekly --placebo 104   # negative control
"""

from __future__ import annotations

import argparse

import numpy as np
import pandas as pd
import rate_signal as rs

from undercurrent.data.schema import read_clean
from undercurrent.data.weekly import to_weekly_asof

FUTURES = {"soybean_oil": "soybean_oil_fut", "palm_oil_usd": "palm_oil_fut"}
GRIDS = {
    "4weekly": {"step_weeks": 4, "warmup": 26, "horizons": [1, 2, 4], "block": 4},
    "weekly": {"step_weeks": 1, "warmup": 104, "horizons": [1], "block": 13},
}


def load_data(shift_weeks: int):
    """Weekly targets; the futures level (for Chronos-2) and last-week change (for M3)."""
    weekly, level, change = {}, {}, {}
    for name, path in rs.TARGETS.items():
        prices = rs.weekly_target(name, path)
        futures = read_clean(rs.CLEAN / f"{FUTURES[name]}.parquet")
        fut = to_weekly_asof(futures, prices.index)["value"].shift(shift_weeks)
        weekly[name] = prices
        level[name] = pd.DataFrame({"fut": fut})
        change[name] = pd.DataFrame({"fut_ret_1w": np.log(fut).diff()})
    return weekly, level, change


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--grid", choices=list(GRIDS), required=True)
    parser.add_argument(
        "--placebo", type=int, default=0, help="shift the futures by this many weeks"
    )
    args = parser.parse_args()
    grid = GRIDS[args.grid]
    name = f"futures_signal_{args.grid}" + (f"_placebo{args.placebo}" if args.placebo else "")
    out_dir = rs.EXPLORE_ROOT / "results" / name
    weekly, level, change = load_data(args.placebo)
    scored = rs.run_models(
        weekly,
        level,
        change,
        out_dir,
        horizons=grid["horizons"],
        feature={"fut_ret_1w": "level"},
        transform={"fut": "log"},
        m2_name="m2_chronos2_fut",
        step_weeks=grid["step_weeks"],
        warmup=grid["warmup"],
    )
    scored.to_parquet(out_dir / "forecasts.parquet", index=False)
    table = rs.period_table(scored, block=grid["block"])
    table.to_csv(out_dir / "periods.csv", index=False)
    with pd.option_context("display.width", 200, "display.max_rows", 400):
        print(table[table.period == "test (from 2021)"].round(4).to_string(index=False))
    print(f"\nResults: {out_dir}")


if __name__ == "__main__":
    main()
