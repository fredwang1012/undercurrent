"""Forecasting models behind one interface (:class:`~undercurrent.models.base.Forecaster`)."""

from __future__ import annotations

from typing import Any

from undercurrent.models.base import Forecaster, ForecastInput

__all__ = ["ForecastInput", "Forecaster", "build_model"]


def build_model(spec: dict[str, Any]) -> Forecaster:
    """Instantiate a model from its experiment-config entry (``type`` plus kwargs)."""
    spec = dict(spec)
    kind = spec.pop("type")
    if kind == "random_walk":
        from undercurrent.models.random_walk import RandomWalk

        return RandomWalk(**spec)
    if kind == "chronos2":
        from undercurrent.models.chronos2 import Chronos2

        return Chronos2(**spec)
    raise ValueError(f"unknown model type {kind!r}")
