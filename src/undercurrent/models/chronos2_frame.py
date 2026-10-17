"""Chronos-2 on a long-format frame (``predict_df``), as used by the frozen palm grid.

Same pinned checkpoint as :class:`undercurrent.models.chronos2.Chronos2`, but with CPU
inference made deterministic (seeded, deterministic algorithms) and the log price as the
target. Chronos-2 forecasts the weekly log price ``horizon`` steps ahead; the return
quantiles are ``q(log P[t+h]) - log P[t]``. The grid's numbers were produced with this
class; folding it into ``Chronos2`` needs a numeric equivalence check first.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

QUANTILE_LEVELS = [i / 100 for i in range(1, 100)]
CHRONOS_MODEL = "amazon/chronos-2"
CHRONOS_REVISION = "29ec3766d36d6f73f0696f85560a422f50e8498c"


class Chronos2Frame:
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
