"""The interface every forecaster (M0-M5) implements.

A model receives, per forecast origin, only the weekly history known at that
origin (built by :func:`undercurrent.data.weekly.load_weekly`) and returns
quantiles of the h-week log return

    y = log P[t+h] - log P[t]

on a shared grid of quantile levels. Everything downstream (CRPS, PIT,
coverage, synthesis) reads that one shape, so models are interchangeable.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class ForecastInput:
    """Everything a model may see at one forecast origin.

    Attributes
    ----------
    series_id : str
        Target series.
    origin : pd.Timestamp
        Forecast origin (a Friday).
    target : pd.Series
        Weekly target prices known at ``origin``, indexed by week, ending at ``origin``.
    covariates : pd.DataFrame, optional
        Weekly drivers known at ``origin``, one column per driver, on the same weeks
        as ``target``. Unused by univariate models.
    """

    series_id: str
    origin: pd.Timestamp
    target: pd.Series
    covariates: pd.DataFrame | None = None

    def __post_init__(self) -> None:
        if self.target.index.max() > self.origin:
            raise ValueError(f"target history extends past origin {self.origin.date()}")
        if self.covariates is not None and self.covariates.index.max() > self.origin:
            raise ValueError(f"covariates extend past origin {self.origin.date()}")


class Forecaster(ABC):
    """Base class for all models."""

    #: Short id written to the forecast table, e.g. ``"m1_chronos2"``.
    name: str

    @abstractmethod
    def predict(
        self, inputs: list[ForecastInput], horizon: int, quantile_levels: np.ndarray
    ) -> np.ndarray:
        """Forecast the ``horizon``-week log return for each input.

        Parameters
        ----------
        inputs : list[ForecastInput]
            One entry per (series, origin). Models may batch them.
        horizon : int
            Weeks ahead.
        quantile_levels : np.ndarray
            Increasing levels in (0, 1).

        Returns
        -------
        np.ndarray
            Shape ``(len(inputs), len(quantile_levels))``, non-decreasing along axis 1.
        """
