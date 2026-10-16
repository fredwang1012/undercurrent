"""Scoring: CRPS from quantiles, coverage, PIT, moving-block bootstrap, effective n."""

from __future__ import annotations

import numpy as np


def crps_from_quantiles(levels, quantiles, y) -> float:
    """CRPS approximated by twice the mean pinball loss over the quantile levels."""
    tau = np.asarray(levels, dtype=float)
    q = np.asarray(quantiles, dtype=float)
    diff = y - q
    pinball = np.maximum(tau * diff, (tau - 1) * diff)
    return float(2.0 * pinball.mean())


def interval_hit(levels, quantiles, y, coverage: float) -> bool:
    """Whether ``y`` lies in the central interval with nominal ``coverage``."""
    lo, hi = (1 - coverage) / 2, 1 - (1 - coverage) / 2
    levels = np.round(np.asarray(levels, dtype=float), 6)
    q_lo = quantiles[int(np.where(levels == round(lo, 6))[0][0])]
    q_hi = quantiles[int(np.where(levels == round(hi, 6))[0][0])]
    return bool(q_lo <= y <= q_hi)


def pit(levels, quantiles, y) -> float:
    """PIT value by linear interpolation of the quantile function (0/1 beyond the ends)."""
    q = np.asarray(quantiles, dtype=float)
    tau = np.asarray(levels, dtype=float)
    if y <= q[0]:
        return float(tau[0] * (y >= q[0]))
    if y >= q[-1]:
        return 1.0
    return float(np.interp(y, q, tau))


def moving_block_bootstrap(
    diff, block: int = 4, n_boot: int = 5000, seed: int = 20261016
) -> tuple[float, float, float]:
    """Mean of ``diff`` and a 95% moving-block bootstrap CI."""
    d = np.asarray(diff, dtype=float)
    n = len(d)
    rng = np.random.default_rng(seed)
    n_blocks = int(np.ceil(n / block))
    starts = rng.integers(0, n - block + 1, size=(n_boot, n_blocks))
    idx = (starts[:, :, None] + np.arange(block)[None, None, :]).reshape(n_boot, -1)[:, :n]
    means = d[idx].mean(axis=1)
    lo, hi = np.quantile(means, [0.025, 0.975])
    return float(d.mean()), float(lo), float(hi)


def effective_n(diff) -> float:
    """Effective sample size under AR(1): ``n (1 - rho) / (1 + rho)``, rho clipped at 0."""
    d = np.asarray(diff, dtype=float)
    d = d - d.mean()
    rho = float(np.dot(d[1:], d[:-1]) / np.dot(d, d)) if np.dot(d, d) > 0 else 0.0
    rho = max(rho, 0.0)
    return len(d) * (1 - rho) / (1 + rho)
