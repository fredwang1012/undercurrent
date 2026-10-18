"""M0: random-walk baseline.

Point forecast of zero return; the spread comes from the empirical
distribution of past h-week log returns up to the origin, re-centred so its
median (default) or mean is zero. The frozen palm grid uses ``center="mean"``.
"""

from __future__ import annotations

from typing import Literal

import numpy as np

from undercurrent.models.base import Forecaster, ForecastInput


def random_walk_quantiles(
    log_price: np.ndarray, horizon: int, levels: np.ndarray, center: str = "median"
) -> np.ndarray:
    """Quantiles of past ``horizon``-step log returns, re-centred to zero median or mean.

    Uses only returns that end inside ``log_price`` (``s + horizon <= t``).
    """
    returns = log_price[horizon:] - log_price[:-horizon]
    if center == "median":
        location = np.median(returns)
    elif center == "mean":
        location = returns.mean()
    else:
        raise ValueError(f"center must be 'median' or 'mean', got {center!r}")
    return np.quantile(returns - location, levels)


class RandomWalk(Forecaster):
    """No-change forecast with empirical h-week return quantiles."""

    def __init__(
        self,
        name: str = "m0_random_walk",
        min_history: int = 52,
        center: Literal["median", "mean"] = "median",
    ):
        if center not in ("median", "mean"):
            raise ValueError(f"center must be 'median' or 'mean', got {center!r}")
        self.name = name
        self.center = center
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
            out[i] = random_walk_quantiles(log_price, horizon, quantile_levels, self.center)
        return out
