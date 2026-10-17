"""Run the frozen palm grid (M0, M1, M2_brent, P1-P4, P3 negative controls) at every origin.

Reads ``configs/frozen_design.yaml`` and the clean tables from ``data/clean``, then runs each
model through the shared :func:`undercurrent.backtest.runner.run_backtest`. Writes
``results/palm_grid/`` in the same layout as :mod:`undercurrent.backtest.run`: the scored
forecast table (``forecasts.parquet``, one row per run x origin, 99 quantile columns, outcome and
scores), ``summary.csv`` and ``run_meta.json``. Every run's inputs are checked for
``release_date <= week`` before use.

Usage
-----
::

    python -m undercurrent.backtest.palm_grid
    python -m undercurrent.backtest.palm_grid --runs M1 P1 --limit 3  # quick smoke
    python -m undercurrent.backtest.palm_grid --exploratory           # add the E runs
    python -m undercurrent.backtest.palm_grid --convert-legacy OLD.parquet  # old file -> new format
"""

from __future__ import annotations

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from undercurrent.backtest import run as backtest_run
from undercurrent.backtest.metrics import quantile_columns, score, summarize
from undercurrent.backtest.runner import make_origins, run_backtest
from undercurrent.data import common
from undercurrent.drivers import panel
from undercurrent.models.random_walk import RandomWalk
from undercurrent.paths import RESULTS_DIR

TARGET = "palm_oil"
TABLES = [TARGET, "usdmyr_bnm", "brent", "ulsd_nyh_fred"]
EXPLORATORY_TABLES = ["nino34", "rain_palm", "freight_ppi", "soyoil_imf"]
OUT_DIR = RESULTS_DIR / "palm_grid"
LEVELS = backtest_run.quantile_grid({"start": 0.01, "stop": 0.99, "step": 0.01})


def run_specs(design: dict) -> dict[str, dict]:
    """Expand the frozen design into ``name -> {model, covariates, control}``."""
    specs = {
        "M0": {"model": "rw", "covariates": [], "control": None},
        "M1": {"model": "chronos", "covariates": [], "control": None},
        "M2_brent": {"model": "chronos", "covariates": ["brent"], "control": None},
    }
    for name, run in design["palm"]["runs"].items():
        specs[name] = {"model": "chronos", "covariates": run["covariates"], "control": None}
    primary = design["palm"]["primary"]
    for kind, params in design["negative_controls"].items():
        specs[f"{primary}_{kind}"] = {
            "model": "chronos",
            "covariates": design["palm"]["runs"][primary]["covariates"],
            "control": {"kind": kind, **params},
        }
    return specs


def exploratory_specs() -> dict[str, dict]:
    """Exploratory runs from ``configs/exploratory_drivers.yaml`` (not frozen)."""
    runs = common.load_config("exploratory_drivers.yaml")["runs"]
    return {
        name: {"model": "chronos", "covariates": run["covariates"], "control": None}
        for name, run in runs.items()
    }


def load_tables(exploratory: bool) -> dict[str, pd.DataFrame]:
    """Clean tables for the grid; the weekly Iowa soy oil is NW_GR116 then AMS_3511."""
    tables = {name: common.read_clean(name) for name in TABLES}
    if exploratory:
        tables.update({name: common.read_clean(name) for name in EXPLORATORY_TABLES})
        soy = pd.concat(
            [common.read_clean("soyoil_iowa_nwgr116"), common.read_clean("soyoil_iowa_ams3511")]
        )
        soy = soy.sort_values("observation_date", kind="stable")
        soy = soy.drop_duplicates("observation_date", keep="last")  # AMS_3511 wins on overlap
        tables["soyoil_iowa"] = soy.assign(series_id="soyoil_iowa").reset_index(drop=True)
    return tables


def check_information_set(releases: pd.DataFrame) -> None:
    """Fail loudly if any value in the inputs was released after the week it sits in."""
    for col in releases.columns:
        late = releases[col].notna() & (releases[col] > releases.index)
        if late.any():
            raise AssertionError(f"{col}: {int(late.sum())} values released after their week")


