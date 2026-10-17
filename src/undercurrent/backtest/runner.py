"""Rolling-origin backtest shared by all models.

At each origin t the model gets the weekly history known at t (and nothing
after it); the outcome ``log P[t+h] - log P[t]`` is only used for scoring.
Origins are non-overlapping (every ``step_weeks`` Fridays from a fixed anchor),
and every series uses the same origin dates, so scores can be resampled jointly
across commodities.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from undercurrent.backtest.metrics import quantile_columns
from undercurrent.data.weekly import weekly_calendar
from undercurrent.models.base import Forecaster, ForecastInput


def make_origins(start: str, end: str | pd.Timestamp, step_weeks: int) -> pd.DatetimeIndex:
    """Every ``step_weeks``-th Friday from ``start`` (the anchor) up to ``end``."""
    return weekly_calendar(start, end)[::step_weeks]


def build_inputs(
    series_id: str,
    prices: pd.Series,
    origins: pd.DatetimeIndex,
    covariates: pd.DataFrame | None = None,
) -> list[ForecastInput]:
    """Cut the causal weekly target (and drivers) at each origin.

    Drivers are returned on exactly the target's weeks, so row i of
    ``covariates`` is what was known about each driver at target week i.
    """
    inputs = []
    for t in origins:
        target = prices.loc[:t].dropna()
        cov = None if covariates is None else covariates.reindex(target.index)
        inputs.append(ForecastInput(series_id, t, target, cov))
    return inputs


def outcomes(prices: pd.Series, origins: pd.DatetimeIndex, horizon: int) -> np.ndarray:
    """Realized ``log P[t+h] - log P[t]`` per origin (NaN if not yet observed)."""
    later = origins + pd.Timedelta(weeks=horizon)
    p_t = prices.reindex(origins).to_numpy()
    p_th = prices.reindex(later).to_numpy()
    return np.log(p_th) - np.log(p_t)


def run_backtest(
    model: Forecaster,
    weekly: dict[str, pd.Series],
    origins: pd.DatetimeIndex,
    horizon: int,
    quantile_levels: np.ndarray,
    warmup_origins: int,
    covariates: dict[str, pd.DataFrame] | None = None,
) -> pd.DataFrame:
    """Forecast every series at every origin and return one row per (series, origin).

    Parameters
    ----------
    model : Forecaster
        Any model implementing the shared interface.
    weekly : dict[str, pd.Series]
        Series id -> weekly prices on the Friday calendar (from ``load_weekly``).
    covariates : dict[str, pd.DataFrame], optional
        Series id -> weekly drivers (one column each) on the same Friday calendar,
        aligned with the same as-of rule. Models that do not use drivers ignore them.
    origins : pd.DatetimeIndex
        Common forecast origins.
    horizon : int
        Weeks ahead.
    quantile_levels : np.ndarray
        Level grid; also defines the quantile column names.
    warmup_origins : int
        The first this-many origins are forecast but flagged ``scored=False``,
        as are origins whose outcome is not observed yet.

    Returns
    -------
    pd.DataFrame
        Columns ``series_id, model, origin, origin_index, horizon, scored, y_true``
        and one ``q<level>`` column per quantile level.
    """
    frames = []
    for series_id, prices in weekly.items():
        usable = origins[origins.isin(prices.dropna().index)]
        drivers = None if covariates is None else covariates[series_id]
        inputs = build_inputs(series_id, prices, usable, drivers)
        q = model.predict(inputs, horizon, quantile_levels)
        if q.shape != (len(inputs), len(quantile_levels)):
            raise ValueError(f"{model.name} returned shape {q.shape}")
        if (np.diff(q, axis=1) < -1e-12).any():
            raise ValueError(f"{model.name} returned crossing quantiles")

        index = origins.get_indexer(usable)
        frame = pd.DataFrame(q, columns=quantile_columns(quantile_levels))
        frame.insert(0, "series_id", series_id)
        frame.insert(1, "model", model.name)
        frame.insert(2, "origin", usable)
        frame.insert(3, "origin_index", index)
        frame.insert(4, "horizon", horizon)
        y_true = outcomes(prices, usable, horizon)
        frame.insert(5, "scored", (index >= warmup_origins) & ~np.isnan(y_true))
        frame.insert(6, "y_true", y_true)
        frames.append(frame)
    return pd.concat(frames, ignore_index=True)
