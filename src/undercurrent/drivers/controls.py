"""Negative-control transforms, applied to raw tables before release-date alignment.

Only the ``value`` column is changed; ``observation_date`` and ``release_date`` stay put,
so the information-set logic is identical to the real driver.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    import pandas as pd


def block_permute(table: pd.DataFrame, block_len: int, seed: int) -> pd.DataFrame:
    """Shuffle contiguous blocks of ``block_len`` observations (keeps within-block autocorr)."""
    out = table.sort_values("observation_date").reset_index(drop=True).copy()
    values = out["value"].to_numpy()
    n_blocks = int(np.ceil(len(values) / block_len))
    blocks = [values[i * block_len : (i + 1) * block_len] for i in range(n_blocks)]
    order = np.random.default_rng(seed).permutation(n_blocks)
    out["value"] = np.concatenate([blocks[i] for i in order])[: len(values)]
    return out


def circular_shift(table: pd.DataFrame, shift: int) -> pd.DataFrame:
    """Roll values by ``shift`` observations (wrapping around the sample)."""
    out = table.sort_values("observation_date").reset_index(drop=True).copy()
    out["value"] = np.roll(out["value"].to_numpy(), shift)
    return out


def irrelevant_series(template: pd.DataFrame, seed: int, scale: float = 0.01) -> pd.DataFrame:
    """A seeded Gaussian random walk (in levels, positive) on the template's dates."""
    out = template.sort_values("observation_date").reset_index(drop=True).copy()
    steps = np.random.default_rng(seed).normal(0.0, scale, len(out))
    out["value"] = np.exp(np.cumsum(steps))
    return out


def as_long(table: pd.DataFrame) -> pd.DataFrame:
    """Return only the long-schema columns (drop flag columns)."""
    return table[["series_id", "observation_date", "value", "release_date"]].copy()
