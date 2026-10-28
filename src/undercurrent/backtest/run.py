"""Run a backtest experiment from a YAML config.

Writes everything for one run to ``results/<run_name>/``: the per-origin
forecast table (``forecasts.parquet``), the score summary (``summary.csv``)
and the run metadata (``run_meta.json``).

Usage
-----
::

    python -m undercurrent.backtest.run --config configs/chronos2_univariate.yaml
"""

from __future__ import annotations

import argparse
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import yaml

from undercurrent.backtest.metrics import score, summarize
from undercurrent.backtest.runner import make_origins, run_backtest, run_combination
from undercurrent.data.weekly import load_registry, load_weekly
from undercurrent.models import COMBINATION_TYPES, build_model
from undercurrent.paths import REPO_ROOT, RESULTS_DIR


def quantile_grid(spec: dict[str, float]) -> np.ndarray:
    """Evenly spaced levels, rounded so column names and lookups are exact."""
    levels = np.arange(spec["start"], spec["stop"] + spec["step"] / 2, spec["step"])
    return np.round(levels, 4)


def git_commit() -> str:
    """Current commit hash, marked dirty if the tree has changes."""
    try:
        sha = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True
        ).strip()
        dirty = subprocess.check_output(
            ["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"
    return f"{sha}{'-dirty' if dirty else ''}"


def run(config: dict[str, Any]) -> pd.DataFrame:
    """Run every model in the config and return the scored forecast table."""
    registry = load_registry()
    weekly = {sid: load_weekly(sid, registry)["value"] for sid in config["targets"]}
    covariates = load_drivers(config.get("drivers") or [], weekly, registry)

    horizon = config["horizon"]
    spec = config["origins"]
    last_week = min(series.index.max() for series in weekly.values())
    origins = make_origins(spec["start"], spec.get("end") or last_week, spec["step_weeks"])
    levels = quantile_grid(config["quantile_levels"])
    print(
        f"{len(origins)} origins {origins[0].date()} -> {origins[-1].date()}, "
        f"h={horizon}, warm-up {config['warmup_origins']}, {len(levels)} quantile levels"
    )

    tables = []
    for model_spec in config["models"]:
        if model_spec["type"] in COMBINATION_TYPES:
            # Combinations read the forecasts of models listed before them.
            combiner = build_model(model_spec)
            print(f"  combining {', '.join(combiner.agents)} -> {combiner.name} ...")
            tables.append(
                run_combination(
                    combiner,
                    pd.concat(tables, ignore_index=True),
                    weekly,
                    origins,
                    horizon,
                    levels,
                    config["warmup_origins"],
                )
            )
            continue
        wanted = model_spec.get("drivers")
        model = build_model({k: v for k, v in model_spec.items() if k != "drivers"})
        print(f"  running {model.name} ...")
        tables.append(
            run_backtest(
                model,
                weekly,
                origins,
                horizon,
                levels,
                config["warmup_origins"],
                select_drivers(covariates, wanted, config.get("drivers") or []),
            )
        )
    names = [name for table in tables for name in table["model"].unique()]
    duplicated = sorted({n for n in names if names.count(n) > 1})
    if duplicated:
        raise ValueError(f"model names must be unique, repeated: {duplicated}")
    return score(pd.concat(tables, ignore_index=True), levels)


def select_drivers(
    covariates: dict[str, pd.DataFrame] | None,
    wanted: list[str] | None,
    available: list[str],
) -> dict[str, pd.DataFrame] | None:
    """Restrict the config's drivers to a model's own ``drivers:`` list (default: all)."""
    if wanted is None:
        return covariates
    unknown = [d for d in wanted if d not in available]
    if unknown:
        raise ValueError(f"model drivers {unknown} are not in the config's drivers {available}")
    if not wanted:
        return None
    return {target: frame[list(wanted)] for target, frame in covariates.items()}


def load_drivers(
    driver_ids: list[str],
    weekly: dict[str, pd.Series],
    registry: dict[str, dict[str, Any]],
) -> dict[str, pd.DataFrame] | None:
    """Align every driver to each target's Friday calendar with the as-of rule."""
    if not driver_ids:
        return None
    out = {}
    for target_id, prices in weekly.items():
        columns = {d: load_weekly(d, registry, weeks=prices.index)["value"] for d in driver_ids}
        out[target_id] = pd.DataFrame(columns, index=prices.index)
    print(f"drivers: {', '.join(driver_ids)}")
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a backtest from a YAML config.")
    parser.add_argument("--config", type=Path, required=True)
    args = parser.parse_args()

    config = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    run_name = config["run_name"]
    scored = run(config)
    summary = summarize(scored)

    out_dir = RESULTS_DIR / run_name
    out_dir.mkdir(parents=True, exist_ok=True)
    scored.to_parquet(out_dir / "forecasts.parquet", index=False)
    summary.to_csv(out_dir / "summary.csv", index=False)
    meta = {
        "run_name": run_name,
        "run_at": datetime.now(tz=timezone.utc).isoformat(timespec="seconds"),
        "git_commit": git_commit(),
        "config": config,
    }
    (out_dir / "run_meta.json").write_text(
        json.dumps(meta, indent=2, default=str) + "\n", encoding="utf-8"
    )

    with pd.option_context("display.width", 140, "display.float_format", "{:.4f}".format):
        print(f"\n{summary.to_string(index=False)}")
    print(f"\nResults: {out_dir}")


if __name__ == "__main__":
    main()
