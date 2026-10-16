"""M0: random-walk baseline.

Point forecast of zero return; the spread comes from the empirical
distribution of past h-week log returns up to the origin, re-centred so its
median is zero.
"""

from __future__ import annotations

import numpy as np

from undercurrent.models.base import Forecaster, ForecastInput


class RandomWalk(Forecaster):
    """No-change forecast with empirical h-week return quantiles."""

    def __init__(self, name: str = "m0_random_walk", min_history: int = 52):
        self.name = name
        self.min_history = min_history

    def predict(
        self, inputs: list[ForecastInput], horizon: int, quantile_levels: np.ndarray
    ) -> np.ndarray:
        out = np.empty((len(inputs), len(quantile_levels)))
        for i, inp in enumerate(inputs):
            log_price = np.log(inp.target.dropna().to_numpy())
            returns = log_price[horizon:] - log_price[:-horizon]
            if len(returns) < self.min_history:
                raise ValueError(
                    f"{inp.series_id} @ {inp.origin.date()}: {len(returns)} past returns, "
                    f"need {self.min_history}"
                )
            out[i] = np.quantile(returns - np.median(returns), quantile_levels)
        return out
