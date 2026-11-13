"""Random walk with GARCH(1,1) volatility (exploration model).

Zero-median forecast like the M0 random walk; the spread comes from a
GARCH(1,1) model of weekly log returns,

    r[t] = sigma[t] * z[t],    sigma2[t] = omega + alpha * r[t-1]^2 + beta * sigma2[t-1],

re-estimated at every origin by maximum likelihood (Student-t errors) on the
returns known at that origin. The h-week return is simulated h weeks forward,
so the spread drifts back toward the long-run level over the horizon instead
of staying at today's volatility. Innovations are either Student-t with the
fitted degrees of freedom (``innovations="t"``) or resampled from the fitted
model's own standardised residuals (``innovations="fhs"``, filtered historical
simulation), which keeps their skew.

The random draws are seeded by the origin date, so a forecast does not depend
on which other origins are in the same batch.
"""

from __future__ import annotations

from typing import Literal

import numpy as np
from scipy.optimize import minimize
from scipy.signal import lfilter
from scipy.special import gammaln

from undercurrent.models.base import Forecaster, ForecastInput

SCALE = 100.0  # fit on percent returns for better-conditioned optimisation


def garch_variance(r: np.ndarray, omega: float, alpha: float, beta: float, s0: float) -> np.ndarray:
    """Conditional variance path; ``sigma2[0] = s0``, later values from the recursion."""
    sigma2 = np.empty_like(r)
    sigma2[0] = s0
    # sigma2[t] - beta * sigma2[t-1] = omega + alpha * r[t-1]^2, a first-order linear filter
    sigma2[1:] = lfilter([1.0], [1.0, -beta], omega + alpha * r[:-1] ** 2, zi=[beta * s0])[0]
    return sigma2


def _neg_loglik(theta: np.ndarray, r: np.ndarray, s0: float) -> float:
    omega, alpha, beta, nu = theta
    sigma2 = garch_variance(r, omega, alpha, beta, s0)
    loglik = (
        gammaln((nu + 1) / 2)
        - gammaln(nu / 2)
        - 0.5 * np.log(np.pi * (nu - 2))
        - 0.5 * np.log(sigma2)
        - (nu + 1) / 2 * np.log1p(r**2 / (sigma2 * (nu - 2)))
    )
    return -float(loglik.sum())


def fit_garch_t(r: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Maximum-likelihood GARCH(1,1) with unit-variance Student-t errors.

    Returns ``(omega, alpha, beta, nu)`` and the conditional variance path.
    The starting variance is the sample variance of ``r`` (data up to the origin only).
    """
    s0 = float(np.var(r))
    result = minimize(
        _neg_loglik,
        x0=np.array([0.05 * s0, 0.08, 0.88, 8.0]),
        args=(r, s0),
        method="SLSQP",
        bounds=[(1e-6 * s0, 10 * s0), (0.0, 0.5), (0.0, 0.999), (2.1, 100.0)],
        constraints=[{"type": "ineq", "fun": lambda th: 0.999 - th[1] - th[2]}],
    )
    if not np.all(np.isfinite(result.x)):
        raise RuntimeError(f"GARCH fit failed: {result.message}")
    omega, alpha, beta, _ = result.x
    return result.x, garch_variance(r, omega, alpha, beta, s0)


class GarchRandomWalk(Forecaster):
    """No-change median, spread from a GARCH(1,1) simulated over the horizon."""

    def __init__(
        self,
        name: str = "garch_t",
        innovations: Literal["t", "fhs"] = "t",
        n_paths: int = 20000,
        min_history: int = 104,
    ):
        self.name = name
        self.innovations = innovations
        self.n_paths = n_paths
        self.min_history = min_history

    def predict(
        self, inputs: list[ForecastInput], horizon: int, quantile_levels: np.ndarray
    ) -> np.ndarray:
        out = np.empty((len(inputs), len(quantile_levels)))
        for i, inp in enumerate(inputs):
            r = np.diff(np.log(inp.target.dropna().to_numpy())) * SCALE
            if len(r) < self.min_history:
                raise ValueError(
                    f"{inp.series_id} @ {inp.origin.date()}: {len(r)} weekly returns, "
                    f"need {self.min_history}"
                )
            (omega, alpha, beta, nu), sigma2 = fit_garch_t(r)
            rng = np.random.default_rng(int(inp.origin.strftime("%Y%m%d")))
            residuals = r / np.sqrt(sigma2)

            s2 = np.full(self.n_paths, omega + alpha * r[-1] ** 2 + beta * sigma2[-1])
            total = np.zeros(self.n_paths)
            for _ in range(horizon):
                if self.innovations == "t":
                    z = rng.standard_t(nu, self.n_paths) * np.sqrt((nu - 2) / nu)
                else:
                    z = rng.choice(residuals, self.n_paths)
                step = np.sqrt(s2) * z
                total += step
                s2 = omega + alpha * step**2 + beta * s2
            out[i] = (np.quantile(total, quantile_levels) - np.median(total)) / SCALE
        return np.maximum.accumulate(out, axis=1)
