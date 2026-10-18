"""Run configs/chronos2_drivers.yaml offline with synthetic tables and a recording model.

Covers raw tables -> weekly as-of alignment -> per-model driver subsets -> backtest -> scores,
without network, API keys, torch or Chronos-2.
"""

import numpy as np
import pandas as pd
import pytest
import yaml

from undercurrent.backtest import run as run_module
from undercurrent.data import schema, weekly
from undercurrent.models.random_walk import RandomWalk
from undercurrent.paths import CONFIG_DIR

CONFIG = yaml.safe_load((CONFIG_DIR / "chronos2_drivers.yaml").read_text(encoding="utf-8"))
SIGNED = {"nino34", "nino34_lag26", "nino34_lag52", "rain_palm"}


def _series(series_id, freq, lag_days, seed):
    obs = pd.date_range("2008-01-02", "2017-06-30", freq=freq)
    rng = np.random.default_rng(seed)
    values = 100 * np.exp(np.cumsum(rng.normal(0, 0.01, len(obs))))
    if series_id in SIGNED:
        values = values - 100
    return pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": obs,
            "value": values,
            "release_date": obs + pd.Timedelta(days=lag_days),
        }
    )


@pytest.fixture
def registry(tmp_path, monkeypatch):
    names = ["palm_oil", *CONFIG["drivers"]]
    reg = {}
    for i, name in enumerate(names):
        freq = "B" if name in {"palm_oil", "brent"} else "W-FRI"
        reg[name] = {
            "path": f"data/clean/{name}.parquet",
            "weekly_agg": "last",
            "positive": name not in SIGNED,
        }
        schema.write_clean(
            _series(name, freq, 1, i), tmp_path / reg[name]["path"], positive=reg[name]["positive"]
        )
    monkeypatch.setattr(weekly, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(run_module, "load_registry", lambda: reg)
    return reg


class Recorder(RandomWalk):
    """Random walk that remembers which driver columns each forecast origin received."""

    seen: dict[str, list[list[str]]] = {}

    def predict(self, inputs, horizon, quantile_levels):
        cols = [None if i.covariates is None else list(i.covariates.columns) for i in inputs]
        Recorder.seen[self.name] = cols
        for inp in inputs:  # nothing after the origin may reach a model
            assert inp.target.index.max() <= inp.origin
            if inp.covariates is not None:
                assert inp.covariates.index.max() <= inp.origin
        return super().predict(inputs, horizon, quantile_levels)


def test_each_model_gets_only_its_own_drivers(registry, monkeypatch):
    Recorder.seen = {}
    monkeypatch.setattr(run_module, "build_model", lambda spec: Recorder(name=spec["name"]))
    config = {
        **CONFIG,
        "origins": {"start": "2016-01-01", "end": "2016-12-30", "step_weeks": 4},
        "warmup_origins": 2,
    }
    scored = run_module.run(config)

    seen = {name: cols[0] for name, cols in Recorder.seen.items()}
    assert set(seen) == {m["name"] for m in CONFIG["models"]}
    assert seen["m2_pogo"] == ["pogo"]
    assert seen["m2_nino34_lags"] == ["nino34_lag26", "nino34_lag52"]
    assert seen["m2_soyoil_iowa"] == ["soyoil_iowa"]
    assert seen["m2_all"] == [
        "brent",
        "pogo",
        "nino34",
        "nino34_lag26",
        "nino34_lag52",
        "rain_palm",
        "freight_ppi",
        "soyoil_imf",
    ]
    assert seen["m1_chronos2"] == CONFIG["drivers"]  # passed but ignored (use_covariates off)
    assert set(scored["model"]) == set(seen)
    assert scored["crps"].notna().all()


def test_every_model_driver_is_listed_and_has_a_transform():
    transform = CONFIG["chronos2"]["covariate_transform"]
    assert set(transform) == set(CONFIG["drivers"])
    assert set(transform.values()) <= {"log", "none"}
    for model in CONFIG["models"]:
        for driver in model.get("drivers", []):
            assert driver in CONFIG["drivers"] and driver in model.get(
                "covariate_transform", transform
            )
    # signed series must not be logged
    assert all(transform[d] == "none" for d in SIGNED)
