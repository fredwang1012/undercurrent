"""Random walk with time-varying volatility (exploration model).

Same zero-median forecast as the M0 random walk
(``undercurrent.models.random_walk``), but the spread follows recent
volatility instead of the whole history:

1. Weekly log returns up to the origin give an exponentially weighted
   volatility ``sigma[t]`` (half-life ``halflife`` weeks), known at week t.
2. The h-week spread at the origin is ``sigma[origin] * sqrt(h)``.
3. Shape: ``distribution="fhs"`` (filtered historical simulation) takes the
   quantiles of past h-week returns, each divided by the volatility known at
   its start; ``distribution="normal"`` uses a normal shape.

Only prices in ``ForecastInput.target`` (released by the origin) are used.
"""

from __future__ import annotations

from typing import Literal

import numpy as np
import pandas as pd
from scipy.stats import norm

from undercurrent.models.base import Forecaster, ForecastInput


class RandomWalkEWMA(Forecaster):
    """No-change median, spread scaled by exponentially weighted volatility."""

    def __init__(
        self,
        name: str = "random_walk_ewma",
        halflife: float = 26,
        distribution: Literal["fhs", "normal"] = "fhs",
        min_history: int = 52,
    ):
        self.name = name
        self.halflife = halflife
        self.distribution = distribution
        self.min_history = min_history

    def predict(
        self, inputs: list[ForecastInput], horizon: int, quantile_levels: np.ndarray
    ) -> np.ndarray:
        out = np.empty((len(inputs), len(quantile_levels)))
        for i, inp in enumerate(inputs):
            log_price = np.log(inp.target.dropna()).reset_index(drop=True)
            weekly_returns = log_price.diff()
            sigma = np.sqrt((weekly_returns**2).ewm(halflife=self.halflife, min_periods=26).mean())
            spread_now = sigma.iloc[-1] * np.sqrt(horizon)

            if self.distribution == "normal":
                out[i] = norm.ppf(quantile_levels) * spread_now
                continue

            # h-week return starting at week t, standardised by the volatility known at t
            h_returns = log_price.shift(-horizon) - log_price
            z = (h_returns / (sigma * np.sqrt(horizon))).dropna().to_numpy()
            if len(z) < self.min_history:
                raise ValueError(
                    f"{inp.series_id} @ {inp.origin.date()}: {len(z)} standardised returns, "
                    f"need {self.min_history}"
                )
            out[i] = np.quantile(z - np.median(z), quantile_levels) * spread_now
        return np.maximum.accumulate(out, axis=1)


def median_plus_spread(
    median_table: pd.DataFrame, spread_table: pd.DataFrame, name: str, quantile_cols: list[str]
) -> pd.DataFrame:
    """Combine one model's median with another model's spread, origin by origin.

    ``quantile = spread_q - spread_median + median_median``. Both inputs are
    forecasts made at the same origin, and nothing is fitted, so the
    combination uses no information beyond the origin.
    """
    keys = ["series_id", "origin"]
    med = median_table.set_index(keys)["q0.5"]
    spread = spread_table.set_index(keys)
    shift = med.reindex(spread.index).to_numpy() - spread["q0.5"].to_numpy()
    shifted = pd.DataFrame(
        spread[quantile_cols].to_numpy() + shift[:, None], index=spread.index, columns=quantile_cols
    )
    combined = pd.concat([spread.drop(columns=quantile_cols), shifted], axis=1)
    combined["model"] = name
    return combined.reset_index()[spread_table.columns]
