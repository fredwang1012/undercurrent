# Undercurrent

A CSC2701 project with Unilever Horizon3 AI Labs (H3L). Team: The Unsupervised.

We forecast palm oil and soybean oil prices 1 to 13 weeks ahead, and ask one question:

**When outside information might move a price (oil, exchange rates, weather), is it better to give it straight to a foundation model, or to a separate model and then combine the two?**

- **Path A:** give the drivers straight to Chronos-2, Amazon's pretrained forecasting model.
- **Path B:** build a small model on the drivers, then combine it with Chronos-2 using Bayesian Predictive Synthesis (BPS).

## What we found (Nov 13)

So far neither path helps, because the drivers we can get publicly don't tell us much about where prices go next.

- **Chronos-2 is no better than assuming the price won't change.** That holds at every horizon, for both oils.
- **Adding our 7 drivers doesn't help,** by either path. So we can't yet say which path is better.
- **BPS does make the forecast ranges more honest on soybean oil.** Chronos-2's 90% ranges held the real outcome only 79% of the time; with BPS it is 85%. On palm oil BPS overdoes it (97%).
- **No driver passes a Granger test,** which asks whether a driver's past helps predict the price. No driver predicts another driver either.
- **Forecasting 13 weeks ahead is not shown to be better than 8.** A weather index, Niño 3.4, looked promising at 13 weeks in the 2007–2015 data, but it didn't hold up in the backtest.
- **The further ahead we forecast, the wider the range:** about 4 times wider at 13 weeks than at 1 week.

These results use forecasts made from 2021 to 2026, one every 4 weeks. On 2018–2020, Chronos-2 did beat the no-change forecast on palm oil (7.3% lower error at 4 weeks [3.5%, 10.8%]); that edge is gone in 2021–2026.

## The models

| | Model | In plain words |
|---|---|---|
| M0 | Random walk | Assumes no change. The baseline to beat |
| M1 | Chronos-2 | The pretrained model, used as it comes, on the price history alone |
| M2 | Chronos-2 + drivers | **Path A** |
| M3 | Driver model | Our own regression of the price change on the drivers |
| M4 | BPS of M1 + M3 | **Path B** |
| M5 | Linear pool of M1 + M3 | A simpler way to combine the two |

## Results at 4 weeks

CRPS is the forecast error: lower is better. Coverage is how often the real outcome fell inside the model's 90% range, so it should be close to 0.90.

| Model | Palm CRPS | Palm coverage | Soybean oil CRPS | Soybean oil coverage |
|---|---|---|---|---|
| M0 random walk | 0.0456 | 0.91 | 0.0519 | 0.80 |
| M1 Chronos-2 | 0.0451 | 0.87 | 0.0519 | 0.79 |
| M2 Chronos-2 + 7 drivers (Path A) | 0.0457 | 0.88 | 0.0535 | 0.81 |
| M3 driver model | 0.0469 | 0.88 | 0.0519 | 0.83 |
| M4 BPS of M1 + M3 (Path B) | 0.0469 | 0.97 | 0.0517 | 0.85 |
| M5 linear pool of M1 + M3 | 0.0452 | 0.88 | 0.0517 | 0.80 |

The next table compares two models on the same forecast dates. A positive number means the first model had the lower error. The brackets are the 95% confidence interval: if it includes zero, the difference could be chance.

| Comparison | Palm | Soybean oil |
|---|---|---|
| Chronos-2 vs random walk (M1 vs M0) | +1.1% [−2.9%, +5.1%] | −0.1% [−7.0%, +6.1%] |
| Drivers fed to Chronos-2 (M2 vs M1) | −1.2% [−4.1%, +3.2%] | −3.0% [−6.5%, +2.3%] |
| Drivers through BPS (M4 vs M1) | −3.9% [−8.2%, +0.3%] | +0.4% [−3.2%, +5.1%] |
| Path B vs Path A (M4 vs M2) | −2.6% [−8.4%, +1.6%] | +3.3% [−2.2%, +7.9%] |

Every interval here includes zero. Across all five horizons we found one clear difference: BPS is worse than Chronos-2 alone on palm oil at 2 weeks (−4.7% [−9.2%, −0.1%]).

## Figures

**How each driver lines up with later price moves** (lags of 1 to 13 weeks, 2007–2015 data):

![Cross-correlation diagram](reports/figures/driver_study/cross_correlation_overview.png)

**What Chronos-2 forecasts on its own, 4 weeks ahead.** The line is its middle forecast, the bands are its 80% and 90% ranges, and the dots are what happened. These show price changes, not prices.

![Chronos-2 zero-shot, palm oil, 4 weeks](reports/figures/shortlist_bps_test/m1_chronos2_palm_oil_usd_h4.png)

![Chronos-2 zero-shot, soybean oil, 4 weeks](reports/figures/shortlist_bps_test/m1_chronos2_soybean_oil_h4.png)

## Reports