def frozen_origins(design: dict) -> pd.DatetimeIndex:
    """The frozen forecast origins (every ``step_days / 7`` weeks from the anchor)."""
    o = design["origins"]
    return make_origins(str(o["start"]), str(o["end"]), o["step_days"] // 7)


def to_saved_table(frames: list[pd.DataFrame], levels: np.ndarray) -> pd.DataFrame:
    """Runner frames -> the saved table: the runner columns plus ``metrics.score`` columns."""
    return score(pd.concat(frames, ignore_index=True), levels)


def convert_legacy(old: pd.DataFrame, levels: np.ndarray) -> pd.DataFrame:
    """Map the legacy ``palm_forecasts.parquet`` (``run, origin, scored, y, q0.01...``)."""
    design = common.load_config("frozen_design.yaml")
    index = frozen_origins(design).get_indexer(pd.DatetimeIndex(old["origin"]))
    if (index < 0).any():
        raise ValueError("legacy file has origins outside the frozen origins")
    names = {f"q{v:.2f}": col for v, col in zip(levels, quantile_columns(levels), strict=True)}
    out = old.rename(columns={"run": "model", "y": "y_true", **names})
    out.insert(0, "series_id", TARGET)
    out["origin_index"] = index
    out["horizon"] = design["target"]["horizon_weeks"]
    head = ["series_id", "model", "origin", "origin_index", "horizon", "scored", "y_true"]
    return score(out[[*head, *quantile_columns(levels)]], levels)


def merge_results(old: pd.DataFrame | None, new: pd.DataFrame, valid: set[str]) -> pd.DataFrame:
    """Replace rows of the models in ``new`` and drop rows of models not in ``valid``."""
    if old is None or old.empty:
        return new
    keep = old[old["model"].isin(valid) & ~old["model"].isin(new["model"].unique())]
    return pd.concat([keep, new], ignore_index=True)


def write_outputs(table: pd.DataFrame, config: dict, out_dir: Path | None = None) -> None:
    """Write ``forecasts.parquet``, ``summary.csv`` and ``run_meta.json`` like ``backtest.run``."""
    out_dir = OUT_DIR if out_dir is None else out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    table.to_parquet(out_dir / "forecasts.parquet", index=False)
    summarize(table).to_csv(out_dir / "summary.csv", index=False)
    meta = {
        "run_name": "palm_grid",
        "run_at": datetime.now(tz=timezone.utc).isoformat(timespec="seconds"),
        "git_commit": backtest_run.git_commit(),
        "config": config,
    }
    (out_dir / "run_meta.json").write_text(
        json.dumps(meta, indent=2, default=str) + "\n", encoding="utf-8"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--runs", nargs="+", default=None)
    parser.add_argument("--limit", type=int, default=None, help="first N origins only")
    parser.add_argument("--exploratory", action="store_true", help="add the E runs")
    parser.add_argument("--cooldown", type=float, default=15, help="seconds between runs")
    parser.add_argument(
        "--convert-legacy", type=Path, default=None, help="convert a legacy palm_forecasts.parquet"
    )
    args = parser.parse_args()

    design = common.load_config("frozen_design.yaml")
    explo = exploratory_specs()
    config = {"design": design, "exploratory_runs": list(explo)}
    if args.convert_legacy:  # return before torch and Chronos2 are imported
        table = convert_legacy(pd.read_parquet(args.convert_legacy), LEVELS)
        write_outputs(table, {**config, "converted_from": str(args.convert_legacy)})
        print(f"converted {len(table)} rows to {OUT_DIR}")
        return

    origins = frozen_origins(design)
    if args.limit:
        origins = origins[: args.limit]
    horizon = design["target"]["horizon_weeks"]
    exploratory = args.exploratory or bool(set(args.runs or []) & set(explo))
    tables = load_tables(exploratory)
    last_week = pd.Timestamp(tables[TARGET]["release_date"].max()).to_period("W-FRI").end_time
    last_week = last_week.normalize()
    specs = run_specs(design)
    valid = set(specs) | set(explo)  # runs allowed in the output file
    if exploratory:
        specs.update(explo)
    if args.runs:
        unknown = sorted(set(args.runs) - valid)
        if unknown:
            parser.error(f"unknown run(s) {unknown}; valid names: {sorted(valid)}")
        specs = {k: v for k, v in specs.items() if k in args.runs}

    chronos = design["chronos"]
    import torch

    from undercurrent.models.chronos2 import Chronos2

    # Full-core CPU runs have shut this laptop down (thermal/power); cap the threads.
    torch.set_num_threads(chronos.get("num_threads", 4))
    model = Chronos2(
        model_id=chronos["model"],
        revision=chronos["revision"],
        device=chronos["device"],
        batch_size=chronos.get("batch_size", 4),
        log_input=True,
        covariate_transform="none",  # drivers arrive as log level / log ratio
        seed=0,
        deterministic=True,
    )
    walk = RandomWalk(center="mean")
    for name, spec in specs.items():
        start = time.time()
        run_tables = panel.apply_control(tables, spec["control"])
        prices, cov, releases = panel.weekly_inputs(run_tables, spec["covariates"], last_week)
        check_information_set(releases)
        if spec["model"] == "rw":
            forecaster = walk
        else:
            forecaster = model
            model.use_covariates = bool(spec["covariates"])
        forecaster.name = name
        frame = run_backtest(
            forecaster,
            {TARGET: prices},
            origins,
            horizon,
            LEVELS,
            design["origins"]["warmup"],
            {TARGET: cov} if cov is not None else None,
        )
        result = to_saved_table([frame], LEVELS)
        assert np.isfinite(result[quantile_columns(LEVELS)].to_numpy()).all()
        if args.limit:
            print(result[["q0.5"]].describe().round(4))
        else:  # save after each run so an interrupted grid keeps finished runs
            path = OUT_DIR / "forecasts.parquet"
            old = pd.read_parquet(path) if path.exists() else None
            write_outputs(merge_results(old, result, valid), config)
        print(f"{name:<22} {len(origins)} origins in {time.time() - start:6.1f}s", flush=True)
        if spec["model"] != "rw":
            time.sleep(args.cooldown)  # let the CPU cool between runs


if __name__ == "__main__":
    main()
