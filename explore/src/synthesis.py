"""Forecast synthesis (exploration): simplified dynamic Bayesian predictive synthesis.

Agents are models already in the run. At each origin, agent j gives a mean
``m_j`` (its median) and the scale agent gives a standard deviation ``s``
(half the 16-84% quantile range). The synthesis is a dynamic linear model on
the standardised outcome (McAlinn and West 2019, with the latent agent states
fixed at the agents' means instead of sampled by MCMC):

    y / s = theta_0 + sum_j theta_j * m_j / s + nu,     nu ~ N(0, V),
    theta_t = theta_{t-1} + omega_t   (state discount delta),
    V learned online with volatility discount beta.

Weights (``theta``), bias (``theta_0``) and calibration of the spread (``V``) all
drift over time. Updating uses only outcomes known at the origin (made at least
``horizon`` weeks earlier), in the order they became known. The forecast is
Student-t: location ``s * F'm``, scale ``s * sqrt(F'RF + S)``.

``quantile_average`` is the simple baseline: the equal-weight average of the
agents' quantiles.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import t as student_t

from undercurrent.backtest.scoring import quantile_columns


def _spread_sd(q: np.ndarray, levels: np.ndarray) -> np.ndarray:
    lo = np.flatnonzero(np.isclose(levels, 0.16))[0]
    hi = np.flatnonzero(np.isclose(levels, 0.84))[0]
    return (q[:, hi] - q[:, lo]) / 2


def bps_synthesis(
    tables: dict[str, pd.DataFrame],
    mean_agents: list[str],
    scale_agent: str,
    levels: np.ndarray,
    horizon: int,
    name: str,
    delta: float = 0.99,
    beta: float = 0.97,
) -> pd.DataFrame:
    qcols = quantile_columns(levels)
    median = np.flatnonzero(np.isclose(levels, 0.5))[0]
    keys = ["series_id", "origin"]
    base = tables[scale_agent].sort_values(keys).reset_index(drop=True)
    frames = []
    for series_id, g in base.groupby("series_id", sort=False):
        g = g.reset_index(drop=True)
        s = _spread_sd(g[qcols].to_numpy(), levels)
        means = np.column_stack(
            [
                tables[a].set_index(keys).loc[series_id].reindex(g["origin"])[qcols[median]]
                for a in mean_agents
            ]
        )
        F = np.column_stack([np.ones(len(g)), means / s[:, None]])  # standardised regressors
        y = g["y_true"].to_numpy() / s
        origins = g["origin"].to_numpy()
        known_at = origins + np.timedelta64(7 * horizon, "D")

        p = F.shape[1]
        m = np.r_[0.0, np.full(p - 1, 1.0 / (p - 1))]
        C = np.diag(np.r_[0.1, np.full(p - 1, 0.25)])
        n, S = 5.0, 1.0
        out = np.empty((len(g), len(levels)))
        k = 0
        for i in range(len(g)):
            while k < i and known_at[k] <= origins[i]:
                if not np.isnan(y[k]):
                    R = C / delta
                    Q = F[k] @ R @ F[k] + S
                    e = y[k] - F[k] @ m
                    A = R @ F[k] / Q
                    n_new = beta * n + 1
                    S_new = S + S / n_new * (e**2 / Q - 1)
                    m = m + A * e
                    C = S_new / S * (R - np.outer(A, A) * Q)
                    n, S = n_new, S_new
                k += 1
            R = C / delta
            loc = F[i] @ m
            scale = np.sqrt(F[i] @ R @ F[i] + S)
            out[i] = s[i] * (loc + scale * student_t.ppf(levels, df=n))

        frame = pd.concat([g.drop(columns=qcols), pd.DataFrame(out, columns=qcols)], axis=1)
        frame["model"] = name
        frames.append(frame[base.columns])
    return pd.concat(frames, ignore_index=True)


def quantile_average(tables: dict[str, pd.DataFrame], agents: list[str], name: str) -> pd.DataFrame:
    keys = ["series_id", "origin"]
    first = tables[agents[0]].sort_values(keys).reset_index(drop=True)
    qcols = [c for c in first.columns if c.startswith("q")]
    stacked = np.stack(
        [tables[a].set_index(keys).reindex(first.set_index(keys).index)[qcols] for a in agents]
    )
    out = pd.concat(
        [first.drop(columns=qcols), pd.DataFrame(stacked.mean(axis=0), columns=qcols)], axis=1
    )
    out["model"] = name
    return out[first.columns]
