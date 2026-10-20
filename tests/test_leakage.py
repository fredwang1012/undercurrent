"""Future-data invariance of the backtest, on synthetic data (no GPU, Chronos or network).

Guards the rule that at origin t only values with ``release_date <= t`` are visible. A daily
target (3-day lag) and a monthly driver (45-day lag) are written as contract tables and run
through the real path (``run.run``: registry -> as-of weekly alignment -> ``run_backtest``).
Every target and driver value released after a cutoff is then replaced by wildly different
numbers (same release dates), and the forecasts at origins up to the cutoff must be
bit-identical. A leaky alignment or model must fail the same comparison.
"""

import numpy as np
import pandas as pd

from undercurrent.backtest import run as run_module
from undercurrent.data import schema, weekly
from undercurrent.models.base import Forecaster
from undercurrent.models.random_walk import RandomWalk

CUTOFF = pd.Timestamp("2016-07-01")
CONFIG = {
    "targets": ["palm_oil"],
    "drivers": ["monthly_driver"],
    "horizon": 4,
    "origins": {"start": "2016-01-01", "end": "2016-12-30", "step_weeks": 4},
    "warmup_origins": 2,
    "quantile_levels": {"start": 0.05, "stop": 0.95, "step": 0.05},
    "models": [
        {"type": "random_walk", "name": "m0_random_walk"},
        {"type": "test", "name": "m2_driver_test"},
    ],
}
LAG_DAYS = {"palm_oil": 3, "monthly_driver": 45}


class DriverUsingModel(Forecaster):
    """Quantiles that move with the last covariate value and the target mean."""

    name = "m2_driver_test"

    def predict(self, inputs, horizon, quantile_levels):
        out = np.empty((len(inputs), len(quantile_levels)))
        for i, inp in enumerate(inputs):
            loc = 1e-3 * np.log(inp.covariates.iloc[-1]).sum() + 1e-3 * np.log(inp.target).mean()
            out[i] = loc + (quantile_levels - 0.5)
        return out


class FullDriverModel(DriverUsingModel):
    """Leaky: also peeks at the last value of the whole, unsplit driver table."""

    def __init__(self, root):
        self.root = root

    def predict(self, inputs, horizon, quantile_levels):
        full = pd.read_parquet(self.root / "data/clean/monthly_driver.parquet")["value"].iloc[-1]
        return super().predict(inputs, horizon, quantile_levels) + 1e-3 * np.log(full)


def _table(series_id, freq, seed):
    obs = pd.date_range("2008-01-02", "2017-06-30", freq=freq)
    values = 100 * np.exp(np.cumsum(np.random.default_rng(seed).normal(0, 0.01, len(obs))))
    return pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": obs,
            "value": values,
            "release_date": obs + pd.Timedelta(days=LAG_DAYS[series_id]),
        }
    )


def _run(root, monkeypatch, *, replace_after=None, align_on_observation=False, leaky=False):
    """Write the tables (optionally with post-cutoff values replaced) and run both models."""
    reg = {}
    for i, (name, freq) in enumerate([("palm_oil", "B"), ("monthly_driver", "ME")]):
        table = _table(name, freq, i)
        if replace_after is not None:
            late = table["release_date"] > replace_after
            table.loc[late, "value"] = np.random.default_rng(99).uniform(1e3, 1e4, late.sum())
        if align_on_observation and name == "monthly_driver":
            table["release_date"] = table["observation_date"]
        reg[name] = {"path": f"data/clean/{name}.parquet", "weekly_agg": "last", "positive": True}
        schema.write_clean(table, root / reg[name]["path"])
    monkeypatch.setattr(weekly, "REPO_ROOT", root)
    monkeypatch.setattr(run_module, "load_registry", lambda: reg)
    models = {
        "m0_random_walk": RandomWalk(),
        "m2_driver_test": FullDriverModel(root) if leaky else DriverUsingModel(),
    }
    monkeypatch.setattr(run_module, "build_model", lambda spec: models[spec["name"]])
    return run_module.run(CONFIG)


def _quantiles(scored, early):
    cols = [c for c in scored.columns if c.startswith("q")]
    rows = scored[scored["origin"] <= CUTOFF] if early else scored[scored["origin"] > CUTOFF]
    return rows.sort_values(["model", "origin"])[cols].to_numpy()


def _compare(tmp_path, monkeypatch, **kwargs):
    """Run on original and on post-cutoff-replaced data; return (early equal, late equal)."""
    base = _run(tmp_path / "a", monkeypatch, **kwargs)
    changed = _run(tmp_path / "b", monkeypatch, replace_after=CUTOFF, **kwargs)
    assert set(base["model"]) == {"m0_random_walk", "m2_driver_test"}
    assert (base["origin"] <= CUTOFF).sum() >= 8
    return tuple(
        np.array_equal(_quantiles(base, early), _quantiles(changed, early))
        for early in (True, False)
    )


def test_replacing_post_cutoff_releases_leaves_earlier_forecasts_identical(tmp_path, monkeypatch):
    early_equal, late_equal = _compare(tmp_path, monkeypatch)
    assert early_equal
    assert not late_equal  # the replaced data does reach later forecasts, so this is a real test


def test_negative_control_alignment_on_observation_date_is_caught(tmp_path, monkeypatch):
    """Aligning the monthly driver on its observation date shows values not yet released."""
    early_equal, _ = _compare(tmp_path, monkeypatch, align_on_observation=True)
    assert not early_equal


def test_negative_control_model_reading_the_full_driver_is_caught(tmp_path, monkeypatch):
    early_equal, _ = _compare(tmp_path, monkeypatch, leaky=True)
    assert not early_equal
