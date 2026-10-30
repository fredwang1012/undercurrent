"""Scores computed from quantile forecasts of the log return."""

from __future__ import annotations

import numpy as np
import pandas as pd


def pinball(q: np.ndarray, levels: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Quantile loss, shape ``(n, k)``."""
    diff = y[:, None] - q
    return np.maximum(levels * diff, (levels - 1) * diff)


def crps_from_quantiles(q: np.ndarray, levels: np.ndarray, y: np.ndarray) -> np.ndarray:
    """CRPS approximated as twice the mean quantile loss over an even level grid."""
    return 2 * pinball(q, levels, y).mean(axis=1)


def pit(q: np.ndarray, levels: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Probability integral transform, interpolated between quantile levels.

    Outcomes beyond the outermost quantiles get the outermost level, so the PIT
    histogram's end bins also hold the tail mass beyond the grid.
    """
    return np.array([np.interp(yi, qi, levels) for qi, yi in zip(q, y, strict=True)])


def coverage(q: np.ndarray, levels: np.ndarray, y: np.ndarray, nominal: float) -> np.ndarray:
    """Whether ``y`` falls inside the central ``nominal`` interval."""
    lo = _column(q, levels, (1 - nominal) / 2)
    hi = _column(q, levels, (1 + nominal) / 2)
    return (y >= lo) & (y <= hi)


def _column(q: np.ndarray, levels: np.ndarray, level: float) -> np.ndarray:
    idx = np.flatnonzero(np.isclose(levels, level))
    if idx.size == 0:
        raise ValueError(f"quantile level {level} is not on the grid")
    return q[:, idx[0]]


def score(forecasts: pd.DataFrame, levels: np.ndarray) -> pd.DataFrame:
    """Add per-origin scores to a forecast table from the runner."""
    q = forecasts[quantile_columns(levels)].to_numpy()
    y = forecasts["y_true"].to_numpy()
    median = _column(q, levels, 0.5)
    return forecasts.assign(
        crps=crps_from_quantiles(q, levels, y),
        pit=pit(q, levels, y),
        cover80=coverage(q, levels, y, 0.8),
        cover90=coverage(q, levels, y, 0.9),
        abs_err=np.abs(y - median),
        sq_err=(y - median) ** 2,
        width80=_column(q, levels, 0.9) - _column(q, levels, 0.1),
    )


def summarize(scored: pd.DataFrame) -> pd.DataFrame:
    """Mean scores per series, horizon and model over the scored (post-warm-up) origins."""
    kept = scored[scored["scored"]]
    summary = kept.groupby(["series_id", "horizon", "model"]).agg(
        n_origins=("crps", "size"),
        crps=("crps", "mean"),
        cover80=("cover80", "mean"),
        cover90=("cover90", "mean"),
        mae=("abs_err", "mean"),
        rmse=("sq_err", lambda s: float(np.sqrt(s.mean()))),
        width80=("width80", "mean"),
    )
    return summary.reset_index()


def quantile_columns(levels: np.ndarray) -> list[str]:
    """Column names for a level grid, e.g. ``q0.05``."""
    return [f"q{level:.3g}" for level in levels]
