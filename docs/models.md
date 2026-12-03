# Models M3, M4 and M5 (Path B)

Path B of the study: a separate driver model (M3) combined with Chronos-2 (M1) by Bayesian Predictive Synthesis (M4), with a learned linear pool (M5) as the simple combination baseline. The primary comparison is **M4 vs M2** (Chronos-2 with the same drivers as native covariates).

| Model | Config `type` | Code | What it is |
|---|---|---|---|
| M3 | `driver_model` | `models/driver_model.py` | Hierarchical Bayesian regression of the h-week return on lagged driver moves |
| M4 | `bps` | `models/bps.py` | Dynamic BPS of two or more agents (McAlinn and West, 2019) |
| M5 | `linear_pool` | `models/combination.py` | Mixture of the agents' CDFs, weights chosen by past CRPS |

All three return the same 99 quantiles of `log P[t+h] - log P[t]` as M0–M2, so the scores (CRPS, PIT, 80/90% coverage) are comparable.

## Run

`horizon:` takes one value or a list (`[4, 1, 8, 13]`); every model runs at every horizon on the same origins, and combinations combine each horizon separately.

```bash
python -m undercurrent.backtest.run --config configs/poc_bps.yaml       # soybean + palm, Brent
python -m undercurrent.backtest.run --config configs/poc_bps_palm.yaml  # palm, Brent + POGO
python -m undercurrent.backtest.evaluate --run poc_bps                  # reports/poc_bps_evaluation.md
```

The driver shortlist (`decision: keep` in `configs/driver_shortlist.yaml`) has two configs: `shortlist_bps.yaml` (M0-M5 with every shortlist driver, horizons 1, 2, 4, 8 and 13 weeks) and `shortlist_chronos_each.yaml` (M0, M1 and Chronos-2 with each driver alone). Driver pruning reads origins up to 2020-12-31 only (`--period validation`); the final driver set is reported on origins from 2021-01-01 only (`--period test`). The period is applied before every table, bootstrap and figure, and is added to the file names. Run notes (thread cap, resuming a stopped run from its checkpoints, timings, running on a GPU machine): [`docs/run_backtests.md`](run_backtests.md).

```bash
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4   # CPU: cap the threads
python -m undercurrent.backtest.run --config configs/shortlist_bps.yaml
python -m undercurrent.backtest.run --config configs/shortlist_chronos_each.yaml
python -m undercurrent.backtest.evaluate --run shortlist_bps --period validation
python -m undercurrent.backtest.evaluate --run shortlist_chronos_each --period validation --fans-from shortlist_bps   # pruning
python -m undercurrent.backtest.evaluate --run shortlist_bps --period test   # reports/shortlist_bps_evaluation_test.md
```

`poc_bps.yaml` uses `palm_oil_usd` (build it first: `python -m undercurrent.data.palm_oil_usd.prepare_palm_oil_usd`, after `palm_oil` and `usdmyr_bnm`).

