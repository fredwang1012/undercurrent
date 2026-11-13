# Driver selection and shortlist backtest: summary for the Nov 13 meeting

**Bottom line.** On the test period (forecasts made from 2021 to 2026), Chronos-2 zero-shot is not detectably better or worse than the random walk at any horizon from 1 to 13 weeks, on either oil, and its rank among the six models ranges from 1st to 5th. Adding the seven shortlisted drivers does not detectably lower Chronos-2's error at any horizon, whether they go into Chronos-2 directly (M2) or through BPS (M4); the point estimates go both ways (BPS is the best model on soybean oil at 1 week, +1.8% [−3.7%, +7.7%] against Chronos-2 alone), and the one detectable difference is that BPS is worse than Chronos-2 alone on palm oil at 2 weeks (4.7% higher CRPS [0.1%, 9.2%]). What BPS changes is the intervals: Chronos-2's 90% intervals hold only 79% [69%, 88%] of soybean oil outcomes at 4 weeks, and BPS raises this to 85% [76%, 93%], but on palm oil its 4-week intervals are too wide (97% [93%, 100%]). No driver passes the Granger tests once we correct for testing many drivers, alone or given the other drivers; Niño 3.4 at 13 weeks is still the stronger of the two links in the 2007–2015 data that survive the strictest adjustment, across all horizons (R² about 19%; the other is wheat on palm at 1 week, R² 3.7%), but it does not appear as a forecast gain in the backtest. The pruning rule, set before the full per-driver run, drops corn and leaves a 6-driver "golden set" candidate, which we have not yet run as a set; **we need H3L's answer on 7 questions** (last section).

Full reports: driver study [`driver_study.md`](driver_study.md); backtest, test period [`shortlist_bps_evaluation_test.md`](shortlist_bps_evaluation_test.md) and [`shortlist_chronos_each_evaluation_test.md`](shortlist_chronos_each_evaluation_test.md); pruning, validation period [`shortlist_chronos_each_evaluation_validation.md`](shortlist_chronos_each_evaluation_validation.md); dated decisions [`docs/decisions.md`](../docs/decisions.md).

## What you asked on Nov 6, and where to find it

