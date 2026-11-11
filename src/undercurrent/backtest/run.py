"""Run a backtest experiment from a YAML config.

Writes everything for one run to ``results/<run_name>/``: the per-origin
forecast table (``forecasts.parquet``), the score summary (``summary.csv``)
and the run metadata (``run_meta.json``).

Checkpoints: each (model, horizon) forecast table is written to
``results/<run_name>/partial/<model>_h<h>.parquet`` as soon as it finishes, so a run that
stops (crash, power cut) resumes where it stopped: re-run the same command and every
finished table is loaded instead of recomputed (combinations read their agents from these
files too). ``partial/meta.json`` holds the config hash and git commit the checkpoints were
made with; if either differs, the run refuses to resume, and ``--fresh`` deletes the
checkpoints and starts again.

Usage
-----
::

    python -m undercurrent.backtest.run --config configs/chronos2_univariate.yaml
    python -m undercurrent.backtest.run --config configs/shortlist_bps.yaml --fresh
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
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


def config_hash(config: dict[str, Any]) -> str:
    """SHA-256 of the config, independent of key order."""
    text = json.dumps(config, sort_keys=True, default=str)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class Checkpoints:
    """Per (model, horizon) forecast tables of one run, kept in ``directory``."""

    def __init__(self, directory: Path, config: dict[str, Any], fresh: bool = False):
        self.directory = Path(directory)
        meta = {"config_hash": config_hash(config), "git_commit": git_commit()}
        meta_path = self.directory / "meta.json"
        if fresh and self.directory.exists():
            for path in [*self.directory.glob("*.parquet"), meta_path]:
                path.unlink(missing_ok=True)
        tables = list(self.directory.glob("*.parquet")) if self.directory.exists() else []
        if meta_path.exists():
            saved = json.loads(meta_path.read_text(encoding="utf-8"))
            changed = [k for k in meta if saved.get(k) != meta[k]]
            if changed:
                raise RuntimeError(
                    f"Checkpoints in {self.directory} were made with a different "
                    f"{' and '.join(k.replace('_', ' ') for k in changed)} "
                    f"({', '.join(f'{k}: {saved.get(k)} now {meta[k]}' for k in changed)}). "
                    "Re-run with --fresh to delete them and start again."
                )
        elif tables:
            raise RuntimeError(
                f"{self.directory} holds forecast tables but no meta.json, so they cannot be "
                "matched to this config. Re-run with --fresh to delete them and start again."
            )
        self.directory.mkdir(parents=True, exist_ok=True)
        meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

    def path(self, model: str, horizon: int) -> Path:
        return self.directory / f"{model}_h{horizon}.parquet"

    def load(self, model: str, horizon: int) -> pd.DataFrame | None:
        path = self.path(model, horizon)
        return pd.read_parquet(path) if path.exists() else None

    def save(self, table: pd.DataFrame, model: str, horizon: int) -> None:
        """Write atomically: a crash mid-write leaves no half file behind."""
        path = self.path(model, horizon)
        tmp = path.with_suffix(".parquet.tmp")
        table.to_parquet(tmp, index=False)
        os.replace(tmp, path)


def run(config: dict[str, Any], checkpoints: Checkpoints | None = None) -> pd.DataFrame:
    """Run every model in the config and return the scored forecast table.

    With ``checkpoints``, each (model, horizon) table is saved as soon as it finishes, and
    tables already saved are loaded instead of recomputed (a model is not even built when
    all its horizons are saved).
    """
    names = [spec["name"] for spec in config["models"]]
    duplicated = sorted({n for n in names if names.count(n) > 1})
    if duplicated:
        raise ValueError(f"model names must be unique, repeated: {duplicated}")

    registry = load_registry()
    weekly = {sid: load_weekly(sid, registry)["value"] for sid in config["targets"]}
    covariates = load_drivers(config.get("drivers") or [], weekly, registry)

    horizons = config_horizons(config)
    spec = config["origins"]
    last_week = min(series.index.max() for series in weekly.values())
    origins = make_origins(spec["start"], spec.get("end") or last_week, spec["step_weeks"])
    levels = quantile_grid(config["quantile_levels"])
    print(
        f"{len(origins)} origins {origins[0].date()} -> {origins[-1].date()}, "
        f"h={', '.join(map(str, horizons))}, warm-up {config['warmup_origins']}, "
        f"{len(levels)} quantile levels"
    )

    tables = []
    for model_spec in config["models"]:
        name = model_spec["name"]
        saved = {}
        if checkpoints is not None:
            for horizon in horizons:
                table = checkpoints.load(name, horizon)
                if table is not None:
                    saved[horizon] = table
            if saved:
                print(f"  {name}: loaded h={', '.join(map(str, saved))} from checkpoints")
        if len(saved) == len(horizons):
            tables.extend(saved[h] for h in horizons)
            continue

        is_combination = model_spec["type"] in COMBINATION_TYPES
        model = build_model(model_spec)
        if is_combination:
            # Combinations read the forecasts of models listed before them, horizon by horizon.
            print(f"  combining {', '.join(model.agents)} -> {model.name} ...")
            earlier = pd.concat(tables, ignore_index=True)
        else:
            wanted = model_spec.get("drivers")
            drivers = select_drivers(covariates, wanted, config.get("drivers") or [])
            print(f"  running {model.name} ...")
        for horizon in horizons:
            if horizon in saved:
                tables.append(saved[horizon])
                continue
            if is_combination:
                table = run_combination(
                    model,
                    earlier[earlier["horizon"] == horizon],
                    weekly,
                    origins,
                    horizon,
                    levels,
                    config["warmup_origins"],
                )
            else:
                table = run_backtest(
                    model, weekly, origins, horizon, levels, config["warmup_origins"], drivers
                )
            if checkpoints is not None:
                checkpoints.save(table, name, horizon)
            tables.append(table)
    return score(pd.concat(tables, ignore_index=True), levels)


def config_horizons(config: dict[str, Any]) -> list[int]:
    """Forecast horizons in weeks: ``horizon: 4`` or ``horizon: [1, 4, 8, 13]``."""
    value = config["horizon"]
    horizons = [value] if isinstance(value, int) else list(value)
    if not horizons or any(not isinstance(h, int) or h < 1 for h in horizons):
        raise ValueError(f"horizon must be a positive integer or a list of them, got {value!r}")
    if len(set(horizons)) != len(horizons):
        raise ValueError(f"repeated horizon in {value!r}")
    return horizons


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


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Run a backtest from a YAML config.")
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument(
        "--fresh",
        action="store_true",
        help="delete this run's checkpoints (results/<run>/partial/) and start again",
    )
    args = parser.parse_args(argv)

    config = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    run_name = config["run_name"]
    out_dir = RESULTS_DIR / run_name
    checkpoints = Checkpoints(out_dir / "partial", config, fresh=args.fresh)
    scored = run(config, checkpoints)
    summary = summarize(scored)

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
