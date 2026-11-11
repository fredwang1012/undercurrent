import sys
import types
from pathlib import Path

import pytest
import yaml

from undercurrent.models import build_model

CONFIG_DIR = Path(__file__).resolve().parents[1] / "configs"
CONFIGS = sorted(CONFIG_DIR.glob("*.yaml"))
NOT_EXPERIMENTS = {"series.yaml", "driver_shortlist.yaml"}
EXPERIMENTS = [p for p in CONFIGS if p.name not in NOT_EXPERIMENTS]


@pytest.mark.parametrize("path", CONFIGS, ids=lambda p: p.name)
def test_config_parses(path):
    assert yaml.safe_load(path.read_text(encoding="utf-8")) is not None


@pytest.fixture
def stub_chronos(monkeypatch):
    """Fake torch and chronos modules so building a Chronos2 model loads no weights."""
    torch = types.SimpleNamespace(
        manual_seed=lambda seed: None,
        set_num_threads=lambda n: None,
        use_deterministic_algorithms=lambda flag: None,
        cuda=types.SimpleNamespace(is_available=lambda: False),
    )
    pipeline = types.SimpleNamespace(from_pretrained=lambda *args, **kwargs: object())
    monkeypatch.setitem(sys.modules, "torch", torch)
    monkeypatch.setitem(sys.modules, "chronos", types.SimpleNamespace(Chronos2Pipeline=pipeline))


@pytest.mark.parametrize("path", EXPERIMENTS, ids=lambda p: p.name)
def test_config_models_build_and_ids_are_registered(path, stub_chronos):
    config = yaml.safe_load(path.read_text(encoding="utf-8"))
    registry = yaml.safe_load((CONFIG_DIR / "series.yaml").read_text(encoding="utf-8"))
    for series_id in [*config["targets"], *(config.get("drivers") or [])]:
        assert series_id in registry, f"{path.name}: {series_id} is not in series.yaml"
    for spec in config["models"]:
        for driver in spec.get("drivers", []):
            assert driver in config["drivers"], f"{path.name}: {spec['name']} uses {driver}"
        assert build_model(spec).name == spec["name"]
