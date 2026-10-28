"""Forecast combinations (M4, M5): models whose inputs are other models' forecasts.

A combiner never sees prices. At each origin t it gets

* the agents' forecasts at t (quantiles, one row per agent), and
* the history of *resolved* forecasts: agent quantiles at earlier origins whose
  outcome ``log P[s+h] - log P[s]`` was already known at t (``s + h <= t``),
  with those outcomes.

The runner (:func:`undercurrent.backtest.runner.run_combination`) builds that
history, so the rule "combination weights are learned only from forecasts whose
outcomes are already known" is enforced in one place for every combiner.
"""

from __future__ import annotations

import itertools
from abc import ABC, abstractmethod
from dataclasses import dataclass

import numpy as np
import pandas as pd

from undercurrent.backtest.metrics import crps_from_quantiles
from undercurrent.models import quantiles


@dataclass(frozen=True)
class CombinationInput:
    """Everything a combiner may see at one origin of one series.

    Attributes
    ----------
    series_id : str
        Target series.
    origin : pd.Timestamp
        Forecast origin.
    current : np.ndarray
        Agent quantiles at ``origin``, shape ``(n_agents, n_levels)``.
    past : np.ndarray
        Agent quantiles at resolved earlier origins, shape ``(n_past, n_agents, n_levels)``,
        oldest first.
    past_outcomes : np.ndarray
        Realized log returns for ``past``, shape ``(n_past,)``.
    past_origins : pd.DatetimeIndex
        Origins of ``past``.
    origin_step : pd.Timedelta, optional
        Spacing of the origin grid, when it is even (set by the runner).
    """

    series_id: str
    origin: pd.Timestamp
    current: np.ndarray
    past: np.ndarray
    past_outcomes: np.ndarray
    past_origins: pd.DatetimeIndex
    origin_step: pd.Timedelta | None = None

    def __post_init__(self) -> None:
        if len(self.past_origins) and self.past_origins.max() >= self.origin:
            raise ValueError(f"combination history reaches origin {self.origin.date()}")
        if np.isnan(self.past_outcomes).any():
            raise ValueError("combination history holds unresolved outcomes")


class Combiner(ABC):
    """Base class for combination models."""

    #: Short id written to the forecast table, e.g. ``"m4_bps"``.
    name: str
    #: Names of the agent models, in the order of ``CombinationInput.current`` rows.
    agents: list[str]
    #: Whether the combiner needs evenly spaced origins with no gaps (checked by the runner).
    requires_even_spacing: bool = False

    @abstractmethod
    def combine(self, inp: CombinationInput, levels: np.ndarray) -> np.ndarray:
        """Return the combined quantiles on ``levels``, shape ``(n_levels,)``."""


def simplex_grid(n_agents: int, step: float) -> np.ndarray:
    """All weight vectors on the simplex whose entries are multiples of ``step``."""
    n = round(1 / step)
    if not np.isclose(n * step, 1.0):
        raise ValueError(f"step {step} must divide 1")
    rows = [c for c in itertools.product(range(n + 1), repeat=n_agents) if sum(c) == n]
    return np.array(rows, dtype=float) / n


class LinearPool(Combiner):
    """M5: linear pool whose weights minimize past CRPS (the simple learned weighting).

    The pool is a mixture of the agents' CDFs (:func:`undercurrent.models.quantiles.mixture`).
    At each origin the weights are the point on a simplex grid with the lowest mean
    CRPS over the resolved history (optionally only the latest ``window`` origins).
    With fewer than ``min_history`` resolved origins it uses equal weights.
    """

    def __init__(
        self,
        name: str = "m5_linear_pool",
        agents: list[str] | None = None,
        step: float = 0.05,
        window: int | None = None,
        min_history: int = 8,
    ):
        if not agents or len(agents) < 2:
            raise ValueError("a linear pool needs at least two agents")
        self.name = name
        self.agents = list(agents)
        self.window = window
        self.min_history = min_history
        self.grid = simplex_grid(len(self.agents), step)

    def weights(self, inp: CombinationInput, levels: np.ndarray) -> np.ndarray:
        """Pool weights learned from the resolved history only."""
        past, y = inp.past, inp.past_outcomes
        if self.window:
            past, y = past[-self.window :], y[-self.window :]
        if len(y) < self.min_history:
            return np.full(len(self.agents), 1 / len(self.agents))
        loss = np.zeros(len(self.grid))
        for agent_q, outcome in zip(past, y, strict=True):
            pooled = quantiles.mixture(agent_q, self.grid, levels)
            loss += crps_from_quantiles(pooled, levels, np.full(len(self.grid), outcome))
        # Ties (e.g. identical agents) go to the first grid point, deterministically.
        return self.grid[int(np.argmin(loss))]

    def combine(self, inp: CombinationInput, levels: np.ndarray) -> np.ndarray:
        return quantiles.mixture(inp.current, self.weights(inp, levels), levels)
