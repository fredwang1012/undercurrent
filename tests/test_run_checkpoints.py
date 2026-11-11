"""Checkpoints in run.py: resume after a crash, refuse a changed config, --fresh recomputes.

Synthetic tables and a counting random walk, so no torch and no data.
"""

import types

import numpy as np
import pandas as pd
import pytest
import yaml

from undercurrent.backtest import run as run_module
from undercurrent.data import schema, weekly
from undercurrent.models import build_model
from undercurrent.models.chronos2 import cap_torch_threads
from undercurrent.models.random_walk import RandomWalk

CONFIG = {
    "run_name": "ckpt",
    "targets": ["a", "b"],
    "drivers": [],
    "horizon": [4, 1],
    "origins": {"start": "2016-01-01", "end": "2017-06-30", "step_weeks": 4},
    "warmup_origins": 4,
    "quantile_levels": {"start": 0.01, "stop": 0.99, "step": 0.01},
    "models": [
        {"type": "random_walk", "name": "m0_random_walk"},
        {"type": "random_walk", "name": "m1_counted"},
        {
            "type": "linear_pool",
            "name": "m5_linear_pool",
            "agents": ["m0_random_walk", "m1_counted"],
        },
    ],
}


class Counted(RandomWalk):
    """Random walk that counts predict calls per model name, and can be told to crash."""

    calls: dict[str, int] = {}
    crash: set[str] = set()

    def predict(self, inputs, horizon, quantile_levels):
        if self.name in Counted.crash:
            raise KeyboardInterrupt(f"{self.name} interrupted")
        Counted.calls[self.name] = Counted.calls.get(self.name, 0) + 1
        return super().predict(inputs, horizon, quantile_levels)


@pytest.fixture
def setup(tmp_path, monkeypatch):
    reg = {}
    for i, name in enumerate(CONFIG["targets"]):
        obs = pd.date_range("2008-01-02", "2018-06-29", freq="B")
        values = 100 * np.exp(np.cumsum(np.random.default_rng(i).normal(0, 0.01, len(obs))))
        table = pd.DataFrame(
            {
                "series_id": name,
                "observation_date": obs,
                "value": values,
                "release_date": obs + pd.Timedelta(days=1),
            }
        )
        reg[name] = {"path": f"data/clean/{name}.parquet", "weekly_agg": "last"}
        schema.write_clean(table, tmp_path / reg[name]["path"])
    monkeypatch.setattr(weekly, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(run_module, "load_registry", lambda: reg)
    monkeypatch.setattr(run_module, "RESULTS_DIR", tmp_path / "results")
    monkeypatch.setattr(run_module, "git_commit", lambda: "abc123")

    def fake_build(spec):
        if spec["type"] == "random_walk":
            return Counted(name=spec["name"])
        return build_model(spec)

    monkeypatch.setattr(run_module, "build_model", fake_build)
    Counted.calls, Counted.crash = {}, set()

    def write(config):
        path = tmp_path / "config.yaml"
        path.write_text(yaml.safe_dump(config), encoding="utf-8")
        return ["--config", str(path)]

    return tmp_path / "results" / "ckpt", write


def test_interrupted_run_resumes_without_recomputing(setup):
    out, write = setup
    Counted.crash = {"m1_counted"}
    with pytest.raises(KeyboardInterrupt):
        run_module.main(write(CONFIG))
    partial = out / "partial"
    assert sorted(p.name for p in partial.glob("*.parquet")) == [
        "m0_random_walk_h1.parquet",
        "m0_random_walk_h4.parquet",
    ]
    assert Counted.calls == {"m0_random_walk": 2}
    assert not (out / "forecasts.parquet").exists()

    Counted.crash = set()
    run_module.main(write(CONFIG))
    assert Counted.calls == {"m0_random_walk": 2, "m1_counted": 2}  # m0 loaded, not rerun
    scored = pd.read_parquet(out / "forecasts.parquet")
    assert set(scored["model"]) == {"m0_random_walk", "m1_counted", "m5_linear_pool"}
    assert sorted(scored["horizon"].unique()) == [1, 4]
    assert scored["crps"].notna().all()


def test_combination_reads_its_agents_from_checkpoints(setup):
    out, write = setup
    run_module.main(write(CONFIG))
    first = pd.read_parquet(out / "forecasts.parquet")
    for path in (out / "partial").glob("m5_*.parquet"):
        path.unlink()
    Counted.calls = {}
    run_module.main(write(CONFIG))
    assert Counted.calls == {}  # agents loaded; only the combination was recomputed
    pd.testing.assert_frame_equal(pd.read_parquet(out / "forecasts.parquet"), first)


def test_changed_config_or_commit_is_refused_and_fresh_recomputes(setup, monkeypatch):
    out, write = setup
    run_module.main(write(CONFIG))
    changed = {**CONFIG, "warmup_origins": 5}
    with pytest.raises(RuntimeError, match="different config hash.*--fresh"):
        run_module.main(write(changed))
    monkeypatch.setattr(run_module, "git_commit", lambda: "def456")
    with pytest.raises(RuntimeError, match="git commit"):
        run_module.main(write(CONFIG))

    Counted.calls = {}
    run_module.main([*write(changed), "--fresh"])
    assert Counted.calls == {"m0_random_walk": 2, "m1_counted": 2}
    scored = pd.read_parquet(out / "forecasts.parquet")
    assert scored.loc[scored["scored"], "origin_index"].min() == 5


def test_tables_without_meta_are_refused(setup):
    out, write = setup
    (out / "partial").mkdir(parents=True)
    pd.DataFrame({"x": [1]}).to_parquet(out / "partial" / "m0_random_walk_h4.parquet")
    with pytest.raises(RuntimeError, match="no meta.json"):
        run_module.main(write(CONFIG))


def test_torch_threads_follow_omp_num_threads(monkeypatch):
    seen = []
    torch = types.SimpleNamespace(set_num_threads=seen.append)
    monkeypatch.setenv("OMP_NUM_THREADS", "4")
    assert cap_torch_threads(torch) == 4 and seen == [4]
    monkeypatch.delenv("OMP_NUM_THREADS")
    assert cap_torch_threads(torch) is None and seen == [4]
