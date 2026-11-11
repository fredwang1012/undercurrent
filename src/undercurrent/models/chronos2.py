"""M1 / M2: Chronos-2, zero-shot, univariate or with past-only driver covariates.

Chronos-2 gets the weekly price history known at the origin and forecasts
price quantiles for the next ``horizon`` weeks. The quantiles at step
``horizon`` are mapped to log returns, ``log(q) - log(P[t])``; the map is
monotone, so price quantiles become return quantiles exactly.

With ``use_covariates=True`` (M2) the drivers in ``ForecastInput.covariates``
are passed as Chronos-2 ``past_covariates``: their history up to the origin
only, never future values (design doc, Section 3.3). Chronos-2 scales each
covariate within its own context window, so no external standardization is
needed and none can leak.

The checkpoint is pinned by Hugging Face commit ``revision`` (Data Notes 4.7):
a model name alone can silently point to updated weights.
"""

from __future__ import annotations

import os
from typing import Any, Literal

import numpy as np

from undercurrent.models.base import Forecaster, ForecastInput


def cap_torch_threads(torch: Any) -> int | None:
    """Set torch's intra-op threads to ``OMP_NUM_THREADS`` when it is set; return the cap.

    torch may start more threads than ``OMP_NUM_THREADS`` asks for, so the cap is applied
    explicitly (heavy CPU runs must stay at the cap).
    """
    value = os.environ.get("OMP_NUM_THREADS", "").strip()
    if not value.isdigit() or int(value) < 1:
        return None
    torch.set_num_threads(int(value))
    return int(value)


class Chronos2(Forecaster):
    """Chronos-2 on the target's own history, optionally with driver covariates."""

    def __init__(
        self,
        name: str = "m1_chronos2",
        model_id: str = "amazon/chronos-2",
        revision: str | None = None,
        device: str = "cuda",
        batch_size: int = 64,
        context_length: int | None = None,
        log_input: bool = False,
        use_covariates: bool = False,
        covariate_transform: Literal["log", "none"] | dict[str, str] = "log",
        seed: int | None = None,
        deterministic: bool = False,
    ):
        """Load the pipeline.

        Parameters
        ----------
        revision : str, optional
            Hugging Face commit hash. Leave unset only for exploration.
        context_length : int, optional
            Keep only the most recent weeks; default uses the full history.
        log_input : bool
            Feed log prices instead of prices (quantiles are mapped back either way).
        use_covariates : bool
            Pass ``ForecastInput.covariates`` as past-only covariates (M2).
        covariate_transform : {"log", "none"} or dict
            Feed drivers as log levels or raw levels. A dict maps each driver to "log" or
            "none" (e.g. "none" for an anomaly that can be negative, "log" for a price).
        seed : int, optional
            Seed torch before loading, for reproducible inference.
        deterministic : bool
            Require deterministic torch algorithms (frozen driver grid runs on CPU).
        """
        import torch
        from chronos import Chronos2Pipeline

        cap_torch_threads(torch)
        if seed is not None:
            torch.manual_seed(seed)
        if deterministic:
            torch.use_deterministic_algorithms(True)
        if device == "cuda" and not torch.cuda.is_available():
            device = "cpu"
        self.name = name
        self.batch_size = batch_size
        self.context_length = context_length
        self.log_input = log_input
        self.use_covariates = use_covariates
        self.covariate_transform = covariate_transform
        self.pipeline = Chronos2Pipeline.from_pretrained(
            model_id, revision=revision, device_map=device
        )

    def _transform_for(self, column: str) -> str:
        """Transform ("log" or "none") for one driver column."""
        transform = self.covariate_transform
        if not isinstance(transform, dict):
            return transform
        if column not in transform:
            raise KeyError(f"covariate_transform has no entry for driver {column!r}")
        return transform[column]

    def _context(self, inp: ForecastInput) -> np.ndarray | dict[str, Any]:
        """Build one Chronos-2 input: the target array, or a dict with covariates."""
        prices = inp.target.to_numpy(dtype=np.float64, copy=True)
        target = np.log(prices) if self.log_input else prices
        if self.context_length:
            target = target[-self.context_length :]
        if not self.use_covariates:
            return target

        if inp.covariates is None:
            raise ValueError(f"{self.name} needs drivers, but none were configured")
        past = {}
        for column in inp.covariates.columns:
            values = inp.covariates[column].to_numpy(dtype=np.float64, copy=True)
            if self._transform_for(column) == "log":
                with np.errstate(divide="ignore", invalid="ignore"):
                    values = np.log(values)
            if np.isinf(values).any():
                raise ValueError(
                    f"{self.name}: driver {column!r} has infinite values after the "
                    f"{self._transform_for(column)!r} transform at {inp.series_id} "
                    f"origin {inp.origin.date()} (log of 0?)"
                )
            past[column] = values[-len(target) :]
        return {"target": target, "past_covariates": past}

    def predict(
        self, inputs: list[ForecastInput], horizon: int, quantile_levels: np.ndarray
    ) -> np.ndarray:
        contexts = [self._context(inp) for inp in inputs]
        last_log_price = np.log([inp.target.iloc[-1] for inp in inputs])

        quantiles, _ = self.pipeline.predict_quantiles(
            contexts,
            prediction_length=horizon,
            quantile_levels=[float(level) for level in quantile_levels],
            batch_size=self.batch_size,
        )
        # One tensor per input, shape (n_variates=1, horizon, n_levels); keep step `horizon`.
        at_h = np.stack([q[0, horizon - 1, :].float().cpu().numpy() for q in quantiles])
        at_h = at_h.astype(np.float64)
        if not self.log_input:
            at_h = np.log(np.clip(at_h, 1e-9, None))
        returns = at_h - last_log_price[:, None]
        # Guard against tiny quantile crossings from interpolation.
        return np.maximum.accumulate(returns, axis=1)
