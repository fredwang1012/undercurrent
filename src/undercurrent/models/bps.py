"""M4: dynamic Bayesian Predictive Synthesis (McAlinn and West, 2019).

The decision maker treats each agent's forecast of the outcome as a latent
"agent state" ``x_jt`` drawn from that agent's forecast density ``h_jt``, and
learns how the outcome relates to those states with a dynamic linear model

    y_t   = theta_0t + sum_j theta_jt x_jt + nu_t,   nu_t ~ N(0, v_t)
    theta_t = theta_{t-1} + omega_t,                 omega_t ~ N(0, v_t W_t)

where ``W_t`` comes from a state discount factor ``beta`` and ``v_t`` evolves by
the standard beta-gamma volatility discount ``delta`` (West and Harrison, 1997).
The intercept absorbs the agents' joint bias, the coefficients their
miscalibration and dependence, and ``v_t`` the uncertainty they all miss.

Here "time" is the sequence of origins (evenly spaced, checked by the runner):
at origin t the history is every earlier origin whose outcome was known at t,
and the forecast is k steps ahead of the last of them, where k is the number of
origin steps between it and t (1 when the horizon is at most the origin step;
``ceil(h / step)`` when it is longer, in which case consecutive outcomes overlap
and the synthesis treats them as independent, an approximation).

Computation follows the paper's two-block Gibbs sampler:

1. latent states ``x_{1:T}`` given ``theta, v``: conditionally normal when each
   agent density is replaced by a normal with the same mean and variance
   (computed from its quantiles);
2. ``theta_{1:T}, v_{1:T}`` given ``x``: forward filtering, backward sampling.

Several short chains run side by side (vectorized), each started at the agent
means. The predictive draws ``x_{T+1}`` from the agents' actual quantile
forecasts, ``theta`` and ``v`` from their k-step evolution, and
then ``y_{T+1}``, so the synthesis keeps the agents' own tail shape.

Seeds depend only on the series and the origin date, so a forecast is a pure function of the
information available at its origin.
"""

from __future__ import annotations

import zlib

import numpy as np

from undercurrent.models import quantiles
from undercurrent.models.combination import CombinationInput, Combiner


