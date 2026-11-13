"""Kronos and Time-MoE against the random walk: weekly candles in, scores out.

Protocol: README, "Kronos and Time-MoE against the random walk" (registered before the run).
Each model's predicted price becomes a predicted log return, and the forecast distribution is
the EWMA random walk's shifted by it, as in ``unrestricted.py``.

Usage (from the repository root)::

    python explore/src/new_models.py --prepare          # weekly candles for the models
    python explore/src/new_models_predict.py --model kronos      (see that file for Time-MoE)
    python explore/src/new_models.py                    # scores
"""

from __future__ import annotations

import argparse

import numpy as np
import pandas as pd
import rate_signal as rs
from random_walk_ewma import RandomWalkEWMA

from undercurrent.backtest.evaluate import block_bootstrap_ci
from undercurrent.backtest.metrics import score
from undercurrent.backtest.runner import make_origins, run_backtest
from undercurrent.data.schema import read_clean
from undercurrent.models.random_walk import RandomWalk

OUT = rs.EXPLORE_ROOT / "results" / "new_models"
HORIZONS = [1, 4, 13]
MODELS = ["kronos", "time_moe"]
#: Post hoc runs with a shorter context, scored when their prediction files exist.
POST_HOC = [f"{m}_predictions_ctx{c}" for m in MODELS for c in (104, 52)]
TEST_FROM = pd.Timestamp("2021-01-01")


def weekly_candles(name: str, prices: pd.Series) -> pd.DataFrame:
    """Open, high, low, close per week from the prices released in that week.

    The close is the weekly as-of price. With one price per week (soybean oil) the open is the
    previous close and high and low are the larger and smaller of the two.
    """
    frame = read_clean(rs.TARGETS[name])
    frame = frame[frame.series_id == name].sort_values("observation_date")
    week = frame.release_date.dt.to_period("W-FRI").dt.end_time.dt.normalize()
    inside = frame.groupby(week).value.agg(["first", "max", "min", "count"]).reindex(prices.index)
    previous = prices.shift(1).fillna(prices)
    daily = inside["count"] > 1
    out = pd.DataFrame({"close": prices})
    out["open"] = np.where(daily, inside["first"], previous)
    out["high"] = np.where(daily, inside["max"], np.maximum(previous, prices))
    out["low"] = np.where(daily, inside["min"], np.minimum(previous, prices))
    out["high"] = out[["open", "high", "close"]].max(axis=1)
    out["low"] = out[["open", "low", "close"]].min(axis=1)
    out.insert(0, "series_id", name)
    return out.rename_axis("week").reset_index()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--prepare", action="store_true", help="write the weekly candles only")
    args = parser.parse_args()
    weekly = {name: rs.weekly_target(name, path) for name, path in rs.TARGETS.items()}
    OUT.mkdir(parents=True, exist_ok=True)
    if args.prepare:
        candles = pd.concat([weekly_candles(n, p) for n, p in weekly.items()], ignore_index=True)
        candles.to_csv(OUT / "weekly_candles.csv", index=False)
        print(candles.groupby("series_id").agg(weeks=("week", "size"), last=("week", "max")))
        return

    origins = make_origins(rs.ORIGIN_START, min(s.index.max() for s in weekly.values()), 1)
    files = [f"{m}_predictions" for m in MODELS] + [
        f for f in POST_HOC if (OUT / f"{f}.csv").exists()
    ]
    preds = {
        f.replace("_predictions", ""): pd.read_csv(OUT / f"{f}.csv", parse_dates=["origin"])
        for f in files
    }
    tables = []
    for h in HORIZONS:
        m0 = run_backtest(RandomWalk(), weekly, origins, h, rs.LEVELS, 0)
        ewma = run_backtest(
            RandomWalkEWMA("ewma_rw", rs.HALFLIFE), weekly, origins, h, rs.LEVELS, 0
        )
        tables += [m0, ewma]
        for model, table in preds.items():
            step = table[table.step == h].set_index(["series_id", "origin"]).price
            out = ewma.copy()
            out["model"] = model
            price = step.reindex(pd.MultiIndex.from_frame(out[["series_id", "origin"]])).to_numpy()
            now = np.array([weekly[s][t] for s, t in zip(out.series_id, out.origin, strict=True)])
            shift = np.log(np.clip(price, 1e-9, None)) - np.log(now)
            out[rs.COLS] = out[rs.COLS].to_numpy() + shift[:, None]
            tables.append(out)
    scored = score(pd.concat(tables, ignore_index=True), rs.LEVELS)
    scored.to_parquet(OUT / "forecasts.parquet", index=False)

    rows = []
    test = scored[scored.scored & (scored.origin >= TEST_FROM)]
    for (name, h), group in test.groupby(["series_id", "horizon"]):
        by_model = {m: g.set_index("origin") for m, g in group.groupby("model")}
        for model, table in by_model.items():
            row = {"series_id": name, "horizon": h, "model": model, "n": len(table)}
            for ref, tag in (("ewma_rw", "ewma"), ("m0_random_walk", "m0")):
                base_crps = by_model[ref].crps.reindex(table.index)
                diff = (base_crps - table.crps).to_numpy()
                lo, hi = block_bootstrap_ci(diff, block=max(13, 2 * h))
                row[f"gain_{tag}"] = 100 * diff.mean() / base_crps.mean()
                row[f"lo_{tag}"] = 100 * lo / base_crps.mean()
                row[f"hi_{tag}"] = 100 * hi / base_crps.mean()
            row["r2_oos"] = (
                1 - ((table.y_true - table["q0.5"]) ** 2).sum() / (table.y_true**2).sum()
            )
            rows.append(row)
    out = pd.DataFrame(rows)
    out.to_csv(OUT / "comparisons.csv", index=False)
    with pd.option_context("display.width", 250, "display.max_rows", 400):
        print(out.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
