# Undercurrent

A CSC2701 project with Unilever Horizon3 AI Labs (H3L). Team: The Unsupervised.

We forecast palm oil and soybean oil prices 1 to 13 weeks ahead, and ask one question:

**When outside information might move a price (oil, exchange rates, weather), is it better to give it straight to a foundation model, or to a separate model and then combine the two?**

- **Path A:** give the drivers straight to Chronos-2, Amazon's pretrained forecasting model.
- **Path B:** build a small model on the drivers, then combine it with Chronos-2 using Bayesian Predictive Synthesis (BPS).

## What we found (final, Dec 2)

Neither path beats a no-change forecast reliably. A small model of our own does: about 3% better at 1 to 4 weeks on public data.

- **Path A against Path B: no clear winner.** With soybean oil as the driver, Path B with a simple average was 1 to 2 points ahead of Path A over 2018–2026, but the difference could be chance. BPS did worse than a simple average.
- **Chronos-2 on its own is not enough.** On palm oil it was 5.0% better than the random walk at 2 weeks in 2018–2020, then −0.1% in 2021–2026. It follows trends, and the trends reversed in 2021–2023. Fine-tuning it on our data made it worse (about −10% at 1 week).
- **Drivers move with palm oil, not before it.** We screened about 25. In the same week, soybean oil's correlation with palm oil is 0.47; one week earlier it is 0.06. Many drivers looked good in 2018–2020 and none held up in 2021–2026.
- **The size of the next move is predictable; its direction is not.** A random walk whose range follows recent volatility (GARCH) is about 2% better than the plain random walk.
- **There is one small timing edge.** US soybean oil trades after the Malaysian cash price is set, so on a Friday it holds about one day of news that the cash price doesn't show yet. A small regression on it lifts the gain to about 3%.
- **A lead, not a result: palm oil futures take it to about 5%.** They have the same timing edge. The futures data came from Yahoo Finance, which the project can't use.
- **At 8 and 13 weeks nothing beats the random walk.**

## The models

| | Model | In plain words |
|---|---|---|
| M0 | Random walk | Assumes no change. The baseline to beat |
| M1 | Chronos-2 | The pretrained model, used as it comes, on the price history alone |
| M2 | Chronos-2 + drivers | **Path A** |
| M3 | Driver model | Our own regression of the price change on the drivers |
| M4 | BPS of M1 + M3 | **Path B** |
| M5 | Linear pool of M1 + M3 | A simpler way to combine the two |
| | GARCH random walk | No change, but the range widens and narrows with recent volatility |
| | Constrained regression | The GARCH range, with its centre moved slightly by palm oil's recent momentum and soybean oil's latest change. Each sign is fixed in advance, and the move is halved and capped |

## Results on palm oil

Each number is how much lower the forecast error (CRPS) is than the random walk's, in percent, at 1 / 2 / 4 weeks. **Bold** means the 95% confidence interval is above zero.

| Model | 2021–2026 (test) | 2018–2026 |
|---|---|---|
| Chronos-2 (M1) | −1.8 / −0.1 / −0.1 | −0.6 / +1.6 / +1.5 |
| Chronos-2 + soybean oil (M2, Path A) | −0.4 / +0.5 / +0.4 | +0.4 / **+2.3** / +2.3 |
| BPS of Chronos-2 and the regression (M4, Path B) | +1.3 / +0.7 / −1.2 | **+1.7** / +1.5 / 0.0 |
| GARCH random walk | **+2.0 / +2.3 / +2.3** | **+2.0 / +1.9** / +1.4 |
| Constrained regression, soybean oil | **+2.5 / +3.3 / +2.9** | **+2.7 / +3.3 / +2.4** |
| Constrained regression + palm futures (exploration only) | **+4.7 / +5.4 / +4.7** | **+5.6 / +5.6 / +3.9** |

