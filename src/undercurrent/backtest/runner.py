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
from undercurrent.models.combination import CombinationInput, Combiner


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
    # One predict call for all series, so a model may pool across targets (M3).
    usable, inputs = {}, []
    for series_id, prices in weekly.items():
        usable[series_id] = origins[origins.isin(prices.dropna().index)]
        drivers = None if covariates is None else covariates[series_id]
        inputs.extend(build_inputs(series_id, prices, usable[series_id], drivers))
    q_all = model.predict(inputs, horizon, quantile_levels)
    if q_all.shape != (len(inputs), len(quantile_levels)):
        raise ValueError(f"{model.name} returned shape {q_all.shape}")
    _check_finite(q_all, model.name, inputs)
    if (np.diff(q_all, axis=1) < -1e-12).any():
        raise ValueError(f"{model.name} returned crossing quantiles")

    frames, start = [], 0
    for series_id, prices in weekly.items():
        dates = usable[series_id]
        q = q_all[start : start + len(dates)]
        start += len(dates)
        frames.append(
            _forecast_frame(
                q,
                series_id,
                model.name,
                dates,
                origins,
                prices,
                horizon,
                quantile_levels,
                warmup_origins,
            )
        )
    return pd.concat(frames, ignore_index=True)


def _check_finite(q: np.ndarray, model_name: str, inputs: list) -> None:
    """Reject NaN or infinite quantiles, which would pass the crossing check and skew scores."""
    bad = np.flatnonzero(~np.isfinite(q).all(axis=1))
    if bad.size:
        first = inputs[bad[0]]
        raise ValueError(
            f"{model_name} returned non-finite quantiles for {first.series_id} "
            f"at origin {first.origin.date()}"
        )


def _forecast_frame(
    q: np.ndarray,
    series_id: str,
    model_name: str,
    dates: pd.DatetimeIndex,
    origins: pd.DatetimeIndex,
    prices: pd.Series,
    horizon: int,
    quantile_levels: np.ndarray,
    warmup_origins: int,
) -> pd.DataFrame:
    """One series' rows of the forecast table (shared by models and combinations)."""
    index = origins.get_indexer(dates)
    frame = pd.DataFrame(q, columns=quantile_columns(quantile_levels))
    frame.insert(0, "series_id", series_id)
    frame.insert(1, "model", model_name)
    frame.insert(2, "origin", dates)
    frame.insert(3, "origin_index", index)
    frame.insert(4, "horizon", horizon)
    y_true = outcomes(prices, dates, horizon)
    frame.insert(5, "scored", (index >= warmup_origins) & ~np.isnan(y_true))
    frame.insert(6, "y_true", y_true)
    return frame


def resolved_before(dates: pd.DatetimeIndex, origin: pd.Timestamp, horizon: int) -> np.ndarray:
    """Mask of ``dates`` whose h-week outcome was already known at ``origin``.

    The outcome of a forecast made at s is the as-of price at s + h, which is
    public by the close of Friday s + h.
    """
    return np.asarray(dates + pd.Timedelta(weeks=horizon) <= origin)


def run_combination(
    combiner: Combiner,
    table: pd.DataFrame,
    weekly: dict[str, pd.Series],
    origins: pd.DatetimeIndex,
    horizon: int,
    quantile_levels: np.ndarray,
    warmup_origins: int,
) -> pd.DataFrame:
    """Combine the agents' forecasts at every origin, learning only from resolved ones.

    Parameters
    ----------
    combiner : Combiner
        M4 / M5 combination model; ``combiner.agents`` names models in ``table``.
    table : pd.DataFrame
        Forecast table of earlier models in the run (from :func:`run_backtest`).
    weekly : dict[str, pd.Series]
        Target prices, used for outcomes exactly as in :func:`run_backtest`.

    Returns
    -------
    pd.DataFrame
        Rows in the same format as :func:`run_backtest`, on the origins where
        every agent has a forecast.

    Notes
    -----
    At origin t a combiner gets the agents' forecasts at t and, for every
    earlier origin s with ``s + h <= t`` (:func:`resolved_before`), the agents'
    forecasts at s and the realized outcome. Nothing else, so the learned
    weights never use an outcome that was unknown at t.
    """
    missing = [a for a in combiner.agents if a not in set(table["model"])]
    if missing:
        raise ValueError(f"{combiner.name}: agents {missing} must run earlier in the config")
    columns = quantile_columns(quantile_levels)
    frames = []
    for series_id, prices in weekly.items():
        rows = table[(table["series_id"] == series_id) & table["model"].isin(combiner.agents)]
        per_agent = [rows[rows["model"] == a].set_index("origin")[columns] for a in combiner.agents]
        dates = per_agent[0].index
        for agent_q in per_agent[1:]:
            dates = dates.intersection(agent_q.index)
        dates = pd.DatetimeIndex(dates.sort_values())
        if getattr(combiner, "requires_even_spacing", False) and len(dates) > 2:
            if len(np.unique(np.diff(dates.to_numpy()))) != 1:
                raise ValueError(
                    f"{combiner.name} needs {series_id} origins evenly spaced with no gaps"
                )
        gaps = np.unique(np.diff(dates.to_numpy()))
        step = pd.Timedelta(gaps[0]) if len(gaps) == 1 else None
        stack = np.stack([a.loc[dates].to_numpy() for a in per_agent], axis=1)
        realized = outcomes(prices, dates, horizon)

        q = np.empty((len(dates), len(quantile_levels)))
        for i, origin in enumerate(dates):
            past = resolved_before(dates, origin, horizon) & ~np.isnan(realized)
            inp = CombinationInput(
                series_id=series_id,
                origin=origin,
                current=stack[i],
                past=stack[past],
                past_outcomes=realized[past],
                past_origins=dates[past],
                origin_step=step,
            )
            q[i] = combiner.combine(inp, quantile_levels)
        bad = np.flatnonzero(~np.isfinite(q).all(axis=1))
        if bad.size:
            raise ValueError(
                f"{combiner.name} returned non-finite quantiles for {series_id} "
                f"at origin {dates[bad[0]].date()}"
            )
        if (np.diff(q, axis=1) < -1e-12).any():
            raise ValueError(f"{combiner.name} returned crossing quantiles")
        frames.append(
            _forecast_frame(
                q,
                series_id,
                combiner.name,
                dates,
                origins,
                prices,
                horizon,
                quantile_levels,
                warmup_origins,
            )
        )
    return pd.concat(frames, ignore_index=True)
