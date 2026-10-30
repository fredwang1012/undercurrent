"""Operations on forecasts stored as quantiles on a shared level grid.

Every model returns quantiles of the log return on the same increasing grid of
levels (0.01..0.99). The combination models (M4, M5) need to treat those
quantiles as full distributions: draw from them, summarize them, and mix them.
All three use one convention: the quantile function is linear between grid
levels, and beyond the outermost levels it continues with the slope of the
outermost interval down to level 0 and up to level 1 (a short uniform tail).
"""

from __future__ import annotations

import numpy as np


def extend_tails(q: np.ndarray, levels: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Add knots at levels 0 and 1 by extending the outermost slopes.

    Parameters
    ----------
    q : np.ndarray
        Quantiles, shape ``(..., k)``, non-decreasing along the last axis.
    levels : np.ndarray
        Increasing levels in (0, 1), shape ``(k,)``.

    Returns
    -------
    tuple[np.ndarray, np.ndarray]
        Quantiles of shape ``(..., k + 2)`` and the matching levels ``[0, *levels, 1]``.
    """
    q = np.asarray(q, dtype=float)
    lo_slope = (q[..., 1] - q[..., 0]) / (levels[1] - levels[0])
    hi_slope = (q[..., -1] - q[..., -2]) / (levels[-1] - levels[-2])
    lo = q[..., 0] - levels[0] * lo_slope
    hi = q[..., -1] + (1 - levels[-1]) * hi_slope
    full_q = np.concatenate([lo[..., None], q, hi[..., None]], axis=-1)
    full_levels = np.concatenate([[0.0], levels, [1.0]])
    return full_q, full_levels


def sample(q: np.ndarray, levels: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Draw from one quantile forecast by inverse CDF at uniform draws ``u``."""
    full_q, full_levels = extend_tails(q, levels)
    return np.interp(u, full_levels, full_q)


def moments(q: np.ndarray, levels: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Mean and variance of quantile forecasts, shape ``(..., k)`` -> two ``(...)`` arrays.

    Integrates the piecewise-linear quantile function (with extended tails) over
    levels in [0, 1]: ``E[X] = int Q(u) du`` and ``E[X^2] = int Q(u)^2 du``,
    both exact for a function linear on each interval.
    """
    full_q, full_levels = extend_tails(q, levels)
    width = np.diff(full_levels)
    a, b = full_q[..., :-1], full_q[..., 1:]
    mean = (width * (a + b) / 2).sum(axis=-1)
    second = (width * (a * a + a * b + b * b) / 3).sum(axis=-1)
    return mean, np.maximum(second - mean**2, 0.0)


def mixture(q: np.ndarray, weights: np.ndarray, levels: np.ndarray) -> np.ndarray:
    """Quantiles of a linear pool (a weighted mixture of the agents' CDFs).

    Parameters
    ----------
    q : np.ndarray
        Agent quantiles, shape ``(n_agents, k)``.
    weights : np.ndarray
        Non-negative pool weights summing to 1, shape ``(n_agents,)`` or
        ``(n_sets, n_agents)`` to evaluate several weight vectors at once.
    levels : np.ndarray
        Level grid, shape ``(k,)``.

    Returns
    -------
    np.ndarray
        Pool quantiles on ``levels``, shape ``(k,)`` or ``(n_sets, k)``.

    Notes
    -----
    Each agent's CDF is piecewise linear between its own knots, with a jump
    wherever quantiles tie (a point mass, e.g. a stale price). The mixture CDF is
    therefore piecewise linear between the union of all knots, plus jumps, and
    inverts exactly: a jump becomes a flat stretch of the pooled quantiles.
    """
    full_q, full_levels = extend_tails(q, levels)
    knots = np.unique(full_q)
    # Left and right limits of every agent's CDF at every knot: (n_agents, n_knots).
    limits = [_cdf_limits(knots, fq, full_levels) for fq in full_q]
    left = np.stack([lo for lo, _ in limits])
    right = np.stack([hi for _, hi in limits])
    w = np.atleast_2d(weights)
    # Walk the pooled CDF graph knot by knot: (x, F(x-)) then (x, F(x)).
    graph_x = np.repeat(knots, 2)
    graph_f = np.stack([w @ left, w @ right], axis=2).reshape(len(w), -1)
    graph_f = np.maximum.accumulate(graph_f, axis=1)
    out = np.stack([np.interp(levels, row, graph_x) for row in graph_f])
    return out[0] if np.ndim(weights) == 1 else out


def _cdf_limits(
    knots: np.ndarray, fq: np.ndarray, full_levels: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Left and right limits, at ``knots``, of the CDF whose quantile function is ``fq``."""
    cdf = np.interp(knots, fq, full_levels)
    first = np.searchsorted(fq, knots, side="left")
    last = np.searchsorted(fq, knots, side="right") - 1
    on_knot = (first < len(fq)) & (fq[np.minimum(first, len(fq) - 1)] == knots)
    left = np.where(on_knot, full_levels[np.minimum(first, len(fq) - 1)], cdf)
    right = np.where(on_knot, full_levels[np.maximum(last, 0)], cdf)
    return left, right
