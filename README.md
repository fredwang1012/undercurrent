# Undercurrent

CSC2701 project with Unilever Horizon3 AI Labs (H3L). Team: The Unsupervised.

**Question.** Should commodity price drivers go straight into a foundation model, or into a separate model that is then combined with it?

- **Path A:** Chronos-2 with the drivers as covariates (M2).
- **Path B:** a Bayesian driver model (M3) combined with Chronos-2 by Bayesian Predictive Synthesis (M4).

Targets: palm oil and soybean oil, in USD. Primary comparison: **M4 vs M2 at 4 weeks**, by CRPS.

## Findings (Nov 13)

- **Chronos-2 vs random walk:** no detectable difference at any horizon, on either oil.
- **Adding the 7 drivers:** no detectable gain, as covariates (M2) or through BPS (M4).
- **Path A vs Path B:** undecided.
- **BPS:** changes interval width, not accuracy. Soybean oil coverage 0.79 to 0.85; palm too wide (0.97).
- **Granger tests:** no driver passes, alone or given the others. No driver predicts another.
- **13 weeks vs 8:** not shown to be better. Niño 3.4 stands out at 13 weeks in 2007–2015 (R² about 19%), with no gain in the backtest.
- **Interval width:** about 4 times wider at 13 weeks than at 1 week.

Test period: 2021–2026, one forecast every 4 weeks, 72 to 75 per horizon. Brackets are 95% CIs. Positive = the first model is better.

## Results at 4 weeks (test period)

| Model | Palm CRPS | Palm 90% coverage | Soybean oil CRPS | Soybean oil 90% coverage |
|---|---|---|---|---|
| M0 random walk | 0.0456 | 0.91 | 0.0519 | 0.80 |
| M1 Chronos-2 | 0.0451 | 0.87 | 0.0519 | 0.79 |
| M2 Chronos-2 + 7 drivers (Path A) | 0.0457 | 0.88 | 0.0535 | 0.81 |
| M3 driver model | 0.0469 | 0.88 | 0.0519 | 0.83 |
| M4 BPS of M1 + M3 (Path B) | 0.0469 | 0.97 | 0.0517 | 0.85 |
| M5 linear pool of M1 + M3 | 0.0452 | 0.88 | 0.0517 | 0.80 |

| Comparison at 4 weeks | Palm | Soybean oil |
|---|---|---|
| Chronos-2 vs random walk (M1 vs M0) | +1.1% [−2.9%, +5.1%] | −0.1% [−7.0%, +6.1%] |
| Drivers as covariates (M2 vs M1) | −1.2% [−4.1%, +3.2%] | −3.0% [−6.5%, +2.3%] |
| Drivers through BPS (M4 vs M1) | −3.9% [−8.2%, +0.3%] | +0.4% [−3.2%, +5.1%] |
| Path B vs Path A (M4 vs M2) | −2.6% [−8.4%, +1.6%] | +3.3% [−2.2%, +7.9%] |

Every interval includes zero. Across all horizons, one difference is detectable: M4 worse than M1 on palm at 2 weeks (−4.7% [−9.2%, −0.1%]).

## Figures

**Cross-correlation diagram** (lags 1 to 13, 2007–2015):

![Cross-correlation diagram](reports/figures/driver_study/cross_correlation_overview.png)

**Chronos-2 zero-shot, 4 weeks, test period** (returns, not prices):

![Chronos-2 zero-shot, palm oil, 4 weeks](reports/figures/shortlist_bps_test/m1_chronos2_palm_oil_usd_h4.png)

![Chronos-2 zero-shot, soybean oil, 4 weeks](reports/figures/shortlist_bps_test/m1_chronos2_soybean_oil_h4.png)

## Reports

- Every horizon, more figures, the data search: [`reports/2026-11-13_meeting_summary.md`](reports/2026-11-13_meeting_summary.md)
- Models and BPS: [`reports/shortlist_bps_evaluation_test.md`](reports/shortlist_bps_evaluation_test.md)
- Chronos-2 with each driver alone: [`reports/shortlist_chronos_each_evaluation_test.md`](reports/shortlist_chronos_each_evaluation_test.md)
- Driver selection: [`reports/driver_study.md`](reports/driver_study.md)

## Decisions

| Date | Decision |
|---|---|
| Nov 6 | **Public data only:** H3L has no licences. Freight, soybean meal, canola and sugar dropped. |
| Nov 6 | **Horizons:** 1, 2, 4, 8 and 13 weeks. |
| Nov 6 | **7 drivers,** chosen on 2007–2015 data: Brent, USD/MYR, INR, dollar index, Niño 3.4, corn, soybeans. |
| Nov 10 | **Corn kept over wheat,** by a rule set before the test. |
| Nov 10 | **Validation to 2020, test from 2021.** |
| Nov 10 | **Pruning drops corn** (near-tie): a 6-driver "golden set" candidate, not yet run as a set. |
| Nov 11 | **Figures show returns only,** until the data terms are settled. |

