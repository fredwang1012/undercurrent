"""Run the frozen palm grid (M0, M1, M2_brent, P1-P4, P3 negative controls) at every origin.

Reads ``configs/frozen_design.yaml`` and the clean tables from ``data/clean``, then runs each
model through the shared :func:`undercurrent.backtest.runner.run_backtest`. Writes
``results/palm_grid/palm_forecasts.parquet`` (one row per run x origin, 99 quantile columns,
outcome). Every run's inputs are checked for ``release_date <= week`` before use.

Usage
-----
::

    python -m undercurrent.backtest.palm_grid
    python -m undercurrent.backtest.palm_grid --runs M1 P1 --limit 3  # quick smoke
    python -m undercurrent.backtest.palm_grid --exploratory           # add the E runs
"""

from __future__ import annotations

import argparse
import time

import numpy as np
import pandas as pd

from undercurrent.backtest.metrics import quantile_columns
from undercurrent.backtest.runner import make_origins, run_backtest
from undercurrent.data import common
from undercurrent.drivers import panel
from undercurrent.models.chronos2 import Chronos2
from undercurrent.models.random_walk import RandomWalk
from undercurrent.paths import RESULTS_DIR

TARGET = "palm_oil"
TABLES = [TARGET, "usdmyr_bnm", "brent", "ulsd_nyh_fred"]
EXPLORATORY_TABLES = ["nino34", "rain_palm", "freight_ppi", "soyoil_imf"]
OUT = RESULTS_DIR / "palm_grid" / "palm_forecasts.parquet"
LEVELS = np.round(np.arange(0.01, 0.995, 0.01), 4)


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


def format_result(frame: pd.DataFrame) -> pd.DataFrame:
    """Rename a backtest frame to the stored schema (``run``, ``y``, ``q0.01`` ...)."""
    names = [f"q{v:.2f}" for v in LEVELS]
    out = frame.rename(columns={"model": "run", "y_true": "y"})
    out = out.rename(columns=dict(zip(quantile_columns(LEVELS), names, strict=True)))
    return out.drop(columns=["series_id", "origin_index", "horizon"])


def merge_results(old: pd.DataFrame | None, new: pd.DataFrame, valid: set[str]) -> pd.DataFrame:
    """Replace rows of the runs in ``new`` and drop rows of runs not in ``valid``."""
    if old is None or old.empty:
        return new
    keep = old[old["run"].isin(valid) & ~old["run"].isin(new["run"].unique())]
    return pd.concat([keep, new], ignore_index=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--runs", nargs="+", default=None)
    parser.add_argument("--limit", type=int, default=None, help="first N origins only")
    parser.add_argument("--exploratory", action="store_true", help="add the E runs")
    parser.add_argument("--cooldown", type=float, default=15, help="seconds between runs")
    args = parser.parse_args()

    design = common.load_config("frozen_design.yaml")
    o = design["origins"]
    origins = make_origins(str(o["start"]), str(o["end"]), o["step_days"] // 7)
    if args.limit:
        origins = origins[: args.limit]
    horizon = design["target"]["horizon_weeks"]
    explo = exploratory_specs()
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
        result = format_result(
            run_backtest(
                forecaster,
                {TARGET: prices},
                origins,
                horizon,
                LEVELS,
                design["origins"]["warmup"],
                {TARGET: cov} if cov is not None else None,
            )
        )
        assert np.isfinite(result.filter(like="q0.").to_numpy()).all()
        if args.limit:
            print(result[["q0.50"]].describe().round(4))
        else:  # save after each run so an interrupted grid keeps finished runs
            OUT.parent.mkdir(parents=True, exist_ok=True)
            old = pd.read_parquet(OUT) if OUT.exists() else None
            merge_results(old, result, valid).to_parquet(OUT, index=False)
        print(f"{name:<22} {len(origins)} origins in {time.time() - start:6.1f}s", flush=True)
        if spec["model"] != "rw":
            time.sleep(args.cooldown)  # let the CPU cool between runs


if __name__ == "__main__":
    main()
