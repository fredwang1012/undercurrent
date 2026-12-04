# explore/

**Do not run the download scripts as they are.** `src/futures_data.py` and `src/market_data.py` download from Yahoo Finance, and `src/fetch_mpob_stocks.py` scrapes MPOB stocks and production. They need a licensed data source first. Every result here that uses their data is exploration only.

Sandbox for exploratory models and runs. **Nothing outside this folder is changed**: code here imports the main `undercurrent` package read-only, and any main-package code that needs changes is copied into `explore/src/` first. Deleting `explore/` returns the project to exactly its previous state.

**What runs on main.** All the code named below is in `src/`, with its configs and tests. The scripts of the 2026-11-11 and 2026-11-12 runs import the current `undercurrent` package and run as they are. The October runner, `src/experiment.py`, imports the package layout from before the October restructuring and does not run on the current main; its configs are kept as the record of those runs. The tests in `tests/` run on main and pass.

**Data rule.** The futures prices come from Yahoo Finance, whose terms do not allow automated download. The project uses public data only, so every result below that uses the futures is exploration and does not go into a deliverable. The no-driver average and the rate signal use public data only.

**Check against main (2026-11-12).** The four-weekly rows of the no-driver average table were recomputed from main's `shortlist_bps` run (M0 and M1) and `src/random_walk_ewma.py`: the gains agree within 0.1 percentage points and the interval ends within 0.2. The weekly-grid rows at 1 week of the same table, and the M0 and EWMA random-walk rows of the weekly futures table, were rerun with Chronos-2 on main's data (303 test origins against 299 and 300 here, because main's data ends a few weeks later): the gains agree within 0.2 percentage points and the interval ends within 0.3. The future-data tests in `tests/` pass on main (10 tests). The results that use the futures, and the other tables, were not rerun: the futures data and the run outputs are not in the repository.

```
explore/
├── src/            exploration code (models, conformal recalibration, runner)
├── configs/        run configs, same format as configs/ plus a few extra keys
├── tests/          future-data invariance tests for the exploration code
├── data/           exploration data, raw and clean (gitignored; rebuild with src/futures_data.py)
├── .packages/      TimesFM and TiRex, installed here only (gitignored; see src/foundation_models.py)
└── results/        run outputs (gitignored via explore/.gitignore)
```

## Run

From the repository root, with the project environment (`pip install -e .` done once). The code for these runs is in the repository:

```bash
python explore/src/driver_universe.py                 # wide-search drivers and the palm target in USD (needs FRED_API_KEY)
python explore/src/futures_data.py                    # same-day futures (Yahoo Finance; exploration only)
python explore/src/rate_signal.py                     # rate signal backtest
python explore/src/futures_signal.py --grid 4weekly   # futures through both routes
python explore/src/futures_signal.py --grid weekly
python explore/src/no_driver_average.py               # after the futures and rate runs
python explore/src/driver_search.py                   # wide driver search (then driver_search_test.py)
python explore/src/market_data.py                     # more same-day markets (Yahoo Finance; exploration only)
python explore/src/unrestricted.py                    # any data, any model
python explore/src/new_models_predict.py --model kronos   # Kronos forecasts; Time-MoE needs its own environment (then new_models.py)
python explore/src/prof_ideas.py                      # instructor's suggestions of 2026-11-20 (needs main's shortlist_bps run)
PYTHONPATH=src python explore/src/chronos2_finetune.py  # fine-tuned Chronos-2 (CUDA torch; resumes if stopped)
```

The palm oil study behind `reports/2026-11-26_process_report.md` has its own run order: see
"Palm oil study for the process report" at the end of this file.

The future-data tests:

```bash
python -m pytest -p no:cacheprovider explore/tests
```

The October runs, through `src/experiment.py` (does not run on the current main, see above):

```bash
python explore/src/experiment.py --config explore/configs/volatility_baselines.yaml
python explore/src/experiment.py --config explore/configs/volatility_baselines_weekly.yaml
python explore/src/experiment.py --config explore/configs/garch_conformal.yaml
python explore/src/experiment.py --config explore/configs/garch_conformal_weekly.yaml
python explore/src/futures_data.py      # same-day futures data (Yahoo Finance)
python explore/src/experiment.py --config explore/configs/same_day_markets_h4_fourweekly.yaml
python explore/src/experiment.py --config explore/configs/same_day_markets_h4.yaml
python explore/src/experiment.py --config explore/configs/same_day_markets_h13.yaml
python explore/src/experiment.py --config explore/configs/palm_futures_replication.yaml
python explore/src/experiment.py --config explore/configs/synthesis_h4.yaml
python explore/src/experiment.py --config explore/configs/synthesis_h13.yaml
```

Exploration series (`explore/configs/series.yaml`) are merged over the main registry by the runner.

`explore/src/experiment.py` is `undercurrent.backtest.experiment` with these additions: exploration model types, `combinations` (one model's median with another model's spread), `calibrations` (conformal recalibration of a model in the run), `compare` / `bootstrap_block` / `periods` keys, and the share of outcomes in the top and bottom PIT deciles in `summary.csv`. Data loading, the as-of rule, origins and scoring are the main package's code, unchanged; the random walk and Chronos-2 rows reproduce `results/chronos2_univariate/` bit for bit.

## Experiments

### Random walk with time-varying volatility (2026-10-17)

`random_walk_ewma` (`src/random_walk_ewma.py`): zero median like the M0 random walk, but the spread is the exponentially weighted volatility of weekly returns (half-life 13 or 26 weeks) times √4, with the shape taken from past 4-week returns standardised by the volatility known at their start (filtered historical simulation). The M0 random walk instead uses the whole history's 4-week returns, so its spread never adapts (soybean oil 4-week return standard deviation: 0.034 in 2018, 0.109 in 2021).

Soybean oil, 4-week log return, CRPS (lower is better). Relative = improvement of the second model over the first; 95% moving-block bootstrap interval on the raw difference.

| Model | CRPS, 114 four-weekly origins | Cover 90% | CRPS, 453 weekly origins | Cover 90% |
|---|---|---|---|---|
| M0 random walk | 0.0450 | 0.85 | 0.0452 | 0.86 |
| M1 Chronos-2 univariate | 0.0446 | 0.80 | 0.0452 | 0.81 |
| Random walk, EWMA volatility, half-life 13 | **0.0440** | 0.89 | **0.0445** | 0.88 |
| Random walk, EWMA volatility, half-life 26 | 0.0442 | 0.88 | 0.0447 | 0.87 |
| Chronos-2 median + EWMA (26) spread | **0.0440** | 0.88 | 0.0446 | 0.87 |

| Comparison | Four-weekly (block 4) | Weekly (block 13) |
|---|---|---|
| M1 Chronos-2 vs M0 | +1.0% [−0.0018, +0.0029] | +0.0% [−0.0019, +0.0021] |
| EWMA 13 vs M0 | **+2.2% [+0.0003, +0.0019]** | **+1.6% [+0.0002, +0.0013]** |
| EWMA 26 vs M0 | **+1.8% [+0.0001, +0.0015]** | +1.2% [+0.0000, +0.0011] |
| EWMA 13 vs M1 Chronos-2 | +1.2% [−0.0016, +0.0027] | +1.6% [−0.0012, +0.0025] |
| Chronos-2 median + EWMA spread vs M1 Chronos-2 | +1.3% [−0.0001, +0.0013] | **+1.4% [+0.0001, +0.0013]** |
| Chronos-2 median + EWMA spread vs EWMA 26 | +0.6% [−0.0017, +0.0024] | +0.1% [−0.0015, +0.0018] |

Reading:
1. The volatility-scaled random walk is the first model in the project whose CRPS gain over M0 has an interval excluding zero.
2. Chronos-2's edge over M0 in calm years came from adapting its spread to recent volatility, but its intervals are too narrow (90% coverage 0.80). Replacing Chronos-2's spread with the EWMA spread helps significantly on weekly origins; adding Chronos-2's median to the EWMA spread adds nothing detectable.
3. On weekly origins, Chronos-2 and M0 tie exactly (+0.0%): the +1.0% on four-weekly origins depends on which origins were picked.
4. Two half-lives were tried (13 and 26); treat the better one with that selection in mind.

### GARCH and conformal recalibration of Chronos-2 (2026-10-17)

Two ways to fix the spread, compared with the volatility-scaled random walk above.

- **GARCH random walk** (`src/garch.py`): zero median; GARCH(1,1) with Student-t errors on weekly log returns, re-estimated by maximum likelihood at every origin on the returns known then, and simulated 4 weeks forward (20,000 paths seeded by the origin date). Innovations Student-t (`garch_t`) or resampled standardised residuals (`garch_fhs`). No tuned parameter.
- **Conformal Chronos-2** (`src/conformal.py`): Chronos-2's quantiles widened or narrowed by its own past errors, using only forecasts whose outcome was known at the origin. Each central interval moves by a conformal quantile of past scores, scaled by the forecast's own 80% width (locally weighted conformalized quantile regression); the median is unchanged. `chronos2_conformal`: expanding-window split conformal. `chronos2_adaptive_conformal`: adaptive conformal inference, the target level of each interval moving by γ = 0.02 after every newly known outcome (set once, not tuned).

`tests/test_leakage.py` checks that changing prices, or outcomes, known after a cutoff leaves every earlier forecast bit-identical (both models and both recalibrations, weekly and four-weekly origins).

| Model | CRPS, 114 four-weekly | Cover 90% | CRPS, 453 weekly | Cover 90% | Width 80% (weekly) | PIT top 10% (weekly) |
|---|---|---|---|---|---|---|
| M0 random walk | 0.0450 | 0.85 | 0.0452 | 0.86 | 0.171 | 0.14 |
| M1 Chronos-2 univariate | 0.0446 | 0.80 | 0.0452 | 0.81 | 0.158 | 0.20 |
| Random walk, EWMA volatility, half-life 13 | **0.0440** | 0.89 | **0.0445** | 0.88 | 0.184 | 0.14 |
| Random walk, EWMA volatility, half-life 26 | 0.0442 | 0.88 | 0.0447 | 0.87 | 0.179 | 0.15 |
| GARCH, resampled residuals | 0.0443 | 0.88 | 0.0447 | 0.87 | 0.179 | 0.14 |
| GARCH, Student-t | 0.0443 | 0.87 | 0.0448 | 0.88 | 0.179 | 0.14 |
| Chronos-2, split conformal | 0.0445 | 0.82 | 0.0449 | 0.83 | 0.182 | 0.17 |
| Chronos-2, adaptive conformal | 0.0445 | 0.88 | 0.0452 | 0.89 | 0.208 | 0.14 |

| Comparison | Four-weekly (block 4) | Weekly (block 13) |
|---|---|---|
| GARCH resampled vs M0 | **+1.6% [+0.0001, +0.0015]** | +1.1% [+0.0000, +0.0010] |
| GARCH Student-t vs M0 | **+1.6% [+0.0001, +0.0014]** | +1.0% [−0.0000, +0.0010] |
| GARCH resampled vs EWMA 13 | −0.7% [−0.0007, +0.0001] | −0.5% [−0.0005, +0.0001] |
| Split conformal vs M1 Chronos-2 | +0.2% [−0.0003, +0.0004] | +0.7% [−0.0000, +0.0008] |
| Adaptive conformal vs M1 Chronos-2 | +0.1% [−0.0006, +0.0007] | +0.1% [−0.0006, +0.0008] |
| Split conformal vs EWMA 13 | −1.1% [−0.0025, +0.0016] | −0.9% [−0.0020, +0.0015] |
| Adaptive conformal vs EWMA 13 | −1.2% [−0.0025, +0.0016] | −1.5% [−0.0024, +0.0013] |

Reading:
1. **GARCH ≈ EWMA.** Both GARCH versions beat M0 by about as much as the EWMA random walk with half-life 26, and trail half-life 13 by 0.5–0.7% (not significant). The fitted model is highly persistent (α + β ≈ 0.985 on the full history), so over 4 weeks it behaves like an EWMA; the extra machinery adds nothing. GARCH has no tuned parameter, so it is the cleaner estimate of what volatility scaling is worth (about +1–1.6% over M0); half-life 13 was picked from two tries.
2. **Conformal recalibration fixes Chronos-2's coverage but not its score.** Adaptive conformal brings 90% coverage from 0.81 to 0.89 and the top PIT decile from 0.20 to 0.14, but the continuous ranked probability score does not move (+0.1%). The correction lags the market: it only learns from outcomes 4 weeks old and only after misses pile up, so it narrows Chronos-2's intervals in calm 2017–19 (to about 0.75× their width) and widens them in 2020–23 (1.3–1.8×) after the volatile period has started, and keeps them wide after it ends. Volatility models update every week from realised returns instead.
3. **The best fix for Chronos-2 remains replacing its spread.** "Chronos-2 median + EWMA spread" (previous experiment, 0.0440 / 0.0446) beats both recalibrated versions; and adding Chronos-2's median to the EWMA spread adds nothing over the EWMA random walk alone.
4. **Every model still under-covers rallies.** With a calibrated spread the top PIT decile holds 14–15% of outcomes, the bottom one 8–11%: soybean oil's 4-week rallies are more frequent and larger than a zero-median, roughly symmetric forecast allows (mean 4-week log return +0.7%, median +0.2% over 2018–2026). A skewed shape or a drift term is the next thing to try on the spread side.

### Same-day market drivers, 4-week and 13-week horizons (2026-10-17)

The FRED drivers reach a Friday origin 5–8 days late, so only same-week co-movement survives. This run uses drivers public at the Friday close, like the USDA Iowa cash price: CBOT soybean oil (ZL) and soybean meal (ZM) and NYMEX heating oil (HO) front-month futures from Yahoo Finance (`src/futures_data.py`; release date = trading date; unadjusted front month, so rolls cause jumps), and MPOB palm oil (Thursday's price, public Friday). Horizons 4 weeks and 13 weeks (one quarter), weekly origins; the 4-week run is also repeated on the 114 four-weekly origins.

**Screening, selection window 2007-07 to 2015-12 only** (predictive regression of the h-week cash return, Newey-West errors). Kept, pre-specified for the driver model:

| Feature | h = 4: R², selection / evaluation (2016–26) | h = 13: R², selection / evaluation |
|---|---|---|
| `basis_level`: log cash − log futures | 0.129 (p < 0.001) / 0.017 (p 0.09) | 0.193 (p < 0.001) / 0.044 (p 0.02) |
| `fut_ret_1w`: futures' last-week log change | 0.025 (p 0.002) / 0.029 (p < 0.001) | 0.014 (p 0.09) / 0.024 (p 0.008) |
| `oil_share_chg4`: 4-week change in oil share of crush value | 0.027 (p 0.02) / 0.012 (p 0.05) | 0.026 (p 0.03) / 0.010 (p 0.21) |

Dropped: basis deviation from its 26-week mean (strong in selection, nothing in evaluation), heating-oil spread change, palm oil and meal returns. Signs of the three kept features agree across windows. `fut_ret_1w` is the first driver in the project significant in both windows: the weekly cash quote lags the futures market.

**Models.** `chronos2_markets`: Chronos-2 with the four same-day series as past covariates. `driver_regression_*`: OLS of the h-week return on the three features, refitted at each origin on outcomes already known (expanding window, or last 5 years), median = fitted value, spread = EWMA (half-life 26) random walk (`src/driver_regression.py`). `chronos2_*_median_ewma_spread`: a Chronos-2 median with the EWMA (26) spread. `driver_regression_futures_lag_only` was added **after** the first run showed `basis_level` failing; read it with that selection in mind.

| Model | CRPS h = 4, 114 four-weekly | CRPS h = 4, 453 weekly | CRPS h = 13, 444 weekly | Cover 90% h = 13 |
|---|---|---|---|---|
| M0 random walk | 0.0450 | 0.0452 | 0.0943 | 0.81 |
| EWMA random walk, half-life 13 | **0.0440** | 0.0445 | 0.0924 | 0.88 |
| EWMA random walk, half-life 26 | 0.0442 | 0.0447 | 0.0932 | 0.86 |
| M1 Chronos-2 univariate | 0.0446 | 0.0452 | 0.0923 | 0.79 |
| Chronos-2 + same-day markets | 0.0454 | 0.0458 | 0.0923 | 0.80 |
| Chronos-2 univariate median + EWMA spread | **0.0440** | 0.0446 | **0.0909** | 0.87 |
| Chronos-2 + markets median + EWMA spread | 0.0448 | 0.0451 | 0.0912 | 0.87 |
| Driver regression, expanding | 0.0466 | 0.0463 | 0.1017 | 0.82 |
| Driver regression, rolling 5 years | 0.0460 | 0.0461 | 0.1083 | 0.81 |
| Driver regression, futures lag only (post hoc) | 0.0442 | **0.0440** | 0.0933 | 0.86 |

| Comparison (relative CRPS, 95% block-bootstrap interval) | h = 4, weekly (block 13) | h = 13, weekly (block 26) |
|---|---|---|
| Chronos-2 + markets vs M1 Chronos-2 | −1.2% [−0.0015, +0.0004] | +0.0% [−0.0023, +0.0021] |
| Driver regression, expanding vs EWMA 26 | −3.5% [−0.0037, +0.0004] | **−9.2% [−0.0181, −0.0015]** |
| Driver regression, rolling vs EWMA 26 | −3.2% [−0.0048, +0.0017] | **−16.2% [−0.0359, −0.0027]** |
| Futures lag only vs EWMA 26 (post hoc) | +1.4% [−0.0003, +0.0018] | −0.1% [−0.0023, +0.0022] |
| Futures lag only vs EWMA 13 (post hoc) | +1.1% [−0.0004, +0.0015] | −0.9% [−0.0027, +0.0010] |
| Chronos-2 univariate median + EWMA spread vs EWMA 26 | +0.1% [−0.0015, +0.0018] | +2.4% [−0.0009, +0.0062] |
| M1 Chronos-2 vs M0 | +0.0% [−0.0019, +0.0021] | +2.1% [−0.0031, +0.0073] |
| EWMA 26 vs M0 | +1.2% [+0.0000, +0.0011] | +1.2% [−0.0004, +0.0029] |

Reading:
1. **Same-day markets do not help Chronos-2.** As past covariates they make it slightly worse at 4 weeks (−1.2%) and change nothing at 13 weeks.
2. **The pre-specified driver model fails out of sample, worst at 13 weeks** (−9% to −16%, significant). The culprit is `basis_level`: in 2007–2015 the cash price sat 2–8% below futures and reverted; from 2021 (renewable diesel demand) cash sat up to 17% above futures for years, and the regression kept forecasting a fall (out-of-sample R² of `basis_level` alone: −0.11 at 4 weeks, −0.17 at 13 weeks). A strong in-sample relationship (R² 0.13–0.19) broke with a structural change.
3. **The cash-lags-futures signal survives** (out-of-sample R² +0.028 at 4 weeks), giving the lowest weekly-origin CRPS so far at 4 weeks (0.0440, +1.4% over EWMA 26, not significant; no gain on four-weekly origins or at 13 weeks). It was chosen after seeing results, so it needs confirmation on new data before it counts.
4. **At 13 weeks, Chronos-2's median starts to carry something.** Chronos-2 univariate has a lower median error than the random walk (0.1255 vs 0.1293 mean absolute error), and its median with the EWMA spread is the best 13-week model (0.0909, +2.4% over EWMA 26, +3.6% over M0), though not significant with 444 overlapping origins. Chronos-2's own intervals are still too narrow (90% coverage 0.79).
5. **Volatility scaling is the only consistent gain at both horizons** (+1.2% over M0), and none of the mean signals is yet significant.

### Pre-registered replication on palm oil (registered 2026-10-17, before the run)

Does the soybean oil "cash lags futures" signal hold on another market? Config `configs/palm_futures_replication.yaml`, written before running it: MPOB palm oil cash price as target, CME USD Malaysian palm oil futures (`CPO=F`) as the only driver, the same `driver_regression_futures_lag_only` model with no tuning, weekly origins, h = 4. **H1:** the lag-only model beats the EWMA (26) random walk with a 95% block-bootstrap interval above zero. **H2:** the slope on the futures' last-week change is positive. Known caveats: USD futures vs MYR cash, thin futures data in 2016, a one-day timing head start for the futures (Thursday cash vs Friday futures), and a weekly correlation of about 0.30 seen in a data-quality check before registration.

**Result (run after registration, `results/palm_futures_replication/`, 456 weekly origins):**

| Model | CRPS | Cover 90% |
|---|---|---|
| M0 random walk | 0.0468 | 0.86 |
| EWMA (26) random walk | 0.0468 | 0.89 |
| Futures lag-only regression | **0.0462** | 0.90 |

- **H1 not met by its own criterion:** +1.2% over the EWMA random walk, interval [−0.0002, +0.0015] just includes zero. Direction and size match soybean oil (+1.4%), and the lag-only model is better in all three periods (2018–19, 2020–22, 2023–26).
- **H2 met:** slope on the futures' last-week change +0.45 (2010-06 to 2015-12, p < 0.001) and +0.47 (2016–26, p = 0.007); soybean oil +0.31 and +0.34.
- Exploratory, not registered: pooling both commodities per origin gives +1.4%, interval [+0.00001, +0.0014].
- Reading: the cash-lags-futures effect is real in sign on both markets but worth only about 1–1.5% CRPS at 4 weeks; part of it is likely the reporting-time gap rather than slow price discovery.

### Other foundation models and forecast synthesis, 4 and 13 weeks (2026-10-17)

`src/foundation_models.py`: TimesFM-2.5 (Google, 200M) and TiRex (NX-AI), zero-shot, univariate, checkpoints pinned by Hugging Face commit; their median with the EWMA (26) spread, as for Chronos-2. Both packages are installed only into `explore/.packages` (`pip install --no-deps --target explore/.packages timesfm==3.0.2 tirex-ts==1.4.2`; the project environment already has their dependencies).

`src/synthesis.py`: a simplified dynamic Bayesian predictive synthesis (agents' means fixed instead of sampled, discount-factor dynamic linear model on the outcome standardised by the EWMA spread; δ = 0.99, β = 0.97 set once), and an equal-weight quantile average. Agents: 4 weeks, futures lag-only + Chronos-2 means, EWMA spread; 13 weeks, Chronos-2 + TimesFM-2.5 + TiRex means, EWMA spread. Configs `synthesis_h4.yaml`, `synthesis_h13.yaml`; weekly origins, blocks of 13 and 26 weeks.

| Model | CRPS, 4 weeks (453) | CRPS, 13 weeks (444) |
|---|---|---|
| M0 random walk | 0.0452 | 0.0943 |
| EWMA (13) random walk | 0.0445 | 0.0924 |
| EWMA (26) random walk | 0.0447 | 0.0932 |
| M1 Chronos-2 univariate | 0.0452 | 0.0923 |
| Chronos-2 + same-day markets (project arm 2) | 0.0458 | 0.0923 |
| Chronos-2 median + EWMA spread | 0.0446 | **0.0909** |
| TimesFM-2.5 median + EWMA spread | 0.0444 | 0.0930 |
| TiRex median + EWMA spread | **0.0437** | 0.0928 |
| Futures lag-only regression (post hoc) | 0.0440 | 0.0933 |
| Equal-weight quantile average | 0.0440 | 0.0915 |
| Bayesian predictive synthesis (as registered in the config) | 0.0454 | 0.1122 |

| Comparison | 4 weeks | 13 weeks |
|---|---|---|
| TiRex median + EWMA vs EWMA 26 | +2.2% [−0.0001, +0.0024] | +0.4% [−0.0040, +0.0052] |
| TimesFM-2.5 median + EWMA vs EWMA 26 | +0.7% [−0.0015, +0.0025] | +0.2% [−0.0034, +0.0041] |
| Chronos-2 median + EWMA vs EWMA 26 | +0.1% [−0.0015, +0.0018] | +2.4% [−0.0009, +0.0062] |
| Quantile average vs EWMA 26 | **+1.5% [+0.0000, +0.0016]** | +1.8% [−0.0012, +0.0053] |
| Synthesis vs EWMA 26 | −1.6% [−0.0045, +0.0033] | **−20.4% [−0.0443, −0.0022]** |
| Synthesis vs Chronos-2 + markets (project's primary comparison) | +0.9% [−0.0023, +0.0034] | **−21.5% [−0.0464, −0.0025]** |

Diagnostic after the run (same saved agent forecasts, synthesis re-run with two corrections; CRPS vs EWMA 26):

| Synthesis variant | 4 weeks | 13 weeks |
|---|---|---|
| As configured (δ = 0.99, every outcome) | −1.6% | −20.4% |
| Static weights (δ = 1) | +0.3% | −5.9% |
| Only non-overlapping outcomes (every h-th origin) | −0.3% | −2.3% |
| Both | +0.4% | −1.9% |

Reading:
1. **The 13-week Chronos-2 signal is not shared by other foundation models.** TimesFM-2.5 and TiRex medians add +0.2% and +0.4% at 13 weeks; Chronos-2's +2.4% (not significant) looks model-specific, possibly chance. At 4 weeks it is TiRex that does best (+2.2%, interval just touching zero), while Chronos-2 adds nothing: the "best" foundation model changes with the horizon, which is what noise looks like.
2. **The synthesis failed, and the reason is identifiable.** With weekly origins, consecutive outcomes overlap (3 of 4 weeks at h = 4, 12 of 13 at h = 13), but the dynamic model treats each as new evidence, and drifting weights then chase that noise. Correcting both brings the synthesis back to about the EWMA random walk, still not better.
3. **Equal weights beat learned weights** (the forecast combination puzzle): the plain quantile average is +1.5% at 4 weeks (interval just above zero) and +1.8% at 13 weeks, ahead of every synthesis variant. With signals this weak and about 450 overlapping outcomes, combination weights cannot be estimated better than "equal".
4. **Project's primary comparison:** synthesis vs Chronos-2 with covariates is +0.9% at 4 weeks (not significant) and −21.5% at 13 weeks as configured. Neither feeding drivers into Chronos-2 nor synthesising separate models beats a volatility-scaled random walk with confidence.

### Wide driver search (registered 2026-11-11, before any screening result)

The driver study on main screened 15 hand-picked drivers and found none that predicts palm oil or soybean oil at 4 weeks. This search asks the same question of a much wider, mechanically chosen set, with a rule that says in advance what counts as a find. Code: `src/driver_universe.py` (download), `src/driver_search.py` (screen). Outputs: `results/driver_search/`.

**Universe (fixed by rule, not by hand).**

- FRED: every daily or weekly series with popularity of at least 10, first observation on or before 2007-01-05 and last observation on or after 2026-06-01. Values are first releases and release dates come from ALFRED, through `undercurrent.data.fred.build_table` (fallback lag before the archive, as on main).
- ECB euro reference rates: IDR, PHP, TRY, PLN, HUF, CZK and ILS per US dollar (currencies FRED does not carry), released the day after the rate.
- NOAA Climate Prediction Center: weekly sea-surface-temperature anomalies of the four Niño regions, and the daily AO, NAO and PNA indices; released observation date + 7 days (no vintages, the rule main uses for Niño 3.4).
- CFTC Commitments of Traders, legacy futures-only: speculators' net position as a share of open interest, and open interest, for soybean oil, soybeans, soybean meal, corn, wheat, WTI crude, NY Harbor ULSD, natural gas, gold, sugar, cotton and the dollar index. A report dated Tuesday is released on Friday afternoon, after the Friday prices, so it enters on report date + 4 days.
- CARD (Iowa State) ethanol sheet: ethanol, distillers grains and natural gas prices and the ethanol operating margin; released observation date + 7 days (as main does for corn).

**Targets and windows.** `soybean_oil` and `palm_oil_usd` (MPOB price / BNM same-day rate, built as on main). Discovery: weeks from 2008-01-04 with the outcome known by 2015-12-25. Confirmation: weeks from 2016-01-01 with the outcome known by 2020-12-25. Origins from 2021 are not read by the search.

**Tests.** For each driver, target and horizon h in 1, 2, 4, 8 and 13 weeks: the target's next h-week log return regressed on one feature of the driver, known at the origin (weekly as-of values):

- `chg_h`: the driver's change over the last h weeks;
- `chg_1`: its change over the last week (not repeated at h = 1);
- `lvl`: its level against its own last 52 weeks (difference from their mean, in their standard deviations).

Changes and levels are in logs for strictly positive series whose unit is not a percent, and in plain units otherwise. A feature with fewer than 100 distinct values in the discovery window is not tested. The statistic is the OLS slope's t value with Newey-West errors, lags max(2h, 4).

**Pass rule.** A test passes if |t| is at least 3.0 in discovery and the confirmation t has the same sign and is at least 1.645 in absolute value.

**Placebo.** The whole search is repeated 200 times with every driver's features circularly shifted in time by its own random offset of at least 52 weeks (one offset per driver, so its features stay together; autocorrelation is kept, the link to the targets is broken). The number of passes in the real data is compared with the placebo distribution. **The search counts as finding something only if the real number of passes is above the placebo's 95th percentile.** Individual passes are then audited (release-date source, near-duplicates) before anything is backtested on origins from 2021.

Not tuned after the fact: the thresholds, the features, the windows and the universe rule above.

**Result (run 2026-11-11, after registration).** 424 candidate series by the rule (382 FRED, 42 others); 418 downloaded (FRED returned server errors for five Kansas City Fed series, and one intervention series has no usable release lag); 409 cover every week from 2007-01-05; 381 have a testable feature; 9,886 tests.

| Run | Passes, real | Placebo: mean, 95th percentile | Share of placebo runs at or above real |
|---|---|---|---|
| As registered (each driver its own shift, 200 runs) | 141 | 35.8, 54 | 0.000 |
| Same shift for every driver (all 575 offsets), added after the first run | 141 | 35.6, 73 | 0.005 |
| ... soybean oil / palm oil | 58 / 83 | 95th percentile 41 / 44 | 0.021 / 0.000 |
| Same shift, crisis origins left out (2008-07 to 2009-06, 2020-02 to 2020-06), added after the first run | 107 | 45.7, 96 | 0.031 |
| ... soybean oil / palm oil | 80 / 27 | 95th percentile 45 / 61 | 0.014 / 0.313 |

- **By the registered rule the search finds something:** 141 passes against a placebo 95th percentile of 54.
- **The registered placebo was too lenient, and we say so.** Shifting each driver on its own breaks the drivers' correlation with each other, but the universe is full of near-copies (dozens of interest rates), which pass or fail together. The stricter placebo shifts every driver by the same offset. The count is still above its 95th percentile (73), by less.
- **Palm oil's passes are the two crises.** They are Federal Reserve emergency lending, commercial paper rates and financial stress measures that jumped in late 2008 and in March 2020, when palm oil was falling. Without those origins palm has 27 passes against 24.7 expected.
- **Soybean oil keeps a cluster without the crises:** US interest rates of 1 to 5 years (level against the last year, and change), negative sign: after rates rise, soybean oil falls over the next 4 to 13 weeks.

**Third stage, origins from 2021 (read once, `src/driver_search_test.py`).** A pass holds if its t value on 2021-01-01 to 2026-09-25 has the discovery sign and is at least 1.645.

| Run | Passes that hold | Same share among tests that did not pass |
|---|---|---|
| As registered | 53 of 141 (38%) | 10% |
| Crisis origins left out | 18 of 107 (17%) | 11% |

By family, registered run: commercial paper rates 17 of 26, inflation-indexed yields 6 of 12, 2 to 5 year yields and their model decompositions 13 of 29, Niño regions 0 of 12, Federal Reserve lending 2 of 17. Nearly all that hold are one feature: **the 13-week change in a short US interest rate, against the next 13-week return of either oil** (t between -1.7 and -2.9 on 2021 to 2026). The story is old enough to count as chosen in advance (tighter money lowers commodity prices with a lag, Frankel 2008).

**What it is worth as a forecast.** Expanding-window regression on the 13-week change in the 2-year Treasury yield (`DGS2`, first releases, no fallback dates), refitted at each origin from 2021, median shifted by the fitted value, spread from the EWMA (26) random walk:

| Target | Out-of-sample R² against a zero forecast | CRPS gain over the EWMA random walk, 72 four-weekly origins |
|---|---|---|
| Soybean oil | +0.9% | +0.6% [-6.2%, +8.0%] |
| Palm oil (USD) | +6.3% | +3.2% [-14.9%, +25.4%] |

Reading:
1. **One candidate comes out of 424 series: the change in short US interest rates over the last quarter, at the 13-week horizon.** It has the same sign in three windows that did not choose each other. It is the first driver in the project to do that at any horizon.
2. **It is not yet a forecast gain.** Out-of-sample R² is positive but small, and the CRPS intervals are far wider than the gain: with 13-week outcomes there are about 22 independent periods from 2021. Each window also holds only three or four rate cycles.
3. **Nothing new at 4 weeks**, the project's primary horizon: the passes that hold are at 13 weeks.
4. **Niño 3.4 does not hold** (0 of 12 on 2021 to 2026), as in main's backtest.
5. Passes from series with late archives (`fallback_share_2007_2020` near 1, for example the Bankrate series and the St. Louis stress index) use today's values with assumed release dates and are not evidence.

### Rate signal backtest, by calm and shock periods (registered 2026-11-11, before the run)

The wide driver search left one candidate: the change in a short US interest rate over the last 13 weeks, against the next 13-week return of both oils. This run puts it through the project's two routes and reports the scores by period. Code: `src/rate_signal.py`; outputs: `results/rate_signal/`.

- **Driver:** the 2-year Treasury yield (`DGS2`, first releases), named as the representative in the search result above, before this run.
- **Targets, origins:** `soybean_oil` and `palm_oil_usd`; every 4 weeks from 2016-01-01, 26 warm-up origins, as on main.
- **Horizons:** 13 weeks (where the search found the signal) and 4 weeks (the project's primary horizon; the search found nothing there, so no gain is expected).
- **Models:** M0 random walk; M1 Chronos-2 alone; M2 Chronos-2 with the yield as a past covariate (route A); M3 main's driver model on the yield's past h-week change; M4 main's BPS of M1 and M3 (route B, as configured on main); M5 main's linear pool; and three models from the 2026-11-11 diagnosis: the EWMA (26) random walk, the robust BPS of M1 and M3 (outcomes and quantiles divided by the EWMA volatility, learning outcomes clipped at 3, prior sd 0.25), and the equal-weight quantile average of M1, M3 and the EWMA random walk.
- **Periods (main's regimes):** calm 2018-19, shock 2020-22, recent 2023-26; and main's test period, origins from 2021.
- **Questions.** (1) At 13 weeks, does either route with the yield beat Chronos-2 alone on the test period? (2) Route B against route A (M4 vs M2), the project's primary comparison. (3) How do the gains split between calm and shock periods?
- **Scores:** CRPS gain over M1, paired on the same origins, 95% moving-block bootstrap (block 4, 5000 resamples, main's seed).
- **Negative control** (design document, section 6): if a model with the yield has a test-period interval above zero, it is rerun with the yield shifted by 104 weeks; the gain must disappear.

**Result (run 2026-11-11, after registration; `results/rate_signal/periods.csv`).** CRPS gain over Chronos-2 alone (M1), percent, with 95% intervals; positive = lower CRPS than M1.

13 weeks, test period (origins from 2021; 71 soybean oil and 72 palm oil origins):

| Model | Soybean oil | Palm oil (USD) |
|---|---|---|
| M2 Chronos-2 + yield (route A) | -2.6 [-5.2, +0.7] | -1.5 [-6.1, +2.3] |
| M3 driver model on the yield | -1.7 [-11.7, +9.7] | -8.7 [-34.2, +15.1] |
| M4 BPS of M1 and M3 (route B) | -4.5 [-13.2, +5.8] | -3.8 [-16.4, +6.8] |
| Robust BPS of M1 and M3 | -2.7 [-11.9, +7.5] | -0.3 [-11.3, +9.0] |
| M5 linear pool | +0.6 [-5.3, +7.8] | -0.8 [-13.9, +11.5] |
| Quantile average of M1, M3 and the EWMA random walk | +1.1 [-4.2, +7.4] | +2.0 [-5.6, +9.5] |

Route B against route A at 13 weeks (M4 vs M2, test period): soybean oil -1.9 [-9.4, +6.7], palm oil -2.3 [-12.8, +8.1].

By period, quantile average and the two BPS versions (the other models are in `periods.csv`):

| Horizon, oil | Model | Calm 2018-19 | Shock 2020-22 | Recent 2023-26 |
|---|---|---|---|---|
| 13, soybean oil | M4 BPS | +0.7 [-3.0, +10.7] | -2.5 [-10.4, +6.6] | -3.5 [-15.0, +12.1] |
| | Robust BPS | +6.3 [-1.0, +17.8] | +1.3 [-7.5, +11.4] | -3.3 [-14.1, +11.4] |
| | Quantile average | +7.2 [-2.9, +19.9] | +3.0 [-5.4, +10.4] | +0.4 [-5.4, +6.9] |
| 13, palm oil | M4 BPS | **-8.2 [-16.3, -3.0]** | +2.5 [-9.3, +16.4] | -4.8 [-20.5, +13.3] |
| | Robust BPS | +4.0 [-5.0, +15.3] | +5.1 [-3.6, +17.6] | -1.0 [-16.2, +16.7] |
| | Quantile average | +7.9 [-2.3, +20.6] | +3.3 [-5.5, +14.0] | +4.1 [-2.6, +12.6] |
| 4, soybean oil | M4 BPS | -4.8 [-8.1, +0.7] | +2.1 [-2.0, +8.1] | -1.6 [-4.8, +3.5] |
| | Robust BPS | -1.6 [-4.3, +2.7] | +3.1 [-1.2, +10.3] | -2.4 [-6.1, +3.3] |
| | Quantile average | **-3.2 [-5.6, -0.2]** | +2.6 [-4.0, +9.1] | 0.0 [-2.4, +3.1] |
| 4, palm oil | M4 BPS | **-10.1 [-13.6, -6.6]** | +0.9 [-2.1, +4.7] | **-9.8 [-13.1, -4.7]** |
| | Robust BPS | **-7.9 [-11.5, -4.1]** | +0.5 [-2.7, +4.7] | -4.8 [-9.6, +1.1] |
| | Quantile average | **-8.6 [-11.7, -3.7]** | +1.1 [-1.5, +3.5] | -3.8 [-7.3, +0.4] |

Reading:
1. **The rate signal does not become a forecast gain, by either route.** At 13 weeks on the test period no model with the yield has an interval above zero, so the negative control was not needed. Feeding the yield to Chronos-2 leans slightly negative on both oils.
2. **Route B against route A is undecided at 13 weeks**, as it was at 4 weeks on main.
3. **Calm against shock at 4 weeks repeats the diagnosis:** every combination is level with or slightly ahead of Chronos-2 in 2020-22 (no interval excludes zero) and behind it in calm years, detectably on palm oil. Chronos-2's own intervals cover 72 to 77% of outcomes in 2020-22 at 4 weeks and 85 to 93% in 2018-19: it is too narrow in the shock years and about right in calm ones, which is where the combinations gain and lose.
4. **At 13 weeks the split is not the same:** the quantile average is ahead in all three periods on both oils (+0.4 to +7.9), though no interval excludes zero with 27 to 46 origins per period.
5. The robust BPS removes most of main's BPS losses (palm oil, 4 weeks, recent: -9.8 to -4.8) without turning them into gains.

### Same-day futures signal through both routes (registered 2026-11-11, before the run)

The wide search and the rate backtest found no driver that improves the forecasts, so this run goes back to the one signal that held in October: the cash price lags the futures market. It was tested then with a regression median and an EWMA spread, at 4 and 13 weeks. It has not been put through the project's two routes, nor tried at 1 and 2 weeks, where a one-week lag should matter most. Code: `src/futures_signal.py` (which reuses `src/rate_signal.py`); outputs: `results/futures_signal_4weekly/` and `results/futures_signal_weekly/`.

**Data caveat.** The futures prices are the Yahoo Finance front-month series downloaded in October (`src/futures_data.py`). The team treats Yahoo's terms as not allowing automated download, so this run is internal exploration and its numbers do not go into a deliverable. Front-month series jump at contract rolls, and the palm futures series is thin in 2016.

- **Driver, one per target:** CBOT soybean oil futures for `soybean_oil`; CME USD Malaysian palm oil futures for `palm_oil_usd`. Released on the trading day.
- **Route A (M2):** Chronos-2 with the futures price as a past covariate, in logs.
- **Route B:** main's driver model (M3) on the futures' last-week log change (`fut_ret_1w`, the feature kept in October), one coefficient per oil pooled toward a shared mean; then main's BPS of M1 and M3 (M4).
- **Other models:** as in the rate backtest (M0, M5, EWMA random walk, robust BPS, quantile average of M1, M3 and the EWMA random walk).
- **Two origin grids.** (a) Main's protocol: every 4 weeks from 2016-01-01, 26 warm-up origins, horizons 1, 2 and 4 weeks. (b) Weekly origins, 104 warm-up origins, horizon 1 week only: consecutive outcomes do not overlap there, so BPS's assumptions hold, and there are four times as many origins.
- **Questions.** (1) Does either route with the futures beat Chronos-2 alone on the test period (origins from 2021)? (2) Route B against route A (M4 vs M2). (3) The split by calm, shock and recent periods.
- **Scores:** CRPS gain over M1, paired, 95% moving-block bootstrap: block 4 on the four-weekly grid (main), block 13 on the weekly grid (as in October).
- **Negative control:** if a model with the futures has a test-period interval above zero, the run is repeated with the futures shifted by 104 weeks; the gain must disappear.

**Result, four-weekly grid (run 2026-11-11, after registration; `results/futures_signal_4weekly/periods.csv`).** CRPS gain over Chronos-2 alone (M1), percent, test period (origins from 2021, 74 or 75 origins). "Shifted" is the negative control, the same run with the futures moved by 104 weeks (`results/futures_signal_4weekly_placebo104/`).

| Horizon, oil | M3 driver model | M3, shifted | Quantile average | Quantile average, shifted | M2 Chronos-2 + futures |
|---|---|---|---|---|---|
| 1, soybean oil | +4.3 [-5.7, +17.0] | +0.4 [-9.5, +9.7] | +5.1 [-0.3, +11.7] | +2.8 [-2.4, +8.3] | +0.2 [-1.6, +1.9] |
| 2, soybean oil | **+9.0 [+0.3, +19.6]** | +2.1 [-3.5, +8.2] | **+6.0 [+1.3, +11.8]** | +2.7 [-1.0, +7.2] | +0.7 [-0.5, +1.6] |
| 4, soybean oil | -0.9 [-8.5, +8.8] | -1.8 [-9.1, +6.6] | +1.8 [-2.3, +7.2] | +1.2 [-2.9, +6.3] | -0.4 [-1.5, +0.5] |
| 1, palm oil | +5.1 [-1.7, +11.8] | +0.8 [-4.0, +5.4] | **+4.6 [+1.6, +7.9]** | +2.7 [+0.0, +5.5] | +1.2 [-0.3, +2.4] |
| 2, palm oil | +5.7 [-0.2, +12.5] | -0.5 [-4.7, +3.3] | **+3.3 [+0.3, +6.4]** | +1.1 [-1.6, +3.5] | +1.0 [-0.1, +2.0] |
| 4, palm oil | +2.2 [-3.9, +8.8] | -1.3 [-4.9, +2.6] | +1.9 [-1.4, +5.6] | +0.1 [-2.5, +2.7] | **+1.3 [+0.4, +2.3]** |

Main's BPS (M4) on the test period: soybean oil +4.2, +4.0, +0.4 at 1, 2 and 4 weeks; palm oil +1.6, -1.6, -2.4; no interval excludes zero. The robust BPS: +5.4 [-0.3, +12.5], +4.6, +0.8 and +3.1, +1.3, +0.8. M5 linear pool at 2 weeks on soybean oil: +8.0 [+0.4, +17.1] (shifted: +0.9).

Reading:
1. **The first detectable gains over Chronos-2 in the project, at 1 and 2 weeks.** The driver model on the futures' last-week change, and the simple combinations that include it, are ahead of Chronos-2 on both oils; five intervals exclude zero.
2. **The negative control holds for the driver model:** with the futures shifted, M3's gains fall from +4.3 to +9.0 to between -0.5 and +2.1. For the quantile average about half of the gain stays (+1.1 to +2.8), which is the EWMA random walk's share, not the futures'.
3. **Nothing at 4 weeks**, the primary horizon, except Chronos-2 with the futures on palm oil (+1.3 [+0.4, +2.3]).
4. **Route A is small and steady, route B larger and noisier.** Chronos-2 with the futures gains 0 to 1.3%. BPS of Chronos-2 and the driver model gains more on soybean oil and nothing on palm oil, where main's BPS still loses in calm periods (2023-26, 2 weeks: -13.4 [-20.2, -6.6]).
5. Caveats: Yahoo data (internal only); part of the effect is the reporting-time gap between the cash quote and the futures close, not slow price discovery; the futures were chosen after October's results.

**Result, weekly grid (1 week, run 2026-11-11; `results/futures_signal_weekly/periods.csv`).** CRPS gain over Chronos-2 alone (M1), percent, 95% intervals with blocks of 13 weeks. Test period: 299 soybean oil and 300 palm oil origins.

| Model | Soybean oil, test | Palm oil, test | Soybean oil, all scored | Palm oil, all scored |
|---|---|---|---|---|
| M0 random walk | +3.5 [-0.7, +8.4] | +1.9 [-1.2, +4.5] | +2.6 [-0.7, +6.3] | +0.7 [-2.1, +3.3] |
| EWMA random walk | +4.1 [-0.1, +9.2] | +2.9 [-0.8, +6.2] | **+3.5 [+0.1, +7.4]** | +1.6 [-1.6, +4.6] |
| M2 Chronos-2 + futures (route A) | **+0.8 [+0.0, +1.6]** | **+1.5 [+0.6, +2.4]** | **+1.1 [+0.5, +1.7]** | **+1.5 [+0.5, +2.5]** |
| M3 driver model | +5.2 [-0.0, +11.2] | +0.6 [-3.5, +5.5] | **+6.7 [+2.7, +11.8]** | +1.1 [-2.3, +4.8] |
| M4 BPS of M1 and M3 (route B) | **+5.5 [+1.4, +10.4]** | +2.7 [-2.6, +8.5] | **+6.5 [+3.5, +10.5]** | +2.9 [-1.0, +6.9] |
| Robust BPS | **+5.6 [+1.8, +10.3]** | +3.0 [-1.2, +7.4] | **+6.6 [+3.8, +10.3]** | **+3.2 [+0.2, +6.4]** |
| M5 linear pool | **+5.6 [+1.0, +11.1]** | +2.1 [-1.0, +5.9] | **+6.9 [+3.4, +11.6]** | +2.2 [-0.5, +5.2] |
| Quantile average | **+5.5 [+2.5, +9.6]** | **+3.4 [+1.2, +6.0]** | **+5.9 [+3.5, +8.9]** | **+3.2 [+1.3, +5.1]** |

Other pairs, test period: route B against route A (M4 vs M2) soybean oil **+4.7 [+0.6, +9.7]**, palm oil +1.2 [-3.8, +6.7]; M3 against the random walk +1.8 [-2.7, +6.1] and -1.3 [-5.1, +3.2]; robust BPS against the EWMA random walk +1.6 [-1.9, +5.2] and +0.1 [-2.3, +3.0].

By period (soybean oil / palm oil): M4 BPS calm +9.5 / +4.0, shock +8.2 / +5.2, recent +4.0 / -1.4; quantile average calm +7.0 / +3.1, shock +7.3 / +3.8, recent +4.1 / +2.3. At 1 week the combinations are ahead in calm years too, unlike at 4 weeks.

Reading:
1. **With four times the origins the 1-week gains are detectable.** Route B beats Chronos-2 alone on soybean oil (+5.5%), and beats route A there (+4.7%): the first decided case of the project's primary comparison, at 1 week and on one oil. On palm oil only the quantile average and Chronos-2 with the futures are detectably ahead.
2. **Most of the gain over Chronos-2 is not the futures.** Chronos-2 alone is behind the random walk at 1 week (by 3.5% and 1.9%, intervals just including zero), so any model built on a random-walk-like agent gains from that. Against the random walk the driver model adds +1.8% (soybean oil) and -1.3% (palm oil), neither detectable; this matches October's +1.2 to +1.4% for the same signal.
3. **The cleanest evidence that the futures carry information is route A:** the same model with and without the driver, +0.8% and +1.5% on the test period and +1.1% and +1.5% on all scored origins, every interval above zero. The effect is small and consistent.
4. So the answer to "do drivers help" depends on timing: drivers that reach the origin days late did not help at any horizon (main, the wide search, the rate backtest); a driver that is public the same day helps by about 1 to 2% at 1 to 2 weeks and not at 4.
5. **Negative control for this grid** (futures shifted 104 weeks, `results/futures_signal_weekly_placebo104/`, run after the results above), test period, gain over M1:

   | Model | Soybean oil: real, shifted | Palm oil: real, shifted |
   |---|---|---|
   | M2 Chronos-2 + futures | +0.8 [+0.0, +1.6], -1.8 [-4.6, +0.5] | +1.5 [+0.6, +2.4], -0.3 [-2.2, +1.5] |
   | M3 driver model | +5.2 [-0.0, +11.2], +3.1 [-1.3, +8.0] | +0.6 [-3.5, +5.5], +1.0 [-2.2, +3.9] |
   | M4 BPS | +5.5 [+1.4, +10.4], +3.9 [+0.3, +8.3] | +2.7 [-2.6, +8.5], +1.7 [-2.5, +5.5] |
   | Robust BPS | +5.6 [+1.8, +10.3], +3.7 [+0.6, +7.7] | +3.0 [-1.2, +7.4], +1.8 [-1.0, +4.4] |
   | Quantile average | +5.5 [+2.5, +9.6], +3.8 [+1.1, +7.4] | +3.4 [+1.2, +6.0], +2.4 [+0.3, +4.4] |

   **Route A passes the control; route B does not.** Chronos-2 with shifted futures loses its gain on both oils. BPS and the other combinations keep most of theirs (soybean oil +3.9 of +5.5), so by the registered rule their gain over Chronos-2 cannot be credited to the futures: it comes from pairing Chronos-2 with a random-walk-like agent at a horizon where Chronos-2 alone is behind the random walk. The futures' own share inside the combinations is about 1.5 to 2 points on soybean oil and about 1 point on palm oil. "Route B beats route A at 1 week" (reading 1) therefore says more about Chronos-2's 1-week weakness than about drivers.

### Chronos-2 averaged with the EWMA random walk, no drivers (registered 2026-11-11, before the run)

The futures runs showed that most of the combinations' gain over Chronos-2 at 1 and 2 weeks stays when the futures are shifted, so it does not come from a driver. This run measures that part directly, with public data only: the equal-weight quantile average of Chronos-2 alone (M1) and the EWMA (26) random walk. Nothing is fitted. Code: `src/no_driver_average.py`, which reads the M0, M1 and EWMA forecast tables already saved by the futures and rate runs (none of the three uses a driver); output: `results/no_driver_average/`.

- **Grids and horizons:** weekly origins at 1 week (104 warm-up origins, blocks of 13); four-weekly origins at 1, 2, 4 and 13 weeks (26 warm-up origins, blocks of 4).
- **Comparisons, test period (origins from 2021) and all scored origins:** the average against M1 (does it improve Chronos-2?), against the EWMA random walk (does Chronos-2 add anything to it?) and against M0.
- **Reading fixed in advance:** the average "improves Chronos-2" where its interval against M1 is above zero; Chronos-2 "adds to the random walk" where the average's interval against the EWMA random walk is above zero.

**Result (run 2026-11-11, after registration; `results/no_driver_average/comparisons.csv`).** CRPS gain of the average, percent, test period.

| Grid, horizon | Oil | Against Chronos-2 alone | Against the EWMA random walk | Against M0 |
|---|---|---|---|---|
| Weekly, 1 | Soybean oil | **+3.3 [+1.2, +6.1]** | -0.9 [-3.5, +1.5] | -0.2 [-2.7, +2.4] |
| Weekly, 1 | Palm oil | **+2.3 [+0.5, +4.0]** | -0.6 [-2.3, +1.4] | +0.4 [-1.4, +2.4] |
| Four-weekly, 1 | Soybean oil | +2.7 [-0.9, +6.8] | +0.5 [-4.4, +6.1] | +1.7 [-3.7, +8.2] |
| Four-weekly, 1 | Palm oil | **+2.9 [+0.8, +5.1]** | -1.1 [-3.2, +1.1] | +1.5 [-1.5, +5.5] |
| Four-weekly, 2 | Soybean oil | +2.6 [-0.4, +6.2] | -1.1 [-4.5, +1.7] | -0.1 [-2.6, +2.7] |
| Four-weekly, 2 | Palm oil | +1.1 [-0.9, +3.1] | +0.2 [-1.5, +2.2] | +0.8 [-1.7, +3.5] |
| Four-weekly, 4 | Soybean oil | +1.8 [-1.0, +5.5] | +0.3 [-3.3, +3.7] | +1.6 [-1.9, +5.5] |
| Four-weekly, 4 | Palm oil | -0.1 [-2.6, +2.3] | +1.4 [-1.1, +3.9] | +0.9 [-1.9, +3.7] |
| Four-weekly, 13 | Soybean oil | +0.6 [-3.7, +6.3] | +2.5 [-2.4, +6.8] | +4.4 [-0.6, +9.1] |
| Four-weekly, 13 | Palm oil | -0.2 [-3.3, +2.8] | +1.2 [-1.6, +4.2] | -0.1 [-4.6, +5.3] |

On all scored origins of the weekly grid the average is +2.8 [+1.1, +5.0] (soybean oil) and +1.8 [+0.2, +3.2] (palm oil) against Chronos-2.

Reading:
1. **At 1 week the average improves Chronos-2 detectably with public data only** (+3.3% and +2.3% on about 300 weekly origins), which accounts for most of what the combinations with the futures gained there (+5.5% and +3.4%).
2. **Chronos-2 adds nothing to the random walk at 1 week.** The average is level with the EWMA random walk and with M0 (every interval includes zero, the point estimates are at or just below zero). The gain over Chronos-2 is the random walk pulling it back, not two models complementing each other.
3. **From 2 weeks up no comparison on the test period is detectable** with 71 to 75 four-weekly origins. On palm oil at 4 weeks the average is level with Chronos-2 and loses 6.8% [-10.7, -1.7] in the calm years, the same split as before.
4. Coverage of the 90% interval moves toward 0.90 where Chronos-2 is too narrow (soybean oil, 4 weeks: 0.78 to 0.84).


### Unrestricted forecast: any data, any model (registered 2026-11-11, before the run)

Every run so far kept the project's rules: public data, Chronos-2 as the base, a frozen design. This run drops them and asks the plain question: **with every series we can obtain and a free choice of model, does any forecast beat the random walk?** Internal exploration only (Yahoo Finance data, a design that is not the project's). Code: `src/market_data.py` (downloads), `src/unrestricted.py` (models and scoring); output: `results/unrestricted/`.

- **Targets, origins, horizons:** soybean oil and palm oil (USD); weekly origins from 2016-01-01; 1, 4 and 13 weeks.
- **Feature sets, nested, all known at the origin by the as-of rule:**
  - **A, own price:** the target's log return over the last 1, 4, 13 and 52 weeks.
  - **B, A + same-day markets (Yahoo Finance):** log return over 1, 4 and 13 weeks of the target's own front-month futures, soybeans, soybean meal, heating oil, crude oil (WTI, Brent), gasoline, natural gas, corn, wheat, sugar, gold, copper, the S&P 500, the VIX, the dollar index and four currencies (MYR, BRL, IDR, CNY per USD), and of the other oil's cash price; three spreads: cash minus own futures (log), the two oils' cash prices and soybean oil futures minus heating oil futures (log, each minus its mean over the last 52 weeks).
  - **C, B + the wide panel:** every series of the wide driver search with full coverage (FRED, ECB, NOAA, CFTC, CARD), each as its change over 1 and 13 weeks and its level against the last 52 weeks.
- **Models:** ridge regression (linear) and gradient boosting (`HistGradientBoostingRegressor`, depth 2, 150 trees, learning rate 0.02, at least 20 rows per leaf; not tuned). Each predicts the h-week log return divided by the EWMA (26) volatility at the origin. Training rows are all earlier origins whose outcome is known at the origin (expanding window); both models are refitted every 4 weeks. The ridge penalty is chosen once per target, horizon and feature set, on origins of 2016 to 2020 whose outcome falls in that window, by squared error, from 1, 10, ..., 10^6.
- **Forecast distribution:** the EWMA random walk's quantiles shifted by the predicted return. A model therefore differs from the EWMA random walk only by its predicted direction and size of the move.
- **Scoring:** CRPS on test origins (from 2021-01-01), paired against the EWMA random walk and against M0; 95% moving-block bootstrap, blocks of max(13, 2h) weeks. Out-of-sample R² of the predicted return against a zero forecast is reported beside it.
- **Reading fixed in advance:** a target and horizon is "predictable" where a model's interval against the EWMA random walk is above zero on the test period. There are 36 such comparisons (2 oils, 3 horizons, 3 feature sets, 2 models), so about one is expected above zero by chance. The feature set where a gain first appears names the data that carries it.
- **Not included, because no free history was found:** deferred futures contracts (the futures curve; Yahoo serves only contracts still listed), option-implied volatility, private flow or shipping data, news text.

**Result (run 2026-11-11, after registration; `results/unrestricted/comparisons.csv`).** CRPS gain over the EWMA random walk, percent, test period (287 to 300 weekly origins).

| Oil, horizon | Ridge A | Ridge B | Ridge C | Trees A | Trees B | Trees C |
|---|---|---|---|---|---|---|
| Soybean oil, 1 | -0.1 [-0.2, +0.0] | +1.0 [-4.2, +6.4] | -0.4 [-5.3, +4.1] | -1.0 [-3.3, +0.9] | +1.8 [-0.8, +4.9] | +1.7 [-1.0, +4.9] |
| Soybean oil, 4 | **-0.4 [-0.7, -0.0]** | -0.0 [-1.4, +1.6] | +0.1 [-1.5, +1.6] | -3.2 [-9.3, +1.8] | -1.5 [-5.9, +2.8] | -0.9 [-6.6, +3.6] |
| Soybean oil, 13 | -5.1 [-8.6, +0.1] | -2.0 [-4.4, +1.3] | +1.3 [-2.5, +5.6] | **-16.6 [-29.7, -3.9]** | -9.2 [-18.5, +1.1] | -3.1 [-15.8, +11.6] |
| Palm oil, 1 | -1.2 [-4.0, +1.3] | **-8.2 [-14.7, -1.2]** | -1.1 [-3.7, +1.1] | -1.0 [-3.9, +1.8] | +0.5 [-3.6, +4.5] | -0.3 [-4.3, +3.0] |
| Palm oil, 4 | -0.5 [-2.0, +1.3] | +0.1 [-0.8, +1.2] | -1.0 [-4.7, +1.8] | -2.2 [-7.8, +2.9] | -1.4 [-6.2, +3.7] | **-7.1 [-15.0, -0.6]** |
| Palm oil, 13 | -0.5 [-2.0, +0.5] | **-1.2 [-2.2, -0.2]** | -0.5 [-8.3, +7.0] | **-7.6 [-17.0, -0.9]** | -6.4 [-14.5, +2.3] | -8.3 [-21.7, +2.7] |

A = own price, B = A + same-day markets, C = B + the wide panel (4, 70 and about 1,260 features). Out-of-sample R² of the predicted return is between -0.33 and +0.05; the highest values are the tree models with set B at 1 week (+0.04 soybean oil, +0.05 palm oil).

Change after the first run: the ridge model on set C gave returns of several hundred percent at two origins (2024-09-20 and 2024-09-27), because a wide-panel series that was almost constant in training jumped. Standardised features are now clipped at 5 standard deviations (ridge only; the tree results are unchanged). The first table is kept as `results/unrestricted/comparisons_first_run_unclipped.csv`; no ridge C comparison was above zero in either run.

Reading:
1. **By the registered rule nothing is predictable: 0 of 36 comparisons are above zero** (about one was expected by chance), and 6 are below zero. Against M0 the picture is the same (no interval above zero; the EWMA random walk itself is +1.2% [+0.2, +2.4] on soybean oil at 4 weeks).
2. **The only pattern in the expected place is soybean oil at 1 week with same-day markets** (trees +1.8%, R² +0.04; ridge +1.0%), the same size as the futures runs above, and not detectable here either. Nothing at 4 or 13 weeks.
3. **More data and a more flexible model made the forecast worse, not better.** The wide panel adds nothing to set B, and the tree models lose up to 17% at 13 weeks: with 400 to 900 overlapping training weeks, a flexible model fits noise.
4. What this run cannot rule out is the data it did not have, first of all the futures curve (deferred contracts). A FEDS Note of 2026-09-03 (Haag, Hottman, Tinkham, "Revisiting the forecasting potential of futures prices") reports that futures beat the no-change forecast when they stand more than 5% away from the spot price (12 commodities including corn, soy and wheat; 3 to 12 months; curve data from Haver Analytics, a paid source).

### Kronos and Time-MoE against the random walk (registered 2026-11-11, before the run)

After the unrestricted run the open question was whether a better pretrained model exists. Two candidates from a web search are tested zero-shot, univariate: **Kronos** (a foundation model trained on financial candlestick data; `NeoQuasar/Kronos-base`, 102M parameters, MIT) and **Time-MoE** (the best model of a 2026 preprint on USDA monthly farm prices, arXiv 2601.06371; `Maple728/TimeMoE-200M`, Apache-2.0). Chronos-2, TimesFM-2.5 and TiRex were tested on 2026-10-17. Code: `src/new_models.py`, `src/new_models_predict.py` (which records the checkpoints, the Kronos code commit and the separate environment Time-MoE needs); output: `results/new_models/`.

- **Targets, origins, horizons:** soybean oil and palm oil (USD); weekly origins of the test period only (from 2021-01-01; nothing is fitted or tuned, so earlier origins are not needed); 1, 4 and 13 weeks.
- **Input:** the last 512 weeks known at the origin (Kronos's maximum context, used for both). Kronos takes weekly candles: for palm oil the first, highest, lowest and last daily price released in the week; for soybean oil, which has one price per week, the open is the previous week's price and high and low are the larger and smaller of the two. No volume. Time-MoE takes the weekly price, standardised over the context as its authors instruct.
- **Forecast:** Kronos, the mean of 20 sampled paths (temperature 1.0, top-p 0.9, the documented defaults; seed fixed); Time-MoE, its point forecast. The predicted price at week h becomes a predicted log return, and the distribution is the EWMA random walk's shifted by it, as in the unrestricted run.
- **Scoring:** CRPS, paired against the EWMA random walk and against M0; 95% moving-block bootstrap, blocks of max(13, 2h) weeks; out-of-sample R² beside it.
- **Reading fixed in advance:** a model "beats the random walk" where its interval against the EWMA random walk is above zero. There are 12 comparisons (2 models, 2 oils, 3 horizons).

**Result (run 2026-11-11 to 12, after registration; `results/new_models/comparisons.csv`).** CRPS gain over the EWMA random walk, percent, test period (287 to 300 weekly origins).

| Oil, horizon | Kronos | Time-MoE |
|---|---|---|
| Soybean oil, 1 | **-590 [-1105, -215]** | **-8.8 [-14.6, -4.1]** |
| Soybean oil, 4 | **-430 [-735, -187]** | -13.8 [-32.2, +0.8] |
| Soybean oil, 13 | **-219 [-400, -46]** | -18.3 [-42.0, +6.2] |
| Palm oil, 1 | **-399 [-801, -108]** | **-7.0 [-11.5, -3.1]** |
| Palm oil, 4 | **-291 [-530, -96]** | **-18.5 [-39.4, -2.3]** |
| Palm oil, 13 | **-146 [-306, -3]** | -37.3 [-90.4, +0.5] |

Changes to the run itself: Time-MoE returns NaN with the project's transformers 5 and was run in a separate environment with transformers 4.40.1; Kronos was run one origin at a time (larger batches were slower on the Apple GPU); the prediction files are CSV, not parquet.

Reading:
1. **Neither model beats the random walk: 0 of 12 comparisons are above zero, 9 are below.**
2. **The Kronos numbers measure the registered input, not a market view.** Kronos standardises the whole context and its tokenizer covers a limited range. With 512 weeks of context the 2021-2022 prices stand 2 to 4 standard deviations above the context mean, and the predicted 1-week return falls with that distance (correlation -0.84): -1% on average when the last price is within 1 standard deviation, -31% between 2 and 3, -74% above 3. A model that reads a 10-year window this way cannot be used on a price level that has left its past range.
3. Time-MoE shows the same direction in a milder form (correlation -0.37; average predicted 13-week return -8%): it pulls the forecast toward the level of the last 10 years.
4. A run with shorter contexts (104 and 52 weeks), added after seeing this result, follows below.

**Shorter contexts (post hoc, run 2026-11-12 after the result above; same files, models `*_ctx104` and `*_ctx52`).** CRPS gain over the EWMA random walk, percent, test period.

| Oil, horizon | Kronos 512, 104, 52 weeks | Time-MoE 512, 104, 52 weeks |
|---|---|---|
| Soybean oil, 1 | -590, -565, -23 | -8.8, -11.3, -10.9 |
| Soybean oil, 4 | -430, -347, -162 | -13.8, -31.2, -26.6 |
| Soybean oil, 13 | -219, -162, -124 | -18.3, -41.8, -31.1 |
| Palm oil, 1 | -399, -345, -27 | -7.0, -6.1, -8.9 |
| Palm oil, 4 | -291, -201, -80 | -18.5, -14.2, -17.2 |
| Palm oil, 13 | -146, -105, -80 | -37.3, -23.1, -19.1 |

Every interval of the 24 shorter-context comparisons is below zero. A one-year context removes most of Kronos's range problem at 1 week (-23% and -27% instead of several hundred percent) but leaves it far behind the random walk at every horizon; Time-MoE does not improve. **Over the three contexts, 0 of 36 comparisons are above zero.** Together with Chronos-2, TimesFM-2.5 and TiRex (2026-10-17), five pretrained models have now been tested on these two prices and none adds to a volatility-scaled random walk; the two tested here subtract from it.

### Simple models and seasonality, from the instructor's suggestions (2026-11-20; not registered, run after the meeting)

On 2026-11-20 the course instructor suggested: forecast 1 week ahead first; look at validation before test; get to know the data with an ARIMA fit (differencing, AR and MA orders); check for seasonality; try moving averages, Holt-Winters or SARIMA as baselines; and smooth the noise by forecasting monthly averages. Code: `src/prof_ideas.py`; output: `results/prof_ideas/`. Public data only.

- **Targets and origins:** soybean oil and palm oil (USD), the scored origins of main's `shortlist_bps` run (validation: to 2020, 40 origins; test: from 2021, 72 to 75 origins), horizons 1, 2, 4, 8 and 13 weeks. The script's random walk reproduces main's M0 CRPS on all 1,142 forecasts (largest difference 5e-16).
- **Models:** each changes only the centre of the forecast. Its distribution is M0's spread shifted by the model's point forecast, so a gain means the point forecast carries signal. Drift; the 4- and 13-week moving average of the price; simple exponential smoothing; Holt-Winters (damped trend, 52-week additive season, last 10 years); ARIMA with the order chosen by BIC on 2007-2015 and refitted at each origin; two annual Fourier pairs on weekly returns (a light SARIMA); and a seasonal mean (the average past return starting within 2 weeks of the same week of the year). `rw_vol` is the EWMA random walk of 2026-10-17 (half-life 26), kept for comparison.
- **Monthly average:** the target is the mean price over the next 4 weeks against today's price. Comparing one 4-week average with the previous one would make a pure random walk look predictable, because consecutive averages share their trend.
- **Scoring:** CRPS gain over M0 in percent (positive = better), 95% moving-block bootstrap (block 4), and out-of-sample R² of the point forecast.

**The data, 2007-2015 only.**

| | Soybean oil | Palm oil |
|---|---|---|
| Order of differencing (ADF, KPSS) | 1 | 1 |
| ARIMA order by BIC | (0,1,0): a random walk | (0,1,1); lag-1 autocorrelation of weekly returns 0.15 |
| Month-of-year effect on weekly returns | none (p = 0.39) | p = 0.011, R² 0.05; 4-week return from December +4.1% (t = 3.4), from May −3.4% (t = −2.0) |
| Volatility clustering (Ljung-Box on squared returns) | strong (p < 0.001) | strong (p < 0.001) |

**Result.** CRPS gain over M0, percent, 4 weeks ahead, test period (75 origins). Other horizons and the validation period are in `results/prof_ideas/results_*.csv` and in the readings below.

| Model | Soybean oil | Palm oil |
|---|---|---|
| Moving average, 4 weeks | **−14.2 [−24.8, −3.3]** | **−16.6 [−30.7, −6.9]** |
| Moving average, 13 weeks | **−64.8 [−102.1, −28.7]** | **−46.3 [−94.6, −16.2]** |
| Simple exponential smoothing | 0.0 (fitted smoothing = none) | 0.0 (same) |
| Holt-Winters, 52-week season | −1.5 [−8.9, +4.8] | **−11.6 [−19.0, −4.4]** |
| ARIMA | −0.3 [−1.6, +0.9] | +0.8 [−0.6, +2.5] |
| Annual harmonics | +0.3 [−3.4, +3.7] | +0.1 [−4.9, +4.4] |
| Seasonal mean | +0.5 [−3.3, +4.0] | −1.5 [−7.2, +3.7] |
| Monthly average target, ARIMA | −0.2 [−1.4, +0.9] | +1.2 [−0.9, +3.8] |
| Monthly average target, seasonal mean | +0.4 [−2.9, +3.4] | +1.3 [−3.5, +5.7] |
| `rw_vol` (spread only, zero centre) | +1.2 [−0.0, +2.8] | −0.4 [−4.1, +2.8] |

Reading:
1. **None of the simple models beats the random walk.** Moving averages and Holt-Winters are clearly worse: prices trend, so pulling the forecast back to a recent average costs accuracy. Fitted exponential smoothing chooses no smoothing at all and becomes the random walk.
2. **Seasonality does not carry over out of sample.** The palm oil month-of-year effect is there in 2007-2015, but the seasonal mean and the harmonics give no gain at 4 weeks in either period. At 1 week on the four-weekly origins they show palm gains (seasonal mean +4.4% [+0.9, +7.7], harmonics +3.3% [+0.8, +5.5]), but **on weekly origins (303 test forecasts) the same models give −0.7% [−2.7, +1.3] and −0.1% [−1.8, +1.5]**: the four-weekly result depends on which weeks were picked, as with Chronos-2 on 2026-10-17. On soybean oil the seasonal models are worse than the random walk in validation at 4, 8 and 13 weeks.
3. **The most consistent small lead is palm oil ARIMA(0,1,1):** +1.3% to +2.0% in validation at 2 and 4 weeks (intervals above zero), +0.8% to +1.1% in test (intervals include zero), and nothing at 1 week on weekly origins (−0.6% [−2.3, +1.1]).
4. **Forecasting the monthly average, judged fairly against today's price, changes nothing:** every interval includes zero.
5. **The only thing that improves the score on soybean oil is still the spread:** the EWMA random walk gains +0.9% to +1.9% at every horizon in test (intervals at or just above zero at 4, 8 and 13 weeks), which repeats the result of 2026-10-17.
6. Together with the earlier runs: simple statistical models, five pretrained models, drivers and a wide driver search all fail to beat a random walk on the forecast centre. These two prices behave as random walks at weekly resolution, with predictable volatility.

### Fine-tuned Chronos-2 (design fixed before the run, 2026-11-20; run 2026-11-20 to 21)

The instructor's main question was whether any part of Chronos-2 can be trained. It can: `Chronos2Pipeline.fit` fine-tunes a copy of the model. Code: `src/chronos2_finetune.py`; output: `results/chronos2_finetune/`. Run on a laptop GPU (RTX 3060, 6 GB) with GPU memory capped at 60% and a pause whenever the GPU reached 80 °C.

- **Check:** zero-shot Chronos-2 in this script (same pinned checkpoint, GPU) reproduces main's M1 on all 1,142 forecasts (largest quantile difference 0.0006 in log-return units).
- **Settings:** full fine-tuning (learning rate 1e-6, the library default; batch 32; 13-week prediction length) on {the two oils; the two oils plus soybeans, corn, wheat, Brent and palm oil in ringgit} × {250, 1000} steps. Inputs are main's M1 inputs: the full weekly price history at each origin.
- **Protocol:** fine-tune on prices up to the week before the first validation origin (2017-12-22) and score the validation origins (to 2020); pick the setting with the lowest validation CRPS relative to M1 over both oils and all horizons; refit it on prices up to 2021-01-15 and score the test origins once. The other three settings are also refitted and are post hoc.
- **Reading fixed in advance:** fine-tuning helps if the chosen setting's test CRPS gain over M1 at 4 weeks has an interval above zero.
- **Change during the run:** the related prices go back decades (Brent to 1987) and the first related setting ran out of GPU memory, so the training context was capped at 768 weeks (1024 also ran out). The oil series are at most 719 weeks long, so the oils settings are unaffected. A half-batch retry was added for memory errors; it was never used.

**Validation:** every setting is worse than zero-shot Chronos-2. Mean CRPS relative to M1: oils 250 steps 1.10, oils 1000 steps 1.26, related 250 steps **1.07 (chosen)**, related 1000 steps 1.11.

**Test, chosen setting (oils plus related prices, 250 steps).** CRPS gain, percent.

| Oil, horizon | vs M1 Chronos-2 zero-shot | vs M0 random walk |
|---|---|---|
| Soybean oil, 1 | **−11.1 [−17.9, −4.8]** | **−12.3 [−23.2, −1.9]** |
| Soybean oil, 4 | +1.3 [−3.4, +5.8] | +1.2 [−6.2, +7.4] |
| Soybean oil, 13 | −0.4 [−2.6, +2.4] | +3.3 [−5.5, +11.2] |
| Palm oil, 1 | **−9.8 [−17.0, −2.6]** | **−11.4 [−19.0, −2.9]** |
| Palm oil, 4 | −1.4 [−4.8, +1.4] | −0.3 [−4.8, +4.0] |
| Palm oil, 13 | −1.6 [−5.3, +1.4] | −1.6 [−7.0, +4.3] |

At 4 weeks, test: fine-tuning on the oils alone for 1000 steps loses 40% to M1 on palm oil and 38% on soybean oil; no setting has an interval above zero against M1 or M0.

Why it hurts, 4 weeks ahead (both oils pooled):

| Setting | Mean size of the median forecast, test | 90% coverage, test |
|---|---|---|
| Zero-shot | 1.2% | 0.83 |
| Related, 250 steps | 1.6% | 0.86 |
| Oils, 250 steps | 2.8% | 0.79 |
| Oils, 1000 steps | 5.9% | 0.66 |

Reading:
1. **Fine-tuning does not help: by the reading fixed in advance, the answer is no** (palm oil −1.4% [−4.8, +1.4], soybean oil +1.3% [−3.4, +5.8] against M1 at 4 weeks). At 1 week it is clearly worse on both oils.
2. **The more it trains, the worse it gets.** Fine-tuning teaches the model to make directional calls: the median moves away from zero (1.2% to 5.9% on average) while the intervals stay about as wide, so coverage drops. Two oils give about 1,400 weeks of data in all; the model learns the trends of the training years, and those trends do not continue.
3. **More series help a little but not enough.** Adding five related prices makes the damage smaller (related settings are closest to zero-shot) but never turns it into a gain.
4. This answers the instructor's question: Chronos-2 can be trained, and on these prices training it makes it worse. Zero-shot Chronos-2, which stays close to "no change", is the better use of the model.

### Palm oil study for the process report (2026-11-23 to 2026-11-26)

The code behind `reports/2026-11-26_process_report.md` and its figures. Target: palm oil (USD), the h-week log return, weekly Friday origins from 2016 (main's `palm_ref1` grid, 104 warm-up origins, scored from 2017-12-29), validation = origins to 2020-12-31, test = from 2021-01-01. Every model is refitted at each origin on the data released by then. Scores: CRPS on 99 quantiles, gain over the random walk with a 95% moving-block bootstrap (block max(13, 2h)). Each script's docstring states its design and, where one was fixed before the run, its reading.

**Data rules.** `fetch_mpob_stocks.py` scrapes MPOB monthly stocks and production into `explore/data/` (gitignored): MPOB's terms for academic use are not confirmed, so the data is not shared and is not used by the final model; `palm_frontier.py` reads it for the fundamentals screen. It loads the file when it is imported, so every script that imports it, including `palm_stats.py` and `palm_recipe_garch.py`, needs the file to exist even where the model does not use it. `palm_futures.py` and `report_figs.py` read the Yahoo Finance palm oil futures (`CPO=F`) written by `futures_data.py`: exploration only, as for every futures result in this file. `palm_levels.py` plots price levels and is for local use only.

Run from the repository root with main's data built:

```bash
# 1. main-runner backtests (configs in explore/configs; outputs in results/<run_name>)
for c in palm_ref1 palm_ref4 palm_c2soy1 palm_c2x1 palm_c2drivers palm_design_soypogo soy_ref1; do
  OMP_NUM_THREADS=4 python -m undercurrent.backtest.run --config explore/configs/$c.yaml
done
# 2. exploration data
python explore/src/fetch_mpob_stocks.py               # MPOB stocks and production (not shared)
python explore/src/futures_data.py                    # Yahoo futures, incl. CPO=F (exploration only)
# 3. EDA and first models
python explore/src/palm_screen.py                     # 2008-2015 screen: momentum, seasonality
python explore/src/palm_models.py                     # random walk variants, momentum, Chronos-2 variants
python explore/src/palm_diag.py                       # out-of-sample R² of each centre, by year (post hoc)
python explore/src/palm_pred_vs_actual.py <fig dir> 4 # predicted vs actual 4-week change
python explore/src/palm_monthly.py                    # monthly aggregation
python explore/src/palm_waves.py <fig dir>            # why overlapping 4-week changes look seasonal
python explore/src/palm_leadlag.py <fig dir>          # lead-lag with soybean oil
python explore/src/palm_lag_ecm.py                    # lags and error correction (soybean oil)
python explore/src/palm_driver_screen.py              # Chronos-2 + each driver
python explore/src/palm_drivers_final.py              # driver regression chosen on validation (winner's curse)
python explore/src/palm_regime.py                     # calm / turbulent switching
python explore/src/palm_events.py <fig dir>           # errors over time and events
# 4. volatility, constrained regression, selection, combinations
python explore/src/palm_frontier.py                   # rvd, HAR, constrained regression, ACI
python explore/src/palm_select.py                     # online model selection vs equal average
python explore/src/soy_replicate.py                   # the recipe transferred to soybean oil
python explore/src/palm_design_compare.py             # project design M0-M5 vs the recipe
python explore/src/palm_strict.py build && python explore/src/palm_strict.py combine 1 2 4 8 13
python explore/src/palm_strict_compare.py             # strict Path A vs Path B, soybean oil only
python explore/src/palm_stats.py                      # ARMA, ETS, Theta, Holt, GARCH, seasonal mean
python explore/src/palm_recipe_garch.py               # GARCH in place of rvd; the clean version
# 5. other model families
python explore/src/palm_tirex2.py && python explore/src/palm_tirex2_score.py   # TiRex-2 (explore/.packages)
python explore/src/palm_lgb.py build && python explore/src/palm_lgb.py score   # LightGBM (explore/.packages)
# 6. futures and the report
python explore/src/palm_futures.py explore/data/clean # futures in the constrained regression, with placebo
python explore/src/report_figs.py reports/figures/process_report explore/data/clean
```

Extra packages for step 5, installed only into `explore/.packages`: `pip install --no-deps --target explore/.packages tirex-2==0.5.0 narwhals==2.29.0 lightgbm==4.7.0 scipy==1.18.1`.

The process report's final model (Section 7), exploration only because its futures are from Yahoo Finance: daily GARCH(1,1) spread plus the constrained-regression centre with palm momentum, soybean oil and three palm futures features; CRPS gain over the random walk +5.6 / +5.6 / +3.9% at 1 / 2 / 4 weeks over 2018-2026, every interval above zero; the random walk at 8 and 13 weeks. The final configuration was chosen after the test period had been seen (from three futures variants); the futures effect itself passed a reading fixed in advance and a placebo with the futures shifted by 104 weeks. The model in the handoff document is the public-data version, the same without the futures features: +2.7 / +3.3 / +2.4% over 2018-2026.
