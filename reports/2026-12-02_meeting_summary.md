# Final results: summary for the Dec 2 meeting

**Bottom line.** On the project's question, Path A against Path B, there is no clear winner: with soybean oil as the driver, Path B with a simple average was 1 to 2 points ahead of Path A over 2018–2026, but not significantly, and BPS did worse than a simple average. Neither path beats the random walk reliably. A small model of our own does. A random walk whose range follows recent volatility (GARCH) is about 2% better than the plain random walk, and a small constrained regression on soybean oil lifts that to about 3% at 1, 2 and 4 weeks (test period, every interval above zero), on public data only. With palm oil futures added, the gain is about 5%, but the futures data came from Yahoo Finance, which the project can't use, so that step is a lead and not a result. At 8 and 13 weeks nothing beats the random walk.

Full reports: the whole project with figures [`2026-11-26_process_report.md`](2026-11-26_process_report.md); exploration runs [`explore/README.md`](../explore/README.md); the Nov 13 results [`2026-11-13_meeting_summary.md`](2026-11-13_meeting_summary.md); dated decisions [`docs/decisions.md`](../docs/decisions.md).

## What we planned on Nov 13, and what happened

| # | Planned | What happened | Where |
|---|---|---|---|
| 1 | Rerun Path A and Path B with the 6 drivers left after pruning | Not run as a set. Chronos-2 with each driver alone, and with all of them together, did not hold up on the test period, so we stopped adding drivers. | [Why the drivers failed](#why-the-drivers-failed) |
| 2 | Add events: COVID, conflicts, tariffs, Indonesia's export policy | We tried event and regime switching. No reliable gain: the shocks can't be predicted in advance. | [What did not work](#what-did-not-work) |
| 3 | Train a simple model of our own | Done. This is the main result. | [Our own model](#our-own-model) |
| 4 | Add Argentina's price series, if H3L approves | Not added. | |

After Nov 13 we also tested the course instructor's suggestions (simple models, seasonality, fine-tuning Chronos-2). None beat the random walk: [What did not work](#what-did-not-work).

## What we did

- **Went back to the data.** Four findings on palm oil, 2008–2026, shaped the model: [What the data says](#what-the-data-says).
- **Built a small model from those findings:** GARCH for the range, and a constrained regression for the centre.
- **Backtest:** as before, but with one forecast every week instead of every 4 weeks. Validation is forecasts made in 2018–2020; test is 2021–2026.
- **Scores:** CRPS (lower is better), shown as the % gain over the random walk, with a 95% interval from a moving-block bootstrap (blocks of 13 weeks or more).

## What the data says

- **Volatility comes in clusters.** Calm years have an annual volatility of about 15%. In 2008, 2020 and 2022 it reached 60 to 80%. So the forecast range has to change over time; the random walk's fixed range is too wide in calm years and too narrow in a shock. ([figure](figures/process_report/fig1_changes_and_volatility.png))
- **Direction has almost no memory; size has a lot.** This week's change says little about next week's (autocorrelation 0.12 at 1 week, about zero after 4). The size of the change stays high or low for months. ([figure](figures/process_report/fig2_acf_returns_vs_squared.png))
- **Seasonality doesn't repeat.** The average 4-week change by month in 2008–2015 and in 2016–2026 only partly agree (correlation 0.35; July, August and October flip sign). A seasonal model gained +1.2 / +1.0 / +0.6% at 1 / 2 / 4 weeks on test, with every interval including zero. Charts of overlapping 4-week changes look wavy even for a shuffled series. ([figure](figures/process_report/fig4_waves_from_overlap.png))
- **Drivers move in the same week.** Soybean oil's correlation with palm oil is 0.47 in the same week and 0.06 one week earlier. ([figure](figures/process_report/fig5_lead_lag.png))

## Why the drivers failed

- **Timing.** By the time a driver is published, the palm price has already moved. Stocks, production and El Niño also arrive a month late, and failed a screen set up in advance on 2008–2015.
- **The winner's curse.** On validation almost every driver seemed to help Chronos-2 (soybean oil plus the palm-to-diesel spread: +7% at 2 to 4 weeks). On test none did, and Chronos-2 with all drivers together was worse than the random walk (−2.8% at 1 week). The best driver regression on validation (+8%) fell to −8.5% at 8 weeks on test. With a few hundred overlapping forecasts, picking the best of many models on one period mostly picks luck.
- **The one exception is a timing edge.** We forecast the Malaysian cash price. On a Friday the latest cash price is Thursday's, but US soybean oil keeps trading after that, so it holds about one day of news the cash price doesn't show yet. ([figure](figures/process_report/fig6_timing.png))

## Our own model

- **The range: GARCH(1,1) on daily returns.** Volatility jumps when a shock hits, then decays back.
- **The centre: a small regression** of the next h-week change (scaled by volatility) on palm oil's 1- and 4-week momentum and soybean oil's change this week and last week.
- **Three guard rails,** because the signal is weak: each coefficient's sign is fixed in advance from economics, and a coefficient with the wrong sign is dropped; the fitted move is halved; and the move is capped at half a standard deviation.

CRPS gain over the random walk (%), palm oil, at 1 / 2 / 4 weeks. **Bold** means the 95% interval is above zero.

| Model | 2018–2026 | Test 2021–2026 | Validation 2018–2020 |
|---|---|---|---|
| Chronos-2 (M1) | −0.6 / +1.6 / +1.5 | −1.8 / −0.1 / −0.1 | +1.8 / **+5.0** / +4.4 |
| Chronos-2 + soybean oil (M2, Path A) | +0.4 / **+2.3** / +2.3 | −0.4 / +0.5 / +0.4 | +2.0 / **+6.0 / +5.7** |
| BPS of M1 and the regression (M4, Path B) | **+1.7** / +1.5 / 0.0 | +1.3 / +0.7 / −1.2 | **+2.5** / +3.0 / +2.2 |
| GARCH random walk | **+2.0 / +1.9** / +1.4 | **+2.0 / +2.3 / +2.3** | +1.8 / +0.9 / −0.2 |
| Constrained regression, soybean oil | **+2.7 / +3.3 / +2.4** | **+2.5 / +3.3 / +2.9** | **+3.1 / +3.4** / +1.4 |
| Equal average of GARCH, the regression and M2 | **+2.7 / +3.2 / +2.5** | **+2.1 / +2.7 / +2.4** | **+3.7 / +4.3 / +2.8** |
| Constrained regression + palm futures (exploration only) | **+5.6 / +5.6 / +3.9** | **+4.7 / +5.4 / +4.7** | **+7.5 / +6.2** / +2.3 |

![Gain over the random walk by model](figures/process_report/fig7_model_ladder.png)

- **Most of the gain comes from the range.** GARCH alone gives about 2%.
- **Path A against Path B.** Path B with a linear pool was 1 to 2 points ahead of Path A at 1 to 4 weeks, not significantly. BPS was worse than a simple average at 2 to 13 weeks. How good the driver model is mattered more than how we combined it.
- **8 and 13 weeks.** No model has an interval above zero. We recommend the random walk there.
- **Coverage.** The 90% range holds 90% of outcomes at 1 and 2 weeks, and 85% at 4 weeks, so it is slightly too narrow there.

**Why Chronos-2 looked good on validation and not on test.** It wins in trending years (2019–2020) and gives it back in the 2021–2023 shocks, when the trends reversed. It behaves like a trend follower.

![Cumulative gain over the random walk](figures/process_report/fig8_cumulative_gain.png)

## The futures lead

- Palm oil futures have the same timing edge as soybean oil: they trade after the cash price is set.
- Adding them lifts the constrained regression from +2.7 / +3.3 / +2.4% to +5.6 / +5.6 / +3.9% over 2018–2026.
- A check set up in advance (futures added to the equal-average model) gave +1.2 / +0.9 / +0.6 points, with every interval above zero.
- A placebo, the futures shifted by two years, gave no gain (−0.1 points). So the gain comes from the futures' information, not from the extra inputs.
- **The data came from Yahoo Finance, whose terms don't allow automated download.** H3L has no data licences, so this stays a lead until there is a licensed source, for example Bursa Malaysia FCPO.

## What did not work

| Idea | Outcome |
|---|---|
| Seasonality (month-of-year average) | Not stable across periods; no gain on test |
| Monthly averages as the target | No gain once scored fairly against today's price |
| Moving averages | Clearly worse than the random walk |
| ARMA, exponential smoothing, Theta, Holt | About equal to the random walk |
| Chronos-2 zero-shot | Good in trending years, weak in 2021–2023 |
| Fine-tuning Chronos-2 | Worse than zero-shot: about −10% at 1 week, −1.4% at 4 weeks on palm oil |
| TiRex-2, a second pretrained model | No gain inside the combination |
| Gradient boosting (LightGBM) | Overfitted: ranges too narrow |
| Event or regime switching | No reliable gain |
| Stocks, production, El Niño | Failed the screen set up in advance |
| Many drivers into Chronos-2 | Gains on validation, losses on test |
| BPS, learned weights, picking the recent best model | All worse than an equal average |

## Limits

- **The final setup was chosen after seeing the test results.** The test period was looked at many times during the project. The setup should be confirmed on data after October 2026.
- **The code for the GARCH and constrained-regression models is not in the repository yet.** The numbers above come from the process report. The building blocks (a GARCH random walk on weekly returns, the same-day futures signal) are in [`explore/`](../explore/README.md).
- **These models were built for palm oil.** On soybean oil, a random walk with a volatility-following range gains 1 to 2% at 4 weeks, and nothing else beat the random walk.
- **MPOB stocks and production** are not in the final model; their terms for academic use were not confirmed.

## Next steps

1. **Get palm oil futures from a licensed source** and rerun the futures step.
2. **Confirm the model on new data,** after October 2026.
3. **Widen the 4-week ranges** with a simple calibration step.
4. **Add the final model's code** to the repository.

## Questions for H3L

1. **Futures data.** Can H3L get palm oil futures (for example Bursa Malaysia FCPO) through a data provider?
2. **Handover.** What would you like handed over: repository access, a written report, anything else?
3. **The class presentation.** Is there anything you would not want shown? We show price changes, not prices, and label the futures step as exploration.
4. **Data terms** (still open from Nov 6). Are MPOB, CARD (Iowa State) and USDA's Grain Transportation Report acceptable for academic use and publishing?
5. **Feedback.** Anything you would have liked done differently?
