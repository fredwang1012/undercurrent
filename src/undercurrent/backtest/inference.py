"""Inference on score differences: moving-block bootstrap and effective sample size.

Per-forecast scores (CRPS, coverage, PIT) live in :mod:`undercurrent.backtest.metrics`.
"""

from __future__ import annotations

import numpy as np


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
