"""Other foundation models' medians with the EWMA random-walk spread (exploration).

Checks whether the 13-week signal in Chronos-2's median is specific to
Chronos-2. TimesFM-2.5 (Google) and TiRex (NX-AI) get the weekly price history
known at the origin, zero-shot, univariate; their median price at step
``horizon`` becomes the forecast median (as a log return), and the spread is the
EWMA random walk's (:class:`random_walk_ewma.RandomWalkEWMA`), as in the
``chronos2_univariate_median_ewma_spread`` combination. Both models only output
deciles, so their own spreads are not used.

The packages are installed into ``explore/.packages`` only (``--no-deps``; the
project environment already has torch, numpy, huggingface_hub, safetensors and
scikit-learn), so the project environment is untouched::

    pip install --no-deps --target explore/.packages timesfm==3.0.2 tirex-ts==1.4.2

Checkpoints are pinned by Hugging Face commit.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Literal

import numpy as np
from random_walk_ewma import RandomWalkEWMA

from undercurrent.models.base import Forecaster, ForecastInput

PACKAGES = Path(__file__).resolve().parents[1] / ".packages"
CHECKPOINTS = {
    "timesfm": ("google/timesfm-2.5-200m-pytorch", "1d952420fba87f3c6dee4f240de0f1a0fbc790e3"),
    "tirex": ("NX-AI/TiRex", "63c740922493f5fbe60b277609ec62babfba2762"),
}


class FoundationMedianEWMA(Forecaster):
    """Median from TimesFM-2.5 or TiRex, spread from the EWMA random walk."""

    def __init__(
        self,
        name: str,
        backend: Literal["timesfm", "tirex"],
        halflife: float = 26,
        batch_size: int = 64,
    ):
        if str(PACKAGES) not in sys.path:
            sys.path.insert(0, str(PACKAGES))
        self.name = name
        self.backend = backend
        self.batch_size = batch_size
        self.spread_model = RandomWalkEWMA(halflife=halflife)
        model_id, revision = CHECKPOINTS[backend]
        if backend == "timesfm":
            import timesfm

            self.model = timesfm.TimesFM_2p5_200M_torch.from_pretrained(model_id, revision=revision)
            self.model.compile(
                timesfm.ForecastConfig(
                    max_context=1024,
                    max_horizon=256,
                    normalize_inputs=True,
                    use_continuous_quantile_head=True,
                    fix_quantile_crossing=True,
                    per_core_batch_size=batch_size,
                )
            )
        else:
            from tirex import load_model

            self.model = load_model(
                model_id, device="cpu", backend="torch", hf_kwargs={"revision": revision}
            )

    def _median_prices(self, contexts: list[np.ndarray], horizon: int) -> np.ndarray:
        if self.backend == "timesfm":
            _, quantiles = self.model.forecast(horizon=horizon, inputs=contexts)
            return quantiles[:, horizon - 1, 5]  # index 0 is the mean, 1-9 the deciles
        quantiles, _ = self.model.forecast(
            context=contexts,
            prediction_length=horizon,
            output_type="numpy",
            batch_size=self.batch_size,
        )
        return quantiles[:, horizon - 1, 4]  # deciles 0.1 ... 0.9

    def predict(
        self, inputs: list[ForecastInput], horizon: int, quantile_levels: np.ndarray
    ) -> np.ndarray:
        spread = self.spread_model.predict(inputs, horizon, quantile_levels)
        median_col = np.flatnonzero(np.isclose(quantile_levels, 0.5))[0]
        contexts = [inp.target.dropna().to_numpy(dtype=np.float64) for inp in inputs]
        last = np.log([c[-1] for c in contexts])
        mu = np.log(np.clip(self._median_prices(contexts, horizon), 1e-9, None)) - last
        return spread - spread[:, [median_col]] + mu[:, None]