| # | You asked | Result in one line | Where |
|---|---|---|---|
| 1 | Select the drivers with the cross-correlation diagram and Granger tests, univariate and multivariate | No driver passes either Granger test after correction; corn stays over wheat by the rule; the Chronos-2 check drops corn, leaving 6 drivers. | [Driver selection](#driver-selection); [`driver_study.md`](driver_study.md#cross-correlation-and-granger-at-a-glance) |
| 2 | A plot of the Chronos-2 zero-shot forecasts | Fan charts at 1, 4 and 13 weeks for each oil, in returns; the 4-week ones are below. | [Chronos-2 and the other models](#chronos-2-and-the-other-models) |
| 3 | Run all the other models; where does Chronos-2 rank? | 1st to 5th of 6, depending on oil and horizon; never detectably different from the random walk on the test period. | [Chronos-2 and the other models](#chronos-2-and-the-other-models) |
| 4 | BPS: do the drivers improve Chronos-2 through Bayesian synthesis? | Not detectably in accuracy at any horizon; the point estimates go both ways. BPS widens Chronos-2's too-narrow soybean oil intervals toward 90%, but makes palm oil intervals too wide. | [BPS with the drivers](#bps-with-the-drivers) |
| 5 | Every horizon with a CI; interval width; is 13 weeks better than 8? | All five horizons are reported with CIs. Niño 3.4 fits better at 13 weeks than at 8 in the driver regression, but that is not an independent test; in the backtest no gain appears at 13 weeks. | [Horizons and interval width](#horizons-and-interval-width) |

## What we did

- **Drivers:** the 7-driver shortlist from the driver study (Brent, USD/MYR, INR, the dollar index, Niño 3.4, corn, soybeans), chosen on the 2007–2015 selection window only.
- **Backtest:** forecasts every 4 weeks from 2016, at 1, 2, 4, 8 and 13 weeks. Scoring starts on 2017-12-29, after 26 warm-up origins that M4 and M5 learn from. Models: M0 random walk; M1 Chronos-2 alone; M2 Chronos-2 with all 7 drivers; M3 a driver model with all 7; M4 BPS of M1 and M3; M5 a linear pool of M1 and M3. A second run gives Chronos-2 each driver alone.
- **Two periods, fixed before the runs:** validation, origins up to 2020-12-31 (40 scored origins, 2017-12-29 to 2020-12-25), used only to prune drivers; test, origins from 2021-01-01 (72 to 75 origins, by horizon), used for every result below.
- **Scores:** CRPS (lower is better) and coverage of the 90% interval. Each number comes with a 95% CI from a moving-block bootstrap over origins. "Gain" is a paired difference on the same origins: positive means lower CRPS than the reference model.

## Driver selection

All on the selection window (each oil's first week to 2015-12-31); details in [`driver_study.md`](driver_study.md).

- **Cross-correlation diagram** ([figure](figures/driver_study/cross_correlation_overview.png)). It shows lag 1 to 13 correlations for every driver and oil. About 1 cell in 20 would be marked by chance, and marked cells cluster at neighbouring lags. Two patterns stand out:
  - Niño 3.4 at lag 13 for both oils: palm −0.11 [−0.17, −0.02], soybean oil −0.10 [−0.19, −0.02];
  - wheat at lag 1: palm +0.19 [+0.08, +0.29], soybean oil +0.11 [+0.01, +0.21].
- **Univariate Granger** (does the driver's past help predict the oil?). No driver has a Holm-adjusted p below 0.05 on either oil. The smallest are USD/MYR on soybean oil (0.174), and wheat (0.388 palm, 0.472 soybean oil).
- **Multivariate Granger** (does it still help once the other drivers' past is known?). On the 8-driver set (the shortlist plus wheat), no driver is below 0.05. The smallest are USD/MYR on soybean oil (0.120) and wheat on palm (0.244). The joint test of all drivers gives p 0.158 (palm) and 0.085 (soybean oil). With all 15 studied drivers the result is the same.
- **Driver-to-driver matrix** (does one driver's past predict another's?). Over the 56 ordered pairs of the shortlist plus wheat, no cell is below 0.05 after Holm (smallest 0.387). So we find no evidence that one kept driver carries another's information with a delay.
- **Predictive regression** (the oil's next h-week change on the driver's past h-week change). At 4 weeks nothing survives Holm. At 13 weeks Niño 3.4 does for both oils: R² 19.8% [7.9%, 38.0%] for palm and 18.9% [6.7%, 32.6%] for soybean oil. It holds in both halves of the window and without 2008-09. Wheat on palm oil at 1 week also survives, even across all horizons (R² 3.7% [0.7%, 8.3%], weaker from 2012 on); palm-belt rainfall on palm oil at 13 weeks survives within its horizon only. The window holds only a few El Niño and La Niña episodes, so this is a hypothesis to test, not a finding.
- **Corn vs wheat.** The rule was set on 2026-11-10 in our notes, before the multivariate test was run, but committed at the same time as its results ([`docs/decisions.md`](../docs/decisions.md)); it was not blind to the univariate results above: keep wheat only if it alone of the two has a multivariate Holm p below 0.05 on at least one oil; otherwise keep corn. Wheat is 0.244 (palm) and 1.000 (soybean oil), and corn is 1.000 on both. Neither passes, so **corn stays and wheat is dropped.**

### Pruning with Chronos-2 (validation period)

**The rule.** It was recorded in our notes on 2026-11-10 before the full per-driver run, and first committed with its outcome (see [`docs/decisions.md`](../docs/decisions.md)). It is applied as written. Run Chronos-2 with each driver alone (m2_*driver*). At 4 weeks, on validation origins (up to 2020-12-31), drop the driver if its mean CRPS is higher than Chronos-2 alone (M1) on **both** oils. Point estimates decide.

**Gain over Chronos-2 alone at 4 weeks**, validation period (40 origins; positive = lower CRPS than M1):

| Driver | Palm oil | Soybean oil | Higher CRPS on both? | Decision |
|---|---|---|---|---|
| Brent | +1.6% [−2.7%, +5.7%] | −1.4% [−4.0%, +1.5%] | no | keep |
| USD/MYR | −1.1% [−4.7%, +2.3%] | +2.0% [−1.8%, +3.9%] | no | keep |
| INR | +0.2% [−3.4%, +4.2%] | −0.6% [−3.2%, +1.7%] | no | keep |
| Dollar index | −1.2% [−4.5%, +2.2%] | +1.9% [−1.8%, +3.9%] | no | keep |
| Niño 3.4 | +0.9% [−2.8%, +4.5%] | −0.1% [−4.6%, +2.1%] | no | keep |
| Soybeans | −0.2% [−3.1%, +1.9%] | +0.7% [−2.0%, +3.1%] | no | keep |
| **Corn** | −0.9% [−4.8%, +1.9%] | 0.0% [−2.7%, +1.6%] | **yes** | **drop** |

- **Corn is dropped by a very small margin.** On soybean oil its mean CRPS is 0.030040 against 0.030039 for Chronos-2 alone, about 0.004% higher. The report shows both as 0.0300; we took the extra decimals from the same forecasts. The rule uses the sign of the point estimate, so corn goes.
- **None of the 14 differences is detectable.** Every interval includes zero. With 40 validation origins, differences of a few percent cannot be told apart from chance. The rule is a tie-breaker set in advance, not evidence that corn hurts or that the others help.
- **The golden set candidate is 6 drivers:** Brent, USD/MYR (palm), INR, the dollar index, Niño 3.4 and soybeans. The grains family now has no member: the rule only drops drivers, so wheat does not come back.

**The same drivers on the test period** (origins from 2021, 75 origins; gain over Chronos-2 alone at 4 weeks, from [`shortlist_chronos_each_evaluation_test.md`](shortlist_chronos_each_evaluation_test.md)):

| Driver | Palm oil | Soybean oil |
|---|---|---|
| Brent | +0.4% [−1.6%, +2.7%] | −2.1% [−6.0%, +1.4%] |
| USD/MYR | −1.4% [−4.3%, +1.8%] | −1.6% [−4.4%, +3.0%] |
| INR | −0.8% [−3.6%, +1.9%] | −1.6% [−3.7%, +2.1%] |
| Dollar index | −1.9% [−4.3%, +0.7%] | −1.6% [−4.0%, +2.2%] |
| Niño 3.4 | +0.3% [−1.8%, +3.0%] | −0.4% [−2.8%, +2.6%] |
| Soybeans | −0.1% [−1.4%, +1.5%] | −2.3% [−4.8%, 0.0%], Chronos-2 alone better |
| Corn (dropped) | +1.1% [−0.6%, +2.9%] | −0.5% [−3.2%, +2.0%] |

On its own, no driver makes Chronos-2 detectably better on the test period. Soybeans make it slightly worse on soybean oil (the interval's upper end is 0.0%). Corn, which the rule dropped, has the best palm point estimate, but its interval also includes zero.

**What has not been run yet.** M2, M3 and M4 below use **all 7 shortlisted drivers, not the pruned 6**. The 6-driver set has been scored only one driver at a time (the table above). Running M2, M3 and M4 with the 6 drivers is the next step.

## Chronos-2 and the other models

Test period, from [`shortlist_bps_evaluation_test.md`](shortlist_bps_evaluation_test.md). Rank is out of 6 models by mean CRPS. "vs random walk" is Chronos-2's gain over the random walk. "Lowest CRPS" is the best-ranked model and its gain over Chronos-2 (when Chronos-2 itself ranks first, the runner-up is shown).

| Oil | h (weeks) | Chronos-2 rank | Chronos-2 vs random walk | Lowest CRPS: model, gain vs Chronos-2 |
|---|---|---|---|---|
| Palm | 1 | 5 of 6 | −1.4% [−5.9%, +3.4%] | M3 driver model, +1.5% [−3.7%, +6.6%] |
| Palm | 2 | 2 of 6 | −0.4% [−4.1%, +3.8%] | M0 random walk, +0.4% [−3.8%, +4.1%] |
| Palm | 4 | 1 of 6 | +1.1% [−2.9%, +5.1%] | Chronos-2; next M5, −0.2% [−1.2%, +0.9%] |
| Palm | 8 | 3 of 6 | −1.2% [−5.5%, +2.9%] | M0 random walk, +1.1% [−2.9%, +5.4%] |
| Palm | 13 | 2 of 6 | 0.0% [−6.2%, +7.3%] | M5 linear pool, +0.7% [−4.2%, +7.2%] |
| Soybean oil | 1 | 5 of 6 | −1.1% [−9.9%, +8.5%] | M4 BPS, +1.8% [−3.7%, +7.7%] |
| Soybean oil | 2 | 4 of 6 | −2.8% [−8.7%, +2.4%] | M0 random walk, +2.7% [−2.4%, +8.5%] |
| Soybean oil | 4 | 5 of 6 | −0.1% [−7.0%, +6.1%] | M5 linear pool, +0.5% [−0.5%, +1.7%] |
| Soybean oil | 8 | 1 of 6 | +1.9% [−6.9%, +10.1%] | Chronos-2; next M5, −0.1% [−0.6%, +0.3%] |
| Soybean oil | 13 | 1 of 6 | +3.7% [−6.3%, +12.0%] | Chronos-2; next M5, −0.7% [−5.2%, +4.2%] |

- **The gaps between models are small.** Every interval in this table includes zero. Of the 75 comparisons with Chronos-2 in the report's ranking table, one is detectable (BPS worse on palm at 2 weeks); about 4 would be by chance alone.
- **Ranks move with the horizon** because the gaps are tiny, so a rank says little on its own.
- **How reliable is Chronos-2?** On the test period it is no better than the random walk. On the validation period (2018–2020) it was better on palm oil at 1, 2 and 4 weeks: +6.5% [+0.1%, +11.7%], +9.5% [+4.8%, +13.6%] and +7.3% [+3.5%, +10.8%] ([validation report](shortlist_bps_evaluation_validation.md)). That edge did not carry into 2021–2026. All validation origins and all but the last 13 test origins (from 2025-10-24) come before Chronos-2's release on 2025-10-20, so its pretraining may have seen these prices; that would flatter Chronos-2, not hurt it. The test report's post-release window is too small to check this. This fits your expectation that foundation models are modest on event-driven commodity markets.

**Chronos-2 zero-shot, 4-week forecasts, test period** (median, 80% and 90% bands, realised return as dots; returns only, not prices):

![Chronos-2 zero-shot, palm oil, 4-week forecasts](figures/shortlist_bps_test/m1_chronos2_palm_oil_usd_h4.png)

![Chronos-2 zero-shot, soybean oil, 4-week forecasts](figures/shortlist_bps_test/m1_chronos2_soybean_oil_h4.png)

**Chronos-2 alone (M1), with the 7 drivers (M2), and BPS (M4), 4-week forecasts:**

![M1, M2 and M4, palm oil, 4-week forecasts](figures/shortlist_bps_test/compare_palm_oil_usd_h4.png)

![M1, M2 and M4, soybean oil, 4-week forecasts](figures/shortlist_bps_test/compare_soybean_oil_h4.png)

The medians of all three models stay close to zero, so they differ mainly in the width of their intervals. The 1- and 13-week charts are in the [test report](shortlist_bps_evaluation_test.md#forecast-figures).

## BPS with the drivers

Gain of M4 (BPS of Chronos-2 and the 7-driver model) over Chronos-2 alone (M1) and over Chronos-2 with the 7 drivers as covariates (M2), test period. Positive = M4 has lower CRPS.

| Oil | h (weeks) | M4 vs M1 | M4 vs M2 | M2 vs M1 |
|---|---|---|---|---|
| Palm | 1 | −1.0% [−4.9%, +2.8%] | −1.2% [−8.3%, +5.4%] | +0.2% [−5.1%, +6.1%] |
| Palm | 2 | **−4.7% [−9.2%, −0.1%]** | −2.7% [−9.0%, +3.7%] | −1.9% [−6.1%, +2.1%] |
| Palm | 4 | −3.9% [−8.2%, +0.3%] | −2.6% [−8.4%, +1.6%] | −1.2% [−4.1%, +3.2%] |
| Palm | 8 | −2.8% [−9.7%, +4.3%] | −1.9% [−10.0%, +5.6%] | −0.9% [−3.7%, +2.9%] |
| Palm | 13 | −2.4% [−14.7%, +9.6%] | +0.2% [−13.8%, +14.7%] | −2.6% [−7.9%, +2.6%] |
| Soybean oil | 1 | +1.8% [−3.7%, +7.7%] | +4.6% [−3.5%, +14.8%] | −2.9% [−11.4%, +5.3%] |
| Soybean oil | 2 | −0.1% [−6.4%, +6.8%] | +3.4% [−4.9%, +10.2%] | −3.6% [−7.9%, +2.4%] |
| Soybean oil | 4 | +0.4% [−3.2%, +5.1%] | +3.3% [−2.2%, +7.9%] | −3.0% [−6.5%, +2.3%] |
| Soybean oil | 8 | −0.8% [−5.5%, +5.7%] | +1.6% [−4.6%, +7.1%] | −2.4% [−6.7%, +2.9%] |
| Soybean oil | 13 | −5.4% [−14.2%, +4.8%] | −2.7% [−11.6%, +5.9%] | −2.6% [−6.7%, +2.7%] |

- **BPS does not make Chronos-2 detectably more accurate.** On palm oil every point estimate is negative (BPS a little worse), and at 2 weeks the difference is detectable. On soybean oil they range from +1.8% to −5.4%, and every interval includes zero.
- **The project's primary comparison, M4 vs M2 at 4 weeks, is undecided:** palm −2.6% [−8.4%, +1.6%], soybean oil +3.3% [−2.2%, +7.9%]. Neither route for the drivers beats the other.
- **Feeding the drivers straight into Chronos-2 (M2) does not detectably help either.** Every M2 vs M1 interval includes zero, and 9 of the 10 point estimates are negative. M2 gives Chronos-2 the drivers as log levels (Niño 3.4 as it is); whether to switch to log returns, per your rule 5, is still open ([README](../README.md#open-questions-for-h3l), under "also open").
- **Where BPS does help is calibration** (next section). On soybean oil, Chronos-2's intervals are too narrow at 4 and 8 weeks, and BPS widens them to intervals whose coverage CIs include 0.90. On palm oil, Chronos-2's coverage intervals already include 0.90 at every horizon, and BPS makes the intervals too wide. Intervals wider than needed raise CRPS, which is the likely reason M4 trails M1 on palm.
- **Why there is little for BPS to work with.** BPS can only add what the driver model (M3) knows, and M3 is not detectably better than the random walk at any horizon on either oil. It is detectably worse on palm at 2 weeks: −3.2% [−5.9%, −0.3%]. The same pattern appeared in Task 1 with Brent alone ([`poc_bps_evaluation.md`](poc_bps_evaluation.md)).

## Horizons and interval width

**90% intervals of Chronos-2 alone (M1) and BPS (M4), test period.** Width is in h-week log-return units (0.10 is roughly a 10% price range). Coverage is the share of outcomes inside the interval; the nominal value is 0.90.

| Oil | h (weeks) | M1 width | M1 coverage | M4 width | M4 coverage |
|---|---|---|---|---|---|
| Palm | 1 | 0.1273 [0.1139, 0.1456] | 0.89 [0.83, 0.96] | 0.1623 [0.1489, 0.1805] | 0.95 [0.89, 0.99] |
| Palm | 2 | 0.1754 [0.1568, 0.2019] | 0.85 [0.77, 0.91] | 0.2475 [0.2252, 0.2797] | 0.93 [0.87, 0.99] |
| Palm | 4 | 0.2531 [0.2237, 0.2941] | 0.87 [0.79, 0.93] | 0.3388 [0.3090, 0.3805] | 0.97 [0.93, 1.00] |
| Palm | 8 | 0.3807 [0.3395, 0.4379] | 0.86 [0.77, 0.93] | 0.5019 [0.4608, 0.5560] | 0.97 [0.92, 1.00] |
| Palm | 13 | 0.5191 [0.4674, 0.5891] | 0.90 [0.81, 0.97] | 0.6398 [0.5901, 0.7059] | 0.96 [0.88, 1.00] |
| Soybean oil | 1 | 0.1403 [0.1280, 0.1557] | 0.92 [0.87, 0.97] | 0.1354 [0.1292, 0.1429] | 0.93 [0.88, 0.97] |
| Soybean oil | 2 | 0.1798 [0.1679, 0.1947] | 0.84 [0.75, 0.91] | 0.2099 [0.2033, 0.2190] | 0.91 [0.84, 0.97] |
| Soybean oil | 4 | 0.2431 [0.2301, 0.2591] | 0.79 [0.69, 0.88] | 0.2891 [0.2809, 0.2992] | 0.85 [0.76, 0.93] |
| Soybean oil | 8 | 0.3544 [0.3360, 0.3771] | 0.73 [0.61, 0.85] | 0.4518 [0.4347, 0.4728] | 0.91 [0.84, 0.99] |
| Soybean oil | 13 | 0.4740 [0.4468, 0.5071] | 0.83 [0.72, 0.94] | 0.6462 [0.6141, 0.6893] | 0.93 [0.88, 1.00] |

- **Intervals widen with the horizon, as expected.** Chronos-2's 90% interval for palm oil is 0.1273 wide at 1 week and 0.5191 at 13 weeks, about four times wider. The widths for every model, at 80% and 90%, are in the [test report](shortlist_bps_evaluation_test.md#interval-width-by-horizon).
- **Chronos-2 is too confident on soybean oil at 4 and 8 weeks.** Its coverage intervals there end below 0.90. BPS brings both back to an interval that includes 0.90.
- **BPS is too cautious on palm oil at 4 and 8 weeks.** Its coverage intervals start above 0.90.

**Is 13 weeks significantly better than 8?**

- **In the driver regression (2007–2015): the interval excludes zero for Niño 3.4, but this is not an independent test.** Its R² is higher at 13 weeks than at 8 by +16.4 [+6.6, +31.5] points (palm) and +15.7 [+6.1, +26.9] (soybean oil), paired on the same weeks. For the other links that survive adjustment, the interval includes zero: wheat on palm −0.4 [−1.7, +12.7], palm-belt rainfall on palm +3.0 [−0.3, +8.7]. Niño 3.4 is in this comparison because its 13-week fit stood out, and the horizons other than 4 weeks were added after the 4-week results were known, so the same data chose the comparison and scored it ([driver study, "13 weeks vs 8 weeks"](driver_study.md#13-weeks-vs-8-weeks)). The backtest is the independent test.
- **In the backtest (2021–2026): no gain appears.** Neither horizon shows skill over the random walk:

  | Model, gain over the random walk | Palm, 8 weeks | Palm, 13 weeks | Soybean oil, 8 weeks | Soybean oil, 13 weeks |
  |---|---|---|---|---|
  | M1 Chronos-2 | −1.2% [−5.5%, +2.9%] | 0.0% [−6.2%, +7.3%] | +1.9% [−6.9%, +10.1%] | +3.7% [−6.3%, +12.0%] |
  | M3 driver model (includes Niño 3.4) | −2.9% [−7.0%, +2.0%] | −4.7% [−14.7%, +8.4%] | +1.2% [−4.5%, +6.2%] | −3.2% [−11.9%, +6.3%] |

  Chronos-2 with Niño 3.4 alone is no better than Chronos-2 alone at 13 weeks either: palm −1.9% [−6.1%, +2.3%], soybean oil 0.0% [−3.4%, +3.7%].
- **Why this is a weak test.** At 13 weeks with origins every 4 weeks, consecutive forecasts overlap. The effective sample is about 25 origins (Chronos-2 vs the random walk, both oils), so the intervals are wide. Your caution holds: the 13-week gain in the driver regression has not shown up as forecast skill on a second sample.

## Data

**Decisions from Nov 6.** H3L has no data licences, and the project uses public data only. Freight is dropped, because the Baltic Dry Index is licensed. Soybean meal, rapeseed/canola and sugar are dropped too, because by Nov 6 we had found no free public weekly series for any of them before 2018 ([`docs/decisions.md`](../docs/decisions.md), 2026-11-06).

**Data search since then.** We searched for free daily or weekly sources that start in 2014 or earlier.

| Source | What it has | Frequency and history | Terms | What we verified |
|---|---|---|---|---|
| **The other group's "2014" data**: most likely Statista's monthly price charts, which most likely repackage the World Bank Pink Sheet | palm oil, soybean oil, soybeans; sugar on a separate chart | monthly; Statista's charts start January 2014 | Statista: paid licence, second-hand. Pink Sheet: CC BY 4.0, free | We read the chart titles. That the group used Statista, and that Statista resells the Pink Sheet, are our inferences. |
| **Argentina, Secretaría de Agricultura (MAGyP), official FOB prices** | soybean oil, soybean meal, soybeans | daily (working days) from 1993, still updated; public JSON API | Argentina's government site is CC BY 4.0 "except where stated otherwise"; no terms page found for the MAGyP domain | We fetched the API on dates from 1993 to Nov 2026. **Terms for that domain not confirmed.** These are official reference prices for export duties, so they need checking against market prices. |
| **Zhengzhou (CZCE) and Dalian (DCE) commodity exchanges** | Zhengzhou: rapeseed, rapeseed oil and meal, sugar. Dalian: soybean oil, meal, soybeans, palm olein | daily settlement prices per contract; yearly history files (Dalian's stop at 2024) | **non-commercial** browsing and download only; no redistribution | We downloaded and read the 2014 files and the terms. Earlier years are listed but not downloaded. How to get Dalian's 2025–26 data is not verified. |
| **CEPEA/ESALQ** (University of São Paulo) | soybeans (Paranaguá), crystal sugar (São Paulo) | daily | CC BY-NC 4.0 (**non-commercial**); no retransmitting the price series | We downloaded both series and read the terms. |

So the later search found candidates for the three dropped series: MAGyP for soybean meal, and the Chinese exchanges and CEPEA for rapeseed and sugar. Their terms are open (questions 5 and 6), and the Chinese exchanges and CEPEA would count only if their non-commercial terms cover a project with Unilever. The Nov 6 drops stand until then, and nothing from this search is in the pipeline yet.

## Next steps

1. **Run M2, M3 and M4 with the pruned 6-driver set**, scored on the test period only, and compare with the 7-driver results above.
2. **Events** (from the Nov 6 discussion: COVID, conflicts, tariffs, Indonesia's export policy), as a later addition.
3. **Train our own simple model**, as a later step and kept simple.
4. **A MAGyP fetcher** for soybean oil, meal and soybeans, if H3L approves the source.

## Questions for H3L

1. **Data terms** (question 3 of Nov 6, still open). Are MPOB, CARD (Iowa State) and USDA's Grain Transportation Report acceptable for academic use and publishing?
2. **Dollar index or BRL** (question 5, still open). We keep the broad dollar index and drop the Brazilian real as a near-duplicate (+0.73). Would H3L rather have BRL, the soybean producer currency?
3. **Niño 3.4 at 13 weeks** (question 6, still open). Should Task 2 keep scoring weather drivers at 13 weeks? It has not shown a gain in the backtest so far. And does H3L have a longer ENSO or weather history to test it on more episodes?
4. **The "2014" data.** Was the other group's source Statista? If so, we would use the free World Bank original, which is monthly.
5. **Non-commercial terms.** Do the Zhengzhou and Dalian exchanges' and CEPEA's non-commercial terms cover this project with Unilever?
6. **MAGyP.** Is Argentina's official FOB price series acceptable as a public source while its terms for that domain are unconfirmed?
7. **Price-level figures and derived series.** May the repo show forecast figures in prices? Until the data terms are settled, we show returns only; price copies stay on our machines. Returns avoid showing price levels, but the realised returns can be chained into the relative price path, so do the sources' terms also cover such derived series?

## Appendix: your notes from Nov 6, mapped

| Your note | Where the result is |
|---|---|
| Cross-correlation diagram | [Driver selection](#driver-selection); the figure opens [`driver_study.md`](driver_study.md#cross-correlation-and-granger-at-a-glance) |
| "Gradual causality" (Granger) | [Driver selection](#driver-selection): univariate and multivariate Granger; [`driver_study.md`](driver_study.md#multivariate-granger) |
| Causal linear effect between drivers | [Driver selection](#driver-selection): driver-to-driver matrix; [`driver_study.md`](driver_study.md#driver-to-driver-granger) |
| Chronos 2 feed drivers? | M2 vs M1 in [BPS with the drivers](#bps-with-the-drivers), and each driver alone in [Pruning with Chronos-2](#pruning-with-chronos-2-validation-period) |
| How reliable is Chronos 2 | [Chronos-2 and the other models](#chronos-2-and-the-other-models) |
| Data first, evaluate, and then put into Chronos | Drivers chosen from the 2007–2015 data first, then pruned inside Chronos-2 on validation: [Pruning with Chronos-2](#pruning-with-chronos-2-validation-period) |
| Train model if time | [Next steps](#next-steps), item 3 |
| 13 weeks might be too long; actually significantly better? | [Horizons and interval width](#horizons-and-interval-width) |
| 2014 onward for soybean oil | [Data](#data): most likely Statista's monthly charts; question 4 |
| No licence at all | [Data](#data): freight, soybean meal, rapeseed/canola and sugar dropped |
| Select drivers | [Driver selection](#driver-selection): 7 shortlisted, 6 after pruning |
| Plot of Chronos zero-shot forecasting | [Chronos-2 and the other models](#chronos-2-and-the-other-models): fan charts |
| Comparison of Chronos zero-shot and other models and BPS | [Chronos-2 and the other models](#chronos-2-and-the-other-models) and [BPS with the drivers](#bps-with-the-drivers) |