- These results use one forecast every week. The Nov 13 tables used one every 4 weeks and 7 drivers; they are in [`reports/2026-11-13_meeting_summary.md`](reports/2026-11-13_meeting_summary.md).
- **The code for the last three rows is in [`explore/src/`](explore/README.md#palm-oil-study-for-the-process-report-2026-11-23-to-2026-11-26):** `palm_stats.py` (GARCH random walk), `palm_recipe_garch.py` (constrained regression), `palm_futures.py` (the futures step, with its placebo), and `report_figs.py`, which computes this table and the figures. The run order is in that section. Two limits: `palm_futures.py` and `report_figs.py` read the Yahoo Finance futures, and `palm_stats.py` and `palm_recipe_garch.py` load the MPOB stocks file when they start, although the soybean oil model does not use it. Neither file is shared.
- The last two rows' setup was chosen after seeing the 2021–2026 results, so it should be confirmed on new data.
- These models were built for palm oil. On soybean oil, a random walk with a volatility-following range gains 1 to 2% at 4 weeks, and nothing else beat the random walk.

## Figures

**Every main model against the random walk, 2018–2026.** Bars are the average gain; lines are 95% intervals. The last group, "Constrained regression + futures (final)", includes Yahoo Finance futures, exploration only.

![Gain over the random walk by model](reports/figures/process_report/fig7_model_ladder.png)

**When the gains happen.** A line going up means the model is beating the random walk in that period. Chronos-2 wins in trending years and gives it back in the 2021–2023 shocks. The blue line includes Yahoo Finance futures, exploration only.

![Cumulative gain over the random walk](reports/figures/process_report/fig8_cumulative_gain.png)

## Reports

- Handoff to H3L (what we built, status, access, how to run, next steps): [`docs/handoff.md`](docs/handoff.md)
- Summary for the Dec 2 meeting: [`reports/2026-12-02_meeting_summary.md`](reports/2026-12-02_meeting_summary.md)
- The whole project, with all nine figures: [`reports/2026-11-26_process_report.md`](reports/2026-11-26_process_report.md)
- Exploration runs (volatility models, futures, simple models, seasonality, fine-tuning): [`explore/README.md`](explore/README.md)
- Nov 13, all six models with 7 drivers: [`reports/2026-11-13_meeting_summary.md`](reports/2026-11-13_meeting_summary.md)
- How we chose the drivers: [`reports/driver_study.md`](reports/driver_study.md)

## Decisions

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

## What's next

1. Get palm oil futures from a licensed source (for example Bursa Malaysia FCPO) and rerun the last step.
2. Confirm the model on data after October 2026.
3. Widen the 4-week ranges: the 90% range held the real outcome 85% of the time.
4. Move our palm oil model from `explore/src/` into the main package, so it runs through the main backtest runner.

## Milestones

| Milestone | Status |
|---|---|
| Data pipeline and first models (Oct 15) | done: [`reports/2026-10-15_baselines.md`](reports/2026-10-15_baselines.md) |
| Task 1: all six models with Brent; first look at 9 drivers (Oct 30) | done: [`reports/earlier_results.md`](reports/earlier_results.md) |
| Driver study: 15 candidates, shortlist of 7 (Nov 6) | done: [`reports/driver_study.md`](reports/driver_study.md) |
| Driver selection and the 7-driver backtest (Nov 13) | done: [`reports/2026-11-13_meeting_summary.md`](reports/2026-11-13_meeting_summary.md) |
| Simple models, seasonality and fine-tuning (Nov 20) | done: [`explore/README.md`](explore/README.md) |
| Our own model and the process report (Nov 26) | done: [`reports/2026-11-26_process_report.md`](reports/2026-11-26_process_report.md); code in [`explore/`](explore/README.md) |
| Task 2: more commodities, calm vs shock periods | not done: we went back to the palm oil data instead |

## Limits

- **The sample is small.** With one forecast every 4 weeks there are 72 to 75 test forecasts per horizon. Weekly forecasts give about 300, but they overlap, so differences of a point or two can't be told apart from chance.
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
explore/            exploration runs, and the scripts for the final palm oil model
notebooks/          the Task 1 notebook (outputs stripped)
reports/            results
src/undercurrent/   data/, models/, backtest/, analysis/
tests/              pytest, run in CI
```

This repository is public: no raw data, keys or `.env` in git. Team workflow: [CONTRIBUTING.md](CONTRIBUTING.md).
