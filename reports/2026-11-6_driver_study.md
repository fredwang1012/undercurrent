# Driver study: summary for the Nov 6 meeting

**Bottom line.** We studied 15 candidate drivers from H3L's Oct 23 list, using only data from before the backtest (2007 to 2015). No driver shows a lagged link to palm oil or soybean oil that holds up once we correct for testing 15 drivers. Following rule 8 ("A clean null result is still a valid finding"), we propose **7 drivers, one per family**, chosen by data availability and economic story. They are the candidates to test in Task 2, not evidence that they help. **We need H3L's answer on 5 questions** (last section).

Full evidence (one card per driver, with figures): [`driver_study.md`](driver_study.md). Selection rule and dated decisions: [`docs/decisions.md`](../docs/decisions.md).

## What we did

- **Targets:** palm oil (MPOB price in MYR, converted to USD with the Bank Negara Malaysia rate) and soybean oil (USDA Iowa crude soybean oil).
- **Candidates:** every item on H3L's list. 15 have a free daily or weekly source and got a full study. The others have a recorded reason (see "Candidates not studied").
- **Selection window:** from each target's first week (soybean oil 2007-04, palm oil 2008-01) to 2015-12-31. Backtest forecasts start in 2016, so no backtest data influenced the choice.
- **For each driver, H3L's checklist:** economic story, free source, frequency, release delay, a plot of returns next to the target, lag 1 to 8 correlations with 95% intervals, correlation with the other drivers, and a keep or drop decision with the reason.
- **Two extra tests:** a 4-week-ahead regression (target's next 4-week change on the driver's past 4-week change) and a Granger test. P-values are Holm-adjusted across the 15 drivers.
- **Selection rule, written down on Nov 3 before the study ran:** keep one driver per family. Within a family, pick by (1) a free daily or weekly source covering 2008 to 2026, (2) the clearest story for both oils, (3) the evidence. Drop any driver with a weekly correlation of 0.7 or more with a kept driver. Statistics are reported but do not decide.

## Proposed shortlist: 7 drivers

| Family | Driver | Source | Why this one |
|---|---|---|---|
| Energy | Brent crude | FRED (EIA), daily | Biodiesel blending demand for both oils. NY Harbor and Gulf Coast diesel dropped as near-duplicates (+0.83 with Brent). Henry Hub gas dropped (one per family). |
| Oilseed | Soybeans | USDA Grain Transportation Report, weekly Iowa cash price, from 2004 | The only oilseed with a free series before 2018. |
| Grains | Corn | CARD (Iowa State), daily Iowa cash price, from 2007 | Competes with soybeans for acres; tied to biofuel policy through ethanol. Kept over wheat (question 4). |
| Producer FX | USD/MYR | Bank Negara Malaysia, daily | Malaysia is the palm producer. BRL and CAD dropped as near-duplicates of the dollar index (+0.73, +0.81). |
| Buyer FX | INR | FRED (Federal Reserve H.10), daily | India is the largest vegetable oil importer. CNY dropped: China matters mainly for soybeans, and the yuan is a managed rate. |
| Dollar | Broad US dollar index | FRED (Federal Reserve H.10), daily | Both oils are priced in USD. |
| Weather | Niño 3.4 | NOAA, weekly | Affects both palm and soybean yields. Palm-belt rainfall dropped: it covers palm only. |

## Results

**The question:** can a driver's movement over the last 4 weeks, as known on a forecast date, predict the target's movement over the next 4 weeks?

**The regression.** One row per Friday *t* in the selection window (447 Fridays for soybean oil, 409 for palm oil):

- *x* = the driver's change over the 4 weeks up to *t*: log(driver at *t*) − log(driver 4 weeks before *t*), using only values released by *t*;
- *y* = the target's change over the 4 weeks after *t*: log(target 4 weeks after *t*) − log(target at *t*).

The table gives two numbers per oil: the **slope** of *y* on *x* (OLS), and **R²**, the share of the variation in *y* that the line explains. For example, Brent on soybean oil is +0.08: a 1% rise in Brent over the last 4 weeks goes with a 0.08% rise in soybean oil over the next 4 weeks, on average. Its 95% interval, [-0.07, +0.23], includes zero, so Brent's recent movement does not tell us which way soybean oil will move. Rows from neighbouring Fridays share 3 of their 4 weeks, so the intervals come from a block bootstrap (8-week blocks), which accounts for that overlap. Only the 4-week horizon (the project's primary horizon) was tested.

**How to read it.** Compare a number with its interval, not with other drivers' numbers. The size of a slope depends on the driver's units and volatility (exchange rates move little, so their slopes are large; Niño 3.4 is in °C). `*` marks an interval that excludes zero, meaning the slope is clearly away from zero relative to its uncertainty. R² has no units, so it can be compared across drivers: 0% means the driver explains nothing about the next 4 weeks, 100% means it explains everything.

Kept drivers plus wheat:

