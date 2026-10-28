"""M3: hierarchical Bayesian driver model on lagged drivers.

For every target i and week s, the outcome is the h-week log return
``y_is = log P_i[s+h] - log P_i[s]`` and the predictors are the drivers' own
recent moves, all as known at week s (the weekly as-of values):

* ``log_change``: ``log D[s] - log D[s-h]`` (prices, ratios, indices),
* ``change``: ``D[s] - D[s-h]``,
* ``level``: ``D[s]`` (e.g. the Nino 3.4 anomaly),
* ``log_level``: ``log D[s]`` (e.g. the POGO price ratio),

optionally plus the target's own past return. The regression is

    y_is = alpha_i + x_is' beta_i + e_is,      e_is ~ N(0, sigma_i^2)
    beta_i ~ N(mu, diag(tau^2)),   mu ~ N(0, prior_mu_sd^2 I),
    tau_k^2 ~ InvGamma(tau_a, tau_b),   sigma_i^2 ~ InvGamma(sigma_a, sigma_b),

so each commodity has its own driver coefficients, pulled toward a shared
mean: commodities that share a driver lend each other strength, and weak
drivers are shrunk toward zero. With one target it is a Bayesian regression
with a learned shrinkage prior.

Information set at origin t: only weeks s with ``s + h <= t`` are training
rows (their outcome is known at t), every predictor is a weekly as-of value,
and the standardization uses training rows only. Rows are taken every
``stride`` weeks back from the latest resolved week (default ``min(h, 4)``):
for h <= 4 the outcomes do not overlap, so the posterior is not overconfident;
for longer horizons they overlap by ``h - 4`` weeks, a trade for enough rows.

Fitted by Gibbs sampling at each origin, all targets at that origin together.
The seed depends only on the origin date.
"""

from __future__ import annotations

from collections import defaultdict
from typing import Literal

import numpy as np
import pandas as pd

from undercurrent.data.weekly import weekly_calendar
from undercurrent.models.base import Forecaster, ForecastInput

Feature = Literal["log_change", "change", "level", "log_level"]


def driver_features(
    inp: ForecastInput,
    horizon: int,
    features: Feature | dict[str, Feature],
    own_lag: bool,
) -> pd.DataFrame:
    """Predictors at every week of ``inp``'s history, on a gap-free Friday calendar."""
    weeks = weekly_calendar(inp.target.index.min(), inp.origin)
    cols = {}
    if inp.covariates is not None:
        cov = inp.covariates.reindex(weeks)
        for name in cov.columns:
            kind = features if isinstance(features, str) else features.get(name)
            if kind is None:
                raise KeyError(f"no feature type for driver {name!r}")
            values = cov[name].astype(float)
            if kind == "log_change":
                values = np.log(values)
                cols[name] = values - values.shift(horizon)
            elif kind == "change":
                cols[name] = values - values.shift(horizon)
            elif kind == "level":
                cols[name] = values
            elif kind == "log_level":
                cols[name] = np.log(values)
            else:
                raise ValueError(f"unknown feature type {kind!r} for {name!r}")
    if own_lag:
        log_p = np.log(inp.target.reindex(weeks).astype(float))
        cols["own_return"] = log_p - log_p.shift(horizon)
    if not cols:
        raise ValueError(f"{inp.series_id}: the driver model needs drivers or own_lag=True")
    return pd.DataFrame(cols, index=weeks)


def training_rows(
    inp: ForecastInput, x: pd.DataFrame, horizon: int, stride: int
) -> tuple[np.ndarray, np.ndarray]:
    """Resolved ``(X, y)`` pairs at ``inp.origin``: weeks s with ``s + h <= origin``."""
    log_p = np.log(inp.target.reindex(x.index).astype(float))
    y = (log_p.shift(-horizon) - log_p).to_numpy()
    resolved = np.flatnonzero(~np.isnan(y))
    if resolved.size == 0:
        return np.empty((0, x.shape[1])), np.empty(0)
    last = resolved.max()
    rows = np.arange(last, -1, -stride)[::-1]
    X = x.to_numpy()[rows]
    y = y[rows]
    ok = ~np.isnan(y) & ~np.isnan(X).any(axis=1)
    return X[ok], y[ok]


