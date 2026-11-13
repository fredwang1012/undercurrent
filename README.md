# Undercurrent

CSC2701 project with Unilever Horizon3 AI Labs (H3L). Team: The Unsupervised.

**Question.** Should commodity price drivers go straight into a foundation model, or into a separate model that is then combined with it?

- **Path A:** Chronos-2 with the drivers as covariates (M2).
- **Path B:** a Bayesian driver model (M3) combined with Chronos-2 by Bayesian Predictive Synthesis (M4).

Targets: palm oil and soybean oil, in USD. Primary comparison: **M4 vs M2 at 4 weeks**, by CRPS.

## Where we are (Nov 13)

Walk-through for the meeting: [`reports/2026-11-13_meeting_summary.md`](reports/2026-11-13_meeting_summary.md).

1. **Chronos-2 zero-shot is not detectably better or worse than the random walk** at 1, 2, 4, 8 or 13 weeks, on either oil. Its rank among the 6 models runs from 1st to 5th.
2. **The 7 drivers do not detectably improve Chronos-2**, as covariates (M2) or through BPS (M4), at any horizon.
3. **Path A vs Path B is undecided.** M4 vs M2 at 4 weeks: palm −2.6% [−8.4%, +1.6%], soybean oil +3.3% [−2.2%, +7.9%].
4. **BPS changes the intervals, not the accuracy.** On soybean oil it widens Chronos-2's too-narrow 90% intervals (coverage 0.79 to 0.85). On palm oil it makes them too wide (0.97).
5. **No driver passes the Granger tests** after correcting for many tests, alone or given the other drivers. Niño 3.4 at 13 weeks stands out in the 2007–2015 data (R² about 19%), but gives no gain in the backtest.
6. **No driver's past predicts another driver's.** Over the 56 ordered pairs of the 7 shortlisted drivers and wheat, no Granger test passes after correction (smallest adjusted p 0.387).
7. **13 weeks is not shown to be better than 8.** Niño 3.4 fits better at 13 weeks than at 8 in the 2007–2015 data (R² higher by about 16 points), but that comparison was chosen after seeing the data. In the backtest, neither Chronos-2 nor the driver model detectably beats the random walk at 8 or at 13 weeks. Intervals widen with the horizon: Chronos-2's 90% interval for palm oil is about 4 times wider at 13 weeks than at 1 week.

Test period: forecasts made from 2021 to 2026, every 4 weeks, 72 to 75 forecasts per horizon. Every number has a 95% CI from a block bootstrap. A positive difference means the first model has lower CRPS.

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

Every interval includes zero. Across all 5 horizons the one detectable difference is M4 worse than M1 on palm at 2 weeks (−4.7% [−9.2%, −0.1%]).

## Figures H3L asked for

**Cross-correlation diagram** (lags 1 to 13, every driver and oil, 2007–2015):

![Cross-correlation diagram](reports/figures/driver_study/cross_correlation_overview.png)

**Chronos-2 zero-shot, 4-week forecasts, test period** (median, 80% and 90% bands, realised return as dots; returns, not prices):

![Chronos-2 zero-shot, palm oil, 4 weeks](reports/figures/shortlist_bps_test/m1_chronos2_palm_oil_usd_h4.png)

![Chronos-2 zero-shot, soybean oil, 4 weeks](reports/figures/shortlist_bps_test/m1_chronos2_soybean_oil_h4.png)

The 1- and 13-week charts, and Chronos-2 against M2 and M4, are in the [Nov 13 summary](reports/2026-11-13_meeting_summary.md#chronos-2-and-the-other-models).

## Full reports


- Models and BPS: [`reports/shortlist_bps_evaluation_test.md`](reports/shortlist_bps_evaluation_test.md).
- Chronos-2 with each driver alone: [`reports/shortlist_chronos_each_evaluation_test.md`](reports/shortlist_chronos_each_evaluation_test.md).
- Driver selection, with the cross-correlation diagram and the Granger tests: [`reports/driver_study.md`](reports/driver_study.md).

## Decisions

| Date | Decision |
|---|---|
| Nov 6 | **Public data only.** H3L has no data licences, so freight, soybean meal, canola and sugar are dropped. |
| Nov 6 | **Horizons: 1, 2, 4, 8 and 13 weeks.** The business mostly wants 1 and 2; 13 is kept. |
| Nov 6 | **Shortlist of 7 drivers,** chosen on 2007–2015 data only: Brent, USD/MYR, INR, the dollar index, Niño 3.4, corn, soybeans. |
| Nov 10 | **Corn over wheat,** by a rule set before the multivariate Granger test. Neither passes it. |
| Nov 10 | **Validation to 2020, test from 2021.** Drivers are pruned on validation only; results are reported on test only. |
| Nov 10 | **Pruning drops corn,** by a near-tie, leaving a 6-driver "golden set" candidate. M2, M3 and M4 above still use all 7. |
| Nov 11 | **Figures in the repo show returns only,** until the data terms are settled. |

Dates, reasons and rules: [`docs/decisions.md`](docs/decisions.md).

## Exploration (not a deliverable)

Yifei's runs in [`explore/`](explore/README.md), outside the project's design:

- **A driver known the same day helps a little at 1 week.** Each oil's own futures price, fed to Chronos-2, lowers CRPS by 0.8% [0.0%, 1.6%] (soybean oil) and 1.5% [0.6%, 2.4%] (palm). Part of this is a fresher price, not prediction. **The futures data is from Yahoo Finance, which the project cannot use.**
- **Chronos-2 averaged with a volatility-scaled random walk, no drivers,** beats Chronos-2 alone at 1 week by 3.3% [1.2%, 6.1%] and 2.3% [0.5%, 4.0%]. It does not beat the random walk itself. This uses public data only, and we reproduced it on main's data.
- **Nothing is detectable at 4 weeks or longer.**

## Open questions for H3L

1. **Data terms.** Are MPOB, CARD (Iowa State) and USDA acceptable for academic use and publishing?
2. **Dollar index or BRL.** We keep the dollar index and drop the Brazilian real as a near-duplicate. Would H3L rather have BRL?
3. **Niño 3.4 at 13 weeks.** Should Task 2 keep scoring weather drivers at 13 weeks? Does H3L have a longer weather history?
4. **The "2014" data.** Was the other group's source Statista? If so, we would use the free original, the World Bank Pink Sheet, which is monthly.
5. **Non-commercial terms.** Do the Zhengzhou and Dalian exchanges' and CEPEA's terms cover a project with Unilever? They would fill the canola and sugar gaps.
6. **Argentina's official export prices (MAGyP).** Daily from 1993 for soybean oil, meal and soybeans. Acceptable as a public source?
7. **Price-level figures.** May the repo show forecasts in prices, not only returns?

Also open from earlier: which Task 2 targets (the EU oilseed series start only in 2021), whether H3L is sending a weather dataset, and whether M2 should take the drivers as log returns.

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

- **Small sample.** 72 to 75 test forecasts per horizon; about 25 independent ones at 13 weeks. Differences of a few percent cannot be detected.
- **Chronos-2 may have seen these prices.** It was released on 2025-10-20, after most of the test period. That would flatter it, not hurt it.
- **No vintages** for Niño 3.4, rainfall and MPOB data: we use today's values with a conservative release lag.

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
