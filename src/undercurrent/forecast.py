"""Forecasters: M0 random walk and Chronos-2 (M1 univariate, M2 with past-only covariates).

All models forecast the 4-week log return at 99 quantile levels. Chronos-2 forecasts the
weekly log price 4 steps ahead; the return quantiles are ``q(log P[t+4]) - log P[t]``.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

QUANTILE_LEVELS = [i / 100 for i in range(1, 100)]
CHRONOS_MODEL = "amazon/chronos-2"
CHRONOS_REVISION = "29ec3766d36d6f73f0696f85560a422f50e8498c"


def random_walk_quantiles(frame: pd.DataFrame, horizon: int, levels=QUANTILE_LEVELS) -> np.ndarray:
    """M0: zero-drift random walk, spread from past realised h-step log returns.

    Uses only returns whose end point is inside the context (``log P[s+h] - log P[s]`` with
    ``s + h <= t``), demeaned so the median forecast is no change.
    """
    y = frame["target"].to_numpy()
    past = y[horizon:] - y[:-horizon]
    past = past - past.mean()
    return np.quantile(past, levels)


class Chronos2:
    """Thin wrapper around a pinned Chronos-2 pipeline with deterministic CPU inference."""

    def __init__(self, device: str = "cpu"):
        import torch
        from chronos import Chronos2Pipeline

        torch.manual_seed(0)
        torch.use_deterministic_algorithms(True)
        self.pipeline = Chronos2Pipeline.from_pretrained(
            CHRONOS_MODEL, revision=CHRONOS_REVISION, device_map=device
        )

    def return_quantiles(
        self, frame: pd.DataFrame, covariates: list[str], horizon: int, levels=QUANTILE_LEVELS
    ) -> np.ndarray:
        """Quantiles of the ``horizon``-step log return for the last row of ``frame``."""
        cols = ["id", "timestamp", "target", *covariates]
        pred = self.pipeline.predict_df(
            frame[cols],
            future_df=None,
            prediction_length=horizon,
            quantile_levels=list(levels),
            id_column="id",
            timestamp_column="timestamp",
            target="target",
        )
        last = pred.sort_values("timestamp").iloc[-1]
        q = np.array([last[str(lv)] for lv in levels], dtype=float)
        return np.sort(q) - float(frame["target"].iloc[-1])