class BPS(Combiner):
    """Dynamic BPS of two or more agents' quantile forecasts."""

    #: The DLM counts time in origin steps, so origins must be evenly spaced with no gaps.
    requires_even_spacing = True

    def __init__(
        self,
        name: str = "m4_bps",
        agents: list[str] | None = None,
        beta: float = 0.99,
        delta: float = 0.95,
        n0: float = 5.0,
        c0_intercept: float = 1.0,
        c0_weight: float = 1.0,
        chains: int = 40,
        burn: int = 60,
        keep: int = 10,
        draws_per_sample: int = 10,
        min_history: int = 8,
        seed: int = 0,
    ):
        """Set the synthesis priors and sampler size.

        Parameters
        ----------
        beta, delta : float
            State and volatility discount factors in (0, 1]; closer to 1 means
            slower-changing weights and volatility.
        n0 : float
            Prior degrees of freedom for the residual variance.
        c0_intercept : float
            Prior variance of the intercept, in units of the prior residual
            variance ``s0`` (so 1 means a bias as large as one residual sd).
        c0_weight : float
            Prior variance of each agent coefficient (prior mean ``1/J``).
        chains, burn, keep : int
            Parallel Gibbs chains, sweeps discarded per chain, sweeps kept per chain.
        draws_per_sample : int
            Predictive draws of ``(x, y)`` per kept posterior sample.
        min_history : int
            Below this many resolved origins, fall back to an equal-weight linear pool.
        """
        if not agents or len(agents) < 2:
            raise ValueError("BPS needs at least two agents")
        if not (0 < beta <= 1 and 0 < delta <= 1):
            raise ValueError("discount factors must lie in (0, 1]")
        self.name = name
        self.agents = list(agents)
        self.beta = beta
        self.delta = delta
        self.n0 = n0
        self.c0_intercept = c0_intercept
        self.c0_weight = c0_weight
        self.chains = chains
        self.burn = burn
        self.keep = keep
        self.draws_per_sample = draws_per_sample
        self.min_history = min_history
        self.seed = seed

    # ------------------------------------------------------------------ sampler

    def _prior(self, agent_var0: np.ndarray) -> tuple[np.ndarray, np.ndarray, float, float]:
        """Initial ``m0, C0, n0, s0``; ``s0`` is the agents' mean forecast variance at time 1."""
        n_agents = len(self.agents)
        s0 = float(np.mean(agent_var0))
        m0 = np.concatenate([[0.0], np.full(n_agents, 1 / n_agents)])
        c0 = np.diag([self.c0_intercept * s0, *([self.c0_weight] * n_agents)])
        return m0, c0, self.n0, s0

    def _forward_filter(self, y, x, m0, c0, n0, s0):
        """Discount DLM filter for every chain at once.

        ``x`` has shape ``(chains, T, J)``. Returns per-time filtered ``m``,
        ``C`` (scaled by ``s``), ``n``, ``d``, ``s``.
        """
        n_chains, n_time, n_agents = x.shape
        p = n_agents + 1
        F = np.concatenate([np.ones((n_chains, n_time, 1)), x], axis=2)
        m = np.broadcast_to(m0, (n_chains, p)).copy()
        C = np.broadcast_to(c0, (n_chains, p, p)).copy()
        n, s = n0, np.full(n_chains, s0)
        d = n * s
        ms = np.empty((n_time, n_chains, p))
        Cs = np.empty((n_time, n_chains, p, p))
        ns = np.empty(n_time)
        ds = np.empty((n_time, n_chains))
        ss = np.empty((n_time, n_chains))
        for t in range(n_time):
            f_t = F[:, t]
            R = C / self.beta
            RF = np.einsum("cij,cj->ci", R, f_t)
            q = np.einsum("ci,ci->c", f_t, RF) + s
            e = y[t] - np.einsum("ci,ci->c", f_t, m)
            A = RF / q[:, None]
            n_new = self.delta * n + 1
            d = self.delta * d + s * e**2 / q
            s_new = d / n_new
            m = m + A * e[:, None]
            C = (s_new / s)[:, None, None] * (R - np.einsum("ci,cj->cij", A, A) * q[:, None, None])
            C = (C + np.swapaxes(C, 1, 2)) / 2
            n, s = n_new, s_new
            ms[t], Cs[t], ns[t], ds[t], ss[t] = m, C, n, d, s
        return ms, Cs, ns, ds, ss

    def _mvn(self, rng, mean, cov):
        """One draw per chain from N(mean, cov), shapes ``(c, p)`` and ``(c, p, p)``."""
        p = mean.shape[-1]
        jitter = 1e-12 * np.eye(p)
        L = np.linalg.cholesky(cov + jitter)
        return mean + np.einsum("cij,cj->ci", L, rng.standard_normal(mean.shape))

    def _backward_sample(self, rng, ms, Cs, ns, ds, ss):
        """Draw ``theta_{1:T}`` and ``v_{1:T}`` given the filter output."""
        n_time, n_chains, p = ms.shape
        theta = np.empty((n_time, n_chains, p))
        v = np.empty((n_time, n_chains))
        phi = rng.gamma(ns[-1] / 2, 2 / ds[-1])
        v[-1] = 1 / phi
        theta[-1] = self._mvn(rng, ms[-1], Cs[-1] * (v[-1] / ss[-1])[:, None, None])
        for t in range(n_time - 2, -1, -1):
            phi = self.delta * phi + rng.gamma((1 - self.delta) * ns[t] / 2, 2 / ds[t])
            v[t] = 1 / phi
            mean = (1 - self.beta) * ms[t] + self.beta * theta[t + 1]
            cov = (1 - self.beta) * Cs[t] * (v[t] / ss[t])[:, None, None]
            theta[t] = self._mvn(rng, mean, cov)
        return theta, v

    def _sample_states(self, rng, y, theta, v, agent_mean, agent_var):
        """Draw latent agent states ``x_t`` given ``theta_t, v_t`` (normal agent densities)."""
        w = np.swapaxes(theta[:, :, 1:], 0, 1)  # (chains, T, J)
        resid = (y[None, :] - np.swapaxes(theta[:, :, 0], 0, 1)) / np.swapaxes(v, 0, 1)
        precision = np.einsum("ctj,ctk->ctjk", w, w) / np.swapaxes(v, 0, 1)[..., None, None]
        precision = precision + np.eye(w.shape[-1]) / agent_var[None, :, :, None]
        rhs = agent_mean[None] / agent_var[None] + w * resid[..., None]
        L = np.linalg.cholesky(precision)
        mean = np.linalg.solve(precision, rhs[..., None])[..., 0]
        z = rng.standard_normal(mean.shape)
        # x = mean + L^{-T} z has covariance precision^{-1}.
        noise = np.linalg.solve(np.swapaxes(L, -1, -2), z[..., None])[..., 0]
        return mean + noise

    # ------------------------------------------------------------------ public

    def combine(self, inp: CombinationInput, levels: np.ndarray) -> np.ndarray:
        n_agents = len(self.agents)
        if len(inp.past_outcomes) < self.min_history:
            return quantiles.mixture(inp.current, np.full(n_agents, 1 / n_agents), levels)

        series_key = zlib.crc32(inp.series_id.encode())
        rng = np.random.default_rng([self.seed, series_key, inp.origin.toordinal()])
        y = inp.past_outcomes.astype(float)
        agent_mean, agent_var = quantiles.moments(inp.past, levels)  # (T, J) each
        agent_var = np.maximum(agent_var, 1e-12)
        m0, c0, n0, s0 = self._prior(agent_var[0])

        x = np.broadcast_to(agent_mean, (self.chains, *agent_mean.shape)).copy()
        kept = []
        for sweep in range(self.burn + self.keep):
            filtered = self._forward_filter(y, x, m0, c0, n0, s0)
            theta, v = self._backward_sample(rng, *filtered)
            x = self._sample_states(rng, y, theta, v, agent_mean, agent_var)
            if sweep >= self.burn:
                # The final filter (given the latest x) defines the k-step predictive.
                ms, Cs, ns, ds, ss = self._forward_filter(y, x, m0, c0, n0, s0)
                kept.append((ms[-1], Cs[-1], ns[-1], ss[-1]))

        return self._predict(rng, kept, inp.current, levels, steps_ahead(inp))

    def _predict(self, rng, kept, current, levels, k=1):
        """Quantiles of the k-step synthesis from the kept posterior summaries.

        With discount evolution the state variance grows by ``W = C (1 - beta) / beta``
        per step, so ``R_k = C (1 + k (1 - beta) / beta)`` (``C / beta`` for k = 1), and
        the volatility's degrees of freedom shrink to ``delta^k n``.
        """
        n_draw = self.draws_per_sample
        samples = []
        for m, C, n, s in kept:
            n_chains = m.shape[0]
            u = rng.random((n_chains, n_draw, len(self.agents)))
            x_next = np.stack(
                [quantiles.sample(current[j], levels, u[..., j]) for j in range(len(self.agents))],
                axis=-1,
            )
            F = np.concatenate([np.ones((n_chains, n_draw, 1)), x_next], axis=2)
            R = C * (1 + k * (1 - self.beta) / self.beta)
            mean = np.einsum("cdi,ci->cd", F, m)
            scale2 = np.einsum("cdi,cij,cdj->cd", F, R, F) + s[:, None]
            dof = self.delta**k * n
            t_draw = rng.standard_t(dof, size=mean.shape)
            samples.append(mean + np.sqrt(scale2) * t_draw)
        draws = np.concatenate([d.ravel() for d in samples])
        return np.quantile(draws, levels)


def steps_ahead(inp: CombinationInput) -> int:
    """Origin steps from the last resolved origin to ``inp.origin`` (at least 1)."""
    past = inp.past_origins
    if len(past) == 0:
        return 1
    step = inp.origin_step
    if step is None:
        if len(past) < 2:
            raise ValueError("steps_ahead needs the origin step or two past origins")
        step = past[-1] - past[-2]
    return max(1, round((inp.origin - past[-1]) / step))
