"""Run an exploration backtest from a YAML config.

Adapted from ``undercurrent.backtest.experiment`` without changing it:

- models can also be exploration models from ``explore/src`` (see ``build``);
- ``combinations`` builds median-plus-spread forecasts from models in the run;
- ``syntheses`` combines models in the run (``synthesis.py``: simplified dynamic
  Bayesian predictive synthesis, or an equal-weight quantile average);
- ``calibrations`` recalibrates a model's forecasts with conformal prediction
  (``conformal.py``), using only outcomes known at each origin;
- ``bootstrap_block`` sets the block length of the bootstrap intervals
  (the main runner fixes it at 4 origins);
- series in ``explore/configs/series.yaml`` are added to the main registry;
- results go to ``explore/results/<run_name>/``.

Data loading, origins, the as-of rule and scoring are the main package's code,
imported unchanged.

Usage
-----
::

    python explore/src/experiment.py --config explore/configs/volatility_baselines.yaml
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd
import yaml
from conformal import conformal_recalibrate
from driver_regression import DriverRegressionEWMA
from foundation_models import FoundationMedianEWMA
from garch import GarchRandomWalk
from random_walk_ewma import RandomWalkEWMA, median_plus_spread
from synthesis import bps_synthesis, quantile_average
from undercurrent.backtest.comparison import compare_models
from undercurrent.backtest.experiment import git_commit, load_aligned_drivers, quantile_grid
from undercurrent.backtest.rolling_origin import forecast_all_origins, origin_dates
from undercurrent.backtest.scoring import add_scores, mean_scores, quantile_columns

from undercurrent.data.weekly import load_registry, load_weekly
from undercurrent.models import Forecaster, build_model

EXPLORE_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = EXPLORE_ROOT / "results"


def build(spec: dict[str, Any]) -> Forecaster:
    """Exploration models first, then the main package's ``build_model``."""
    spec = dict(spec)
    exploration = {
        "random_walk_ewma": RandomWalkEWMA,
        "garch": GarchRandomWalk,
        "driver_regression": DriverRegressionEWMA,
        "foundation_median": FoundationMedianEWMA,
    }
    if spec["type"] in exploration:
        return exploration[spec.pop("type")](**spec)
    return build_model(spec)


def registry_with_exploration_series() -> dict[str, dict[str, Any]]:
    """Main registry plus ``explore/configs/series.yaml`` (paths relative to the repository)."""
    extra = yaml.safe_load((EXPLORE_ROOT / "configs" / "series.yaml").read_text(encoding="utf-8"))
    return load_registry() | extra


def run_experiment(config: dict[str, Any]) -> pd.DataFrame:
    registry = registry_with_exploration_series()
    weekly = {sid: load_weekly(sid, registry)["value"] for sid in config["targets"]}
    covariates = load_aligned_drivers(config.get("drivers") or [], weekly, registry)

    horizon = config["horizon"]
    spec = config["origins"]
    last_week = min(series.index.max() for series in weekly.values())
    origins = origin_dates(spec["start"], spec.get("end") or last_week, spec["step_weeks"])
    levels = quantile_grid(config["quantile_levels"])
    print(
        f"{len(origins)} origins {origins[0].date()} -> {origins[-1].date()}, "
        f"h={horizon}, warm-up {config['warmup_origins']}, {len(levels)} quantile levels"
    )

    tables = {}
    for model_spec in config["models"]:
        model = build(model_spec)
        print(f"  running {model.name} ...")
        tables[model.name] = forecast_all_origins(
            model, weekly, origins, horizon, levels, config["warmup_origins"], covariates
        )
    for combo in config.get("combinations") or []:
        print(f"  combining {combo['name']} ...")
        tables[combo["name"]] = median_plus_spread(
            tables[combo["median_from"]],
            tables[combo["spread_from"]],
            combo["name"],
            quantile_columns(levels),
        )
    for synth in config.get("syntheses") or []:
        print(f"  synthesising {synth['name']} ...")
        if synth["method"] == "bps":
            tables[synth["name"]] = bps_synthesis(
                tables,
                synth["mean_agents"],
                synth["scale_agent"],
                levels,
                horizon,
                synth["name"],
                delta=synth.get("delta", 0.99),
                beta=synth.get("beta", 0.97),
            )
        else:
            tables[synth["name"]] = quantile_average(tables, synth["agents"], synth["name"])
    for calib in config.get("calibrations") or []:
        print(f"  recalibrating {calib['base']} -> {calib['name']} ...")
        tables[calib["name"]] = conformal_recalibrate(
            tables[calib["base"]],
            levels,
            horizon,
            calib["name"],
            gamma=calib.get("gamma", 0.0),
            min_calibration=calib.get("min_calibration", 20),
        )
    return add_scores(pd.concat(tables.values(), ignore_index=True), levels)


def summarize(scored: pd.DataFrame) -> pd.DataFrame:
    """Main-package mean scores plus the share of outcomes in each outer PIT decile."""
    kept = scored[scored["scored"]]
    tails = kept.groupby(["series_id", "model"])["pit"].agg(
        pit_top10=lambda p: (p > 0.9).mean(), pit_bottom10=lambda p: (p < 0.1).mean()
    )
    return mean_scores(scored).merge(tails.reset_index(), on=["series_id", "model"])


def compare_pairs(scored: pd.DataFrame, pairs: list[list[str]], block: int) -> pd.DataFrame:
    rows = [compare_models(scored, base, cand, block=block) for base, cand in pairs]
    return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()


def scores_by_period(scored: pd.DataFrame, periods: dict[str, list[str]]) -> pd.DataFrame:
    kept = scored[scored["scored"]]
    columns = {
        name: kept[kept["origin"].between(pd.Timestamp(start), pd.Timestamp(end))]
        .groupby(["series_id", "model"])["crps"]
        .mean()
        for name, (start, end) in periods.items()
    }
    return pd.DataFrame(columns).reset_index()


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an exploration backtest from a YAML config.")
    parser.add_argument("--config", type=Path, required=True)
    args = parser.parse_args()

    config = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    run_name = config["run_name"]
    scored = run_experiment(config)
    summary = summarize(scored).sort_values(["series_id", "crps"])
    comparisons = compare_pairs(scored, config.get("compare") or [], config["bootstrap_block"])
    periods = scores_by_period(scored, config.get("periods") or {})

    out_dir = RESULTS_DIR / run_name
    out_dir.mkdir(parents=True, exist_ok=True)
    scored.to_parquet(out_dir / "forecasts.parquet", index=False)
    summary.to_csv(out_dir / "summary.csv", index=False)
    comparisons.to_csv(out_dir / "comparisons.csv", index=False)
    periods.to_csv(out_dir / "periods.csv", index=False)
    meta = {
        "run_name": run_name,
        "run_at": datetime.now(tz=timezone.utc).isoformat(timespec="seconds"),
        "git_commit": git_commit(),
        "config": config,
    }
    (out_dir / "run_meta.json").write_text(
        json.dumps(meta, indent=2, default=str) + "\n", encoding="utf-8"
    )

    with pd.option_context("display.width", 160, "display.float_format", "{:.4f}".format):
        print(f"\n{summary.to_string(index=False)}")
        if not comparisons.empty:
            cols = ["baseline", "candidate", "n_origins", "relative", "ci_low", "ci_high"]
            per_series = comparisons.loc[comparisons.series_id != "all", cols]
            print(f"\n{per_series.to_string(index=False)}")
        if not periods.empty:
            print(f"\n{periods.to_string(index=False)}")
    print(f"\nResults: {out_dir}")


if __name__ == "__main__":
    main()