| Driver | Palm oil: slope | Palm oil: R² | Soybean oil: slope | Soybean oil: R² |
|---|---|---|---|---|
| Brent | +0.03 [-0.14, +0.26] | 0.1% [0.0%, 6.9%] | +0.08 [-0.07, +0.23] | 1.1% [0.0%, 8.4%] |
| Soybeans | -0.01 [-0.23, +0.20] | 0.0% [0.0%, 5.9%] | -0.00 [-0.17, +0.16] | 0.0% [0.0%, 4.3%] |
| Corn | +0.01 [-0.17, +0.16] | 0.0% [0.0%, 4.5%] | +0.109 [-0.005, +0.215] | 1.9% [0.0%, 7.7%] |
| USD/MYR | -0.25 [-0.95, +0.35] | 0.4% [0.0%, 4.3%] | -0.59 [-1.21, -0.11]* | 2.7% [0.1%, 9.2%] |
| INR | -0.44 [-1.16, +0.26] | 1.6% [0.0%, 10.7%] | -0.46 [-1.04, +0.08] | 2.3% [0.0%, 10.8%] |
| Dollar index | -0.58 [-1.46, +0.31] | 1.3% [0.0%, 7.1%] | -0.750 [-1.514, -0.005]* | 2.7% [0.1%, 9.9%] |
| Niño 3.4 | -0.02 [-0.05, +0.01] | 0.5% [0.0%, 4.6%] | -0.01 [-0.03, +0.01] | 0.2% [0.0%, 2.7%] |
| Wheat (dropped) | +0.05 [-0.12, +0.21] | 0.3% [0.0%, 4.7%] | +0.07 [-0.05, +0.19] | 0.8% [0.0%, 5.7%] |

- **Every driver explains less than 3% of the next 4 weeks.** The highest R² of all 15 drivers is 2.7% (USD/MYR and the dollar index, on soybean oil). For all but those two, the interval starts at 0.0%.
- **Nothing survives adjustment for testing 15 drivers.** With 15 drivers tested at the 5% level, the chance that at least one looks significant by luck alone is about 54%. The Holm adjustment corrects for this: it multiplies the smallest p-value by 15, the next by 14, and so on, separately for each oil. After it, the smallest p-value across all 15 drivers is 0.17 (USD/MYR on soybean oil, Granger test). The two starred soybean oil slopes above have adjusted p-values of 0.29 (USD/MYR) and 0.68 (dollar index).
- **Lag correlations:** 19 of the 240 (15 drivers × 8 lags × 2 oils) have intervals that exclude zero, against about 12 expected by chance alone. They cluster at neighbouring lags, so we do not read them as signals.
- **Most suggestive, though dropped: wheat.** Its lag-1 correlation excludes zero for both oils (palm +0.19 [+0.08, +0.29], soybean oil +0.11 [+0.01, +0.21]). Granger p is 0.026 and 0.034, but 0.39 and 0.47 after adjustment.
- **Caveat on USD/MYR:** palm oil in USD is the MYR price divided by this rate, so part of its link to palm is built in. Its soybean oil result has no such link.

Our reading: this matches rule 8. Futures markets price news fast, and lagged drivers carry little 4-week signal in 2007 to 2015.

## Candidates not studied

| Candidate | Status | Reason |
|---|---|---|
| Soybean meal / crush margin | pending | No free weekly meal price before 2018-11 (USDA archives checked). Needs a futures source (question 1). |
| Rapeseed / canola | pending | USDA daily from 2020-02, EU weekly from 2021-01. ICE and Euronext futures are licensed (question 1). |
| Sugar | pending | Free data is monthly only; ICE No. 11 is licensed (question 1). Low priority on H3L's list. |
| Freight (Baltic Dry Index) | pending | Licensed (question 2). |
| Wheat | dropped | Second grains member; corn has the clearer story for the two oils (question 4). |
| Coconut oil, fertilizers, TTF gas | dropped | Monthly only, or no free daily source (rule 3). |
| Indonesian rupiah | dropped | Bank Indonesia's JISDOR rate starts 2013-05, after the window begins. |
| Commodity indices, gold | dropped | H3L's Tier 3 advice. |

## How we applied H3L's rules

| Rule | What we did |
|---|---|
| 1. Known at the forecast date | Every value enters at its release date. FRED series use first-release values from ALFRED (FRED's vintage archive). A future-data invariance test runs in CI. |
| 2. Release delays | Measured from ALFRED for FRED series. Conservative 7 days for sources with no vintages (CARD, USDA report, NOAA, NASA). |
| 3. Weekly grid | Each Friday uses the latest value released by then. Monthly series dropped. |
| 4. Close times | Every driver enters at least one day after the day it describes. |
| 5. Log returns | Yes. Plain differences for Niño 3.4 and rainfall, which can be negative. |
| 6. Futures rolls | No futures used: every price is a spot or cash price. Four one-week entry errors in the USDA cash prices were removed, by a documented rule. |
| 7. Small set | 7 drivers, one per family. |
| 8. Weak signal | Reported as a null result. |

## Questions for H3L

1. **Futures source.** Soybean meal, canola and sugar have no free weekly history before 2018. Can H3L supply futures data? Yahoo Finance's terms forbid automated download. Without a source these three stay out.
2. **Freight.** Does H3L have a Baltic Dry Index licence? If not, we found a free backup: USDA's weekly ocean freight rates, US Gulf and Pacific Northwest to Japan, from 2002. They are dry bulk rates like the BDI, from a third-party source whose terms we still need to confirm. They are not studied yet. Should we use them?
3. **Data terms.** Are MPOB, CARD (Iowa State) and USDA's Grain Transportation Report acceptable for academic use and publishing?
4. **Corn or wheat.** We keep corn for its story. Wheat has the most suggestive statistics, though not significant after adjustment. Keep corn, switch to wheat, or keep both (8 drivers)?
5. **Dollar index or BRL.** We keep the broad dollar index and drop the Brazilian real as a near-duplicate (+0.73). Would H3L rather have BRL, the soybean producer currency?

## Next, before Task 2

- Study the remaining items from H3L's list: the palm oil vs gasoil spread (POGO), whether diesel adds anything beyond Brent, lagged palm oil and soybean oil as drivers of each other (Tier 3), and freight if question 2 is yes.
- Score the confirmed shortlist in the Task 2 backtest.
