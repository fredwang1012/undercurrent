# Driver study

Targets: palm_oil_usd, soybean_oil. Drivers: brent, ulsd_nyh_fred, diesel_gulf, natural_gas, usdmyr_bnm, brl_usd, cad_usd, cny_usd, inr_usd, usd_index, nino34, rain_palm, corn, soybeans, wheat. One card per driver, following H3L's checklist (Oct 23). Decisions and reasons come from `configs/driver_shortlist.yaml`.

## Cross-correlation and Granger at a glance

The lag correlations and the univariate Granger test were in the Nov 6 report too, on each driver's card, and are now summarised here; the lag correlations now run to lag 13 instead of 8. The multivariate Granger test and the driver-to-driver Granger matrix are new. Everything here uses the selection window only.

![Lag correlations, every driver and target](figures/driver_study/cross_correlation_overview.png)

Each cell is corr(target change at t, driver change at t - k), k = 1 to 13 weeks; a dot marks a cell whose 95% interval excludes zero. Kept drivers are the rows above the line. With no relationship at all, about 1 cell in 20 would get a dot by chance, and neighbouring lags are correlated, so dots cluster.

**Granger tests, selection window.** Univariate: does the driver's past add to an AR model of the target (lag order by BIC, 1 to 13; Holm across the 15 drivers). Multivariate, set (a): the same question given the other drivers of set (a) (next subsection).

| driver | decision | palm_oil_usd lag | palm_oil_usd p | palm_oil_usd Holm p | palm_oil_usd multivariate Holm p (a) | soybean_oil lag | soybean_oil p | soybean_oil Holm p | soybean_oil multivariate Holm p (a) |
|---|---|---|---|---|---|---|---|---|---|
| brent | keep | 1 | 0.977 | 1.000 | 1.000 | 1 | 0.892 | 1.000 | 1.000 |
| usdmyr_bnm | keep | 1 | 0.326 | 1.000 | 1.000 | 1 | 0.012 | 0.174 | 0.120 |
| inr_usd | keep | 1 | 0.473 | 1.000 | 0.683 | 1 | 0.713 | 1.000 | 1.000 |
| usd_index | keep | 1 | 0.294 | 1.000 | 1.000 | 1 | 0.181 | 1.000 | 1.000 |
| nino34 | keep | 1 | 0.883 | 1.000 | 1.000 | 1 | 0.404 | 1.000 | 1.000 |
| corn | keep | 1 | 0.238 | 1.000 | 1.000 | 1 | 0.313 | 1.000 | 1.000 |
| soybeans | keep | 1 | 0.293 | 1.000 | 1.000 | 1 | 0.147 | 1.000 | 1.000 |
| ulsd_nyh_fred | drop | 1 | 0.844 | 1.000 | not in the model | 1 | 0.918 | 1.000 | not in the model |
| diesel_gulf | drop | 1 | 0.806 | 1.000 | not in the model | 1 | 0.949 | 1.000 | not in the model |
| natural_gas | drop | 1 | 0.331 | 1.000 | not in the model | 1 | 0.755 | 1.000 | not in the model |
| brl_usd | drop | 1 | 0.697 | 1.000 | not in the model | 1 | 0.040 | 0.520 | not in the model |
| cad_usd | drop | 1 | 0.535 | 1.000 | not in the model | 1 | 0.282 | 1.000 | not in the model |
| cny_usd | drop | 1 | 0.176 | 1.000 | not in the model | 1 | 0.124 | 1.000 | not in the model |
| rain_palm | drop | 1 | 0.902 | 1.000 | not in the model | 1 | 0.416 | 1.000 | not in the model |
| wheat | drop | 1 | 0.026 | 0.388 | 0.244 | 1 | 0.034 | 0.472 | 1.000 |

### Multivariate Granger

One model per target: the target's weekly change on a constant, its own lags 1 to p and lags 1 to p of every driver in the set together; p is chosen by BIC from 1 to 4 on the same rows for every p (the weeks where the target and every driver's lags are present). For each driver, an HC3 Wald test (chi2) that all its p lag coefficients are zero; Holm adjusts across the drivers in the model. The last row tests all drivers' lags together. The model is fitted only when it has at least 5 rows per parameter at p = 4.

How to read it: the univariate test asks whether a driver's past helps predict the target on its own; the multivariate test asks whether it still helps once the other drivers' past is known. A driver that passes alone but not here may only be standing in for another driver it moves with; one that passes here adds something the others do not. usdmyr_bnm is mechanically linked to palm_oil_usd (the palm price in USD is the ringgit price divided by this rate), so its palm result is not evidence of an economic effect.

**Set (a), kept drivers outside grains plus every grains driver** (8: brent, usdmyr_bnm, inr_usd, usd_index, nino34, corn, soybeans, wheat).

palm_oil_usd (10 parameters, 41.2 rows per parameter):

| driver | lag order p | n (weeks) | chi2 | p | Holm p |
|---|---|---|---|---|---|
| brent | 1 | 412 | 0.06 | 0.811 | 1.000 |
| usdmyr_bnm | 1 | 412 | 0.95 | 0.329 | 1.000 |
| inr_usd | 1 | 412 | 2.74 | 0.098 | 0.683 |
| usd_index | 1 | 412 | 1.18 | 0.277 | 1.000 |
| nino34 | 1 | 412 | 0.00 | 0.969 | 1.000 |
| corn | 1 | 412 | 0.48 | 0.488 | 1.000 |
| soybeans | 1 | 412 | 0.49 | 0.483 | 1.000 |
| wheat | 1 | 412 | 4.68 | 0.030 | 0.244 |
| all drivers (joint) | 1 | 412 | 11.85 | 0.158 | one test |

soybean_oil (10 parameters, 45.0 rows per parameter):

| driver | lag order p | n (weeks) | chi2 | p | Holm p |
|---|---|---|---|---|---|
| brent | 1 | 450 | 0.54 | 0.464 | 1.000 |
| usdmyr_bnm | 1 | 450 | 5.92 | 0.015 | 0.120 |
| inr_usd | 1 | 450 | 1.88 | 0.170 | 1.000 |
| usd_index | 1 | 450 | 1.67 | 0.197 | 1.000 |
| nino34 | 1 | 450 | 0.59 | 0.441 | 1.000 |
| corn | 1 | 450 | 0.34 | 0.558 | 1.000 |
| soybeans | 1 | 450 | 0.83 | 0.361 | 1.000 |
| wheat | 1 | 450 | 1.84 | 0.175 | 1.000 |
| all drivers (joint) | 1 | 450 | 13.88 | 0.085 | one test |

**Set (b), every studied driver** (15: brent, ulsd_nyh_fred, diesel_gulf, natural_gas, usdmyr_bnm, brl_usd, cad_usd, cny_usd, inr_usd, usd_index, nino34, rain_palm, corn, soybeans, wheat).

palm_oil_usd (17 parameters, 24.2 rows per parameter):

| driver | lag order p | n (weeks) | chi2 | p | Holm p |
|---|---|---|---|---|---|
| brent | 1 | 412 | 0.09 | 0.765 | 1.000 |
| ulsd_nyh_fred | 1 | 412 | 0.01 | 0.941 | 1.000 |
| diesel_gulf | 1 | 412 | 0.21 | 0.650 | 1.000 |
| natural_gas | 1 | 412 | 1.24 | 0.266 | 1.000 |
| usdmyr_bnm | 1 | 412 | 0.60 | 0.438 | 1.000 |
| brl_usd | 1 | 412 | 0.27 | 0.606 | 1.000 |
| cad_usd | 1 | 412 | 0.00 | 0.966 | 1.000 |
| cny_usd | 1 | 412 | 0.73 | 0.393 | 1.000 |
| inr_usd | 1 | 412 | 2.49 | 0.115 | 1.000 |
| usd_index | 1 | 412 | 0.89 | 0.345 | 1.000 |
| nino34 | 1 | 412 | 0.07 | 0.796 | 1.000 |
| rain_palm | 1 | 412 | 0.03 | 0.868 | 1.000 |
| corn | 1 | 412 | 0.32 | 0.571 | 1.000 |
| soybeans | 1 | 412 | 0.54 | 0.460 | 1.000 |
| wheat | 1 | 412 | 4.54 | 0.033 | 0.498 |
| all drivers (joint) | 1 | 412 | 14.52 | 0.487 | one test |

soybean_oil (17 parameters, 26.5 rows per parameter):

| driver | lag order p | n (weeks) | chi2 | p | Holm p |
|---|---|---|---|---|---|
| brent | 1 | 450 | 0.00 | 0.969 | 1.000 |
| ulsd_nyh_fred | 1 | 450 | 0.05 | 0.830 | 1.000 |
| diesel_gulf | 1 | 450 | 0.33 | 0.565 | 1.000 |
| natural_gas | 1 | 450 | 0.27 | 0.606 | 1.000 |
| usdmyr_bnm | 1 | 450 | 5.10 | 0.024 | 0.359 |
| brl_usd | 1 | 450 | 1.97 | 0.161 | 1.000 |
| cad_usd | 1 | 450 | 0.00 | 0.990 | 1.000 |
| cny_usd | 1 | 450 | 1.63 | 0.201 | 1.000 |
| inr_usd | 1 | 450 | 2.11 | 0.147 | 1.000 |
| usd_index | 1 | 450 | 0.03 | 0.868 | 1.000 |
| nino34 | 1 | 450 | 0.45 | 0.501 | 1.000 |
| rain_palm | 1 | 450 | 0.73 | 0.391 | 1.000 |
| corn | 1 | 450 | 0.25 | 0.620 | 1.000 |
| soybeans | 1 | 450 | 0.35 | 0.553 | 1.000 |
| wheat | 1 | 450 | 1.66 | 0.197 | 1.000 |
| all drivers (joint) | 1 | 450 | 20.23 | 0.163 | one test |

### Driver-to-driver Granger

For the kept drivers and the other grains candidate: each cell is the Holm p of a Granger test (the univariate test above, but with lag order by BIC from 1 to 4 rather than 1 to 13; HC3) of whether the row driver's past weekly changes help predict the column driver's weekly change. Holm adjusts across all 56 off-diagonal cells; `*` marks a Holm p below 0.05. Drivers sit in the week their values describe, as for the driver-to-driver correlations (353 to 417 weeks per pair).

How to read it: a starred cell means one driver's moves tend to precede the other's in this window, so the two carry partly the same information with a delay; it does not show that one causes the other.

| past of ↓ predicts → | brent | usdmyr_bnm | inr_usd | usd_index | nino34 | corn | soybeans | wheat |
|---|---|---|---|---|---|---|---|---|
| brent |  | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| usdmyr_bnm | 1.000 |  | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| inr_usd | 1.000 | 1.000 |  | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| usd_index | 1.000 | 0.391 | 1.000 |  | 1.000 | 1.000 | 1.000 | 1.000 |
| nino34 | 1.000 | 1.000 | 0.387 | 1.000 |  | 1.000 | 1.000 | 1.000 |
| corn | 0.919 | 1.000 | 1.000 | 1.000 | 1.000 |  | 1.000 | 1.000 |
| soybeans | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.387 |  | 1.000 |
| wheat | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |  |

## Final driver selection

Per kept driver and the other grains candidate, on the selection window: the univariate and multivariate (set a) Granger Holm p, the lag correlation (lags 1 to 13) with the largest absolute value, and the h-week regressions whose Holm p (across drivers, within the horizon) is below 0.05.

| driver | decision | target | univariate Granger Holm p | multivariate Granger Holm p (a) | strongest lag correlation [95% CI] | regressions with Holm p < 0.05 |
|---|---|---|---|---|---|---|
| brent | keep | palm_oil_usd | 1.000 | 1.000 | lag 11: -0.10 [-0.24, +0.01] | none |
| brent | keep | soybean_oil | 1.000 | 1.000 | lag 11: -0.111 [-0.218, -0.003]* | none |
| usdmyr_bnm | keep | palm_oil_usd | 1.000 | 1.000 | lag 1: -0.101 [-0.195, +0.003] | none |
| usdmyr_bnm | keep | soybean_oil | 0.174 | 0.120 | lag 1: -0.12 [-0.20, -0.03]* | none |
| inr_usd | keep | palm_oil_usd | 1.000 | 0.683 | lag 4: -0.10 [-0.20, +0.01] | none |
| inr_usd | keep | soybean_oil | 1.000 | 1.000 | lag 4: -0.10 [-0.17, -0.02]* | none |
| usd_index | keep | palm_oil_usd | 1.000 | 1.000 | lag 6: +0.16 [+0.02, +0.30]* | none |
| usd_index | keep | soybean_oil | 1.000 | 1.000 | lag 5: -0.11 [-0.24, +0.02] | none |
| nino34 | keep | palm_oil_usd | 1.000 | 1.000 | lag 13: -0.11 [-0.17, -0.02]* | h=13: -0.12 [-0.19, -0.06]*, R² 19.8% [7.9%, 38.0%], Holm p < 0.006 |
| nino34 | keep | soybean_oil | 1.000 | 1.000 | lag 13: -0.10 [-0.19, -0.02]* | h=13: -0.10 [-0.15, -0.05]*, R² 18.9% [6.7%, 32.6%], Holm p < 0.006 |
| corn | keep | palm_oil_usd | 1.000 | 1.000 | lag 6: -0.11 [-0.26, +0.03] | none |
| corn | keep | soybean_oil | 1.000 | 1.000 | lag 10: +0.10 [+0.01, +0.19]* | none |
| soybeans | keep | palm_oil_usd | 1.000 | 1.000 | lag 1: +0.14 [+0.01, +0.27]* | none |
| soybeans | keep | soybean_oil | 1.000 | 1.000 | lag 10: +0.17 [+0.06, +0.28]* | none |
| wheat | drop | palm_oil_usd | 0.388 | 0.244 | lag 1: +0.19 [+0.08, +0.29]* | h=1: +0.15 [+0.06, +0.23]*, R² 3.7% [0.7%, 8.3%], Holm p 0.006 |
| wheat | drop | soybean_oil | 0.472 | 1.000 | lag 1: +0.11 [+0.01, +0.21]* | none |

**Rule (set on 2026-11-10 in our notes, before these results existed, and committed together with them; not blind to the univariate results above; see [`docs/decisions.md`](../docs/decisions.md)):** the 2026-11-03 shortlist rule stands, and the only open choice is the grains member. Using set (a), if exactly one of corn and wheat has a multivariate Granger Holm p below 0.05 on at least one target, keep that one; otherwise keep corn (rule step 2, the decision of 2026-11-05). No other decision depends on these tests.

**Selection:** none of corn and wheat has a multivariate Holm p below 0.05 on either target, so the grains member is **corn**. The shortlist decision matches. Kept: brent, usdmyr_bnm, inr_usd, usd_index, nino34, corn, soybeans.

## Shortlist

Every candidate with its decision and reason, including candidates that have no data and so no card. The rule, and when it was set, are in [`docs/decisions.md`](../docs/decisions.md); statistics are cited in the reasons but do not gate the decision. Each card has 26 lag correlations (13 lags, 2 targets), each starred when its 95% interval excludes zero. With no relationship at all, chance alone would star about 1.3 of them per card (26 × 0.05), and neighbouring lags are correlated, so stars tend to cluster. Stars are described here, not tested.