- Every horizon, more figures and the data search: [`reports/2026-11-13_meeting_summary.md`](reports/2026-11-13_meeting_summary.md)
- All six models: [`reports/shortlist_bps_evaluation_test.md`](reports/shortlist_bps_evaluation_test.md)
- Chronos-2 with each driver on its own: [`reports/shortlist_chronos_each_evaluation_test.md`](reports/shortlist_chronos_each_evaluation_test.md)
- How we chose the drivers: [`reports/driver_study.md`](reports/driver_study.md)

## Decisions so far

| Date | What we decided | Why |
|---|---|---|
| Nov 6 | Use public data only | H3L has no data licences. That rules out freight, soybean meal, canola and sugar |
| Nov 6 | Forecast 1, 2, 4, 8 and 13 weeks ahead | The business mostly wants 1 and 2; 13 is long, but H3L asked to keep it |
| Nov 6 | Shortlist 7 drivers: Brent, USD/MYR, INR, the dollar index, Niño 3.4, corn, soybeans | Chosen on 2007–2015 data only, so the backtest years stay untouched |
| Nov 10 | Keep corn, not wheat | We set the rule before running the test. Neither passed, so corn stayed |
| Nov 10 | Prune drivers on 2018–2020, report results on 2021–2026 | So we never choose and score on the same years |
| Nov 10 | Pruning drops corn, leaving 6 drivers | It lost by a near-tie. The results above still use all 7 |
| Nov 11 | Show price changes, not prices, in figures | Until the data terms are settled |

The full log, with each rule as written: [`docs/decisions.md`](docs/decisions.md).

## Side exploration (not a deliverable)

Yifei tried ideas outside the project's design, in [`explore/`](explore/README.md):

- **A driver known the same day helps a little at 1 week.** Giving Chronos-2 each oil's own futures price lowers the error by 0.8% [0.0%, 1.6%] on soybean oil and 1.5% [0.6%, 2.4%] on palm. Part of that is simply a fresher price. **The futures data comes from Yahoo Finance, which the project can't use.**
- **Averaging Chronos-2 with a random walk, no drivers,** beats Chronos-2 alone at 1 week by 3.3% [1.2%, 6.1%] and 2.3% [0.5%, 4.0%], but it doesn't beat the random walk itself. This uses public data, and we reproduced it.
- **At 4 weeks or longer, nothing helped.**

## Open questions for H3L

1. **Data terms.** Can we use MPOB, CARD and USDA data for academic work and publishing?
2. **Dollar index or BRL?** We kept the dollar index, since the two move together.
3. **Niño 3.4 at 13 weeks.** Should Task 2 keep testing it? Is there a longer weather history?
4. **The "2014" data.** Was the other group's source Statista? It's paid and monthly.
5. **Non-commercial terms.** Do the Chinese exchanges' and CEPEA's terms cover this project? They have canola and sugar.
6. **Argentina's official export prices (MAGyP).** Can we use them? They go back daily to 1993.
7. **Price figures.** Can the repo show prices, not only price changes?

Still open from earlier: which commodities to add in Task 2, whether H3L is sending weather data, and whether M2 should take the drivers as changes, not levels.

## What's next

1. Rerun Path A and Path B with the 6 drivers left after pruning.
2. Add events: COVID, conflicts, tariffs, Indonesia's export policy.
3. Train a simple model of our own.
4. Add Argentina's price series, if H3L approves.

## Milestones

| Milestone | Status |
|---|---|
| Data pipeline and first models (Oct 15) | done: [`reports/2026-10-15_baselines.md`](reports/2026-10-15_baselines.md) |
| Task 1: all six models with Brent; first look at 9 drivers (Oct 30) | done: [`reports/earlier_results.md`](reports/earlier_results.md) |
| Driver study: 15 candidates, shortlist of 7 (Nov 6) | done: [`reports/driver_study.md`](reports/driver_study.md) |
| Driver selection and the 7-driver backtest (Nov 13) | done: [`reports/2026-11-13_meeting_summary.md`](reports/2026-11-13_meeting_summary.md) |
| Task 2: more commodities, calm vs shock periods (Nov 27) | started |
| Final notebook and report (Dec 7) | not started |

## Limits

- **The sample is small.** There are 72 to 75 test forecasts per horizon, and only about 25 independent ones at 13 weeks, so differences of a few percent can't be told apart from chance.
- **Chronos-2 may have seen these prices.** It was released in October 2025, after most of the test period. That would make it look better, not worse.
- **Some series have no revision history** (Niño 3.4, rainfall, MPOB). We use today's values with a cautious release delay.

## How it works

- **Data.** Every value is stored with the date it became public. A forecast made on a Friday uses only what was public by that day: [`docs/pipeline.md`](docs/pipeline.md).
- **Prices.** Palm oil: the Malaysian Palm Oil Board's daily price, in USD. Soybean oil: USDA's Iowa crude soybean oil price.
- **Forecasts.** Each model gives a range for the price change over the next h weeks, as 99 quantiles: [`docs/models.md`](docs/models.md).
- **No peeking at the future.** A test changes all data released after a cutoff and checks that every earlier forecast stays the same.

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