The evaluation report gives every number with a 95% confidence interval (moving-block bootstrap over origins, block 4, seed 20261016 as in the frozen design; `all` rows average the two oils at each origin and resample them together). It lists: a headline table at h = 4 (CRPS and 90% coverage per model, ready for the README); per series and horizon, CRPS, 80/90% coverage and PIT tail shares; the primary verdict (M4 vs M2 at h = 4) in its own table; paired CRPS differences, absolute and relative, for M4 vs M2 at every horizon, M4 vs M1, M4 vs M5, M2 vs M1, M1 vs M0 and M3 vs M0, with AR(1) effective sample sizes; paired coverage differences for the same pairs (does one model's interval hold the outcome more often, on the same origins); and CRPS by regime (calm 2018–19, volatile 2020–22, recent 2023–; origins assigned by date) and after the Chronos-2 release (2025-10-20, and 2025-10-30 as an alternative cutoff). Fewer than 8 origins give no interval and no verdict. It also ranks the models by mean CRPS per series and horizon, with each model's paired CRPS difference against M1 (Chronos-2 alone) and a verdict, summarizes M1's rank, and gives the mean width of the 80% and 90% intervals by horizon. The markdown holds aggregate scores only, never prices. The forecast figures it writes to `reports/figures/<run>/` (M1 at h = 1, 4 and 13 per series, and M1, M2 and M4 overlaid at h = 4) show h-week log returns only; `--price-figures` also draws price-level copies into the git-ignored `reports/figures/local/`, and `--no-figures` skips them.

Combinations are listed after their agents in `models:` and name them with `agents:`. The runner runs the ordinary models first, then each combination on their forecast table (`run_combination` in `backtest/runner.py`). Rough CPU cost beyond Chronos-2: M3 about 10 s per target, M4 about 50 s per target, M5 a few seconds.

## The point-in-time rule for combinations

At origin t a combiner gets the agents' forecasts at t, and for every earlier origin s with **s + h weeks ≤ t** (h the horizon), the agents' forecasts at s and the realized outcome. The outcome of s is the as-of price on Friday s + h, which is public by then. `run_combination` builds this history in one place, so M4 and M5 cannot see an unresolved outcome; `CombinationInput` also refuses a history that reaches the origin or holds a missing outcome. With h = 4 and origins every 4 weeks, the history at t is every earlier origin.

M4 also needs evenly spaced origins with no gaps (the runner checks): its DLM counts time in origin steps. It forecasts k steps ahead of the last resolved origin: k = 1 when the horizon is at most the origin step, `ceil(h / step)` when it is longer. For h > step consecutive outcomes overlap and the synthesis treats them as independent, an approximation that makes it somewhat overconfident about its own weights at long horizons.

The 26 warm-up origins are therefore the combinations' first training set: at the first scored origin M4 and M5 learn from 26 resolved forecasts for h ≤ 4 (25 at h = 8, 23 at h = 13). Below `min_history` resolved origins (default 8) both use an equal-weight linear pool.

`tests/test_combination.py` checks this with the future-data invariance test: replacing every price released after a cutoff (which changes later outcomes and later agent forecasts) leaves every M3, M4 and M5 forecast at or before the cutoff bit-identical.

## M3: hierarchical driver model

For target i and week s, with drivers known at s (weekly as-of values):

```
y_is = alpha_i + x_is' beta_i + e_is,          e_is ~ N(0, sigma_i^2)
beta_i ~ N(mu, diag(tau^2)),  mu ~ N(0, 0.5^2 I),  tau_k^2 ~ InvGamma(2, 0.02),  sigma_i^2 ~ InvGamma(2, 1)
```

- **Predictors** (`features`): `log_change` = `log D[s] - log D[s-h]` (the driver's move over the same h weeks as the forecast), `change`, `level`, or `log_level`, per driver. `own_lag: true` adds the target's own past h-week return (off by default, so M3 is a pure driver model).
- **Training rows** at origin t: weeks s with s + h ≤ t, every `min(h, 4)` weeks back from the latest resolved week. For h ≤ 4 the outcomes do not overlap, so the posterior is not overconfident; at longer horizons they overlap, a trade for enough rows. Rows with a missing driver are dropped; a driver not yet released at the origin enters at its training mean.
- **Standardization** of predictors and outcome uses the training rows only; priors are on that standardized scale.
- **Hierarchy.** All targets at an origin are fit together, each with its own coefficients pulled toward a shared mean `mu`. A driver that moves both oils lends strength across them; weak drivers shrink toward zero. With one target it is a Bayesian regression with a learned shrinkage prior. This needs every target to have the same drivers, and a target with fewer than `min_train` training rows at any origin stops the run with an error (start the origins later or lower `min_train`).
- **Fit.** Gibbs sampling, 1,500 sweeps (500 burn-in), 4 predictive draws per kept sweep. Seeded by the origin date.

## M4: dynamic BPS

Each agent's forecast of the outcome is a latent state `x_jt` drawn from that agent's forecast density. The synthesis is a dynamic linear model in those states:

```
y_t     = theta_0t + sum_j theta_jt x_jt + nu_t,   nu_t ~ N(0, v_t)
theta_t = theta_{t-1} + omega_t                    (state discount beta = 0.99)
v_t     = v_{t-1} * delta / gamma_t                (volatility discount delta = 0.95)
theta_0 | v_0 ~ N(m0, C0 v0/s0),  m0 = (0, 1/J, ..., 1/J),  1/v0 ~ Gamma(n0/2, n0 s0/2),  n0 = 5
```

`s0` is the agents' mean forecast variance at the first resolved origin (agent information only, no outcomes), `C0 = diag(s0, 1, ..., 1)`. Time is the sequence of resolved origins.

- The intercept learns the agents' joint bias, the coefficients their miscalibration and overlap, `v_t` the uncertainty they all miss. This is where BPS can fix Chronos-2's overconfidence (90% coverage of 0.80–0.84 in the 2026-10-15 results), which a linear pool cannot.
- **Sampler.** The paper's two-block Gibbs sampler: latent states given `(theta, v)` (conditionally normal when each agent density is replaced by a normal with its mean and variance, computed exactly from its quantiles), then `(theta, v)` given the states by forward filtering, backward sampling. 40 short chains run vectorized from the agent means: 60 burn-in and 10 kept sweeps each.
- **Predictive.** For each kept sample, `x_{T+1}` is drawn from the agents' actual quantile forecasts (not the normal approximation), then `y_{T+1}` from the one-step Student-t predictive. 4,000 draws give the 99 quantiles. Seeds depend on the series and the origin date, so Monte Carlo noise is not shared across commodities.
- **Check.** With `beta = delta = 1` the filter reduces to conjugate Bayesian regression; a test checks it matches the closed form exactly. Another test gives BPS one biased, overconfident agent and one honest agent; BPS recovers the right centre and spread.

The discount factors and priors are config parameters. McAlinn and West use discount factors between 0.95 and 0.99; a sensitivity run over `beta` and `delta` should be fixed before test results are looked at (charter, decision rule).

## M5: learned linear pool

The pool is the mixture of the agents' CDFs, exact for piecewise-linear quantile functions, including point masses from tied quantiles. At each origin the weights are the point on a simplex grid (step 0.05) with the lowest mean CRPS over the resolved history; `window: n` uses only the latest n origins. A linear pool can only widen or reweight; it cannot shift or rescale the agents, which is the difference BPS is meant to show.

## Conventions shared by M4 and M5

Quantile forecasts are treated as distributions with a quantile function linear between the 99 levels and continued with the outermost slope down to level 0 and up to level 1 (`models/quantiles.py`). Sampling, moments and mixtures all use that one convention.

## Notes and open items

- **Real-data results.** The first scored run of `poc_bps.yaml` (2026-10-28) is in `reports/poc_bps_evaluation.md`; `poc_bps_palm.yaml` was not run: the shortlist configs, which cover both oils, replaced it.
- **One evaluation implementation.** `backtest/evaluate.py` is the only one on main. The exploration scripts in `explore/` import its bootstrap (`block_bootstrap_ci`) or carry their own scoring; see `explore/README.md`.
- **Horizons: decided.** H3L asked on Nov 6 for 1, 2, 4, 8 and 13 weeks, and the shortlist configs run all five; 4 weeks stays the primary horizon (the 2026-10-28 Task 1 settings in `docs/decisions.md`). `poc_bps.yaml` (Task 1, 2026-10-28) ran 1, 4, 8 and 13 and is kept as it was run.
- **Design-doc check.** The priors and sampler settings above are defaults, not values taken from the partner's design document (Sections 3–4). Check them against it, and change them only before scored results are inspected.