| id | family | decision | reason |
|---|---|---|---|
| brent | energy | keep | Energy member. Free daily source from 1987 (rule step 1; release dates come from ALFRED where its archive covers the series, otherwise from the fallback: observation date + 90th-percentile measured lag), and the clearest story: crude drives biodiesel blending demand for both oils. h=4 beta palm +0.03 [-0.14, +0.26], soybean +0.08 [-0.07, +0.23]; Granger Holm p 1.000 for both. 2 of its 26 lag correlations exclude zero, both with soybean oil (lag 11, -0.111 [-0.218, -0.003]; lag 13, +0.09 [+0.01, +0.18]), of opposite signs and about what chance alone gives (1.3 per card). Kept as the energy member to carry into Task 2, not because it helps. |
| ulsd_nyh_fred | energy | drop | Near-duplicate of Brent: same-week correlation +0.83 [+0.79, +0.87] (0.7 or more), and +0.93 [+0.90, +0.96] with diesel_gulf. One energy member is kept. h=4 beta palm +0.00 [-0.16, +0.23], soybean +0.06 [-0.09, +0.22]. Still used inside the POGO ratio. |
| diesel_gulf | energy | drop | Near-duplicate of Brent (+0.83 [+0.79, +0.87]) and of NY Harbor diesel (+0.93 [+0.90, +0.96]). h=4 beta palm +0.00 [-0.16, +0.22], soybean +0.05 [-0.10, +0.20]. One lag-7 correlation with soybean oil excludes zero (+0.12 [+0.03, +0.20]), among 26 lag correlations on this card, so it is not read as a signal. |
| natural_gas | energy | drop | Second energy member and not a near-duplicate (+0.19 [+0.11, +0.28] with Brent), so it is dropped on the one-per-family step: Brent has the clearer story for both oils. Its story is fertilizer cost, and no free weekly fertilizer series exists (see fertilizers). h=4 beta palm +0.04 [-0.07, +0.13], soybean +0.06 [-0.02, +0.15]. One of its 26 lag correlations excludes zero (soybean oil lag 13, -0.089 [-0.175, -0.002]), about what chance alone gives (1.3 per card). |
| usdmyr_bnm | producer FX | keep | Only producer FX member, for palm (Malaysia is the producer). Free daily BNM source from 2003, released the next day. Caution: palm_oil_usd is built by dividing the ringgit price by this same-day rate, so its correlation with the rate is partly mechanical and is not evidence of an economic effect on palm. Not a near-duplicate of the kept dollar index (+0.61 [+0.56, +0.67], below 0.7). Palm h=4 beta -0.25 [-0.95, +0.35] (h=4 Holm p 1.000). On soybean oil, where there is no mechanical link, h=4 beta -0.59 [-1.21, -0.11]* (h=4 p 0.020, h=4 Holm p 0.294) and Granger p 0.012 (Granger Holm p 0.174): neither is significant after adjusting across the 15 drivers. |
| brl_usd | producer FX | drop | Near-duplicate of the kept dollar index: same-week correlation +0.73 [+0.64, +0.79] (0.7 or more). Brazil is the largest soybean exporter, so this is the soybean producer currency, and it could replace the dollar index if H3L prefers commodity-specific FX (open question for H3L). 5 of its 26 lag correlations are starred (chance alone gives about 1.3 per card, and stars cluster): soybean lags 3, 5 and 7, all negative, which is the story's sign (a weaker real encourages Brazilian sales), and palm lags 5 (negative) and 6 (positive). Soybean h=4 beta -0.24 [-0.54, +0.08] (h=4 p 0.149, h=4 Holm p 1.000) and Granger p 0.040 (Granger Holm p 0.520); palm h=4 beta -0.24 [-0.65, +0.17] (h=4 Holm p 1.000). |
| cad_usd | producer FX | drop | Canada is the largest canola exporter, but no canola series is available, and producer FX keeps one member (USD/MYR). Near-duplicate of the dollar index: +0.81 [+0.75, +0.87]. h=4 beta palm -0.11 [-0.61, +0.39], soybean -0.18 [-0.57, +0.27]. |
| cny_usd | buyer FX | drop | Buyer FX keeps one member, and India has the clearer story for both oils (largest vegetable oil importer); China matters mainly for soybeans, and the yuan is a managed rate, so weekly moves are small. Not a near-duplicate of the dollar index (+0.29 [+0.21, +0.38]). h=4 beta palm +0.89 [-1.47, +3.48], soybean -0.75 [-2.71, +1.13]: intervals too wide to say anything. |
| inr_usd | buyer FX | keep | Buyer FX member. Free daily FRED H.10 source from 1973. India is the largest vegetable oil importer, so the story covers both oils. Not a near-duplicate of the dollar index (+0.58 [+0.50, +0.64]) or of USD/MYR (+0.49 [+0.41, +0.58]). h=4 beta palm -0.44 [-1.16, +0.26], soybean -0.46 [-1.04, +0.08] (h=4 Holm p 1.000 for both). |
| usd_index | dollar | keep | Only dollar member. Free daily series from 1995 (goods-only index before 2019-02-04, broad index after; see decisions.md). Release dates come from ALFRED where its archive covers the rows (goods index from 2014-03) and from the fallback before that, as for Brent. Most commodities are priced in dollars. h=4 beta palm -0.58 [-1.46, +0.31]; soybean -0.750 [-1.514, -0.005]* (the upper bound is just below zero; h=4 p 0.048, h=4 Holm p 0.678: the soybean interval does not survive adjustment across the 15 drivers). It overlaps with CAD (+0.81 [+0.75, +0.87]) and BRL (+0.73 [+0.64, +0.79]), which are dropped as near-duplicates; BRL could replace it if H3L prefers commodity-specific FX. Its correlation with the kept USD/MYR is +0.61 [+0.56, +0.67], below 0.7. |
| nino34 | weather | keep | Weather member. Free weekly NOAA series from 1981 (no vintages, conservative 7-day release lag). One official index, and the only weather member whose story covers both oils: palm yields (El Nino dries South-East Asia) and soybean yields (persistent La Nina cuts US and southeast South American soybean yields; Hamed et al. 2023, Earth System Dynamics 14:255-272, doi:10.5194/esd-14-255-2023). rain_palm is five hand-picked points and its story covers palm only (rule step 2). h=4 beta palm -0.02 [-0.05, +0.01], soybean -0.01 [-0.03, +0.01] (h=4 Holm p 1.000 for both). 3 of its 26 lag correlations exclude zero: soybean oil lag 2 (+0.10 [+0.01, +0.18]) and lag 13 for both oils (palm -0.11 [-0.17, -0.02], soybean -0.10 [-0.19, -0.02]), the sign of its 13-week slope. At 13 weeks it is the one result in the study that survives adjustment for both oils (slope palm -0.12 [-0.19, -0.06], R² 19.8%; soybean -0.10 [-0.15, -0.05], R² 18.9%; Holm p below 0.03 even across all 5 horizons, 75 tests per oil) and holds in both halves of the window and without 2008-09: a move toward La Nina goes with higher prices over the next quarter. Its R² at 13 weeks is above its R² at 8 weeks by +16.4 [+6.6, +31.5] points (palm) and +15.7 [+6.1, +26.9] (soybean; paired bootstrap, same Fridays). The window holds only a few ENSO episodes, so this is a hypothesis for Task 2, not a finding. |
| rain_palm | weather | drop | Second weather member, dropped on the one-per-family step and not on its statistics. Its story covers palm only, so rule step 2 favours nino34. Neither driver's selection-window statistics separate them: nino34 has one palm lag correlation excluding zero, at lag 13 (-0.11 [-0.17, -0.02]), and a palm h=4 beta of -0.02 [-0.05, +0.01]; rain_palm has one, at lag 2 (-0.14 [-0.23, -0.04]), among 26 lag correlations, so it is not read as a signal. Palm Granger p 0.902 (Granger Holm p 1.000). At 13 weeks its palm slope survives adjustment within that horizon (+0.006 [+0.002, +0.009]) and has the same sign as nino34's (wetter goes with higher prices), but not across all 5 horizons (Holm p 0.146) and not from 2012 on. Reopen if H3L supplies a weather dataset. |
| corn | grains | keep | Grains member, kept over wheat at rule step 2 and again by the grains rule of 2026-11-10 (docs/decisions.md): corn competes with soybeans for US acres and is tied to biofuel policy through ethanol, the same channel as vegetable oil demand for biodiesel, while wheat's story (grain sentiment, Black Sea shocks) is mainly a shock signal. Free daily Iowa corn price from 2007-01-05 in CARD's ethanol operating margins sheet, the site the soybean oil target comes from (rule step 1). CARD does not name the price's source and keeps no vintages, so values are released by a conservative rule, observation date + 7 days, as for nino34; its download terms are the same open question as the target's (question 5). A cash price, so there are no futures rolls. Not a near-duplicate of any kept driver (strongest: soybeans, +0.54 [+0.44, +0.63]; the dollar index -0.35 [-0.47, -0.23]). Selection-window evidence is null: h=4 beta palm +0.01 [-0.17, +0.16]; soybean +0.109 [-0.005, +0.215], positive as the story expects but the interval includes zero (h=4 p 0.057, h=4 Holm p 0.744); Granger Holm p 1.000 for both. One of its 26 lag correlations excludes zero (soybean oil lag 10, +0.10 [+0.01, +0.19]), about what chance alone gives (1.3 per card). Multivariate Granger (set a: the six kept drivers outside grains plus corn and wheat): corn Holm p 1.000 for both oils, wheat 0.244 (palm) and 1.000 (soybean). Neither is below 0.05 on either oil, so the rule keeps corn. Kept as the grains member to carry into Task 2, not because it helps. |
| soybeans | oilseed/crush | keep | Oilseed/crush member, the only one with a usable source (meal and rapeseed have none before 2018). Free weekly Iowa soybean cash price from 2004-02-06 in USDA's Grain Transportation Report, Table 2 (rule step 1); released observation date + 7 days (the report comes out the next Thursday; no vintages), and one week (2008-06-06) is dropped as a one-week basis spike against Chicago futures. A cash price, so there are no futures rolls. Story: soybean oil comes from crushing beans, so beans set the cost of oil supply; for palm, beans are the main competing oilseed. H3L's list warns that beans and soybean oil move together in the same week: with the 7-day release lag no same-week bean price reaches a forecast, and even at lag 0 (last week's beans) the correlation with soybean oil is only +0.13 [+0.01, +0.24]. Not a near-duplicate of any kept driver (strongest: corn, +0.54 [+0.44, +0.63]; Brent +0.43 [+0.31, +0.53]). Selection-window evidence is null: h=4 beta palm -0.01 [-0.23, +0.20], soybean -0.00 [-0.17, +0.16] (h=4 Holm p 1.000 for both); Granger Holm p 1.000 for both. 3 of its 26 lag correlations exclude zero: palm lag 1 (+0.14 [+0.01, +0.27]) and soybean oil lags 10 (+0.17 [+0.06, +0.28]) and 11 (-0.15 [-0.25, -0.04]), of opposite signs, so they are not read as a signal. Kept as the oilseed member to carry into Task 2, not because it helps. |
| wheat | grains | drop | Second grains member, dropped on the one-per-family step at rule step 2, not on its statistics, and kept out by the grains rule of 2026-11-10 (docs/decisions.md): corn has the clearer story for the two oils (acreage and biofuel), while H3L's list calls wheat mostly a shock signal (grain sentiment, Black Sea shocks that also hit sunflower oil). Free weekly Kansas hard red winter wheat cash price from 2004-02-06 in USDA's Grain Transportation Report, Table 2; released observation date + 7 days, and three weeks (2009-06-19, 2013-09-20, 2022-03-04) are dropped as one-week basis spikes against Kansas City futures. Not a near-duplicate (strongest: soybeans, +0.51 [+0.41, +0.60]; corn +0.50 [+0.39, +0.61]). Its statistics are the most suggestive of the 15 drivers: the lag-1 correlation excludes zero for both oils (palm +0.19 [+0.08, +0.29], soybean +0.11 [+0.01, +0.21]) and Granger p is 0.026 (palm) and 0.034 (soybean), but Granger Holm p 0.388 and 0.472, and h=4 beta palm +0.05 [-0.12, +0.21], soybean +0.07 [-0.05, +0.19] (h=4 Holm p 1.000 for both). At 1 week, wheat on palm survives adjustment even across all 5 horizons (slope +0.15 [+0.06, +0.23], R² 3.7%, Holm p 0.006 within the horizon, 0.030 across all 75 tests per oil) and holds without 2008-09, but is weaker from 2012 on (p 0.073). Given the other drivers' past (multivariate Granger, set a: the six kept drivers outside grains plus corn and wheat), its Holm p is 0.244 (palm) and 1.000 (soybean), and corn's is 1.000 for both. Under the rule set before these results (keep wheat only if it alone of the two is below 0.05 on at least one oil), corn stays and wheat is dropped. |
| soybean_meal_crush_margin | oilseed/crush | drop | By Nov 6 no free public weekly series before 2018 had been found, and H3L confirmed on Nov 6 that the project uses public data only (H3L has no data licences). Soybeans have a weekly series (USDA Grain Transportation Report, from 2004), but a crush margin also needs soybean meal, and no free daily or weekly meal series reaches back to 2008: USDA's Iowa Soybean Processor Report is archived only from 2018-11-27 (ESMIS) and the MARS feedstuff report (AMS_3511) from 2022-02-07 (both verified 2026-11-05); EU weekly from 2021-01-04; monthly otherwise. Candidates found since (daily, terms open): docs/decisions.md, 2026-11-11. |
| rapeseed_canola | oilseed/crush | drop | By Nov 6 no free public weekly series before 2018 had been found, and H3L confirmed on Nov 6 that the project uses public data only (H3L has no data licences). The EU agri-food API has weekly rapeseed and crude rape oil, but only from 2021-01-04 (earlier years return no results), too short for the selection window (which ends 2015-12-31). ICE canola and Euronext rapeseed futures are licensed. USDA's daily canola report (MARS AMS_2887) starts 2020-02-26 (verified 2026-11-05). The EU series is usable as a Task 2 target from 2021. Candidates found since (daily, terms open): docs/decisions.md, 2026-11-11. |
| coconut_oil | oilseed/crush | drop | Monthly only (World Bank Pink Sheet), and the rule drops monthly series. |
| sugar | grains | drop | By Nov 6 no free public weekly series before 2018 had been found: only monthly World Bank data (ICE #11 is licensed), and the rule drops monthly series. H3L confirmed on Nov 6 that the project uses public data only (H3L has no data licences). Candidates found since (daily, terms open): docs/decisions.md, 2026-11-11. |
| fertilizers | grains | drop | No free weekly series. USDA AMS (Illinois only) is bi-weekly, with history from about 2008 unverified, and the World Bank series is monthly. Fails rule step 1, and the monthly series is dropped by the rule. |
| ttf_gas | energy | drop | No free daily TTF series (ICE Endex is licensed); the IMF proxy is monthly and is a Russian border price, not TTF. Henry Hub (natural_gas) is the free gas series. |
| idr | producer FX | drop | Bank Indonesia's JISDOR starts 2013-05-20, after the selection window begins, and no free bulk download was found; FRED has no daily IDR series. CAD and INR were added as further FX candidates; neither replaces a palm producer currency (decisions.md, 2026-11-03). |
| freight_bdi | freight | drop | H3L has no Baltic Dry Index or other data licence (Nov 6 meeting). The Baltic Dry Index is licensed, and free sites show only the latest value, so freight is reported as a limitation. Whether the USDA AMS ocean-rate file reaches back to 2008 is not verified. |
| commodity_indices | commodity indices | drop | H3L's driver list puts broad commodity indices (Bloomberg Commodity Index, S&P GSCI) in Tier 3, use with care: "They already contain vegetable oils and energy. You may be feeding the target back in as a driver." Dropped on that advice; no source was checked. |
| gold | commodity indices | drop | H3L's driver list puts gold in Tier 3, use with care: "No direct mechanism. It mostly tracks the US dollar and risk mood. Use the dollar index directly instead." The dollar index is kept, so gold is dropped; no source was checked. |

## Method

- **Selection window:** from each target's first week (palm_oil_usd 2008-01, soybean_oil 2007-04) to 2015-12-31. Every statistic uses this window only, so no backtest data steers the choice. The returns panel of each figure also shows the later period, shaded, for context. The coverage table lists each series' full span to show source availability, not results.
- **Weekly changes:** driver values are as released by each Friday. Changes are log returns for always-positive series and plain differences for the others (nino34, rain_palm). Lag k pairs the target change with the driver change k weeks earlier. Every driver-vs-target statistic uses these Fridays, so it uses only what was known at each origin.
- **Close times (H3L's rule 4):** every driver value enters at least one day after the day it describes (`lag_min_days` in the coverage table), so a same-day close from a later market cannot reach a Friday origin.
- **Driver-to-driver correlations:** these compare drivers only, so each driver is placed in the week its values describe, not the week they were released: its last observation in each Friday-ending week, by observation date. On the Fridays above, two drivers with different release lags would show the same move in different weeks. Weekly changes as above, on the weeks from 2008-01-04 (palm_oil_usd's first week, from which every target has data) to 2015-12-25; each pair uses the weeks where both drivers have a change, and its n is shown.
- **Correlations:** lags 1 to 13 (driver leads); each has a 95% moving-block bootstrap interval (block 4, 5000 resamples, seed 20261016).
- **h = 4 beta:** the target's next 4-week change regressed on the driver's past 4-week change, with a 95% moving-block bootstrap interval (8-week blocks, 5000 resamples, seed 20261016) over the regression rows. A block is twice the 4-week horizon, so most of the overlap between consecutive 4-week returns stays inside a block. Only rows whose 4 forward weeks also end inside the selection window are used. `h=4 p` is two-sided: twice the smaller share of resampled slopes at or below zero and at or above zero, capped at 1; `h=4 Holm p` adjusts it across the drivers, separately for each target. A p of 0 (no resampled slope on the other side of zero) is shown as < 0.0004, the smallest non-zero p with 5000 resamples (2/5000), and a Holm p of 0 as that bound times the number of drivers. `h = 4 R²` is the share of the variance of the target's next 4-week change that the line explains (the squared correlation of the regression rows), in percent, with a 95% interval from the same resamples. An R² cannot be negative and resampling pushes it up a little, so an interval that starts near 0% means the driver explains about nothing.
- **Other horizons:** the same regression for h = 1, 2, 4, 8, 13 weeks: the target's next h-week change on the driver's past h-week change, on the rows whose h forward weeks end inside the selection window. Its bootstrap blocks are twice the horizon and at least 4 weeks (4 for h = 1, 4 for h = 2, 8 for h = 4, 16 for h = 8, 26 for h = 13). The Holm adjustment is across the drivers within each horizon and target; the robustness section also gives, for the results that survive it, the Holm p across all 5 horizons. Neighbouring rows share h - 1 of their h weeks, so a 13-week regression has only about 30 non-overlapping periods in the window and wide intervals.
- **Granger test:** does the driver's past add to an AR model of the target (lag order chosen by BIC from 1 to 13, HC3 Wald test)? `Granger Holm p` adjusts the Granger p-values across the drivers in this study, separately for each target. The multivariate and driver-to-driver Granger tests are described in their subsections.
- **Reading the tables:** `*` marks an interval that excludes zero. An interval with a bound that would print as 0.00 gets 3 decimals, or 4 if needed. With fewer than 104 weeks in the window there is no statistic (`too short`).
- **Figures and tables:** returns and statistics only, never price levels.

## Results by horizon

The predictive regression at each horizon, across all drivers, on the selection window. Each driver's numbers are on its card. Holm p adjusts across the drivers within one horizon and target.

| h (weeks) | target | slopes excluding zero | smallest Holm p | largest R² [95% CI] |
|---|---|---|---|---|
| 1 | palm_oil_usd | soybeans +0.13 [+0.01, +0.26]*; wheat +0.15 [+0.06, +0.23]* | wheat 0.006 | wheat 3.7% [0.7%, 8.3%] |
| 1 | soybean_oil | usdmyr_bnm -0.43 [-0.76, -0.09]*; wheat +0.08 [+0.01, +0.16]* | usdmyr_bnm 0.204 | brl_usd 1.4% [0.0%, 5.7%] |
| 2 | palm_oil_usd | rain_palm -0.0015 [-0.0028, -0.0002]* | rain_palm 0.270 | rain_palm 1.4% [0.0%, 4.4%] |
| 2 | soybean_oil | none | brent 1.000 | brl_usd 1.1% [0.0%, 4.1%] |
| 4 | palm_oil_usd | none | brent 1.000 | brl_usd 1.7% [0.0%, 11.2%] |
| 4 | soybean_oil | usdmyr_bnm -0.59 [-1.21, -0.11]*; usd_index -0.750 [-1.514, -0.005]* | usdmyr_bnm 0.294 | usd_index 2.7% [0.1%, 9.9%] |
| 8 | palm_oil_usd | nino34 -0.05 [-0.09, -0.01]* | nino34 0.072 | nino34 3.4% [0.3%, 9.6%] |
| 8 | soybean_oil | nino34 -0.0375 [-0.0771, -0.0002]*; corn +0.18 [+0.01, +0.34]* | corn 0.624 | corn 4.4% [0.1%, 14.9%] |
| 13 | palm_oil_usd | nino34 -0.12 [-0.19, -0.06]*; rain_palm +0.006 [+0.002, +0.009]*; soybeans -0.29 [-0.50, -0.04]* | nino34 < 0.006 | nino34 19.8% [7.9%, 38.0%] |
| 13 | soybean_oil | nino34 -0.10 [-0.15, -0.05]* | nino34 < 0.006 | nino34 18.9% [6.7%, 32.6%] |

## Robustness of the results that survive adjustment

Every regression above with a Holm p below 0.05, refitted on parts of the selection window: before and from 2012 (rows whose forward weeks cross 2012 are left out of the first half), and without the 2008-09 commodity crash (2008-07-01 to 2009-06-30). Same bootstrap as the full fit; p is not adjusted. `Holm p, all horizons` adjusts the whole-window p across every horizon and driver of the target at once (5 horizons × the drivers), the strictest adjustment. A result that keeps its sign and stays away from zero in each part does not rest on one period, but a 13-week regression still has only about 15 non-overlapping periods in each half.

| h (weeks) | target | driver | sample | beta [95% CI] | R² [95% CI] | p | Holm p, all horizons | n (weeks) |
|---|---|---|---|---|---|---|---|---|
| 1 | palm_oil_usd | wheat | whole window | +0.15 [+0.06, +0.23]* | 3.7% [0.7%, 8.3%] | < 0.001 | 0.030 | 415 |
| 1 | palm_oil_usd | wheat | to 2011 | +0.18 [+0.06, +0.28]* | 4.9% [0.5%, 12.1%] | 0.004 |  | 207 |
| 1 | palm_oil_usd | wheat | from 2012 | +0.09 [-0.01, +0.19] | 1.4% [0.0%, 6.2%] | 0.073 |  | 207 |
| 1 | palm_oil_usd | wheat | without 2008-07 to 2009-06 | +0.13 [+0.04, +0.20]* | 3.3% [0.3%, 7.9%] | 0.002 |  | 363 |
| 13 | palm_oil_usd | nino34 | whole window | -0.12 [-0.19, -0.06]* | 19.8% [7.9%, 38.0%] | < 0.0004 | < 0.03 | 391 |
| 13 | palm_oil_usd | nino34 | to 2011 | -0.15 [-0.32, -0.05]* | 22.3% [4.8%, 46.6%] | 0.002 |  | 183 |
| 13 | palm_oil_usd | nino34 | from 2012 | -0.07 [-0.12, -0.03]* | 15.0% [5.0%, 35.9%] | < 0.0004 |  | 195 |
| 13 | palm_oil_usd | nino34 | without 2008-07 to 2009-06 | -0.09 [-0.13, -0.04]* | 20.2% [4.2%, 43.6%] | 0.001 |  | 339 |
| 13 | palm_oil_usd | rain_palm | whole window | +0.006 [+0.002, +0.009]* | 3.3% [0.5%, 9.3%] | 0.002 | 0.146 | 391 |
| 13 | palm_oil_usd | rain_palm | to 2011 | +0.0090 [+0.0003, +0.0129]* | 3.6% [0.0%, 10.7%] | 0.040 |  | 183 |
| 13 | palm_oil_usd | rain_palm | from 2012 | +0.003 [-0.001, +0.008] | 2.4% [0.0%, 11.5%] | 0.193 |  | 195 |
| 13 | palm_oil_usd | rain_palm | without 2008-07 to 2009-06 | +0.006 [+0.001, +0.010]* | 6.4% [0.5%, 15.7%] | 0.002 |  | 339 |
| 13 | soybean_oil | nino34 | whole window | -0.10 [-0.15, -0.05]* | 18.9% [6.7%, 32.6%] | < 0.0004 | < 0.03 | 429 |
| 13 | soybean_oil | nino34 | to 2011 | -0.13 [-0.23, -0.06]* | 22.6% [6.9%, 42.6%] | < 0.0004 |  | 221 |
| 13 | soybean_oil | nino34 | from 2012 | -0.05 [-0.09, -0.03]* | 11.2% [2.9%, 31.4%] | 0.002 |  | 195 |
| 13 | soybean_oil | nino34 | without 2008-07 to 2009-06 | -0.08 [-0.12, -0.03]* | 19.6% [3.7%, 36.0%] | < 0.0004 |  | 377 |

### 13 weeks vs 8 weeks

At the Nov 6 meeting H3L said that 13 weeks is on the long side but should still be kept, that a longer horizon means more uncertainty and wider intervals, and asked how much better 13 weeks is than 8: a small gain might not hold on another sample. For every regression above with a Holm p below 0.05 at any horizon: R² at 8 and at 13 weeks on the same Fridays (those with rows at both horizons whose 13 forward weeks end inside the selection window, so the values can differ a little from the cards), and the difference in percentage points. Each resample draws one set of moving-block indices and applies it to both horizons (paired; block 26, twice the longer horizon; 5000 resamples, seed 20261016). `*` marks a difference whose interval excludes zero.

| target | driver | Holm p < 0.05 at h | R² h=8 [95% CI] | R² h=13 [95% CI] | R²(13) − R²(8) [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|
| palm_oil_usd | wheat | 1 | 0.5% [0.0%, 7.4%] | 0.0% [0.0%, 17.4%] | -0.4 [-1.7, +12.7] points | 391 |
| palm_oil_usd | nino34 | 13 | 3.4% [0.2%, 9.3%] | 19.8% [7.9%, 38.0%] | +16.4 [+6.6, +31.5] points* | 391 |
| palm_oil_usd | rain_palm | 13 | 0.3% [0.0%, 2.3%] | 3.3% [0.5%, 9.3%] | +3.0 [-0.3, +8.7] points | 391 |
| soybean_oil | nino34 | 13 | 3.2% [0.0%, 8.8%] | 18.9% [6.7%, 32.6%] | +15.7 [+6.1, +26.9] points* | 429 |

In 2 of 4 rows the interval of the difference excludes zero. Our reading: where the interval includes zero, this window does not show 13 weeks to be better than 8; where it excludes zero, the regression is in this table because its fit stood out at some horizon, and the horizons other than 4 weeks were added after the 4-week results were known, so the difference is not an independent test. The Task 2 backtest is that test.

## Coverage

Span of each clean table. `frequency_days` is the median gap between observations. The lag columns are days from observation to release: `lag_min_days` over all rows; `lag_median_days` and `lag_p90_days` over the rows dated by ALFRED, FRED's archive of first releases, for a series it covers from `alfred_from` on, and over all rows for the others. A FRED series' earlier rows are fallback-dated (observation date + the 90th-percentile measured lag); `fallback_pct_selection` is their share of the rows observed in the selection window (2007-04-13 to 2015-12-31).

| series_id | start | end | frequency_days | lag_min_days | lag_median_days | lag_p90_days | alfred_from | fallback_pct_selection | unit | source |
|---|---|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 2008-01-02 | 2026-10-27 | 1.0 | 1.0 | 1.0 | 3.0 |  |  | USD/tonne | derived by data/palm_oil_usd/prepare_palm_oil_usd.py from palm_oil / usdmyr_bnm (same-day rate) |
| soybean_oil | 2007-04-13 | 2026-10-23 | 7.0 | 0.0 | 0.0 | 0.0 |  |  | US cents/lb | USDA AMS Iowa crude soybean oil, midpoint (via CARD, Iowa State) |
| brent | 1987-05-20 | 2026-10-27 | 1.0 | 1.0 | 6.0 | 8.0 | 2011-04-06 | 45.8 | USD/barrel | FRED DCOILBRENTEU (EIA), first-release values from ALFRED |
| ulsd_nyh_fred | 2006-06-14 | 2026-10-14 | 1.0 | 1.0 | 6.0 | 8.0 | 2011-04-06 | 45.7 | USD/gallon | FRED DDFUELNYH (EIA), New York Harbor ULSD, first-release values from ALFRED; input to pogo |
| diesel_gulf | 2006-06-14 | 2026-10-27 | 1.0 | 1.0 | 6.0 | 8.0 | 2011-04-06 | 45.8 | USD/gallon | FRED DDFUELUSGULF (EIA), U.S. Gulf Coast ultra-low-sulfur diesel spot, first-release values from ALFRED |
| natural_gas | 1997-01-07 | 2026-10-27 | 1.0 | 1.0 | 6.0 | 8.0 | 2014-12-09 | 87.6 | USD/million BTU | FRED DHHNGSP (EIA), Henry Hub spot, first-release values from ALFRED |
| usdmyr_bnm | 2003-05-02 | 2026-10-28 | 1.0 | 1.0 | 1.0 | 1.0 |  |  | MYR per USD | BNM 17:00 middle rate via data.gov.my (CC BY 4.0); also converts palm to USD (palm_oil_usd, pogo) |
| brl_usd | 1995-01-02 | 2026-10-30 | 1.0 | 1.0 | 5.0 | 7.0 | 2014-03-17 | 79.4 | BRL per USD | FRED DEXBZUS (Federal Reserve H.10), first-release values from ALFRED |
| cad_usd | 1971-01-04 | 2026-10-30 | 1.0 | 1.0 | 5.0 | 7.0 | 2014-03-10 | 79.2 | CAD per USD | FRED DEXCAUS (Federal Reserve H.10), first-release values from ALFRED |
| cny_usd | 1981-01-02 | 2026-10-30 | 1.0 | 1.0 | 5.0 | 7.0 | 2014-03-12 | 79.3 | CNY per USD | FRED DEXCHUS (Federal Reserve H.10), first-release values from ALFRED |
| inr_usd | 1973-01-02 | 2026-10-30 | 1.0 | 1.0 | 5.0 | 7.0 | 2014-03-17 | 79.4 | INR per USD | FRED DEXINUS (Federal Reserve H.10), first-release values from ALFRED |
| usd_index | 1995-01-04 | 2026-10-30 | 1.0 | 1.0 | 5.0 | 7.0 | 2014-03-18 | 79.5 | index, Jan 1997 = 100 before 2019-02-04, rescaled usd_broad after | derived in prepare_usd_index; usd_goods before 2019-02-04, usd_broad times k (ratio on the last common day on or before the switch) from then, each row with its own source's release date |
| nino34 | 1981-09-02 | 2026-10-07 | 7.0 | 7.0 | 7.0 | 7.0 |  |  | deg C anomaly (1991-2020 base) | NOAA CPC weekly Nino 3.4; release = week centre + 7 days (no vintages) |
| rain_palm | 2007-01-12 | 2026-10-09 | 7.0 | 7.0 | 7.0 | 7.0 |  |  | mm/day, weekly mean | NASA POWER daily rainfall, mean of 5 palm-belt points; release = week end + 7 days (no vintages) |
| corn | 2007-01-05 | 2026-11-06 | 1.0 | 7.0 | 7.0 | 7.0 |  |  | USD/bushel | CARD (Iowa State) ethanol operating margins sheet, daily Iowa corn price (CARD does not name its source); release = observation date + 7 days (no vintages) |
| soybeans | 2004-02-06 | 2026-10-30 | 7.0 | 7.0 | 7.0 | 7.0 |  |  | USD/bushel | USDA AMS Grain Transportation Report Table 2, Iowa soybean cash price (origin of the IA to Gulf route), weekly; release = observation date + 7 days; one-week basis spikes dropped |
| wheat | 2004-02-06 | 2026-10-30 | 7.0 | 7.0 | 7.0 | 7.0 |  |  | USD/bushel | USDA AMS Grain Transportation Report Table 2, Kansas hard red winter wheat cash price (origin of the KS to Gulf route), weekly; release = observation date + 7 days; one-week basis spikes dropped |

## Sources checked

Driver decisions are in the Shortlist above.

| candidate | source | frequency | history_start | release_delay | terms | Source verdict |
|---|---|---|---|---|---|---|
| Brent crude (FRED DCOILBRENTEU) | https://fred.stlouisfed.org/series/DCOILBRENTEU (EIA); first-release dates from ALFRED https://alfred.stlouisfed.org | daily | 1987-05-20 | median 6 days after the observation date (90th percentile 8), measured by ALFRED for observations from 2011-04-06 (FRED adds them weekly, mostly on Wednesdays); earlier rows use the fallback, observation date + 8 days | https://www.eia.gov/about/copyrights_reuse.php : EIA data are public domain and may be used and distributed with an acknowledgment that includes the publication date. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified). | Source is fine (free, daily, from 1987). Decision: keep. |
| NY Harbor ULSD diesel (FRED DDFUELNYH) | https://fred.stlouisfed.org/series/DDFUELNYH (EIA) | daily | 2006-06-14 | median 6 days after the observation date (90th percentile 8), measured by ALFRED for observations from 2011-04-06 (FRED adds them weekly, mostly on Wednesdays); earlier rows use the fallback, observation date + 8 days | https://www.eia.gov/about/copyrights_reuse.php : EIA data are public domain and may be used and distributed with an acknowledgment that includes the publication date. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified). | Source is fine (free, daily, from 2006) and nearly duplicates Brent. Decision: drop. |
| US Gulf Coast ULSD diesel (FRED DDFUELUSGULF) | https://fred.stlouisfed.org/series/DDFUELUSGULF (EIA) | daily | 2006-06-14 | median 6 days after the observation date (90th percentile 8), measured by ALFRED for observations from 2011-04-06 (FRED adds them weekly, mostly on Wednesdays); earlier rows use the fallback, observation date + 8 days | https://www.eia.gov/about/copyrights_reuse.php : EIA data are public domain and may be used and distributed with an acknowledgment that includes the publication date. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified). | Source is fine (free, daily, from 2006) and nearly duplicates Brent and NY Harbor diesel. Decision: drop. |
| FX USD/MYR (Bank Negara Malaysia via data.gov.my) | https://data.gov.my (BNM 17:00 middle rate) | daily (business days) | 2003-05-02 | 1 day after the observation date | https://data.gov.my/data-catalogue/exchangerates_daily_1700 : CC BY 4.0: academic use and publishing allowed with attribution (data source Central Bank of Malaysia; verified 2026-11-03) | Source is fine (free, daily, from 2003). Decision: keep. |
| FX BRL (FRED DEXBZUS) | https://fred.stlouisfed.org/series/DEXBZUS (Federal Reserve H.10) | daily | 1995-01-02 | median 5 days after the observation date (90th percentile 7), measured by ALFRED for observations from 2014-03-17 (the weekly H.10 release, mostly on Mondays); earlier rows use the fallback, observation date + 7 days | https://www.federalreserve.gov/disclaimer.htm : Board information is in the public domain and may be copied and distributed with credit to the Board as source; non-Board materials need permission. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified). | Source is fine (free, daily, from 1995). Decision: drop. |
| FX CNY (FRED DEXCHUS) | https://fred.stlouisfed.org/series/DEXCHUS (Federal Reserve H.10) | daily | 1981-01-02 | median 5 days after the observation date (90th percentile 7), measured by ALFRED for observations from 2014-03-12 (the weekly H.10 release, mostly on Mondays); earlier rows use the fallback, observation date + 7 days | https://www.federalreserve.gov/disclaimer.htm : Board information is in the public domain and may be copied and distributed with credit to the Board as source; non-Board materials need permission. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified). | Source is fine (free, daily, from 1981). Decision: drop. |
| Broad US dollar index (FRED DTWEXB before 2019-02-04, DTWEXBGS after) | https://fred.stlouisfed.org/series/DTWEXB and https://fred.stlouisfed.org/series/DTWEXBGS (Federal Reserve H.10); spliced in prepare_usd_index | daily | 1995-01-04 | median 5 days after the observation date (90th percentile 7), measured by ALFRED for goods-index observations from 2014-03-18 and for every broad-index row, from the 2019-02-04 switch on (the weekly H.10 release, mostly on Mondays); earlier rows use the fallback, observation date + 7 days | https://www.federalreserve.gov/disclaimer.htm : Board information is in the public domain and may be copied and distributed with credit to the Board as source; non-Board materials need permission. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified). | Source is fine (free, daily, from 1995). Decision: keep. |
| Nino 3.4 (NOAA CPC weekly) | https://www.cpc.ncep.noaa.gov/data/indices/wksst9120.for | weekly | 1981-09-02 | 7 days after the week centre (conservative rule; no vintage archive) | https://www.weather.gov/disclaimer (linked from the CPC footer) : NWS/NOAA information is public domain and may be used without charge for any lawful purpose, if not presented as official government material or as NOAA endorsement. This is the general NWS/NOAA policy, not a page specific to this file. | Source is fine (free, weekly, from 1981); no vintages. Decision: keep. |
| Palm-belt rainfall (NASA POWER, mean of 5 points) | https://power.larc.nasa.gov (daily rainfall at Johor, Pahang, Sabah, Riau, Central Kalimantan) | weekly (built from daily) | 2007-01-12 | 7 days after the week end (conservative rule; no vintage archive) | terms page not found (https://power.larc.nasa.gov/docs/acknowledgements/ loads but states no data terms; https://power.larc.nasa.gov/docs/services/data-policy/ returned HTTP 404) | Source is free, daily, from 2007 as a weekly mean of five hand-picked points. Terms not verified. Decision: drop. |
| soybeans (USDA Grain Transportation Report, weekly Iowa cash price) | https://www.ams.usda.gov/services/transportation-analysis/gtr-datasets, Table 2 (https://www.ams.usda.gov/sites/default/files/media/GTRTable2A_B.xlsx), sheet Data, Soybean IA to Gulf, origin price ($/bushel). Also checked: USDA MARS daily cash grain bids (AMS_2850 Iowa, AMS_3192 Illinois) start 2020-02-24 (verified 2026-11-05); ESMIS keeps Iowa bids only for Aug-Sep 2025; the old Market News archive (search.ams.usda.gov/mndms) did not respond; World Bank Pink Sheet (monthly); EU portal (2021+). | weekly (usually Friday) | 2004-02-06 (verified 2026-11-05: 1166 weeks to 2026-10-30, 445 in the selection window) | the GTR comes out each Thursday with the prices of the Friday before; rule: observation date + 7 days; no vintage archive | USDA AMS report data are US federal content, normally public domain; the AMS policy page was not verified. | Source is free, weekly, from 2004; no vintages. Decision: keep. |
| soybean meal | World Bank Pink Sheet (monthly; also IMF via FRED PSMEAUSDM, monthly); EU portal 'Soya meal' (2021+); USDA AMS MARS (~2018+) | monthly / weekly (EU 2021+) | EU 2021-01-04 (verified); FRED PSMEAUSDM exists (series code seen in search, start unverified) | monthly, about the first business days of next month | IMF re-use terms https://www.imf.org/external/terms.htm: download/publish/redistribute allowed with credit 'Source: International Monetary Fund' (read from a 2015 quote; current wording not verified). FRED notes mark IMF series as copyrighted, reprinted with permission. | Monthly only for 2008-2015, which fails the rule; daily or weekly meal prices are licensed futures, and H3L uses public data only (Nov 6). Decision: drop. |
| soybean crush margin (oil + meal - beans) | Derived. No free published margin series found. Daily would need CBOT ZL, ZM, ZS (no free source, see Yahoo). Monthly proxy from Pink Sheet soybean oil, meal, beans. | monthly proxy only | Pink Sheet 1960 (unverified) | monthly | inherits the components (World Bank CC BY 4.0) | Only a monthly proxy is free, which fails the rule; daily or weekly meal prices are licensed futures, and H3L uses public data only (Nov 6). Decision: drop. |
| rapeseed / canola | EU Agri-food Data Portal, API https://api.tech.ec.europa.eu/agrifood/api/oilseeds/prices (portal page https://agridata.ec.europa.eu/extensions/DataPortal/oilseeds-protein-crops.html) | weekly | 2021-01-04 (verified via API); earlier years returned 'No results found' for 2008, 2010, 2012, 2014, 2016, 2018, 2019, 2020 | weekly; week of 2026-10-19..25 was available on 2026-11-03 (about 1 week lag) | https://agriculture.ec.europa.eu/ and the portal legal notice: EU content under CC BY 4.0 (read via a secondary quote; the legal notice https://agridata.ec.europa.eu/extensions/DataPortal/legal_notice.html not verified). Academic use and publishing allowed with attribution. | use for Task 2 target (2021+). Not usable for 2008-2015 selection; ICE canola/Euronext rapeseed futures are licensed, and H3L uses public data only (Nov 6). Decision: drop. |
| coconut oil | World Bank Pink Sheet https://www.worldbank.org/en/research/commodity-markets (monthly xlsx) | monthly | 1960 (unverified) | monthly; next update 2026-11-03 | https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets (CC BY 4.0): academic use and publishing allowed with attribution | Monthly only, so it fails the weekly requirement. Decision: drop. |
| corn (CARD ethanol sheet, daily Iowa corn price) | https://www.card.iastate.edu/tools/operating-margins/ethanol/ (CSV https://www.card.iastate.edu/tools/operating-margins/ethanol/data/hist_eth_gm.csv, column corn_price, USD/bushel). Also checked: World Bank Pink Sheet maize and FRED/IMF PMAIZMTUSDM (monthly); EU portal cereals https://api.tech.ec.europa.eu/agrifood/api/cereal/prices (weekly, EU maize, start unverified) | daily (business days) | 2007-01-05 (verified 2026-11-05: 4971 business days to 2026-10-30, no missing values, longest gap 11 days) | not stated; CARD posts about weekly (on 2026-11-05 the newest row was 2026-10-30). Conservative rule: observation date + 7 days; no vintage archive | CARD states no data terms on the page; the same open question as the soybean oil target (meeting summary of 2026-11-13, question 1). The underlying source of the price is not named. | Source is free, daily, from 2007; no vintages and terms not confirmed. Decision: keep. |
| wheat (USDA Grain Transportation Report, weekly Kansas HRW cash price) | Same file as soybeans: GTR Table 2, sheet Data, HRW KS to Gulf, origin price ($/bushel). Also checked: World Bank Pink Sheet (monthly); EU portal cereals (weekly, start unverified). | weekly (usually Friday) | 2004-02-06 (verified 2026-11-05: 1171 weeks to 2026-10-30, 446 in the selection window) | the GTR comes out each Thursday with the prices of the Friday before; rule: observation date + 7 days; no vintage archive | USDA AMS report data are US federal content, normally public domain; the AMS policy page was not verified. | Source is free, weekly, from 2004; no vintages. Decision: drop (second grains member). |
| sugar | World Bank Pink Sheet sugar world (monthly); no free daily/weekly source (ICE #11 is licensed) | monthly | 1960 (unverified) | monthly | CC BY 4.0: allowed | Monthly only (ICE #11 is licensed), which fails the rule, and H3L uses public data only (Nov 6). Decision: drop. |
| fertilizers (urea, DAP, potash) | USDA AMS Illinois Production Cost Report (report 3195) https://mymarketnews.ams.usda.gov/viewReport/3195, bi-weekly, urea 46%, DAP, white potash. Fallback: World Bank Pink Sheet (monthly). | bi-weekly (AMS) / monthly (WB) | AMS: September 2008 per University of Illinois farmdoc (secondary, unverified; old product code gx_gr210) | bi-weekly, Friday per farmdoc summaries (unverified) | AMS website policy page not verified (access refused); US federal government data are normally public domain. WB: CC BY 4.0. | Bi-weekly (AMS, Illinois-only prices, history unverified) or monthly (World Bank); no free weekly series. Decision: drop. |
| natural gas Henry Hub | FRED DHHNGSP https://fred.stlouisfed.org/series/DHHNGSP (from EIA Natural Gas Spot and Futures Prices) | daily | 1997-01-07 | median 6 days after the observation date (90th percentile 8), measured by ALFRED for observations from 2014-12-09 (FRED adds them weekly, mostly on Wednesdays); earlier rows use the fallback, observation date + 8 days | https://fred.stlouisfed.org/docs/api/terms_of_use.html : no academic exception; the series is tagged 'Public Domain: Citation Requested', but the page also says 'Data in this graph are copyrighted ... review series notes'. Academic use and publishing are allowed for public-domain series; the series notes are not verified. | Source is fine (free, daily, from 1997); series notes not verified. Decision: drop. |
| natural gas TTF | No free daily source. ICE Endex is licensed; FRED PNGASEUUSDM (IMF) is monthly and is a Russian-border-price proxy, not TTF, for 2008. | monthly proxy only | unverified | monthly | ICE: licensed/paid. IMF: allowed with credit. | No free daily TTF. Decision: drop. |
| FX IDR (Bank Indonesia JISDOR) | https://www.bi.go.id/en/statistik/informasi-kurs/jisdor/default.aspx | daily (business days) | JISDOR from 2013-05-20 per BI https://www.bi.go.id/en/fungsi-utama/moneter/informasi-kurs (the JISDOR page itself shows only recent rows; a free full-history file was not confirmed). That fails the 2008-2015 window; FRED's H.10 has no daily IDR. | same business day; publication time not verified (stated as 08:00, 15:30 or 16:30 WIB in different places) | No terms found, footer says 'Copyright 2026 Bank Indonesia'. Unclear. | Source starts 2013-05-20, after the selection window begins, and no free bulk download was found. Decision: drop. |
| FX CAD (FRED DEXCAUS) | https://fred.stlouisfed.org/series/DEXCAUS (Federal Reserve H.10) | daily | 1971-01-04 | median 5 days after the observation date (90th percentile 7), measured by ALFRED for observations from 2014-03-10 (the weekly H.10 release, mostly on Mondays); earlier rows use the fallback, observation date + 7 days | https://www.federalreserve.gov/disclaimer.htm : Board information is in the public domain and may be copied and distributed with credit to the Board as source; non-Board materials need permission. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified). | Source is fine (free, daily, from 1971). Decision: drop. |
| FX INR (FRED DEXINUS) | https://fred.stlouisfed.org/series/DEXINUS (Federal Reserve H.10) | daily | 1973-01-02 | median 5 days after the observation date (90th percentile 7), measured by ALFRED for observations from 2014-03-17 (the weekly H.10 release, mostly on Mondays); earlier rows use the fallback, observation date + 7 days | https://www.federalreserve.gov/disclaimer.htm : Board information is in the public domain and may be copied and distributed with credit to the Board as source; non-Board materials need permission. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified). | Source is fine (free, daily, from 1973). Decision: keep. |
| freight (Baltic Dry Index) | Baltic Exchange https://www.balticexchange.com (licensed) | daily | 1985 | each London business day | licensed/paid; free sites (Trading Economics, OilPriceAPI) are commercial, latest values only on free tiers | Licensed, no free source, and H3L has no licence (Nov 6). Decision: drop. |
| freight alternative (USDA AMS Grain Transportation Report) | https://www.ams.usda.gov/services/transportation-analysis/gtr-datasets (weekly xlsx, Gulf/PNW to Japan ocean rate; rates sourced from O'Neil Commodity Consulting) | weekly (ocean rate); some tables monthly | not verified (access refused); a 2020 GTR mentions Panamax data 2007-19, annual | Thursday weekly | AMS says data aggregated from non-confidential, non-copyrighted sources; policy page not verified (access refused) | A freight backup only if the weekly file reaches back to 2008, which is not verified. |
| MPOB crude palm kernel oil (CPKO) | MPOB BEPI https://bepi.mpob.gov.my/admin2/daily.php -> POST https://bepi.mpob.gov.my/admin2/price_local_daily_view.php | daily (business days) | 2012-01 (verified: January 2012 returned CPKO values); 2022-2026 not verified (a cached copy of the page lists the years 2012-2021) | unstated; daily prices are posted after the market day | No MPOB terms/disclaimer page found on bepi.mpob.gov.my or in searches. Unclear. | use if H3L approves (Task 2 target; Peninsular Malaysia local delivered CPKO, RM/tonne; starts 2012, fine for a target) |
| EU rapeseed weekly (Task 2 target) | https://api.tech.ec.europa.eu/agrifood/api/oilseeds/prices?beginDate=DD/MM/YYYY&endDate=DD/MM/YYYY | weekly (per member state, e.g. DE, FR, PL, DK, RO) | 2021-01-04 (verified) | about 1 week | CC BY 4.0: allowed with attribution | use (pick DE or PL as the benchmark; prices are in national currency/ton, mostly EUR) |
| EU sunflower seed weekly (Task 2 target) | same API; product 'Sunflower seed' (BG, DE, ES, FR, HR, HU, IT, RO, SK) | weekly | 2021-01-04 (verified for the oilseeds endpoint; the start of each product not verified separately) | about 1 week | CC BY 4.0: allowed | use |
| rapeseed oil / sunflower oil weekly (Task 2 targets) | same API; products 'Crude rape oil' (Oct 2026: DK, PL, RO), 'Crude sunflower oil' (BG, ES, IT, RO), 'Crude soya bean oil' (DE, ES, IT) | weekly | 2021-01-04 (rape, sunflower and soya oil all present in Jan 2021 data) | about 1 week | CC BY 4.0: allowed | use (corrects the earlier 'none found'; short history, thin member-state coverage, price definitions vary by market stage) |
| Yahoo Finance continuous futures (ZS=F, ZM=F, ZL=F, ZC=F, ZW=F, RS=F, SB=F) | https://finance.yahoo.com (e.g. via yfinance) | daily | unverified (not downloaded, since terms forbid it) | end of day | https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html : s.2(d)(ix) forbids collecting data 'using any automated means' (robots, spiders, scrapers) without express prior permission; s.2(e) forbids commercial reuse; s.2(h) forbids distribution without written permission. The Yahoo API terms (https://legal.yahoo.com/us/en/yahoo/terms/product-atos/apiforydn/index.html) cover only the developer APIs, not the finance data endpoint, and mention no academic exception. Reading: NOT allowed for automated download without written permission. | drop unless H3L or Yahoo grants written permission (only the first 100k of 127k characters of the general terms were verified) |

## Cards

### brent

**Decision: keep.** Energy member. Free daily source from 1987 (rule step 1; release dates come from ALFRED where its archive covers the series, otherwise from the fallback: observation date + 90th-percentile measured lag), and the clearest story: crude drives biodiesel blending demand for both oils. h=4 beta palm +0.03 [-0.14, +0.26], soybean +0.08 [-0.07, +0.23]; Granger Holm p 1.000 for both. 2 of its 26 lag correlations exclude zero, both with soybean oil (lag 11, -0.111 [-0.218, -0.003]; lag 13, +0.09 [+0.01, +0.18]), of opposite signs and about what chance alone gives (1.3 per card). Kept as the energy member to carry into Task 2, not because it helps.

- **Story:** Vegetable oils are blended into biodiesel. When crude rises, blending pays more and demand for oil rises. Brent and WTI move almost together, so only one of them is used.
- **Family:** energy
- **Source:** FRED DCOILBRENTEU (EIA), first-release values from ALFRED; terms: https://www.eia.gov/about/copyrights_reuse.php : EIA data are public domain and may be used and distributed with an acknowledgment that includes the publication date. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified).
- **Frequency:** daily, 1987-05-20 to 2026-10-27 (weekly change: log return)
- **Release lag:** median 6 days, 90th percentile 8 days after the observation date, over the rows dated by ALFRED, FRED's archive of first releases (observations from 2011-04-06). Earlier rows are fallback-dated (observation date + 8 days, the 90th-percentile measured lag): 46% of the rows in the selection window (2007-04-13 to 2015-12-31).
- **Close time:** not documented (EIA daily spot price)
- **Starred lag correlations:** 2 of 26: soybean_oil lag 11 negative, lag 13 positive
- **Correlation with the other kept drivers** (selection window, weekly changes by observation week): usdmyr_bnm -0.35 [-0.44, -0.26]* (n = 417 weeks); inr_usd -0.25 [-0.35, -0.15]* (n = 417 weeks); usd_index -0.48 [-0.58, -0.37]* (n = 417 weeks); nino34 -0.02 [-0.10, +0.05] (n = 417 weeks); corn +0.31 [+0.17, +0.44]* (n = 417 weeks); soybeans +0.43 [+0.31, +0.53]* (n = 394 weeks)
- **Strongest correlation with any other studied driver:** ulsd_nyh_fred, +0.83 [+0.79, +0.87]* (n = 417 weeks)

![brent and palm_oil_usd](figures/driver_study/brent_palm_oil_usd.png)

**brent vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.977 | 1.000 | +0.03 [-0.14, +0.26] | 0.678 | 1.000 | 0.1% [0.0%, 6.9%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.05 [-0.06, +0.17] | -0.06 [-0.15, +0.05] | +0.01 [-0.10, +0.12] | +0.10 [-0.03, +0.21] | -0.04 [-0.17, +0.10] | -0.05 [-0.16, +0.07] | +0.02 [-0.10, +0.14] | -0.01 [-0.12, +0.09] | +0.03 [-0.07, +0.13] | -0.01 [-0.12, +0.10] | -0.10 [-0.24, +0.01] | -0.04 [-0.14, +0.07] | +0.02 [-0.07, +0.13] |

By horizon: palm_oil_usd's next h-week change on brent's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.04 [-0.05, +0.14] | 0.371 | 1.000 | 0.3% [0.0%, 2.8%] | 415 |
| 2 | -0.02 [-0.12, +0.09] | 0.741 | 1.000 | 0.1% [0.0%, 2.2%] | 413 |
| 4 | +0.03 [-0.14, +0.26] | 0.678 | 1.000 | 0.1% [0.0%, 6.9%] | 409 |
| 8 | -0.05 [-0.20, +0.15] | 0.612 | 1.000 | 0.3% [0.0%, 6.7%] | 401 |
| 13 | -0.23 [-0.32, +0.04] | 0.134 | 1.000 | 8.0% [0.0%, 19.2%] | 391 |

![brent and soybean_oil](figures/driver_study/brent_soybean_oil.png)

**brent vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.892 | 1.000 | +0.08 [-0.07, +0.23] | 0.284 | 1.000 | 1.1% [0.0%, 8.4%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.01 [-0.09, +0.11] | -0.05 [-0.13, +0.03] | +0.02 [-0.08, +0.11] | +0.08 [-0.04, +0.19] | -0.02 [-0.12, +0.10] | +0.07 [-0.04, +0.19] | +0.08 [-0.02, +0.19] | +0.02 [-0.08, +0.13] | +0.05 [-0.05, +0.16] | +0.05 [-0.06, +0.16] | -0.111 [-0.218, -0.003]* | -0.01 [-0.10, +0.09] | +0.09 [+0.01, +0.18]* |

By horizon: soybean_oil's next h-week change on brent's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.01 [-0.07, +0.09] | 0.836 | 1.000 | 0.0% [0.0%, 1.4%] | 453 |
| 2 | -0.03 [-0.12, +0.06] | 0.538 | 1.000 | 0.1% [0.0%, 2.2%] | 451 |
| 4 | +0.08 [-0.07, +0.23] | 0.284 | 1.000 | 1.1% [0.0%, 8.4%] | 447 |
| 8 | +0.13 [-0.01, +0.28] | 0.074 | 0.893 | 3.1% [0.0%, 10.0%] | 439 |
| 13 | +0.02 [-0.14, +0.14] | 0.954 | 1.000 | 0.1% [0.0%, 4.7%] | 429 |

### ulsd_nyh_fred

**Decision: drop.** Near-duplicate of Brent: same-week correlation +0.83 [+0.79, +0.87] (0.7 or more), and +0.93 [+0.90, +0.96] with diesel_gulf. One energy member is kept. h=4 beta palm +0.00 [-0.16, +0.23], soybean +0.06 [-0.09, +0.22]. Still used inside the POGO ratio.

- **Story:** Biodiesel competes with diesel directly, and traders watch the palm oil vs gasoil spread closely. Diesel is very close to crude, so the question is whether it adds anything beyond Brent. It is the diesel leg of the POGO spread.
- **Family:** energy
- **Source:** FRED DDFUELNYH (EIA), New York Harbor ULSD, first-release values from ALFRED; input to pogo; terms: https://www.eia.gov/about/copyrights_reuse.php : EIA data are public domain and may be used and distributed with an acknowledgment that includes the publication date. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified).
- **Frequency:** daily, 2006-06-14 to 2026-10-14 (weekly change: log return)
- **Release lag:** median 6 days, 90th percentile 8 days after the observation date, over the rows dated by ALFRED, FRED's archive of first releases (observations from 2011-04-06). Earlier rows are fallback-dated (observation date + 8 days, the 90th-percentile measured lag): 46% of the rows in the selection window (2007-04-13 to 2015-12-31).
- **Close time:** not documented (EIA daily spot price, New York Harbor)
- **Starred lag correlations:** 1 of 26: soybean_oil lag 7 positive
- **Correlation with the kept drivers** (selection window, weekly changes by observation week): brent +0.83 [+0.79, +0.87]* (n = 417 weeks); usdmyr_bnm -0.29 [-0.38, -0.21]* (n = 417 weeks); inr_usd -0.23 [-0.34, -0.13]* (n = 417 weeks); usd_index -0.45 [-0.55, -0.35]* (n = 417 weeks); nino34 +0.00 [-0.08, +0.09] (n = 417 weeks); corn +0.31 [+0.20, +0.42]* (n = 417 weeks); soybeans +0.41 [+0.32, +0.51]* (n = 394 weeks)
- **Strongest correlation with any other studied driver:** diesel_gulf, +0.93 [+0.90, +0.96]* (n = 417 weeks)

![ulsd_nyh_fred and palm_oil_usd](figures/driver_study/ulsd_nyh_fred_palm_oil_usd.png)

**ulsd_nyh_fred vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.844 | 1.000 | +0.00 [-0.16, +0.23] | 0.868 | 1.000 | 0.0% [0.0%, 5.4%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.04 [-0.07, +0.15] | -0.06 [-0.16, +0.04] | -0.03 [-0.12, +0.07] | +0.06 [-0.08, +0.19] | -0.01 [-0.11, +0.11] | -0.07 [-0.17, +0.03] | +0.0836 [-0.0001, +0.1687] | -0.04 [-0.15, +0.06] | +0.02 [-0.09, +0.11] | -0.01 [-0.11, +0.10] | -0.06 [-0.17, +0.04] | -0.06 [-0.17, +0.05] | +0.03 [-0.07, +0.15] |

By horizon: palm_oil_usd's next h-week change on ulsd_nyh_fred's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.03 [-0.06, +0.13] | 0.468 | 1.000 | 0.2% [0.0%, 2.3%] | 415 |
| 2 | -0.04 [-0.15, +0.08] | 0.491 | 1.000 | 0.2% [0.0%, 3.0%] | 413 |
| 4 | +0.00 [-0.16, +0.23] | 0.868 | 1.000 | 0.0% [0.0%, 5.4%] | 409 |
| 8 | -0.07 [-0.26, +0.24] | 0.593 | 1.000 | 0.5% [0.0%, 8.7%] | 401 |
| 13 | -0.26 [-0.39, +0.11] | 0.206 | 1.000 | 7.1% [0.0%, 23.2%] | 391 |

![ulsd_nyh_fred and soybean_oil](figures/driver_study/ulsd_nyh_fred_soybean_oil.png)

**ulsd_nyh_fred vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.918 | 1.000 | +0.06 [-0.09, +0.22] | 0.432 | 1.000 | 0.5% [0.0%, 5.9%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.01 [-0.10, +0.11] | -0.04 [-0.13, +0.05] | -0.01 [-0.11, +0.09] | +0.03 [-0.08, +0.13] | +0.04 [-0.07, +0.15] | +0.03 [-0.06, +0.12] | +0.12 [+0.03, +0.20]* | -0.05 [-0.15, +0.05] | +0.09 [-0.01, +0.19] | +0.08 [-0.03, +0.19] | -0.06 [-0.15, +0.03] | -0.06 [-0.17, +0.05] | +0.09 [-0.01, +0.18] |

By horizon: soybean_oil's next h-week change on ulsd_nyh_fred's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.01 [-0.09, +0.10] | 0.905 | 1.000 | 0.0% [0.0%, 1.5%] | 453 |
| 2 | -0.03 [-0.12, +0.06] | 0.496 | 1.000 | 0.2% [0.0%, 2.2%] | 451 |
| 4 | +0.06 [-0.09, +0.22] | 0.432 | 1.000 | 0.5% [0.0%, 5.9%] | 447 |
| 8 | +0.154 [-0.004, +0.362] | 0.056 | 0.723 | 3.2% [0.0%, 11.4%] | 439 |
| 13 | +0.05 [-0.12, +0.24] | 0.666 | 1.000 | 0.4% [0.0%, 6.8%] | 429 |

### diesel_gulf

**Decision: drop.** Near-duplicate of Brent (+0.83 [+0.79, +0.87]) and of NY Harbor diesel (+0.93 [+0.90, +0.96]). h=4 beta palm +0.00 [-0.16, +0.22], soybean +0.05 [-0.10, +0.20]. One lag-7 correlation with soybean oil excludes zero (+0.12 [+0.03, +0.20]), among 26 lag correlations on this card, so it is not read as a signal.

- **Story:** Biodiesel made from soybean oil competes with petroleum diesel directly. Diesel is very close to crude, so the question is whether it adds anything beyond Brent. It is the same product as NY Harbor diesel at another US hub, a near duplicate.
- **Family:** energy
- **Source:** FRED DDFUELUSGULF (EIA), U.S. Gulf Coast ultra-low-sulfur diesel spot, first-release values from ALFRED; terms: https://www.eia.gov/about/copyrights_reuse.php : EIA data are public domain and may be used and distributed with an acknowledgment that includes the publication date. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified).
- **Frequency:** daily, 2006-06-14 to 2026-10-27 (weekly change: log return)
- **Release lag:** median 6 days, 90th percentile 8 days after the observation date, over the rows dated by ALFRED, FRED's archive of first releases (observations from 2011-04-06). Earlier rows are fallback-dated (observation date + 8 days, the 90th-percentile measured lag): 46% of the rows in the selection window (2007-04-13 to 2015-12-31).
- **Close time:** not documented (EIA daily spot price, U.S. Gulf Coast)
- **Starred lag correlations:** 1 of 26: soybean_oil lag 7 positive
- **Correlation with the kept drivers** (selection window, weekly changes by observation week): brent +0.83 [+0.79, +0.87]* (n = 417 weeks); usdmyr_bnm -0.30 [-0.39, -0.22]* (n = 417 weeks); inr_usd -0.25 [-0.35, -0.14]* (n = 417 weeks); usd_index -0.47 [-0.57, -0.36]* (n = 417 weeks); nino34 -0.00 [-0.08, +0.07] (n = 417 weeks); corn +0.31 [+0.20, +0.43]* (n = 417 weeks); soybeans +0.43 [+0.33, +0.53]* (n = 394 weeks)
- **Strongest correlation with any other studied driver:** ulsd_nyh_fred, +0.93 [+0.90, +0.96]* (n = 417 weeks)

![diesel_gulf and palm_oil_usd](figures/driver_study/diesel_gulf_palm_oil_usd.png)

**diesel_gulf vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.806 | 1.000 | +0.00 [-0.16, +0.22] | 0.868 | 1.000 | 0.0% [0.0%, 5.3%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.03 [-0.08, +0.15] | -0.03 [-0.13, +0.08] | -0.04 [-0.14, +0.06] | +0.06 [-0.07, +0.19] | -0.00 [-0.10, +0.12] | -0.09 [-0.19, +0.03] | +0.07 [-0.01, +0.15] | -0.05 [-0.17, +0.06] | +0.02 [-0.09, +0.11] | -0.00 [-0.11, +0.11] | -0.07 [-0.19, +0.04] | -0.06 [-0.17, +0.06] | +0.02 [-0.09, +0.15] |

By horizon: palm_oil_usd's next h-week change on diesel_gulf's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.03 [-0.06, +0.13] | 0.524 | 1.000 | 0.1% [0.0%, 2.2%] | 415 |
| 2 | -0.02 [-0.14, +0.10] | 0.724 | 1.000 | 0.1% [0.0%, 2.6%] | 413 |
| 4 | +0.00 [-0.16, +0.22] | 0.868 | 1.000 | 0.0% [0.0%, 5.3%] | 409 |
| 8 | -0.09 [-0.27, +0.18] | 0.475 | 1.000 | 0.8% [0.0%, 9.4%] | 401 |
| 13 | -0.27 [-0.40, +0.05] | 0.135 | 1.000 | 8.3% [0.0%, 24.2%] | 391 |

![diesel_gulf and soybean_oil](figures/driver_study/diesel_gulf_soybean_oil.png)

**diesel_gulf vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.949 | 1.000 | +0.05 [-0.10, +0.20] | 0.464 | 1.000 | 0.4% [0.0%, 5.4%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 [-0.12, +0.11] | -0.02 [-0.11, +0.06] | -0.02 [-0.13, +0.09] | +0.02 [-0.08, +0.13] | +0.03 [-0.08, +0.13] | +0.04 [-0.06, +0.14] | +0.12 [+0.03, +0.20]* | -0.04 [-0.14, +0.06] | +0.104 [-0.001, +0.205] | +0.06 [-0.05, +0.17] | -0.09 [-0.18, +0.01] | -0.05 [-0.16, +0.06] | +0.094 [-0.005, +0.183] |

By horizon: soybean_oil's next h-week change on diesel_gulf's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -0.00 [-0.10, +0.10] | 0.967 | 1.000 | 0.0% [0.0%, 1.7%] | 453 |
| 2 | -0.03 [-0.12, +0.06] | 0.550 | 1.000 | 0.1% [0.0%, 2.0%] | 451 |
| 4 | +0.05 [-0.10, +0.20] | 0.464 | 1.000 | 0.4% [0.0%, 5.4%] | 447 |
| 8 | +0.13 [-0.02, +0.32] | 0.082 | 0.898 | 2.6% [0.0%, 9.6%] | 439 |
| 13 | +0.02 [-0.15, +0.18] | 0.881 | 1.000 | 0.1% [0.0%, 5.2%] | 429 |

### natural_gas

**Decision: drop.** Second energy member and not a near-duplicate (+0.19 [+0.11, +0.28] with Brent), so it is dropped on the one-per-family step: Brent has the clearer story for both oils. Its story is fertilizer cost, and no free weekly fertilizer series exists (see fertilizers). h=4 beta palm +0.04 [-0.07, +0.13], soybean +0.06 [-0.02, +0.15]. One of its 26 lag correlations excludes zero (soybean oil lag 13, -0.089 [-0.175, -0.002]), about what chance alone gives (1.3 per card).

- **Story:** Natural gas is the main cost input for nitrogen fertilizer and is part of the energy complex. US and European gas can diverge a lot, and Henry Hub is the US price.
- **Family:** energy
- **Source:** FRED DHHNGSP (EIA), Henry Hub spot, first-release values from ALFRED; terms: https://fred.stlouisfed.org/docs/api/terms_of_use.html : no academic exception; the series is tagged 'Public Domain: Citation Requested', but the page also says 'Data in this graph are copyrighted ... review series notes'. Academic use and publishing are allowed for public-domain series; the series notes are not verified.
- **Frequency:** daily, 1997-01-07 to 2026-10-27 (weekly change: log return)
- **Release lag:** median 6 days, 90th percentile 8 days after the observation date, over the rows dated by ALFRED, FRED's archive of first releases (observations from 2014-12-09). Earlier rows are fallback-dated (observation date + 8 days, the 90th-percentile measured lag): 88% of the rows in the selection window (2007-04-13 to 2015-12-31).
- **Close time:** not documented (EIA daily Henry Hub spot price)
- **Starred lag correlations:** 1 of 26: soybean_oil lag 13 negative
- **Correlation with the kept drivers** (selection window, weekly changes by observation week): brent +0.19 [+0.11, +0.28]* (n = 417 weeks); usdmyr_bnm -0.16 [-0.25, -0.07]* (n = 417 weeks); inr_usd -0.06 [-0.16, +0.05] (n = 417 weeks); usd_index -0.17 [-0.26, -0.07]* (n = 417 weeks); nino34 +0.04 [-0.04, +0.13] (n = 417 weeks); corn +0.20 [+0.12, +0.29]* (n = 417 weeks); soybeans +0.19 [+0.09, +0.28]* (n = 394 weeks)
- **Strongest correlation with any other studied driver:** ulsd_nyh_fred, +0.20 [+0.11, +0.30]* (n = 417 weeks)

![natural_gas and palm_oil_usd](figures/driver_study/natural_gas_palm_oil_usd.png)

**natural_gas vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.331 | 1.000 | +0.04 [-0.07, +0.13] | 0.508 | 1.000 | 0.3% [0.0%, 4.2%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 [-0.13, +0.07] | -0.05 [-0.14, +0.04] | -0.00 [-0.10, +0.08] | +0.08 [-0.02, +0.15] | -0.01 [-0.08, +0.06] | +0.05 [-0.04, +0.12] | +0.02 [-0.07, +0.11] | -0.04 [-0.14, +0.05] | +0.07 [-0.02, +0.16] | -0.06 [-0.13, +0.04] | +0.02 [-0.08, +0.12] | +0.04 [-0.06, +0.15] | -0.03 [-0.13, +0.05] |

By horizon: palm_oil_usd's next h-week change on natural_gas's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -0.01 [-0.06, +0.04] | 0.599 | 1.000 | 0.1% [0.0%, 1.7%] | 415 |
| 2 | -0.04 [-0.11, +0.02] | 0.226 | 1.000 | 0.5% [0.0%, 3.2%] | 413 |
| 4 | +0.04 [-0.07, +0.13] | 0.508 | 1.000 | 0.3% [0.0%, 4.2%] | 409 |
| 8 | +0.04 [-0.19, +0.23] | 0.721 | 1.000 | 0.2% [0.0%, 9.9%] | 401 |
| 13 | -0.11 [-0.24, +0.05] | 0.282 | 1.000 | 2.1% [0.0%, 9.7%] | 391 |

![natural_gas and soybean_oil](figures/driver_study/natural_gas_soybean_oil.png)

**natural_gas vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.755 | 1.000 | +0.06 [-0.02, +0.15] | 0.155 | 1.000 | 1.0% [0.0%, 6.1%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 [-0.11, +0.07] | -0.04 [-0.14, +0.07] | +0.06 [-0.03, +0.16] | +0.02 [-0.07, +0.10] | +0.06 [-0.02, +0.15] | -0.01 [-0.10, +0.08] | +0.06 [-0.02, +0.13] | -0.02 [-0.11, +0.07] | +0.05 [-0.04, +0.13] | -0.02 [-0.10, +0.06] | +0.00 [-0.08, +0.10] | +0.06 [-0.03, +0.14] | -0.089 [-0.175, -0.002]* |

By horizon: soybean_oil's next h-week change on natural_gas's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -0.01 [-0.05, +0.03] | 0.676 | 1.000 | 0.0% [0.0%, 1.2%] | 453 |
| 2 | -0.01 [-0.07, +0.04] | 0.745 | 1.000 | 0.0% [0.0%, 1.9%] | 451 |
| 4 | +0.06 [-0.02, +0.15] | 0.155 | 1.000 | 1.0% [0.0%, 6.1%] | 447 |
| 8 | +0.08 [-0.06, +0.24] | 0.280 | 1.000 | 1.8% [0.0%, 12.6%] | 439 |
| 13 | +0.00 [-0.11, +0.14] | 0.898 | 1.000 | 0.0% [0.0%, 4.9%] | 429 |

### usdmyr_bnm

**Decision: keep.** Only producer FX member, for palm (Malaysia is the producer). Free daily BNM source from 2003, released the next day. Caution: palm_oil_usd is built by dividing the ringgit price by this same-day rate, so its correlation with the rate is partly mechanical and is not evidence of an economic effect on palm. Not a near-duplicate of the kept dollar index (+0.61 [+0.56, +0.67], below 0.7). Palm h=4 beta -0.25 [-0.95, +0.35] (h=4 Holm p 1.000). On soybean oil, where there is no mechanical link, h=4 beta -0.59 [-1.21, -0.11]* (h=4 p 0.020, h=4 Holm p 0.294) and Granger p 0.012 (Granger Holm p 0.174): neither is significant after adjusting across the 15 drivers.

- **Story:** Malaysia is a palm oil producer. A weak producer currency pushes exports and lowers USD prices. Caution: palm_oil_usd is built by dividing the ringgit price by this same-day rate, so its USD changes contain this rate mechanically.
- **Family:** producer FX
- **Source:** BNM 17:00 middle rate via data.gov.my (CC BY 4.0); also converts palm to USD (palm_oil_usd, pogo); terms: https://data.gov.my/data-catalogue/exchangerates_daily_1700 : CC BY 4.0: academic use and publishing allowed with attribution (data source Central Bank of Malaysia; verified 2026-11-03)
- **Frequency:** daily, 2003-05-02 to 2026-10-28 (weekly change: log return)
- **Release lag:** median 1 day, 90th percentile 1 day after the observation date, over all rows (no ALFRED dates)
- **Close time:** 17:00 Bank Negara Malaysia middle rate; republication time not documented, so released observation date + 1 day
- **Starred lag correlations:** 2 of 26: soybean_oil lag 1 negative, lag 5 negative
- **Correlation with the other kept drivers** (selection window, weekly changes by observation week): brent -0.35 [-0.44, -0.26]* (n = 417 weeks); inr_usd +0.49 [+0.41, +0.58]* (n = 417 weeks); usd_index +0.61 [+0.56, +0.67]* (n = 417 weeks); nino34 +0.06 [-0.04, +0.15] (n = 417 weeks); corn -0.17 [-0.27, -0.07]* (n = 417 weeks); soybeans -0.24 [-0.32, -0.16]* (n = 394 weeks)
- **Strongest correlation with any other studied driver:** usd_index, listed above

![usdmyr_bnm and palm_oil_usd](figures/driver_study/usdmyr_bnm_palm_oil_usd.png)

**usdmyr_bnm vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.326 | 1.000 | -0.25 [-0.95, +0.35] | 0.473 | 1.000 | 0.4% [0.0%, 4.3%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.101 [-0.195, +0.003] | +0.03 [-0.06, +0.12] | -0.02 [-0.13, +0.08] | -0.03 [-0.11, +0.06] | -0.03 [-0.13, +0.07] | -0.03 [-0.13, +0.07] | +0.05 [-0.04, +0.15] | +0.00 [-0.09, +0.11] | +0.03 [-0.07, +0.12] | -0.05 [-0.14, +0.03] | -0.05 [-0.13, +0.04] | +0.01 [-0.07, +0.09] | +0.06 [-0.05, +0.15] |

By horizon: palm_oil_usd's next h-week change on usdmyr_bnm's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -0.38 [-0.77, +0.01] | 0.054 | 0.707 | 1.0% [0.0%, 3.8%] | 415 |
| 2 | -0.10 [-0.53, +0.37] | 0.698 | 1.000 | 0.1% [0.0%, 2.0%] | 413 |
| 4 | -0.25 [-0.95, +0.35] | 0.473 | 1.000 | 0.4% [0.0%, 4.3%] | 409 |
| 8 | -0.08 [-1.35, +0.97] | 0.782 | 1.000 | 0.0% [0.0%, 7.8%] | 401 |
| 13 | -0.14 [-1.48, +1.08] | 0.865 | 1.000 | 0.1% [0.0%, 8.3%] | 391 |

![usdmyr_bnm and soybean_oil](figures/driver_study/usdmyr_bnm_soybean_oil.png)

**usdmyr_bnm vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.012 | 0.174 | -0.59 [-1.21, -0.11]* | 0.020 | 0.294 | 2.7% [0.1%, 9.2%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 [-0.20, -0.03]* | -0.01 [-0.09, +0.07] | -0.06 [-0.15, +0.03] | -0.01 [-0.09, +0.08] | -0.10 [-0.21, -0.01]* | -0.04 [-0.13, +0.05] | -0.01 [-0.11, +0.09] | -0.06 [-0.15, +0.04] | +0.03 [-0.06, +0.12] | -0.03 [-0.13, +0.06] | -0.03 [-0.11, +0.06] | +0.01 [-0.07, +0.10] | +0.01 [-0.08, +0.11] |

By horizon: soybean_oil's next h-week change on usdmyr_bnm's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -0.43 [-0.76, -0.09]* | 0.014 | 0.204 | 1.3% [0.1%, 4.1%] | 453 |
| 2 | -0.33 [-0.70, +0.07] | 0.112 | 1.000 | 0.8% [0.0%, 3.9%] | 451 |
| 4 | -0.59 [-1.21, -0.11]* | 0.020 | 0.294 | 2.7% [0.1%, 9.2%] | 447 |
| 8 | -0.58 [-1.66, +0.24] | 0.134 | 1.000 | 2.6% [0.0%, 13.6%] | 439 |
| 13 | -0.65 [-2.11, +0.33] | 0.171 | 1.000 | 2.8% [0.0%, 16.5%] | 429 |

### brl_usd

**Decision: drop.** Near-duplicate of the kept dollar index: same-week correlation +0.73 [+0.64, +0.79] (0.7 or more). Brazil is the largest soybean exporter, so this is the soybean producer currency, and it could replace the dollar index if H3L prefers commodity-specific FX (open question for H3L). 5 of its 26 lag correlations are starred (chance alone gives about 1.3 per card, and stars cluster): soybean lags 3, 5 and 7, all negative, which is the story's sign (a weaker real encourages Brazilian sales), and palm lags 5 (negative) and 6 (positive). Soybean h=4 beta -0.24 [-0.54, +0.08] (h=4 p 0.149, h=4 Holm p 1.000) and Granger p 0.040 (Granger Holm p 0.520); palm h=4 beta -0.24 [-0.65, +0.17] (h=4 Holm p 1.000).

- **Story:** Brazil is the largest soybean exporter. A weak producer currency pushes exports and lowers USD prices, so a weaker real encourages Brazilian sales, which weighs on soybean prices.
- **Family:** producer FX
- **Source:** FRED DEXBZUS (Federal Reserve H.10), first-release values from ALFRED; terms: https://www.federalreserve.gov/disclaimer.htm : Board information is in the public domain and may be copied and distributed with credit to the Board as source; non-Board materials need permission. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified).
- **Frequency:** daily, 1995-01-02 to 2026-10-30 (weekly change: log return)
- **Release lag:** median 5 days, 90th percentile 7 days after the observation date, over the rows dated by ALFRED, FRED's archive of first releases (observations from 2014-03-17). Earlier rows are fallback-dated (observation date + 7 days, the 90th-percentile measured lag): 79% of the rows in the selection window (2007-04-13 to 2015-12-31).
- **Close time:** noon buying rate in New York (Federal Reserve H.10)
- **Starred lag correlations:** 5 of 26: palm_oil_usd lag 5 negative, lag 6 positive; soybean_oil lag 3 negative, lag 5 negative, lag 7 negative
- **Correlation with the kept drivers** (selection window, weekly changes by observation week): brent -0.46 [-0.60, -0.31]* (n = 417 weeks); usdmyr_bnm +0.47 [+0.39, +0.55]* (n = 417 weeks); inr_usd +0.46 [+0.39, +0.54]* (n = 417 weeks); usd_index +0.73 [+0.64, +0.79]* (n = 417 weeks); nino34 -0.05 [-0.14, +0.03] (n = 417 weeks); corn -0.31 [-0.43, -0.19]* (n = 417 weeks); soybeans -0.40 [-0.51, -0.27]* (n = 394 weeks)
- **Strongest correlation with any other studied driver:** usd_index, listed above

![brl_usd and palm_oil_usd](figures/driver_study/brl_usd_palm_oil_usd.png)

**brl_usd vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.697 | 1.000 | -0.24 [-0.65, +0.17] | 0.289 | 1.000 | 1.7% [0.0%, 11.2%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 [-0.20, +0.10] | -0.07 [-0.17, +0.05] | -0.04 [-0.14, +0.07] | -0.00 [-0.17, +0.16] | -0.19 [-0.32, -0.05]* | +0.17 [+0.03, +0.29]* | -0.03 [-0.11, +0.08] | -0.02 [-0.10, +0.08] | +0.03 [-0.10, +0.14] | +0.00 [-0.10, +0.12] | +0.03 [-0.08, +0.13] | +0.09 [-0.04, +0.23] | +0.01 [-0.08, +0.11] |

By horizon: palm_oil_usd's next h-week change on brl_usd's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -0.08 [-0.33, +0.15] | 0.489 | 1.000 | 0.3% [0.0%, 4.0%] | 415 |
| 2 | -0.21 [-0.46, +0.05] | 0.120 | 1.000 | 1.3% [0.0%, 5.9%] | 413 |
| 4 | -0.24 [-0.65, +0.17] | 0.289 | 1.000 | 1.7% [0.0%, 11.2%] | 409 |
| 8 | +0.07 [-0.27, +0.38] | 0.755 | 1.000 | 0.1% [0.0%, 3.8%] | 401 |
| 13 | +0.38 [-0.27, +0.72] | 0.271 | 1.000 | 3.9% [0.0%, 13.5%] | 391 |

![brl_usd and soybean_oil](figures/driver_study/brl_usd_soybean_oil.png)

**brl_usd vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.040 | 0.520 | -0.24 [-0.54, +0.08] | 0.149 | 1.000 | 2.2% [0.0%, 10.1%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 [-0.24, +0.02] | +0.01 [-0.07, +0.09] | -0.100 [-0.194, -0.002]* | +0.06 [-0.07, +0.20] | -0.1471 [-0.2944, -0.0003]* | +0.05 [-0.09, +0.18] | -0.113 [-0.219, -0.003]* | -0.02 [-0.11, +0.07] | +0.01 [-0.08, +0.10] | -0.05 [-0.16, +0.05] | +0.0959 [-0.0001, +0.1909] | +0.01 [-0.12, +0.13] | -0.02 [-0.10, +0.07] |

By horizon: soybean_oil's next h-week change on brl_usd's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -0.18 [-0.35, +0.03] | 0.087 | 1.000 | 1.4% [0.0%, 5.7%] | 453 |
| 2 | -0.18 [-0.35, +0.02] | 0.083 | 1.000 | 1.1% [0.0%, 4.1%] | 451 |
| 4 | -0.24 [-0.54, +0.08] | 0.149 | 1.000 | 2.2% [0.0%, 10.1%] | 447 |
| 8 | -0.21 [-0.50, +0.08] | 0.134 | 1.000 | 1.7% [0.0%, 7.7%] | 439 |
| 13 | -0.12 [-0.44, +0.26] | 0.586 | 1.000 | 0.5% [0.0%, 7.1%] | 429 |

### cad_usd

**Decision: drop.** Canada is the largest canola exporter, but no canola series is available, and producer FX keeps one member (USD/MYR). Near-duplicate of the dollar index: +0.81 [+0.75, +0.87]. h=4 beta palm -0.11 [-0.61, +0.39], soybean -0.18 [-0.57, +0.27].

- **Story:** Canada is the largest canola exporter. A weak producer currency pushes exports and lowers USD prices, so a weaker Canadian dollar makes its oilseeds cheaper abroad.
- **Family:** producer FX
- **Source:** FRED DEXCAUS (Federal Reserve H.10), first-release values from ALFRED; terms: https://www.federalreserve.gov/disclaimer.htm : Board information is in the public domain and may be copied and distributed with credit to the Board as source; non-Board materials need permission. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified).
- **Frequency:** daily, 1971-01-04 to 2026-10-30 (weekly change: log return)
- **Release lag:** median 5 days, 90th percentile 7 days after the observation date, over the rows dated by ALFRED, FRED's archive of first releases (observations from 2014-03-10). Earlier rows are fallback-dated (observation date + 7 days, the 90th-percentile measured lag): 79% of the rows in the selection window (2007-04-13 to 2015-12-31).
- **Close time:** noon buying rate in New York (Federal Reserve H.10)
- **Starred lag correlations:** 3 of 26: palm_oil_usd lag 6 positive; soybean_oil lag 7 negative, lag 11 positive
- **Correlation with the kept drivers** (selection window, weekly changes by observation week): brent -0.52 [-0.62, -0.41]* (n = 417 weeks); usdmyr_bnm +0.43 [+0.38, +0.51]* (n = 417 weeks); inr_usd +0.41 [+0.31, +0.51]* (n = 417 weeks); usd_index +0.81 [+0.75, +0.87]* (n = 417 weeks); nino34 +0.01 [-0.06, +0.10] (n = 417 weeks); corn -0.32 [-0.45, -0.19]* (n = 417 weeks); soybeans -0.33 [-0.46, -0.20]* (n = 394 weeks)
- **Strongest correlation with any other studied driver:** usd_index, listed above

![cad_usd and palm_oil_usd](figures/driver_study/cad_usd_palm_oil_usd.png)

**cad_usd vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.535 | 1.000 | -0.11 [-0.61, +0.39] | 0.594 | 1.000 | 0.1% [0.0%, 3.5%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 [-0.20, +0.05] | -0.03 [-0.16, +0.11] | +0.03 [-0.08, +0.12] | -0.02 [-0.15, +0.10] | -0.128 [-0.241, +0.001] | +0.21 [+0.05, +0.34]* | -0.00 [-0.09, +0.08] | +0.03 [-0.09, +0.15] | +0.01 [-0.09, +0.12] | -0.04 [-0.17, +0.11] | +0.02 [-0.07, +0.10] | +0.11 [-0.01, +0.25] | -0.05 [-0.16, +0.05] |

By horizon: palm_oil_usd's next h-week change on cad_usd's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -0.20 [-0.53, +0.13] | 0.224 | 1.000 | 0.6% [0.0%, 4.0%] | 415 |
| 2 | -0.15 [-0.51, +0.25] | 0.445 | 1.000 | 0.3% [0.0%, 3.4%] | 413 |
| 4 | -0.11 [-0.61, +0.39] | 0.594 | 1.000 | 0.1% [0.0%, 3.5%] | 409 |
| 8 | +0.44 [-0.42, +1.12] | 0.268 | 1.000 | 1.4% [0.0%, 10.7%] | 401 |
| 13 | +0.56 [-0.17, +1.16] | 0.122 | 1.000 | 2.2% [0.0%, 12.9%] | 391 |

![cad_usd and soybean_oil](figures/driver_study/cad_usd_soybean_oil.png)

**cad_usd vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.282 | 1.000 | -0.18 [-0.57, +0.27] | 0.410 | 1.000 | 0.4% [0.0%, 4.4%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 [-0.19, +0.06] | +0.06 [-0.03, +0.16] | -0.03 [-0.12, +0.06] | -0.02 [-0.14, +0.08] | -0.07 [-0.21, +0.10] | +0.08 [-0.04, +0.19] | -0.109 [-0.210, -0.003]* | +0.01 [-0.10, +0.11] | -0.03 [-0.13, +0.07] | -0.01 [-0.13, +0.09] | +0.11 [+0.02, +0.21]* | +0.02 [-0.11, +0.14] | -0.04 [-0.14, +0.05] |

By horizon: soybean_oil's next h-week change on cad_usd's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -0.18 [-0.45, +0.16] | 0.287 | 1.000 | 0.5% [0.0%, 3.6%] | 453 |
| 2 | +0.04 [-0.19, +0.32] | 0.701 | 1.000 | 0.0% [0.0%, 1.4%] | 451 |
| 4 | -0.18 [-0.57, +0.27] | 0.410 | 1.000 | 0.4% [0.0%, 4.4%] | 447 |
| 8 | -0.14 [-0.75, +0.60] | 0.740 | 1.000 | 0.2% [0.0%, 5.9%] | 439 |
| 13 | -0.33 [-0.88, +0.50] | 0.610 | 1.000 | 1.2% [0.0%, 6.8%] | 429 |

### cny_usd

**Decision: drop.** Buyer FX keeps one member, and India has the clearer story for both oils (largest vegetable oil importer); China matters mainly for soybeans, and the yuan is a managed rate, so weekly moves are small. Not a near-duplicate of the dollar index (+0.29 [+0.21, +0.38]). h=4 beta palm +0.89 [-1.47, +3.48], soybean -0.75 [-2.71, +1.13]: intervals too wide to say anything.

- **Story:** China is the largest soybean importer, so its currency matters for oilseed demand. The yuan is a managed rate, so weekly moves are small.
- **Family:** buyer FX
- **Source:** FRED DEXCHUS (Federal Reserve H.10), first-release values from ALFRED; terms: https://www.federalreserve.gov/disclaimer.htm : Board information is in the public domain and may be copied and distributed with credit to the Board as source; non-Board materials need permission. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified).
- **Frequency:** daily, 1981-01-02 to 2026-10-30 (weekly change: log return)
- **Release lag:** median 5 days, 90th percentile 7 days after the observation date, over the rows dated by ALFRED, FRED's archive of first releases (observations from 2014-03-12). Earlier rows are fallback-dated (observation date + 7 days, the 90th-percentile measured lag): 79% of the rows in the selection window (2007-04-13 to 2015-12-31).
- **Close time:** noon buying rate in New York (Federal Reserve H.10)
- **Starred lag correlations:** 2 of 26: soybean_oil lag 10 negative, lag 11 positive
- **Correlation with the kept drivers** (selection window, weekly changes by observation week): brent -0.16 [-0.29, -0.05]* (n = 417 weeks); usdmyr_bnm +0.28 [+0.17, +0.38]* (n = 417 weeks); inr_usd +0.14 [+0.05, +0.22]* (n = 417 weeks); usd_index +0.29 [+0.21, +0.38]* (n = 417 weeks); nino34 +0.09 [+0.01, +0.16]* (n = 417 weeks); corn -0.14 [-0.23, -0.04]* (n = 417 weeks); soybeans -0.13 [-0.23, -0.03]* (n = 394 weeks)
- **Strongest correlation with any other studied driver:** usd_index, listed above

![cny_usd and palm_oil_usd](figures/driver_study/cny_usd_palm_oil_usd.png)

**cny_usd vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.176 | 1.000 | +0.89 [-1.47, +3.48] | 0.359 | 1.000 | 0.3% [0.0%, 5.1%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 [-0.20, +0.04] | +0.04 [-0.09, +0.14] | -0.02 [-0.12, +0.08] | +0.04 [-0.07, +0.15] | -0.01 [-0.10, +0.06] | +0.10 [-0.02, +0.22] | +0.00 [-0.09, +0.11] | +0.07 [-0.03, +0.17] | +0.01 [-0.09, +0.11] | -0.07 [-0.18, +0.02] | +0.03 [-0.06, +0.16] | -0.04 [-0.14, +0.05] | -0.00 [-0.07, +0.09] |

By horizon: palm_oil_usd's next h-week change on cny_usd's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -1.20 [-2.63, +0.70] | 0.191 | 1.000 | 0.8% [0.0%, 4.1%] | 415 |
| 2 | -0.24 [-2.49, +1.56] | 0.816 | 1.000 | 0.0% [0.0%, 2.2%] | 413 |
| 4 | +0.89 [-1.47, +3.48] | 0.359 | 1.000 | 0.3% [0.0%, 5.1%] | 409 |
| 8 | +1.45 [-2.35, +6.29] | 0.514 | 1.000 | 0.9% [0.0%, 8.6%] | 401 |
| 13 | +2.57 [-4.68, +10.46] | 0.932 | 1.000 | 2.6% [0.0%, 20.2%] | 391 |

![cny_usd and soybean_oil](figures/driver_study/cny_usd_soybean_oil.png)

**cny_usd vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.124 | 1.000 | -0.75 [-2.71, +1.13] | 0.424 | 1.000 | 0.3% [0.0%, 4.0%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 [-0.19, +0.04] | +0.04 [-0.05, +0.13] | -0.01 [-0.10, +0.07] | -0.04 [-0.12, +0.05] | -0.01 [-0.10, +0.09] | -0.04 [-0.13, +0.05] | +0.06 [-0.06, +0.17] | -0.04 [-0.13, +0.04] | +0.03 [-0.06, +0.12] | -0.14 [-0.25, -0.01]* | +0.096 [+0.001, +0.206]* | -0.07 [-0.16, +0.04] | +0.02 [-0.05, +0.10] |

By horizon: soybean_oil's next h-week change on cny_usd's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -1.16 [-2.67, +0.57] | 0.175 | 1.000 | 0.8% [0.0%, 3.8%] | 453 |
| 2 | -0.19 [-1.86, +1.59] | 0.782 | 1.000 | 0.0% [0.0%, 2.0%] | 451 |
| 4 | -0.75 [-2.71, +1.13] | 0.424 | 1.000 | 0.3% [0.0%, 4.0%] | 447 |
| 8 | -0.79 [-3.23, +1.88] | 0.457 | 1.000 | 0.4% [0.0%, 6.7%] | 439 |
| 13 | -0.04 [-3.21, +5.49] | 0.955 | 1.000 | 0.0% [0.0%, 12.8%] | 429 |

### inr_usd

**Decision: keep.** Buyer FX member. Free daily FRED H.10 source from 1973. India is the largest vegetable oil importer, so the story covers both oils. Not a near-duplicate of the dollar index (+0.58 [+0.50, +0.64]) or of USD/MYR (+0.49 [+0.41, +0.58]). h=4 beta palm -0.44 [-1.16, +0.26], soybean -0.46 [-1.04, +0.08] (h=4 Holm p 1.000 for both).

- **Story:** India is the largest vegetable oil importer. A weaker rupee makes imports dearer there, which can cut demand.
- **Family:** buyer FX
- **Source:** FRED DEXINUS (Federal Reserve H.10), first-release values from ALFRED; terms: https://www.federalreserve.gov/disclaimer.htm : Board information is in the public domain and may be copied and distributed with credit to the Board as source; non-Board materials need permission. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified).
- **Frequency:** daily, 1973-01-02 to 2026-10-30 (weekly change: log return)
- **Release lag:** median 5 days, 90th percentile 7 days after the observation date, over the rows dated by ALFRED, FRED's archive of first releases (observations from 2014-03-17). Earlier rows are fallback-dated (observation date + 7 days, the 90th-percentile measured lag): 79% of the rows in the selection window (2007-04-13 to 2015-12-31).
- **Close time:** noon buying rate in New York (Federal Reserve H.10)
- **Starred lag correlations:** 1 of 26: soybean_oil lag 4 negative
- **Correlation with the other kept drivers** (selection window, weekly changes by observation week): brent -0.25 [-0.35, -0.15]* (n = 417 weeks); usdmyr_bnm +0.49 [+0.41, +0.58]* (n = 417 weeks); usd_index +0.58 [+0.50, +0.64]* (n = 417 weeks); nino34 +0.10 [-0.01, +0.19] (n = 417 weeks); corn -0.14 [-0.27, -0.01]* (n = 417 weeks); soybeans -0.19 [-0.28, -0.09]* (n = 394 weeks)
- **Strongest correlation with any other studied driver:** usd_index, listed above

![inr_usd and palm_oil_usd](figures/driver_study/inr_usd_palm_oil_usd.png)

**inr_usd vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.473 | 1.000 | -0.44 [-1.16, +0.26] | 0.224 | 1.000 | 1.6% [0.0%, 10.7%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.03 [-0.09, +0.14] | -0.04 [-0.16, +0.08] | -0.09 [-0.20, +0.02] | -0.10 [-0.20, +0.01] | -0.03 [-0.12, +0.07] | +0.08 [-0.03, +0.20] | +0.00 [-0.10, +0.11] | -0.03 [-0.15, +0.09] | -0.04 [-0.12, +0.05] | +0.06 [-0.06, +0.16] | -0.02 [-0.13, +0.09] | +0.08 [-0.03, +0.18] | -0.00 [-0.09, +0.09] |

By horizon: palm_oil_usd's next h-week change on inr_usd's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.08 [-0.29, +0.42] | 0.645 | 1.000 | 0.1% [0.0%, 2.0%] | 415 |
| 2 | -0.22 [-0.68, +0.21] | 0.340 | 1.000 | 0.4% [0.0%, 3.7%] | 413 |
| 4 | -0.44 [-1.16, +0.26] | 0.224 | 1.000 | 1.6% [0.0%, 10.7%] | 409 |
| 8 | -0.08 [-0.87, +0.81] | 0.852 | 1.000 | 0.0% [0.0%, 6.7%] | 401 |
| 13 | -0.07 [-0.88, +0.82] | 0.716 | 1.000 | 0.0% [0.0%, 8.7%] | 391 |

![inr_usd and soybean_oil](figures/driver_study/inr_usd_soybean_oil.png)

**inr_usd vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.713 | 1.000 | -0.46 [-1.04, +0.08] | 0.100 | 1.000 | 2.3% [0.0%, 10.8%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.01 [-0.10, +0.13] | -0.03 [-0.13, +0.07] | -0.07 [-0.18, +0.05] | -0.10 [-0.17, -0.02]* | -0.01 [-0.11, +0.09] | +0.03 [-0.07, +0.13] | -0.06 [-0.16, +0.03] | -0.03 [-0.14, +0.08] | -0.03 [-0.11, +0.05] | +0.02 [-0.06, +0.11] | -0.02 [-0.12, +0.08] | +0.03 [-0.07, +0.14] | -0.01 [-0.10, +0.08] |

By horizon: soybean_oil's next h-week change on inr_usd's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.04 [-0.31, +0.39] | 0.813 | 1.000 | 0.0% [0.0%, 1.8%] | 453 |
| 2 | -0.18 [-0.53, +0.21] | 0.394 | 1.000 | 0.4% [0.0%, 2.8%] | 451 |
| 4 | -0.46 [-1.04, +0.08] | 0.100 | 1.000 | 2.3% [0.0%, 10.8%] | 447 |
| 8 | -0.38 [-0.96, +0.36] | 0.321 | 1.000 | 1.4% [0.0%, 8.1%] | 439 |
| 13 | -0.63 [-1.43, +0.26] | 0.185 | 1.000 | 3.5% [0.0%, 12.3%] | 429 |

### usd_index

**Decision: keep.** Only dollar member. Free daily series from 1995 (goods-only index before 2019-02-04, broad index after; see decisions.md). Release dates come from ALFRED where its archive covers the rows (goods index from 2014-03) and from the fallback before that, as for Brent. Most commodities are priced in dollars. h=4 beta palm -0.58 [-1.46, +0.31]; soybean -0.750 [-1.514, -0.005]* (the upper bound is just below zero; h=4 p 0.048, h=4 Holm p 0.678: the soybean interval does not survive adjustment across the 15 drivers). It overlaps with CAD (+0.81 [+0.75, +0.87]) and BRL (+0.73 [+0.64, +0.79]), which are dropped as near-duplicates; BRL could replace it if H3L prefers commodity-specific FX. Its correlation with the kept USD/MYR is +0.61 [+0.56, +0.67], below 0.7.

- **Story:** Most commodities are priced in US dollars, so a stronger dollar tends to lower their USD prices. This series chains the goods-only index (before 2019-02-04) to the broad index, so it has a series for the whole history. Rows are dated by ALFRED where its archive covers them (goods index from 2014-03, broad index from the 2019-02-04 switch) and by the fallback (observation date + 90th-percentile measured lag) before that (see docs/decisions.md).
- **Family:** dollar
- **Source:** derived in prepare_usd_index; usd_goods before 2019-02-04, usd_broad times k (ratio on the last common day on or before the switch) from then, each row with its own source's release date; terms: https://www.federalreserve.gov/disclaimer.htm : Board information is in the public domain and may be copied and distributed with credit to the Board as source; non-Board materials need permission. Via FRED: https://fred.stlouisfed.org/docs/api/terms_of_use.html : FRED API terms; they do not address academic use, and series with third-party copyright need the owner's permission (each series' FRED notes not verified).
- **Frequency:** daily, 1995-01-04 to 2026-10-30 (weekly change: log return)
- **Release lag:** median 5 days, 90th percentile 7 days after the observation date, over the rows dated by ALFRED, FRED's archive of first releases (observations from 2014-03-18). Earlier rows are fallback-dated (observation date + 7 days, the 90th-percentile measured lag): 80% of the rows in the selection window (2007-04-13 to 2015-12-31).
- **Close time:** not documented (Federal Reserve H.10 index; each row keeps its source's release date)
- **Starred lag correlations:** 3 of 26: palm_oil_usd lag 5 negative, lag 6 positive; soybean_oil lag 11 positive
- **Correlation with the other kept drivers** (selection window, weekly changes by observation week): brent -0.48 [-0.58, -0.37]* (n = 417 weeks); usdmyr_bnm +0.61 [+0.56, +0.67]* (n = 417 weeks); inr_usd +0.58 [+0.50, +0.64]* (n = 417 weeks); nino34 +0.06 [-0.03, +0.14] (n = 417 weeks); corn -0.35 [-0.47, -0.23]* (n = 417 weeks); soybeans -0.37 [-0.48, -0.25]* (n = 394 weeks)
- **Strongest correlation with any other studied driver:** cad_usd, +0.81 [+0.75, +0.87]* (n = 417 weeks)

![usd_index and palm_oil_usd](figures/driver_study/usd_index_palm_oil_usd.png)

**usd_index vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.294 | 1.000 | -0.58 [-1.46, +0.31] | 0.200 | 1.000 | 1.3% [0.0%, 7.1%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 [-0.21, +0.03] | -0.06 [-0.19, +0.08] | -0.03 [-0.12, +0.06] | -0.05 [-0.18, +0.08] | -0.13 [-0.23, -0.01]* | +0.16 [+0.02, +0.30]* | +0.02 [-0.07, +0.11] | +0.05 [-0.06, +0.16] | +0.01 [-0.11, +0.12] | -0.03 [-0.15, +0.10] | +0.01 [-0.08, +0.10] | +0.09 [-0.04, +0.21] | -0.01 [-0.12, +0.10] |

By horizon: palm_oil_usd's next h-week change on usd_index's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -0.45 [-1.03, +0.14] | 0.139 | 1.000 | 0.9% [0.0%, 4.5%] | 415 |
| 2 | -0.55 [-1.18, +0.23] | 0.155 | 1.000 | 1.2% [0.0%, 6.0%] | 413 |
| 4 | -0.58 [-1.46, +0.31] | 0.200 | 1.000 | 1.3% [0.0%, 7.1%] | 409 |
| 8 | +0.40 [-1.02, +1.73] | 0.557 | 1.000 | 0.5% [0.0%, 11.1%] | 401 |
| 13 | +0.65 [-0.88, +1.67] | 0.420 | 1.000 | 1.4% [0.0%, 10.5%] | 391 |

![usd_index and soybean_oil](figures/driver_study/usd_index_soybean_oil.png)

**usd_index vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.181 | 1.000 | -0.750 [-1.514, -0.005]* | 0.048 | 0.678 | 2.7% [0.1%, 9.9%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 [-0.20, +0.04] | -0.01 [-0.10, +0.09] | -0.08 [-0.17, +0.01] | -0.03 [-0.14, +0.08] | -0.11 [-0.24, +0.02] | +0.05 [-0.07, +0.16] | -0.07 [-0.17, +0.04] | +0.03 [-0.08, +0.14] | -0.02 [-0.13, +0.07] | -0.05 [-0.15, +0.05] | +0.086 [+0.002, +0.172]* | -0.02 [-0.14, +0.09] | -0.04 [-0.13, +0.06] |

By horizon: soybean_oil's next h-week change on usd_index's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -0.41 [-0.92, +0.22] | 0.200 | 1.000 | 0.8% [0.0%, 4.2%] | 453 |
| 2 | -0.39 [-0.86, +0.17] | 0.156 | 1.000 | 0.7% [0.0%, 3.6%] | 451 |
| 4 | -0.750 [-1.514, -0.005]* | 0.048 | 0.678 | 2.7% [0.1%, 9.9%] | 447 |
| 8 | -0.54 [-1.64, +0.70] | 0.400 | 1.000 | 1.4% [0.0%, 9.7%] | 439 |
| 13 | -0.72 [-1.71, +0.40] | 0.274 | 1.000 | 2.4% [0.0%, 10.5%] | 429 |

### nino34

**Decision: keep.** Weather member. Free weekly NOAA series from 1981 (no vintages, conservative 7-day release lag). One official index, and the only weather member whose story covers both oils: palm yields (El Nino dries South-East Asia) and soybean yields (persistent La Nina cuts US and southeast South American soybean yields; Hamed et al. 2023, Earth System Dynamics 14:255-272, doi:10.5194/esd-14-255-2023). rain_palm is five hand-picked points and its story covers palm only (rule step 2). h=4 beta palm -0.02 [-0.05, +0.01], soybean -0.01 [-0.03, +0.01] (h=4 Holm p 1.000 for both). 3 of its 26 lag correlations exclude zero: soybean oil lag 2 (+0.10 [+0.01, +0.18]) and lag 13 for both oils (palm -0.11 [-0.17, -0.02], soybean -0.10 [-0.19, -0.02]), the sign of its 13-week slope. At 13 weeks it is the one result in the study that survives adjustment for both oils (slope palm -0.12 [-0.19, -0.06], R² 19.8%; soybean -0.10 [-0.15, -0.05], R² 18.9%; Holm p below 0.03 even across all 5 horizons, 75 tests per oil) and holds in both halves of the window and without 2008-09: a move toward La Nina goes with higher prices over the next quarter. Its R² at 13 weeks is above its R² at 8 weeks by +16.4 [+6.6, +31.5] points (palm) and +15.7 [+6.1, +26.9] (soybean; paired bootstrap, same Fridays). The window holds only a few ENSO episodes, so this is a hypothesis for Task 2, not a finding.

- **Story:** El Nino dries South-East Asia and cuts palm yields months later. For soybean oil, persistent La Nina (negative anomalies) cuts soybean yields in the US and southeast South America (Hamed et al. 2023, Earth System Dynamics 14:255-272, doi:10.5194/esd-14-255-2023); that paper studies persistent events, not weekly changes. The anomaly is a slow-moving climate signal rather than a traded price.
- **Family:** weather
- **Source:** NOAA CPC weekly Nino 3.4; release = week centre + 7 days (no vintages); terms: https://www.weather.gov/disclaimer (linked from the CPC footer) : NWS/NOAA information is public domain and may be used without charge for any lawful purpose, if not presented as official government material or as NOAA endorsement. This is the general NWS/NOAA policy, not a page specific to this file.
- **Frequency:** weekly, 1981-09-02 to 2026-10-07 (weekly change: difference)
- **Release lag:** median 7 days, 90th percentile 7 days after the observation date, over all rows (no ALFRED dates)
- **Close time:** weekly value centred on a Wednesday, no market close; released centre + 7 days by a conservative rule (no vintage archive)
- **Starred lag correlations:** 3 of 26: palm_oil_usd lag 13 negative; soybean_oil lag 2 positive, lag 13 negative
- **Correlation with the other kept drivers** (selection window, weekly changes by observation week): brent -0.02 [-0.10, +0.05] (n = 417 weeks); usdmyr_bnm +0.06 [-0.04, +0.15] (n = 417 weeks); inr_usd +0.10 [-0.01, +0.19] (n = 417 weeks); usd_index +0.06 [-0.03, +0.14] (n = 417 weeks); corn -0.03 [-0.12, +0.05] (n = 417 weeks); soybeans -0.03 [-0.11, +0.06] (n = 394 weeks)
- **Strongest correlation with any other studied driver:** inr_usd, listed above

![nino34 and palm_oil_usd](figures/driver_study/nino34_palm_oil_usd.png)

**nino34 vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.883 | 1.000 | -0.02 [-0.05, +0.01] | 0.277 | 1.000 | 0.5% [0.0%, 4.6%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 [-0.11, +0.09] | +0.05 [-0.04, +0.14] | -0.05 [-0.14, +0.06] | -0.05 [-0.15, +0.05] | -0.04 [-0.13, +0.04] | +0.02 [-0.06, +0.12] | +0.02 [-0.06, +0.11] | -0.05 [-0.13, +0.03] | -0.03 [-0.12, +0.05] | -0.02 [-0.12, +0.06] | -0.01 [-0.09, +0.09] | -0.01 [-0.10, +0.05] | -0.11 [-0.17, -0.02]* |

By horizon: palm_oil_usd's next h-week change on nino34's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | -0.00 [-0.02, +0.02] | 0.754 | 1.000 | 0.0% [0.0%, 1.4%] | 415 |
| 2 | +0.00 [-0.02, +0.02] | 0.800 | 1.000 | 0.0% [0.0%, 1.8%] | 413 |
| 4 | -0.02 [-0.05, +0.01] | 0.277 | 1.000 | 0.5% [0.0%, 4.6%] | 409 |
| 8 | -0.05 [-0.09, -0.01]* | 0.005 | 0.072 | 3.4% [0.3%, 9.6%] | 401 |
| 13 | -0.12 [-0.19, -0.06]* | < 0.0004 | < 0.006 | 19.8% [7.9%, 38.0%] | 391 |

![nino34 and soybean_oil](figures/driver_study/nino34_soybean_oil.png)

**nino34 vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.404 | 1.000 | -0.01 [-0.03, +0.01] | 0.320 | 1.000 | 0.2% [0.0%, 2.7%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.03 [-0.07, +0.12] | +0.10 [+0.01, +0.18]* | -0.06 [-0.15, +0.03] | -0.04 [-0.13, +0.05] | -0.02 [-0.11, +0.07] | +0.03 [-0.06, +0.12] | -0.04 [-0.12, +0.03] | -0.06 [-0.14, +0.02] | +0.06 [-0.03, +0.14] | -0.02 [-0.10, +0.07] | -0.04 [-0.12, +0.04] | +0.01 [-0.07, +0.09] | -0.10 [-0.19, -0.02]* |

By horizon: soybean_oil's next h-week change on nino34's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.01 [-0.01, +0.02] | 0.500 | 1.000 | 0.1% [0.0%, 1.5%] | 453 |
| 2 | +0.01 [-0.01, +0.03] | 0.149 | 1.000 | 0.6% [0.0%, 3.5%] | 451 |
| 4 | -0.01 [-0.03, +0.01] | 0.320 | 1.000 | 0.2% [0.0%, 2.7%] | 447 |
| 8 | -0.0375 [-0.0771, -0.0002]* | 0.048 | 0.678 | 3.0% [0.0%, 10.3%] | 439 |
| 13 | -0.10 [-0.15, -0.05]* | < 0.0004 | < 0.006 | 18.9% [6.7%, 32.6%] | 429 |

### rain_palm

**Decision: drop.** Second weather member, dropped on the one-per-family step and not on its statistics. Its story covers palm only, so rule step 2 favours nino34. Neither driver's selection-window statistics separate them: nino34 has one palm lag correlation excluding zero, at lag 13 (-0.11 [-0.17, -0.02]), and a palm h=4 beta of -0.02 [-0.05, +0.01]; rain_palm has one, at lag 2 (-0.14 [-0.23, -0.04]), among 26 lag correlations, so it is not read as a signal. Palm Granger p 0.902 (Granger Holm p 1.000). At 13 weeks its palm slope survives adjustment within that horizon (+0.006 [+0.002, +0.009]) and has the same sign as nino34's (wetter goes with higher prices), but not across all 5 horizons (Holm p 0.146) and not from 2012 on. Reopen if H3L supplies a weather dataset.

- **Story:** Rainfall over the main palm areas affects yields, with dry spells hitting output months later. It is the mean of five hand-picked points, unweighted.
- **Family:** weather
- **Source:** NASA POWER daily rainfall, mean of 5 palm-belt points; release = week end + 7 days (no vintages); terms: terms page not found (https://power.larc.nasa.gov/docs/acknowledgements/ loads but states no data terms; https://power.larc.nasa.gov/docs/services/data-policy/ returned HTTP 404)
- **Frequency:** weekly, 2007-01-12 to 2026-10-09 (weekly change: difference)
- **Release lag:** median 7 days, 90th percentile 7 days after the observation date, over all rows (no ALFRED dates)
- **Close time:** weekly Saturday to Friday mean, no market close; released week end + 7 days by a conservative rule (no vintage archive)
- **Starred lag correlations:** 1 of 26: palm_oil_usd lag 2 negative
- **Correlation with the kept drivers** (selection window, weekly changes by observation week): brent +0.04 [-0.05, +0.13] (n = 417 weeks); usdmyr_bnm +0.01 [-0.06, +0.09] (n = 417 weeks); inr_usd +0.00 [-0.09, +0.10] (n = 417 weeks); usd_index +0.03 [-0.05, +0.12] (n = 417 weeks); nino34 +0.02 [-0.06, +0.10] (n = 417 weeks); corn -0.04 [-0.13, +0.05] (n = 417 weeks); soybeans +0.02 [-0.07, +0.10] (n = 394 weeks)
- **Strongest correlation with any other studied driver:** brent, listed above

![rain_palm and palm_oil_usd](figures/driver_study/rain_palm_palm_oil_usd.png)

**rain_palm vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.902 | 1.000 | -0.000 [-0.002, +0.001] | 0.547 | 1.000 | 0.1% [0.0%, 1.6%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.01 [-0.09, +0.10] | -0.14 [-0.23, -0.04]* | +0.05 [-0.04, +0.14] | +0.02 [-0.09, +0.12] | -0.01 [-0.08, +0.07] | -0.03 [-0.12, +0.06] | +0.04 [-0.06, +0.12] | +0.04 [-0.05, +0.11] | +0.04 [-0.03, +0.13] | -0.06 [-0.15, +0.03] | -0.03 [-0.12, +0.06] | +0.02 [-0.04, +0.08] | +0.02 [-0.06, +0.09] |

By horizon: palm_oil_usd's next h-week change on rain_palm's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.000 [-0.001, +0.001] | 0.890 | 1.000 | 0.0% [0.0%, 1.1%] | 415 |
| 2 | -0.0015 [-0.0028, -0.0002]* | 0.018 | 0.270 | 1.4% [0.0%, 4.4%] | 413 |
| 4 | -0.000 [-0.002, +0.001] | 0.547 | 1.000 | 0.1% [0.0%, 1.6%] | 409 |
| 8 | +0.001 [-0.001, +0.004] | 0.280 | 1.000 | 0.3% [0.0%, 2.8%] | 401 |
| 13 | +0.006 [+0.002, +0.009]* | 0.002 | 0.028 | 3.3% [0.5%, 9.3%] | 391 |

![rain_palm and soybean_oil](figures/driver_study/rain_palm_soybean_oil.png)

**rain_palm vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.416 | 1.000 | -0.001 [-0.003, +0.001] | 0.236 | 1.000 | 0.2% [0.0%, 2.6%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.03 [-0.06, +0.13] | -0.09 [-0.20, +0.01] | +0.06 [-0.03, +0.14] | +0.02 [-0.09, +0.13] | -0.08 [-0.17, +0.01] | -0.02 [-0.11, +0.07] | +0.03 [-0.07, +0.12] | +0.02 [-0.07, +0.10] | -0.02 [-0.10, +0.07] | -0.02 [-0.11, +0.07] | +0.08 [-0.02, +0.18] | -0.01 [-0.10, +0.08] | -0.02 [-0.11, +0.07] |

By horizon: soybean_oil's next h-week change on rain_palm's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.000 [-0.001, +0.001] | 0.467 | 1.000 | 0.1% [0.0%, 1.7%] | 453 |
| 2 | -0.001 [-0.002, +0.001] | 0.370 | 1.000 | 0.3% [0.0%, 2.6%] | 451 |
| 4 | -0.001 [-0.003, +0.001] | 0.236 | 1.000 | 0.2% [0.0%, 2.6%] | 447 |
| 8 | -0.001 [-0.003, +0.002] | 0.481 | 1.000 | 0.2% [0.0%, 1.8%] | 439 |
| 13 | +0.002 [-0.001, +0.005] | 0.277 | 1.000 | 0.4% [0.0%, 3.1%] | 429 |

### corn

**Decision: keep.** Grains member, kept over wheat at rule step 2 and again by the grains rule of 2026-11-10 (docs/decisions.md): corn competes with soybeans for US acres and is tied to biofuel policy through ethanol, the same channel as vegetable oil demand for biodiesel, while wheat's story (grain sentiment, Black Sea shocks) is mainly a shock signal. Free daily Iowa corn price from 2007-01-05 in CARD's ethanol operating margins sheet, the site the soybean oil target comes from (rule step 1). CARD does not name the price's source and keeps no vintages, so values are released by a conservative rule, observation date + 7 days, as for nino34; its download terms are the same open question as the target's (question 5). A cash price, so there are no futures rolls. Not a near-duplicate of any kept driver (strongest: soybeans, +0.54 [+0.44, +0.63]; the dollar index -0.35 [-0.47, -0.23]). Selection-window evidence is null: h=4 beta palm +0.01 [-0.17, +0.16]; soybean +0.109 [-0.005, +0.215], positive as the story expects but the interval includes zero (h=4 p 0.057, h=4 Holm p 0.744); Granger Holm p 1.000 for both. One of its 26 lag correlations excludes zero (soybean oil lag 10, +0.10 [+0.01, +0.19]), about what chance alone gives (1.3 per card). Multivariate Granger (set a: the six kept drivers outside grains plus corn and wheat): corn Holm p 1.000 for both oils, wheat 0.244 (palm) and 1.000 (soybean). Neither is below 0.05 on either oil, so the rule keeps corn. Kept as the grains member to carry into Task 2, not because it helps.

- **Story:** Corn competes with soybeans for US farmland, so a high corn price pulls acres away from soybeans and tightens future soybean oil supply. Corn ethanol also ties corn to energy and biofuel policy, the same channel that drives vegetable oil demand for biodiesel. The link to oil prices is indirect and works mainly over seasons.
- **Family:** grains
- **Source:** CARD (Iowa State) ethanol operating margins sheet, daily Iowa corn price (CARD does not name its source); release = observation date + 7 days (no vintages); terms: CARD states no data terms on the page; the same open question as the soybean oil target (meeting summary of 2026-11-13, question 1). The underlying source of the price is not named.
- **Frequency:** daily, 2007-01-05 to 2026-11-06 (weekly change: log return)
- **Release lag:** median 7 days, 90th percentile 7 days after the observation date, over all rows (no ALFRED dates)
- **Close time:** daily Iowa cash price, close time not documented; released observation date + 7 days by a conservative rule (no vintage archive)
- **Starred lag correlations:** 1 of 26: soybean_oil lag 10 positive
- **Correlation with the other kept drivers** (selection window, weekly changes by observation week): brent +0.31 [+0.17, +0.44]* (n = 417 weeks); usdmyr_bnm -0.17 [-0.27, -0.07]* (n = 417 weeks); inr_usd -0.14 [-0.27, -0.01]* (n = 417 weeks); usd_index -0.35 [-0.47, -0.23]* (n = 417 weeks); nino34 -0.03 [-0.12, +0.05] (n = 417 weeks); soybeans +0.54 [+0.44, +0.63]* (n = 394 weeks)
- **Strongest correlation with any other studied driver:** soybeans, listed above

![corn and palm_oil_usd](figures/driver_study/corn_palm_oil_usd.png)

**corn vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.238 | 1.000 | +0.01 [-0.17, +0.16] | 0.984 | 1.000 | 0.0% [0.0%, 4.5%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.09 [-0.01, +0.18] | +0.02 [-0.09, +0.13] | +0.02 [-0.10, +0.14] | +0.02 [-0.14, +0.18] | -0.01 [-0.11, +0.08] | -0.11 [-0.26, +0.03] | +0.05 [-0.07, +0.18] | -0.05 [-0.17, +0.06] | -0.02 [-0.12, +0.09] | +0.07 [-0.03, +0.18] | -0.04 [-0.17, +0.09] | -0.01 [-0.15, +0.13] | +0.11 [-0.03, +0.25] |

By horizon: palm_oil_usd's next h-week change on corn's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.07 [-0.01, +0.15] | 0.070 | 0.835 | 0.8% [0.0%, 3.2%] | 415 |
| 2 | +0.06 [-0.06, +0.17] | 0.340 | 1.000 | 0.5% [0.0%, 3.9%] | 413 |
| 4 | +0.01 [-0.17, +0.16] | 0.984 | 1.000 | 0.0% [0.0%, 4.5%] | 409 |
| 8 | -0.03 [-0.27, +0.24] | 0.852 | 1.000 | 0.1% [0.0%, 8.9%] | 401 |
| 13 | -0.16 [-0.37, +0.10] | 0.272 | 1.000 | 2.5% [0.0%, 14.1%] | 391 |

![corn and soybean_oil](figures/driver_study/corn_soybean_oil.png)

**corn vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.313 | 1.000 | +0.109 [-0.005, +0.215] | 0.057 | 0.744 | 1.9% [0.0%, 7.7%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.05 [-0.06, +0.16] | +0.02 [-0.08, +0.12] | +0.085 [-0.001, +0.175] | -0.02 [-0.15, +0.11] | +0.02 [-0.09, +0.14] | +0.07 [-0.03, +0.18] | +0.08 [-0.04, +0.20] | -0.08 [-0.17, +0.01] | +0.05 [-0.05, +0.16] | +0.10 [+0.01, +0.19]* | -0.09 [-0.19, +0.02] | +0.06 [-0.05, +0.18] | +0.07 [-0.03, +0.16] |

By horizon: soybean_oil's next h-week change on corn's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.04 [-0.04, +0.13] | 0.337 | 1.000 | 0.3% [0.0%, 2.6%] | 453 |
| 2 | +0.07 [-0.02, +0.16] | 0.135 | 1.000 | 0.8% [0.0%, 4.1%] | 451 |
| 4 | +0.109 [-0.005, +0.215] | 0.057 | 0.744 | 1.9% [0.0%, 7.7%] | 447 |
| 8 | +0.18 [+0.01, +0.34]* | 0.042 | 0.624 | 4.4% [0.1%, 14.9%] | 439 |
| 13 | +0.10 [-0.10, +0.25] | 0.299 | 1.000 | 1.3% [0.0%, 10.7%] | 429 |

### soybeans

**Decision: keep.** Oilseed/crush member, the only one with a usable source (meal and rapeseed have none before 2018). Free weekly Iowa soybean cash price from 2004-02-06 in USDA's Grain Transportation Report, Table 2 (rule step 1); released observation date + 7 days (the report comes out the next Thursday; no vintages), and one week (2008-06-06) is dropped as a one-week basis spike against Chicago futures. A cash price, so there are no futures rolls. Story: soybean oil comes from crushing beans, so beans set the cost of oil supply; for palm, beans are the main competing oilseed. H3L's list warns that beans and soybean oil move together in the same week: with the 7-day release lag no same-week bean price reaches a forecast, and even at lag 0 (last week's beans) the correlation with soybean oil is only +0.13 [+0.01, +0.24]. Not a near-duplicate of any kept driver (strongest: corn, +0.54 [+0.44, +0.63]; Brent +0.43 [+0.31, +0.53]). Selection-window evidence is null: h=4 beta palm -0.01 [-0.23, +0.20], soybean -0.00 [-0.17, +0.16] (h=4 Holm p 1.000 for both); Granger Holm p 1.000 for both. 3 of its 26 lag correlations exclude zero: palm lag 1 (+0.14 [+0.01, +0.27]) and soybean oil lags 10 (+0.17 [+0.06, +0.28]) and 11 (-0.15 [-0.25, -0.04]), of opposite signs, so they are not read as a signal. Kept as the oilseed member to carry into Task 2, not because it helps.

- **Story:** Soybean oil comes from crushing beans, so the bean price sets the cost of oil supply. For soybean oil the two are one family and move in the same week, so only lagged values can say anything; for palm oil, beans are the main competing oilseed.
- **Family:** oilseed/crush
- **Source:** USDA AMS Grain Transportation Report Table 2, Iowa soybean cash price (origin of the IA to Gulf route), weekly; release = observation date + 7 days; one-week basis spikes dropped; terms: USDA AMS report data are US federal content, normally public domain; the AMS policy page was not verified.
- **Frequency:** weekly, 2004-02-06 to 2026-10-30 (weekly change: log return)
- **Release lag:** median 7 days, 90th percentile 7 days after the observation date, over all rows (no ALFRED dates)
- **Close time:** weekly Iowa cash price (usually Friday), close time not documented; released observation date + 7 days (the GTR comes out the next Thursday)
- **Starred lag correlations:** 3 of 26: palm_oil_usd lag 1 positive; soybean_oil lag 10 positive, lag 11 negative
- **Correlation with the other kept drivers** (selection window, weekly changes by observation week): brent +0.43 [+0.31, +0.53]* (n = 394 weeks); usdmyr_bnm -0.24 [-0.32, -0.16]* (n = 394 weeks); inr_usd -0.19 [-0.28, -0.09]* (n = 394 weeks); usd_index -0.37 [-0.48, -0.25]* (n = 394 weeks); nino34 -0.03 [-0.11, +0.06] (n = 394 weeks); corn +0.54 [+0.44, +0.63]* (n = 394 weeks)
- **Strongest correlation with any other studied driver:** corn, listed above

![soybeans and palm_oil_usd](figures/driver_study/soybeans_palm_oil_usd.png)

**soybeans vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.293 | 1.000 | -0.01 [-0.23, +0.20] | 0.871 | 1.000 | 0.0% [0.0%, 5.9%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.14 [+0.01, +0.27]* | -0.05 [-0.17, +0.07] | +0.01 [-0.10, +0.10] | +0.01 [-0.13, +0.15] | -0.00 [-0.14, +0.14] | -0.09 [-0.21, +0.02] | +0.02 [-0.09, +0.12] | -0.02 [-0.14, +0.08] | +0.00 [-0.12, +0.14] | +0.04 [-0.08, +0.16] | -0.07 [-0.20, +0.07] | -0.04 [-0.16, +0.09] | -0.06 [-0.20, +0.09] |

By horizon: palm_oil_usd's next h-week change on soybeans's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.13 [+0.01, +0.26]* | 0.038 | 0.526 | 2.0% [0.0%, 7.3%] | 415 |
| 2 | +0.02 [-0.11, +0.17] | 0.756 | 1.000 | 0.1% [0.0%, 2.9%] | 413 |
| 4 | -0.01 [-0.23, +0.20] | 0.871 | 1.000 | 0.0% [0.0%, 5.9%] | 409 |
| 8 | -0.10 [-0.40, +0.15] | 0.437 | 1.000 | 0.8% [0.0%, 12.4%] | 401 |
| 13 | -0.29 [-0.50, -0.04]* | 0.025 | 0.322 | 6.0% [0.3%, 23.3%] | 391 |

![soybeans and soybean_oil](figures/driver_study/soybeans_soybean_oil.png)

**soybeans vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.147 | 1.000 | -0.00 [-0.17, +0.16] | 0.983 | 1.000 | 0.0% [0.0%, 4.3%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.09 [-0.04, +0.23] | -0.05 [-0.18, +0.07] | +0.00 [-0.10, +0.10] | -0.06 [-0.17, +0.06] | +0.03 [-0.08, +0.13] | +0.02 [-0.09, +0.14] | +0.10 [-0.02, +0.20] | +0.01 [-0.10, +0.11] | +0.01 [-0.10, +0.11] | +0.17 [+0.06, +0.28]* | -0.15 [-0.25, -0.04]* | +0.01 [-0.10, +0.12] | -0.01 [-0.10, +0.09] |

By horizon: soybean_oil's next h-week change on soybeans's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.08 [-0.03, +0.21] | 0.157 | 1.000 | 0.9% [0.0%, 5.2%] | 453 |
| 2 | +0.00 [-0.11, +0.11] | 0.984 | 1.000 | 0.0% [0.0%, 1.9%] | 451 |
| 4 | -0.00 [-0.17, +0.16] | 0.983 | 1.000 | 0.0% [0.0%, 4.3%] | 447 |
| 8 | +0.12 [-0.14, +0.34] | 0.366 | 1.000 | 1.6% [0.0%, 11.8%] | 439 |
| 13 | +0.12 [-0.15, +0.29] | 0.482 | 1.000 | 1.5% [0.0%, 10.9%] | 429 |

### wheat

**Decision: drop.** Second grains member, dropped on the one-per-family step at rule step 2, not on its statistics, and kept out by the grains rule of 2026-11-10 (docs/decisions.md): corn has the clearer story for the two oils (acreage and biofuel), while H3L's list calls wheat mostly a shock signal (grain sentiment, Black Sea shocks that also hit sunflower oil). Free weekly Kansas hard red winter wheat cash price from 2004-02-06 in USDA's Grain Transportation Report, Table 2; released observation date + 7 days, and three weeks (2009-06-19, 2013-09-20, 2022-03-04) are dropped as one-week basis spikes against Kansas City futures. Not a near-duplicate (strongest: soybeans, +0.51 [+0.41, +0.60]; corn +0.50 [+0.39, +0.61]). Its statistics are the most suggestive of the 15 drivers: the lag-1 correlation excludes zero for both oils (palm +0.19 [+0.08, +0.29], soybean +0.11 [+0.01, +0.21]) and Granger p is 0.026 (palm) and 0.034 (soybean), but Granger Holm p 0.388 and 0.472, and h=4 beta palm +0.05 [-0.12, +0.21], soybean +0.07 [-0.05, +0.19] (h=4 Holm p 1.000 for both). At 1 week, wheat on palm survives adjustment even across all 5 horizons (slope +0.15 [+0.06, +0.23], R² 3.7%, Holm p 0.006 within the horizon, 0.030 across all 75 tests per oil) and holds without 2008-09, but is weaker from 2012 on (p 0.073). Given the other drivers' past (multivariate Granger, set a: the six kept drivers outside grains plus corn and wheat), its Holm p is 0.244 (palm) and 1.000 (soybean), and corn's is 1.000 for both. Under the rule set before these results (keep wheat only if it alone of the two is below 0.05 on at least one oil), corn stays and wheat is dropped.

- **Story:** Wheat captures broad grain sentiment, and Black Sea supply shocks hit wheat and sunflower oil together, so it is mostly useful as a shock signal. Hard red winter is the US wheat class most exposed to world export markets.
- **Family:** grains
- **Source:** USDA AMS Grain Transportation Report Table 2, Kansas hard red winter wheat cash price (origin of the KS to Gulf route), weekly; release = observation date + 7 days; one-week basis spikes dropped; terms: USDA AMS report data are US federal content, normally public domain; the AMS policy page was not verified.
- **Frequency:** weekly, 2004-02-06 to 2026-10-30 (weekly change: log return)
- **Release lag:** median 7 days, 90th percentile 7 days after the observation date, over all rows (no ALFRED dates)
- **Close time:** weekly Kansas cash price (usually Friday), close time not documented; released observation date + 7 days (the GTR comes out the next Thursday)
- **Starred lag correlations:** 2 of 26: palm_oil_usd lag 1 positive; soybean_oil lag 1 positive
- **Correlation with the kept drivers** (selection window, weekly changes by observation week): brent +0.30 [+0.15, +0.44]* (n = 394 weeks); usdmyr_bnm -0.12 [-0.22, -0.02]* (n = 394 weeks); inr_usd -0.14 [-0.24, -0.04]* (n = 394 weeks); usd_index -0.31 [-0.43, -0.17]* (n = 394 weeks); nino34 -0.088 [-0.162, -0.001]* (n = 394 weeks); corn +0.50 [+0.39, +0.61]* (n = 394 weeks); soybeans +0.51 [+0.41, +0.60]* (n = 390 weeks)
- **Strongest correlation with any other studied driver:** soybeans, listed above

![wheat and palm_oil_usd](figures/driver_study/wheat_palm_oil_usd.png)

**wheat vs palm_oil_usd**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.026 | 0.388 | +0.05 [-0.12, +0.21] | 0.621 | 1.000 | 0.3% [0.0%, 4.7%] | 409 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.19 [+0.08, +0.29]* | -0.04 [-0.15, +0.06] | +0.01 [-0.08, +0.10] | +0.08 [-0.06, +0.19] | -0.01 [-0.16, +0.14] | -0.05 [-0.17, +0.05] | -0.05 [-0.14, +0.04] | -0.06 [-0.14, +0.03] | +0.03 [-0.08, +0.13] | -0.05 [-0.14, +0.07] | -0.06 [-0.16, +0.02] | +0.04 [-0.08, +0.15] | +0.06 [-0.06, +0.18] |

By horizon: palm_oil_usd's next h-week change on wheat's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.15 [+0.06, +0.23]* | < 0.001 | 0.006 | 3.7% [0.7%, 8.3%] | 415 |
| 2 | +0.05 [-0.05, +0.15] | 0.363 | 1.000 | 0.3% [0.0%, 2.8%] | 413 |
| 4 | +0.05 [-0.12, +0.21] | 0.621 | 1.000 | 0.3% [0.0%, 4.7%] | 409 |
| 8 | -0.07 [-0.26, +0.11] | 0.469 | 1.000 | 0.5% [0.0%, 6.9%] | 401 |
| 13 | -0.01 [-0.37, +0.27] | 0.665 | 1.000 | 0.0% [0.0%, 17.4%] | 391 |

![wheat and soybean_oil](figures/driver_study/wheat_soybean_oil.png)

**wheat vs soybean_oil**, statistics on the selection window

| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p | h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|---|---|
| 1 | 0.034 | 0.472 | +0.07 [-0.05, +0.19] | 0.293 | 1.000 | 0.8% [0.0%, 5.7%] | 447 |

| lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | lag 9 | lag 10 | lag 11 | lag 12 | lag 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0.11 [+0.01, +0.21]* | -0.06 [-0.17, +0.05] | +0.04 [-0.05, +0.12] | +0.04 [-0.06, +0.13] | +0.03 [-0.09, +0.15] | -0.02 [-0.14, +0.09] | +0.06 [-0.03, +0.15] | -0.06 [-0.16, +0.04] | +0.03 [-0.06, +0.12] | +0.04 [-0.07, +0.15] | -0.02 [-0.13, +0.10] | +0.10 [-0.01, +0.20] | +0.05 [-0.05, +0.15] |

By horizon: soybean_oil's next h-week change on wheat's past h-week change

| h (weeks) | beta [95% CI] | p | Holm p | R² [95% CI] | n (weeks) |
|---|---|---|---|---|---|
| 1 | +0.08 [+0.01, +0.16]* | 0.036 | 0.498 | 1.3% [0.0%, 4.3%] | 453 |
| 2 | +0.01 [-0.08, +0.10] | 0.789 | 1.000 | 0.0% [0.0%, 1.7%] | 451 |
| 4 | +0.07 [-0.05, +0.19] | 0.293 | 1.000 | 0.8% [0.0%, 5.7%] | 447 |
| 8 | +0.10 [-0.10, +0.27] | 0.308 | 1.000 | 1.7% [0.0%, 10.4%] | 439 |
| 13 | +0.22 [-0.12, +0.41] | 0.235 | 1.000 | 6.7% [0.0%, 21.4%] | 429 |