class DriverModel(Forecaster):
    """Hierarchical Bayesian regression of h-week returns on lagged driver moves."""

    def __init__(
        self,
        name: str = "m3_driver",
        features: Feature | dict[str, Feature] = "log_change",
        own_lag: bool = False,
        stride: int | None = None,
        min_train: int = 40,
        prior_mu_sd: float = 0.5,
        tau_a: float = 2.0,
        tau_b: float = 0.02,
        sigma_a: float = 2.0,
        sigma_b: float = 1.0,
        alpha_sd: float = 1.0,
        n_iter: int = 1500,
        burn: int = 500,
        draws_per_sample: int = 4,
        seed: int = 0,
    ):
        """Set the feature map, priors (on standardized data) and sampler size.

        Parameters
        ----------
        features : str or dict
            Feature type for every driver, or a map from driver to type.
        own_lag : bool
            Also use the target's own past h-week return.
        stride : int, optional
            Weeks between training rows; defaults to ``min(horizon, 4)``.
        min_train : int
            Fewest training rows a target needs at an origin.
        prior_mu_sd, tau_a, tau_b, sigma_a, sigma_b, alpha_sd : float
            Priors for standardized predictors and outcome (see module docstring).
            ``tau_b / (tau_a - 1)`` is the prior mean of each ``tau_k^2``.
        n_iter, burn, draws_per_sample : int
            Gibbs sweeps, sweeps discarded, predictive draws per kept sweep.
        """
        self.name = name
        self.features = features
        self.own_lag = own_lag
        self.stride = stride
        self.min_train = min_train
        self.prior_mu_sd = prior_mu_sd
        self.tau_a, self.tau_b = tau_a, tau_b
        self.sigma_a, self.sigma_b = sigma_a, sigma_b
        self.alpha_sd = alpha_sd
        self.n_iter = n_iter
        self.burn = burn
        self.draws_per_sample = draws_per_sample
        self.seed = seed

    def predict(
        self, inputs: list[ForecastInput], horizon: int, quantile_levels: np.ndarray
    ) -> np.ndarray:
        out = np.empty((len(inputs), len(quantile_levels)))
        by_origin: dict[pd.Timestamp, list[int]] = defaultdict(list)
        for i, inp in enumerate(inputs):
            by_origin[inp.origin].append(i)
        for origin, idx in by_origin.items():
            group = [inputs[i] for i in idx]
            out[idx] = self._fit_predict(group, origin, horizon, quantile_levels)
        return out

    def _fit_predict(
        self,
        group: list[ForecastInput],
        origin: pd.Timestamp,
        horizon: int,
        levels: np.ndarray,
    ) -> np.ndarray:
        """Fit all targets at one origin jointly and return their forecast quantiles."""
        stride = self.stride or min(horizon, 4)
        data = []
        names = None
        for inp in group:
            x = driver_features(inp, horizon, self.features, self.own_lag)
            if names is None:
                names = list(x.columns)
            elif list(x.columns) != names:
                raise ValueError("every target must have the same drivers to share a prior")
            X, y = training_rows(inp, x, horizon, stride)
            if len(y) < self.min_train:
                raise ValueError(
                    f"{inp.series_id} @ {origin.date()}: {len(y)} training rows, "
                    f"need {self.min_train}"
                )
            # Standardize with training rows only.
            x_mean, x_sd = X.mean(axis=0), X.std(axis=0)
            x_sd = np.where(x_sd > 0, x_sd, 1.0)
            y_sd = y.std() if y.std() > 0 else 1.0
            now = x.iloc[-1].to_numpy(dtype=float)
            # A driver not yet released at the origin enters at its training mean.
            now = np.where(np.isnan(now), x_mean, now)
            data.append(
                {
                    "Z": np.column_stack([np.ones(len(y)), (X - x_mean) / x_sd]),
                    "y": y / y_sd,
                    "z_now": np.concatenate([[1.0], (now - x_mean) / x_sd]),
                    "y_sd": y_sd,
                }
            )

        rng = np.random.default_rng([self.seed, origin.toordinal()])
        draws = self._gibbs(rng, data)
        return np.stack([np.quantile(d, levels) for d in draws])

    def _gibbs(self, rng: np.random.Generator, data: list[dict]) -> list[np.ndarray]:
        """Posterior predictive draws (in return units) for every target in ``data``."""
        n_series = len(data)
        n_coef = data[0]["Z"].shape[1]
        k = n_coef - 1
        mu = np.zeros(k)
        tau2 = np.full(k, self.tau_b / max(self.tau_a - 1, 1e-6))
        sigma2 = np.ones(n_series)
        coef = np.zeros((n_series, n_coef))
        ZtZ = [d["Z"].T @ d["Z"] for d in data]
        Zty = [d["Z"].T @ d["y"] for d in data]
        out = [[] for _ in range(n_series)]

        for sweep in range(self.n_iter):
            prior_mean = np.concatenate([[0.0], mu])
            prior_prec = np.diag(np.concatenate([[1 / self.alpha_sd**2], 1 / tau2]))
            for i, d in enumerate(data):
                prec = ZtZ[i] / sigma2[i] + prior_prec
                rhs = Zty[i] / sigma2[i] + prior_prec @ prior_mean
                L = np.linalg.cholesky(prec)
                mean = np.linalg.solve(prec, rhs)
                coef[i] = mean + np.linalg.solve(L.T, rng.standard_normal(n_coef))
                resid = d["y"] - d["Z"] @ coef[i]
                shape = self.sigma_a + len(resid) / 2
                rate = self.sigma_b + resid @ resid / 2
                sigma2[i] = 1 / rng.gamma(shape, 1 / rate)

            beta = coef[:, 1:]
            mu_prec = n_series / tau2 + 1 / self.prior_mu_sd**2
            mu_mean = (beta.sum(axis=0) / tau2) / mu_prec
            mu = mu_mean + rng.standard_normal(k) / np.sqrt(mu_prec)
            dev2 = ((beta - mu) ** 2).sum(axis=0)
            tau2 = 1 / rng.gamma(self.tau_a + n_series / 2, 1 / (self.tau_b + dev2 / 2))

            if sweep >= self.burn:
                for i, d in enumerate(data):
                    noise = rng.standard_normal(self.draws_per_sample) * np.sqrt(sigma2[i])
                    out[i].append((d["z_now"] @ coef[i] + noise) * d["y_sd"])
        return [np.concatenate(o) for o in out]
