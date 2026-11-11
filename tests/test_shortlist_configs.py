"""configs/shortlist_bps.yaml and shortlist_chronos_each.yaml: drivers, transforms, end to end.

The driver list must be the shortlist's `decision: keep` entries, every transform must match
the `positive` flag in series.yaml, and the BPS config must run through run.py offline with
mixed transforms, a signed driver, a driver that starts after the targets and a 2-week horizon
(synthetic tables; Chronos-2 replaced by a random walk that builds the real Chronos-2 input).
"""

import numpy as np
import pandas as pd
import pytest
import yaml

from undercurrent.backtest import run as run_module
from undercurrent.data import schema, weekly
from undercurrent.models import build_model
from undercurrent.models.chronos2 import Chronos2
from undercurrent.models.random_walk import RandomWalk
from undercurrent.paths import CONFIG_DIR


def _load(name):
    return yaml.safe_load((CONFIG_DIR / name).read_text(encoding="utf-8"))


BPS_CONFIG = _load("shortlist_bps.yaml")
EACH_CONFIG = _load("shortlist_chronos_each.yaml")
SERIES = _load("series.yaml")
KEEP = [d["id"] for d in _load("driver_shortlist.yaml")["drivers"] if d["decision"] == "keep"]
POSITIVE = {d: SERIES[d].get("positive", True) for d in KEEP}
FAST_M3 = {"n_iter": 200, "burn": 50, "min_train": 20}
SMALL_BPS = {"chains": 8, "burn": 15, "keep": 3, "draws_per_sample": 5}


@pytest.mark.parametrize("config", [BPS_CONFIG, EACH_CONFIG], ids=["bps", "each"])
def test_drivers_are_the_shortlist_and_protocol_matches_poc_bps(config):
    assert sorted(config["drivers"]) == sorted(KEEP)
    assert len(config["drivers"]) == len(set(config["drivers"]))
    poc = _load("poc_bps.yaml")
    for key in ["targets", "origins", "warmup_origins", "quantile_levels"]:
        assert config[key] == poc[key], key
    assert config["horizon"] == [4, 1, 2, 8, 13]
    poc_chronos = next(m for m in poc["models"] if m["type"] == "chronos2")
    for model in config["models"]:
        if model["type"] == "chronos2":
            assert model["model_id"] == poc_chronos["model_id"]
            assert model["revision"] == poc_chronos["revision"]


def _expected_transform(driver):
    return "log" if POSITIVE[driver] else "none"


def test_bps_config_transforms_follow_the_positive_flag():
    models = {m["name"]: m for m in BPS_CONFIG["models"]}
    assert set(models) == {
        "m0_random_walk",
        "m1_chronos2",
        "m2_chronos2_shortlist",
        "m3_driver",
        "m4_bps",
        "m5_linear_pool",
    }
    m2, m3 = models["m2_chronos2_shortlist"], models["m3_driver"]
    assert m2["use_covariates"] and "drivers" not in m2  # all config drivers
    assert m2["covariate_transform"] == {d: _expected_transform(d) for d in KEEP}
    assert m3["features"] == {d: "log_change" if POSITIVE[d] else "change" for d in KEEP}
    assert models["m1_chronos2"]["drivers"] == []
    assert not POSITIVE["nino34"]  # the one signed driver: never logged
    for combo in ["m4_bps", "m5_linear_pool"]:
        assert models[combo]["agents"] == ["m1_chronos2", "m3_driver"]
    assert (models["m4_bps"]["beta"], models["m4_bps"]["delta"]) == (0.99, 0.95)


def test_each_config_has_one_model_per_driver():
    models = {m["name"]: m for m in EACH_CONFIG["models"]}
    one_driver = {n: m for n, m in models.items() if n.startswith("m2_")}
    assert {n: m["drivers"] for n, m in one_driver.items()} == {f"m2_{d}": [d] for d in KEEP}
    for model in one_driver.values():
        assert model["use_covariates"]
        assert model["covariate_transform"] == {d: _expected_transform(d) for d in KEEP}
    assert set(models) - set(one_driver) == {"m0_random_walk", "m1_chronos2"}


# --------------------------------------------------------------------------- end to end

#: Driver -> first observation date; corn starts after both targets (2008-01).
LATE = {"corn": "2010-07-02"}


@pytest.fixture
def registry(tmp_path, monkeypatch):
    reg = {}
    for i, name in enumerate([*BPS_CONFIG["targets"], *BPS_CONFIG["drivers"]]):
        obs = pd.date_range(LATE.get(name, "2008-01-02"), "2018-06-29", freq="B")
        rng = np.random.default_rng(i)
        values = 100 * np.exp(np.cumsum(rng.normal(0, 0.01, len(obs))))
        positive = SERIES[name].get("positive", True)
        if not positive:
            values = values - 100  # a signed anomaly, crosses zero
        table = pd.DataFrame(
            {
                "series_id": name,
                "observation_date": obs,
                "value": values,
                "release_date": obs + pd.Timedelta(days=1),
            }
        )
        reg[name] = {"path": f"data/clean/{name}.parquet", "weekly_agg": "last"}
        reg[name]["positive"] = positive
        schema.write_clean(table, tmp_path / reg[name]["path"], positive=positive)
    monkeypatch.setattr(weekly, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(run_module, "load_registry", lambda: reg)
    return reg


class ChronosInputCheck(RandomWalk):
    """Random walk that first builds the real Chronos-2 input of every forecast."""

    seen: dict[str, list] = {}

    def __init__(self, spec):
        super().__init__(name=spec["name"], center="mean")
        shell = Chronos2.__new__(Chronos2)  # no torch, no weights
        shell.name = spec["name"]
        shell.log_input = False
        shell.context_length = None
        shell.use_covariates = spec.get("use_covariates", False)
        shell.covariate_transform = spec.get("covariate_transform", "log")
        self.shell = shell

    def predict(self, inputs, horizon, quantile_levels):
        contexts = [self.shell._context(inp) for inp in inputs]  # raises on log of <= 0
        ChronosInputCheck.seen.setdefault(self.name, []).extend(contexts)
        return super().predict(inputs, horizon, quantile_levels)


def test_shortlist_bps_runs_end_to_end(registry, monkeypatch):
    ChronosInputCheck.seen = {}

    def fake_build(spec):
        if spec["type"] == "chronos2":
            return ChronosInputCheck(spec)
        if spec["type"] == "driver_model":
            return build_model({**spec, **FAST_M3})
        if spec["type"] == "bps":
            return build_model({**spec, **SMALL_BPS})
        return build_model(spec)

    monkeypatch.setattr(run_module, "build_model", fake_build)
    config = {
        **BPS_CONFIG,
        "origins": {"start": "2016-01-01", "end": None, "step_weeks": 4},
        "warmup_origins": 10,
    }
    scored = run_module.run(config)

    assert sorted(scored["horizon"].unique()) == [1, 2, 4, 8, 13]
    assert set(scored["model"]) == {m["name"] for m in BPS_CONFIG["models"]}
    summary = run_module.summarize(scored)
    assert summary["crps"].notna().all()
    assert (summary.groupby(["series_id", "horizon"])["n_origins"].nunique() == 1).all()

    m2 = ChronosInputCheck.seen["m2_chronos2_shortlist"][0]["past_covariates"]
    assert set(m2) == set(KEEP)
    assert np.nanmin(m2["nino34"]) < 0  # passed as it is, not logged
    assert np.isnan(m2["corn"][0]) and np.isfinite(m2["corn"][-1])  # late start: masked
    assert all(isinstance(c, np.ndarray) for c in ChronosInputCheck.seen["m1_chronos2"])
