"""Run the frozen palm grid (M0, M1, M2_brent, P1-P4, P3 negative controls) at every origin.

Reads ``configs/frozen_design.yaml`` and the clean tables from ``data/clean``. Writes
``results/palm_grid/palm_forecasts.parquet`` (one row per run x origin, 99 quantile columns,
outcome). Every Chronos input frame is checked for ``release_date <= origin`` before use.

Usage
-----
::

    python -m undercurrent.backtest.palm_grid
    python -m undercurrent.backtest.palm_grid --runs M1 P3 --limit 3  # quick smoke
"""

from __future__ import annotations

import argparse
import time

import numpy as np
import pandas as pd

from undercurrent.data import common
from undercurrent.drivers import panel
from undercurrent.models.chronos2_frame import QUANTILE_LEVELS, Chronos2Frame
from undercurrent.models.random_walk import random_walk_quantiles
from undercurrent.paths import RESULTS_DIR

TABLES = ["palm_mpob", "usdmyr_bnm", "brent_fred", "ulsd_nyh_fred"]
OUT = RESULTS_DIR / "palm_grid" / "palm_forecasts.parquet"


def run_specs(design: dict) -> dict[str, dict]:
    """Expand the frozen design into ``name -> {covariates, control}``."""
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


def check_information_set(frame: pd.DataFrame, origin: pd.Timestamp) -> None:
    """Fail loudly if any value in the input frame was released after the origin."""
    for col in [c for c in frame.columns if c.endswith("__release")]:
        late = frame[col].dropna() > origin
        if late.any():
            raise AssertionError(f"{col}: {int(late.sum())} values released after {origin.date()}")
    if frame["timestamp"].max() > origin:
        raise AssertionError("context extends past origin")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--runs", nargs="+", default=None)
    parser.add_argument("--limit", type=int, default=None, help="first N origins only")
    args = parser.parse_args()

    design = common.load_config("frozen_design.yaml")
    o = design["origins"]
    origins = panel.origins(str(o["start"]), str(o["end"]), o["step_days"])
    if args.limit:
        origins = origins[: args.limit]
    horizon = design["target"]["horizon_weeks"]
    tables = {name: common.read_clean(name) for name in TABLES}
    specs = run_specs(design)
    if args.runs:
        specs = {k: v for k, v in specs.items() if k in args.runs}

    outcomes = {t: panel.realized_return(tables, t, horizon, "palm_mpob") for t in origins}
    model = Chronos2Frame(design["chronos"]["device"])
    rows = []
    for name, spec in specs.items():
        start = time.time()
        run_tables = panel.apply_control(tables, spec["control"])
        for origin in origins:
            frame = panel.model_frame(run_tables, origin, spec["covariates"])
            check_information_set(frame, origin)
            if spec["model"] == "rw":
                q = random_walk_quantiles(
                    frame["target"].to_numpy(), horizon, np.array(QUANTILE_LEVELS), center="mean"
                )
            else:
                q = model.return_quantiles(frame, spec["covariates"], horizon)
            rows.append(
                {
                    "run": name,
                    "origin": origin,
                    "y": outcomes[origin],
                    **dict(zip([f"q{lv:.2f}" for lv in QUANTILE_LEVELS], q, strict=True)),
                }
            )
        print(f"{name:<22} {len(origins)} origins in {time.time() - start:6.1f}s", flush=True)

    result = pd.DataFrame(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    if args.runs and OUT.exists() and not args.limit:
        old = pd.read_parquet(OUT)
        result = pd.concat([old[~old["run"].isin(result["run"].unique())], result])
    if not args.limit:
        result.to_parquet(OUT, index=False)
        print(f"wrote {len(result)} rows to {OUT}")
    else:
        print(result.groupby("run")[["q0.50"]].describe().round(4))
    assert np.isfinite(result.filter(like="q0.").to_numpy()).all()


if __name__ == "__main__":
    main()