Reasons and rules: [`docs/decisions.md`](docs/decisions.md).

## Exploration (not a deliverable)

Yifei's runs in [`explore/`](explore/README.md):

- **Same-day futures in Chronos-2:** +0.8% [0.0%, 1.6%] (soybean oil) and +1.5% [0.6%, 2.4%] (palm) at 1 week. Partly a fresher price. **Yahoo data: the project cannot use it.**
- **Chronos-2 averaged with a random walk, no drivers:** +3.3% [1.2%, 6.1%] and +2.3% [0.5%, 4.0%] over Chronos-2 at 1 week; no better than the random walk itself. Public data, reproduced on main.
- **4 weeks or longer:** nothing detectable.

## Open questions for H3L

1. **Data terms:** are MPOB, CARD and USDA fine for academic use and publishing?
2. **Dollar index or BRL?** We keep the dollar index.
3. **Niño 3.4 at 13 weeks:** keep scoring it in Task 2? Any longer weather history?
4. **"2014" data:** was the other group's source Statista (monthly)?
5. **Non-commercial terms:** do the Chinese exchanges' and CEPEA's terms cover this project? They have canola and sugar.
6. **Argentina's official export prices (MAGyP):** acceptable source? Daily from 1993.
7. **Price-level figures:** may the repo show prices, not only returns?

Also open: Task 2 targets, a weather dataset from H3L, log returns for M2's drivers.

## Next steps

1. Run M2, M3 and M4 with the pruned 6-driver set.
2. Add events (COVID, conflicts, tariffs, Indonesia's export policy).
3. Train our own simple model.
4. Add the MAGyP series, if H3L approves the source.

## Milestones

| Milestone | Status |
|---|---|
| Data pipeline with release dates, baselines M0–M2 (Oct 15) | done: [`reports/2026-10-15_baselines.md`](reports/2026-10-15_baselines.md) |
| Task 1: M0–M5 on both oils with Brent; first screening of 9 drivers (Oct 30) | done: [`reports/earlier_results.md`](reports/earlier_results.md) |
| Driver study: 15 candidates, shortlist of 7 (Nov 6) | done: [`reports/driver_study.md`](reports/driver_study.md) |
| Driver selection and shortlist backtest (Nov 13) | done: [`reports/2026-11-13_meeting_summary.md`](reports/2026-11-13_meeting_summary.md) |
| Task 2: more commodities, calm vs shock periods (Nov 27) | started |
| Final notebook and report (Dec 7) | not started |

## Limitations

- **Small sample:** 72 to 75 test forecasts per horizon, about 25 independent ones at 13 weeks.
- **Chronos-2 may have seen these prices:** released 2025-10-20, after most of the test period.
- **No vintages** for Niño 3.4, rainfall and MPOB data: today's values with a release lag.

## How it works

- **Data.** Every series is stored with its release date. A forecast made on a Friday sees only values released by that day: [`docs/pipeline.md`](docs/pipeline.md).
- **Targets.** Palm oil: MPOB daily price in USD. Soybean oil: USDA Iowa crude soybean oil.
- **Models.** Each outputs 99 quantiles of the h-week log return: [`docs/models.md`](docs/models.md).
- **Leakage tests.** Changing any data released after a cutoff leaves every earlier forecast identical.

## Run

```bash
pip install -r requirements.txt -r requirements-dev.txt && pip install -e .
cp .env.example .env    # add FRED_API_KEY

OMP_NUM_THREADS=4 python -m undercurrent.backtest.run --config configs/shortlist_bps.yaml
python -m undercurrent.backtest.evaluate --run shortlist_bps --period test
```

Build the data first: each series has `python -m undercurrent.data.<id>.fetch_<id>` and `prepare_<id>` ([`docs/drivers.md`](docs/drivers.md)). Resuming a stopped run and timings: [`docs/run_backtests.md`](docs/run_backtests.md).

## Layout

```
configs/            run configs and series.yaml
data/               raw/ and clean/, gitignored
docs/               pipeline, models, drivers, decisions, how to run
explore/            exploration runs, not deliverables
reports/            results
src/undercurrent/   data/, models/, backtest/, analysis/
tests/              pytest, run in CI
```

Private repo: no raw data, keys or `.env` in git. Team workflow: [CONTRIBUTING.md](CONTRIBUTING.md).
