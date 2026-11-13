"""Conformal recalibration of quantile forecasts (exploration).

Widens or narrows a model's quantile forecasts using that model's own past
errors, counting only forecasts whose outcome was known at the origin (made at
least ``horizon`` weeks earlier). Nothing else is learned, so the recalibrated
forecast uses no information beyond the origin.

For each central interval ``[q(tau), q(1 - tau)]``, ``tau = 0.01 ... 0.49``, a
past forecast's conformity score is

    E = max(q(tau) - y, y - q(1 - tau)) / s,

with ``s`` that forecast's own 80% interval width, so the correction scales
with the model's current uncertainty (locally weighted conformalized quantile
regression; Romano, Patterson and Candès 2019). At origin t the interval becomes

    [q(tau) - Q * s, q(1 - tau) + Q * s],

``Q`` being the finite-sample level-``c`` quantile of the known scores. The
median is unchanged.

``gamma = 0``: ``c`` is the nominal coverage, i.e. split conformal on an
expanding window. ``gamma > 0``: adaptive conformal inference (Gibbs and Candès
2021); after each newly known outcome, ``c <- c + gamma * (miss - (1 - nominal))``,
so an interval widens after it misses and narrows after it covers, tracking the
nominal coverage when the error distribution drifts.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from undercurrent.backtest.scoring import quantile_columns


def conformal_recalibrate(
    table: pd.DataFrame,
    levels: np.ndarray,
    horizon: int,
    name: str,
    gamma: float = 0.0,
    min_calibration: int = 20,
) -> pd.DataFrame:
    """Recalibrated copy of one model's forecast table (all origins, warm-up included).

    Origins with fewer than ``min_calibration`` known outcomes keep the raw quantiles.
    """
    qcols = quantile_columns(levels)
    lo = np.flatnonzero(levels < 0.5)
    hi = len(levels) - 1 - lo  # mirror level 1 - tau
    if not np.allclose(levels[lo] + levels[hi], 1):
        raise ValueError("quantile grid must be symmetric around 0.5")
    nominal = 1 - 2 * levels[lo]
    i10 = np.flatnonzero(np.isclose(levels, 0.1))[0]
    i90 = np.flatnonzero(np.isclose(levels, 0.9))[0]

    frames = []
    for _, g in table.groupby("series_id", sort=False):
        g = g.sort_values("origin").reset_index(drop=True)
        q = g[qcols].to_numpy()
        y = g["y_true"].to_numpy()
        origins = g["origin"].to_numpy()
        known_at = origins + np.timedelta64(7 * horizon, "D")
        scale = q[:, i90] - q[:, i10]
        scores = np.maximum(q[:, lo] - y[:, None], y[:, None] - q[:, hi]) / scale[:, None]

        issued = q.copy()
        c = nominal.copy()
        calib: list[np.ndarray] = []
        k = 0
        for i in range(len(g)):
            # outcomes that became known by this origin, in the order they arrived
            while k < i and known_at[k] <= origins[i]:
                if not np.isnan(y[k]):
                    calib.append(scores[k])
                    if gamma > 0:
                        miss = (y[k] < issued[k, lo]) | (y[k] > issued[k, hi])
                        c = c + gamma * (miss - (1 - nominal))
                k += 1
            if len(calib) < min_calibration:
                continue
            q_hat = _conformal_quantile(np.array(calib), c)
            row = q[i].copy()
            row[lo] -= q_hat * scale[i]
            row[hi] += q_hat * scale[i]
            issued[i] = np.sort(row)

        out = pd.concat([g.drop(columns=qcols), pd.DataFrame(issued, columns=qcols)], axis=1)
        out["model"] = name
        frames.append(out)
    return pd.concat(frames, ignore_index=True)[table.columns]


def _conformal_quantile(scores: np.ndarray, level: np.ndarray) -> np.ndarray:
    """Per column, the ceil((m + 1) * level)-th smallest of m scores, clipped to [1, m]."""
    m = len(scores)
    rank = np.clip(np.ceil((m + 1) * level).astype(int), 1, m)
    ordered = np.sort(scores, axis=0)
    return ordered[rank - 1, np.arange(scores.shape[1])]
