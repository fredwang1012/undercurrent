"""Forecasting models behind one interface (:class:`~undercurrent.models.base.Forecaster`)."""

from __future__ import annotations

from typing import Any

from undercurrent.models.base import Forecaster, ForecastInput
from undercurrent.models.combination import Combiner

__all__ = ["COMBINATION_TYPES", "Combiner", "ForecastInput", "Forecaster", "build_model"]

#: Config ``type`` values of models that combine other models' forecasts (M4, M5).
COMBINATION_TYPES = {"bps", "linear_pool"}


def build_model(spec: dict[str, Any]) -> Forecaster | Combiner:
    """Instantiate a model from its experiment-config entry (``type`` plus kwargs)."""
    spec = dict(spec)
    kind = spec.pop("type")
    drivers = spec.pop("drivers", None)
    if drivers and not (kind == "chronos2" and spec.get("use_covariates")):
        raise ValueError(
            f"model {spec.get('name', kind)!r} lists drivers {drivers} but does not use "
            "them (set use_covariates: true on a chronos2 model)"
        )
    if kind == "random_walk":
        from undercurrent.models.random_walk import RandomWalk

        return RandomWalk(**spec)
    if kind == "chronos2":
        from undercurrent.models.chronos2 import Chronos2

        return Chronos2(**spec)
    if kind == "driver_model":
        from undercurrent.models.driver_model import DriverModel

        return DriverModel(**spec)
    if kind == "bps":
        from undercurrent.models.bps import BPS

        return BPS(**spec)
    if kind == "linear_pool":
        from undercurrent.models.combination import LinearPool

        return LinearPool(**spec)
    raise ValueError(f"unknown model type {kind!r}")
