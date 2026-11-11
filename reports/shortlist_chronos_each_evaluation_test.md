# Evaluation: shortlist_chronos_each (test period: origins from 2021-01-01)

This report covers the test period: origins from 2021-01-01. Every table, ranking, interval and figure below uses these origins only. The split is by origin date, so at h = 8 and 13 the outcomes of the last 2020 origins are prices from early 2021.

Models: m0_random_walk, m1_chronos2, m2_brent, m2_corn, m2_inr_usd, m2_nino34, m2_soybeans, m2_usd_index, m2_usdmyr_bnm. Horizons (weeks): 1, 2, 4, 8, 13. Scored origins 2021-01-22 to 2026-09-25.

Target: h-week log return. CRPS is twice the mean pinball loss over 99 quantiles (lower is better). Coverage is the share of outcomes inside the central interval (nominal 0.80 / 0.90). PIT tails are the shares of outcomes in the bottom and top decile of the forecast (nominal 0.10 each).

Every number is shown as `value [95% CI]`: a moving-block bootstrap over origins (block 4 origins, 5000 resamples, seed 20261016), which keeps the serial dependence between neighbouring origins. `all` averages the series at each origin and resamples them together. Fewer than 8 origins give no interval.

## Headline: h = 4 weeks

Per-model CIs say how precisely each score is known. To compare two models use the paired differences below: they share origins, so they are much tighter than the overlap of two separate intervals suggests.

| model | palm_oil_usd CRPS | palm_oil_usd cover 90% | soybean_oil CRPS | soybean_oil cover 90% | all CRPS | all cover 90% |
|---|---|---|---|---|---|---|
| m0_random_walk | 0.0456 [0.0347, 0.0610] | 0.91 [0.81, 0.97] | 0.0519 [0.0426, 0.0610] | 0.80 [0.71, 0.88] | 0.0487 [0.0404, 0.0588] | 0.85 [0.78, 0.91] |
| m1_chronos2 | 0.0451 [0.0337, 0.0611] | 0.87 [0.79, 0.93] | 0.0519 [0.0432, 0.0606] | 0.79 [0.69, 0.88] | 0.0485 [0.0399, 0.0589] | 0.83 [0.75, 0.89] |
| m2_brent | 0.0449 [0.0332, 0.0613] | 0.88 [0.80, 0.95] | 0.0530 [0.0438, 0.0622] | 0.81 [0.72, 0.89] | 0.0490 [0.0398, 0.0596] | 0.85 [0.78, 0.91] |
| m2_corn | 0.0446 [0.0333, 0.0603] | 0.84 [0.75, 0.91] | 0.0522 [0.0432, 0.0612] | 0.77 [0.67, 0.87] | 0.0484 [0.0397, 0.0588] | 0.81 [0.73, 0.87] |
| m2_inr_usd | 0.0455 [0.0342, 0.0614] | 0.87 [0.77, 0.93] | 0.0527 [0.0437, 0.0612] | 0.80 [0.72, 0.89] | 0.0491 [0.0403, 0.0594] | 0.83 [0.77, 0.89] |
| m2_nino34 | 0.0450 [0.0336, 0.0606] | 0.88 [0.80, 0.95] | 0.0521 [0.0432, 0.0609] | 0.79 [0.68, 0.88] | 0.0486 [0.0397, 0.0590] | 0.83 [0.77, 0.89] |
| m2_soybeans | 0.0451 [0.0336, 0.0611] | 0.84 [0.75, 0.91] | 0.0531 [0.0440, 0.0623] | 0.77 [0.67, 0.87] | 0.0491 [0.0403, 0.0597] | 0.81 [0.73, 0.87] |
| m2_usd_index | 0.0460 [0.0343, 0.0622] | 0.88 [0.80, 0.95] | 0.0527 [0.0436, 0.0613] | 0.80 [0.71, 0.91] | 0.0494 [0.0405, 0.0597] | 0.84 [0.77, 0.91] |
| m2_usdmyr_bnm | 0.0457 [0.0342, 0.0619] | 0.89 [0.81, 0.96] | 0.0527 [0.0435, 0.0613] | 0.81 [0.72, 0.92] | 0.0492 [0.0403, 0.0594] | 0.85 [0.79, 0.92] |

## Chronos-2's rank

Rank of m1_chronos2 (Chronos-2 on the target alone, zero-shot) by mean CRPS, out of the number of models scored at that series and horizon (1 = lowest CRPS). A rank orders the means only; whether a gap is larger than chance is in the paired column of the model ranking below.

| series_id | h = 1 | h = 2 | h = 4 | h = 8 | h = 13 |
|---|---|---|---|---|---|
| palm_oil_usd | 7 of 9 | 2 of 9 | 4 of 9 | 5 of 9 | 2 of 9 |
| soybean_oil | 4 of 9 | 4 of 9 | 2 of 9 | 3 of 9 | 2 of 9 |
| all | 4 of 9 | 2 of 9 | 2 of 9 | 2 of 9 | 2 of 9 |

## Forecast figures

Each figure shows forecasts of the h-week log return, log P(t+h) - log P(t), by forecast origin t: the median line, the 80% and 90% bands, and the realised return as dots. The bands join forecasts made 4 weeks apart. A return of 0.10 is about a 10% price change. The figures show returns only, not prices.

![Chronos-2 zero-shot (no drivers), palm oil, 1-week forecasts](figures/shortlist_chronos_each_test/m1_chronos2_palm_oil_usd_h1.png)

![Chronos-2 zero-shot (no drivers), palm oil, 4-week forecasts](figures/shortlist_chronos_each_test/m1_chronos2_palm_oil_usd_h4.png)

![Chronos-2 zero-shot (no drivers), palm oil, 13-week forecasts](figures/shortlist_chronos_each_test/m1_chronos2_palm_oil_usd_h13.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 1-week forecasts](figures/shortlist_chronos_each_test/m1_chronos2_soybean_oil_h1.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 4-week forecasts](figures/shortlist_chronos_each_test/m1_chronos2_soybean_oil_h4.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 13-week forecasts](figures/shortlist_chronos_each_test/m1_chronos2_soybean_oil_h13.png)

## Model ranking

Per series and horizon, models sorted by mean CRPS (rank 1 = lowest). `CRPS gain vs m1_chronos2` is the paired difference against m1_chronos2 on the origins scored for both, (m1_chronos2 CRPS - model CRPS) / m1_chronos2 mean CRPS: positive = lower CRPS than m1_chronos2. `better` / `worse` mean the 95% CI excludes 0; otherwise there is no detectable difference at this power. Each verdict is a separate comparison, not adjusted for the 120 comparisons in this table, so about 5% of them (about 6) may read better or worse by chance alone.

| series_id | horizon | rank | model | n | CRPS [95% CI] | CRPS gain vs m1_chronos2 [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 1 | m2_corn | 75 | 0.0229 [0.0171, 0.0300] | +3.2% [-1.0%, +6.9%] | no detectable difference |
| palm_oil_usd | 1 | 2 | m2_brent | 75 | 0.0231 [0.0172, 0.0303] | +2.3% [-1.5%, +6.2%] | no detectable difference |
| palm_oil_usd | 1 | 3 | m2_soybeans | 75 | 0.0232 [0.0173, 0.0303] | +2.1% [-1.6%, +5.7%] | no detectable difference |
| palm_oil_usd | 1 | 4 | m0_random_walk | 75 | 0.0233 [0.0170, 0.0311] | +1.4% [-3.3%, +5.8%] | no detectable difference |
| palm_oil_usd | 1 | 5 | m2_usdmyr_bnm | 75 | 0.0236 [0.0175, 0.0310] | +0.2% [-5.4%, +5.5%] | no detectable difference |
| palm_oil_usd | 1 | 6 | m2_inr_usd | 75 | 0.0237 [0.0177, 0.0309] | +0.1% [-4.4%, +4.6%] | no detectable difference |
| palm_oil_usd | 1 | 7 | m1_chronos2 | 75 | 0.0237 [0.0176, 0.0310] |  | reference |
| palm_oil_usd | 1 | 8 | m2_nino34 | 75 | 0.0237 [0.0176, 0.0310] | -0.1% [-4.5%, +5.4%] | no detectable difference |
| palm_oil_usd | 1 | 9 | m2_usd_index | 75 | 0.0239 [0.0176, 0.0316] | -0.8% [-5.8%, +3.8%] | no detectable difference |
| palm_oil_usd | 2 | 1 | m0_random_walk | 75 | 0.0343 [0.0250, 0.0464] | +0.4% [-3.8%, +4.1%] | no detectable difference |
| palm_oil_usd | 2 | 2 | m1_chronos2 | 75 | 0.0344 [0.0253, 0.0460] |  | reference |
| palm_oil_usd | 2 | 3 | m2_corn | 75 | 0.0345 [0.0256, 0.0461] | -0.5% [-3.0%, +1.5%] | no detectable difference |
| palm_oil_usd | 2 | 4 | m2_soybeans | 75 | 0.0347 [0.0258, 0.0463] | -1.0% [-3.2%, +0.9%] | no detectable difference |
| palm_oil_usd | 2 | 5 | m2_brent | 75 | 0.0348 [0.0256, 0.0465] | -1.1% [-4.0%, +1.5%] | no detectable difference |
| palm_oil_usd | 2 | 6 | m2_inr_usd | 75 | 0.0348 [0.0259, 0.0464] | -1.3% [-4.4%, +1.4%] | no detectable difference |
| palm_oil_usd | 2 | 7 | m2_nino34 | 75 | 0.0349 [0.0261, 0.0461] | -1.5% [-4.1%, +1.7%] | no detectable difference |
| palm_oil_usd | 2 | 8 | m2_usdmyr_bnm | 75 | 0.0350 [0.0259, 0.0466] | -1.7% [-5.7%, +1.6%] | no detectable difference |
| palm_oil_usd | 2 | 9 | m2_usd_index | 75 | 0.0352 [0.0261, 0.0470] | -2.4% [-5.4%, +0.1%] | no detectable difference |
| palm_oil_usd | 4 | 1 | m2_corn | 75 | 0.0446 [0.0333, 0.0603] | +1.1% [-0.6%, +2.9%] | no detectable difference |
| palm_oil_usd | 4 | 2 | m2_brent | 75 | 0.0449 [0.0332, 0.0613] | +0.4% [-1.6%, +2.7%] | no detectable difference |
| palm_oil_usd | 4 | 3 | m2_nino34 | 75 | 0.0450 [0.0336, 0.0606] | +0.3% [-1.8%, +3.0%] | no detectable difference |
| palm_oil_usd | 4 | 4 | m1_chronos2 | 75 | 0.0451 [0.0337, 0.0611] |  | reference |
| palm_oil_usd | 4 | 5 | m2_soybeans | 75 | 0.0451 [0.0336, 0.0611] | -0.1% [-1.4%, +1.5%] | no detectable difference |
| palm_oil_usd | 4 | 6 | m2_inr_usd | 75 | 0.0455 [0.0342, 0.0614] | -0.8% [-3.6%, +1.9%] | no detectable difference |
| palm_oil_usd | 4 | 7 | m0_random_walk | 75 | 0.0456 [0.0347, 0.0610] | -1.1% [-5.2%, +2.9%] | no detectable difference |
| palm_oil_usd | 4 | 8 | m2_usdmyr_bnm | 75 | 0.0457 [0.0342, 0.0619] | -1.4% [-4.3%, +1.8%] | no detectable difference |
| palm_oil_usd | 4 | 9 | m2_usd_index | 75 | 0.0460 [0.0343, 0.0622] | -1.9% [-4.3%, +0.7%] | no detectable difference |
| palm_oil_usd | 8 | 1 | m2_corn | 74 | 0.0677 [0.0505, 0.0927] | +1.7% [-0.2%, +4.1%] | no detectable difference |
| palm_oil_usd | 8 | 2 | m0_random_walk | 74 | 0.0681 [0.0516, 0.0936] | +1.1% [-2.9%, +5.4%] | no detectable difference |
| palm_oil_usd | 8 | 3 | m2_brent | 74 | 0.0682 [0.0508, 0.0940] | +1.0% [-1.0%, +3.3%] | no detectable difference |
| palm_oil_usd | 8 | 4 | m2_soybeans | 74 | 0.0683 [0.0510, 0.0939] | +0.7% [-0.9%, +2.7%] | no detectable difference |
| palm_oil_usd | 8 | 5 | m1_chronos2 | 74 | 0.0689 [0.0519, 0.0946] |  | reference |
| palm_oil_usd | 8 | 6 | m2_nino34 | 74 | 0.0692 [0.0520, 0.0945] | -0.4% [-2.7%, +2.5%] | no detectable difference |
| palm_oil_usd | 8 | 7 | m2_inr_usd | 74 | 0.0695 [0.0520, 0.0957] | -0.9% [-3.7%, +1.9%] | no detectable difference |
| palm_oil_usd | 8 | 8 | m2_usdmyr_bnm | 74 | 0.0696 [0.0522, 0.0958] | -1.0% [-3.7%, +1.9%] | no detectable difference |
| palm_oil_usd | 8 | 9 | m2_usd_index | 74 | 0.0699 [0.0522, 0.0963] | -1.6% [-4.2%, +1.2%] | no detectable difference |
| palm_oil_usd | 13 | 1 | m2_corn | 72 | 0.0860 [0.0631, 0.1198] | +0.2% [-3.2%, +3.4%] | no detectable difference |
| palm_oil_usd | 13 | 2 | m1_chronos2 | 72 | 0.0862 [0.0638, 0.1199] |  | reference |
| palm_oil_usd | 13 | 3 | m2_soybeans | 72 | 0.0862 [0.0632, 0.1202] | 0.0% [-3.2%, +2.7%] | no detectable difference |
| palm_oil_usd | 13 | 4 | m0_random_walk | 72 | 0.0862 [0.0620, 0.1245] | 0.0% [-7.3%, +6.2%] | no detectable difference |
| palm_oil_usd | 13 | 5 | m2_brent | 72 | 0.0864 [0.0633, 0.1202] | -0.2% [-3.4%, +3.0%] | no detectable difference |
| palm_oil_usd | 13 | 6 | m2_nino34 | 72 | 0.0878 [0.0648, 0.1216] | -1.9% [-6.1%, +2.3%] | no detectable difference |
| palm_oil_usd | 13 | 7 | m2_inr_usd | 72 | 0.0882 [0.0647, 0.1236] | -2.4% [-6.9%, +1.8%] | no detectable difference |
| palm_oil_usd | 13 | 8 | m2_usd_index | 72 | 0.0884 [0.0648, 0.1236] | -2.6% [-6.5%, +1.2%] | no detectable difference |
| palm_oil_usd | 13 | 9 | m2_usdmyr_bnm | 72 | 0.0888 [0.0652, 0.1237] | -3.0% [-7.1%, +1.3%] | no detectable difference |
| soybean_oil | 1 | 1 | m0_random_walk | 75 | 0.0219 [0.0178, 0.0268] | +1.1% [-8.4%, +9.8%] | no detectable difference |
| soybean_oil | 1 | 2 | m2_corn | 75 | 0.0220 [0.0181, 0.0268] | +0.6% [-3.9%, +5.2%] | no detectable difference |
| soybean_oil | 1 | 3 | m2_usd_index | 75 | 0.0221 [0.0183, 0.0268] | +0.4% [-4.3%, +5.1%] | no detectable difference |
| soybean_oil | 1 | 4 | m1_chronos2 | 75 | 0.0222 [0.0184, 0.0268] |  | reference |
| soybean_oil | 1 | 5 | m2_usdmyr_bnm | 75 | 0.0223 [0.0184, 0.0272] | -0.6% [-7.0%, +6.0%] | no detectable difference |
| soybean_oil | 1 | 6 | m2_inr_usd | 75 | 0.0224 [0.0186, 0.0271] | -0.9% [-5.5%, +4.0%] | no detectable difference |
| soybean_oil | 1 | 7 | m2_nino34 | 75 | 0.0224 [0.0184, 0.0273] | -1.0% [-5.9%, +4.1%] | no detectable difference |
| soybean_oil | 1 | 8 | m2_soybeans | 75 | 0.0226 [0.0185, 0.0274] | -1.8% [-5.9%, +1.9%] | no detectable difference |
| soybean_oil | 1 | 9 | m2_brent | 75 | 0.0230 [0.0188, 0.0286] | -4.0% [-12.4%, +2.4%] | no detectable difference |
| soybean_oil | 2 | 1 | m0_random_walk | 75 | 0.0355 [0.0287, 0.0436] | +2.7% [-2.4%, +8.5%] | no detectable difference |
| soybean_oil | 2 | 2 | m2_nino34 | 75 | 0.0363 [0.0289, 0.0455] | +0.6% [-2.9%, +3.7%] | no detectable difference |
| soybean_oil | 2 | 3 | m2_corn | 75 | 0.0364 [0.0289, 0.0457] | +0.1% [-3.3%, +3.1%] | no detectable difference |
| soybean_oil | 2 | 4 | m1_chronos2 | 75 | 0.0365 [0.0295, 0.0452] |  | reference |
| soybean_oil | 2 | 5 | m2_usd_index | 75 | 0.0369 [0.0292, 0.0463] | -1.2% [-4.4%, +2.9%] | no detectable difference |
| soybean_oil | 2 | 6 | m2_soybeans | 75 | 0.0370 [0.0292, 0.0465] | -1.3% [-4.4%, +1.6%] | no detectable difference |
| soybean_oil | 2 | 7 | m2_usdmyr_bnm | 75 | 0.0370 [0.0292, 0.0465] | -1.3% [-5.3%, +3.8%] | no detectable difference |
| soybean_oil | 2 | 8 | m2_inr_usd | 75 | 0.0371 [0.0294, 0.0463] | -1.6% [-4.6%, +2.3%] | no detectable difference |
| soybean_oil | 2 | 9 | m2_brent | 75 | 0.0373 [0.0294, 0.0473] | -2.1% [-7.8%, +2.2%] | no detectable difference |
| soybean_oil | 4 | 1 | m0_random_walk | 75 | 0.0519 [0.0426, 0.0610] | +0.1% [-6.1%, +7.0%] | no detectable difference |
| soybean_oil | 4 | 2 | m1_chronos2 | 75 | 0.0519 [0.0432, 0.0606] |  | reference |
| soybean_oil | 4 | 3 | m2_nino34 | 75 | 0.0521 [0.0432, 0.0609] | -0.4% [-2.8%, +2.6%] | no detectable difference |
| soybean_oil | 4 | 4 | m2_corn | 75 | 0.0522 [0.0432, 0.0612] | -0.5% [-3.2%, +2.0%] | no detectable difference |
| soybean_oil | 4 | 5 | m2_usdmyr_bnm | 75 | 0.0527 [0.0435, 0.0613] | -1.6% [-4.4%, +3.0%] | no detectable difference |
| soybean_oil | 4 | 6 | m2_usd_index | 75 | 0.0527 [0.0436, 0.0613] | -1.6% [-4.0%, +2.2%] | no detectable difference |
| soybean_oil | 4 | 7 | m2_inr_usd | 75 | 0.0527 [0.0437, 0.0612] | -1.6% [-3.7%, +2.1%] | no detectable difference |
| soybean_oil | 4 | 8 | m2_brent | 75 | 0.0530 [0.0438, 0.0622] | -2.1% [-6.0%, +1.4%] | no detectable difference |
| soybean_oil | 4 | 9 | m2_soybeans | 75 | 0.0531 [0.0440, 0.0623] | -2.3% [-4.8%, 0.0%] | worse |
| soybean_oil | 8 | 1 | m2_corn | 74 | 0.0796 [0.0626, 0.0934] | +0.6% [-1.0%, +2.5%] | no detectable difference |
| soybean_oil | 8 | 2 | m2_nino34 | 74 | 0.0799 [0.0629, 0.0941] | +0.2% [-2.7%, +3.8%] | no detectable difference |
| soybean_oil | 8 | 3 | m1_chronos2 | 74 | 0.0801 [0.0632, 0.0943] |  | reference |
| soybean_oil | 8 | 4 | m2_usdmyr_bnm | 74 | 0.0807 [0.0638, 0.0946] | -0.8% [-3.4%, +3.6%] | no detectable difference |
| soybean_oil | 8 | 5 | m2_usd_index | 74 | 0.0807 [0.0638, 0.0947] | -0.8% [-3.2%, +2.8%] | no detectable difference |
| soybean_oil | 8 | 6 | m2_brent | 74 | 0.0811 [0.0641, 0.0950] | -1.3% [-4.6%, +2.2%] | no detectable difference |
| soybean_oil | 8 | 7 | m2_inr_usd | 74 | 0.0812 [0.0638, 0.0953] | -1.4% [-3.8%, +2.2%] | no detectable difference |
| soybean_oil | 8 | 8 | m2_soybeans | 74 | 0.0815 [0.0642, 0.0959] | -1.7% [-3.6%, 0.0%] | worse |
| soybean_oil | 8 | 9 | m0_random_walk | 74 | 0.0816 [0.0622, 0.0987] | -1.9% [-10.2%, +7.0%] | no detectable difference |
| soybean_oil | 13 | 1 | m2_corn | 72 | 0.0992 [0.0729, 0.1192] | +1.0% [-0.5%, +2.6%] | no detectable difference |
| soybean_oil | 13 | 2 | m1_chronos2 | 72 | 0.1002 [0.0739, 0.1202] |  | reference |
| soybean_oil | 13 | 3 | m2_nino34 | 72 | 0.1002 [0.0737, 0.1203] | 0.0% [-3.4%, +3.7%] | no detectable difference |
| soybean_oil | 13 | 4 | m2_usdmyr_bnm | 72 | 0.1007 [0.0748, 0.1197] | -0.5% [-3.6%, +4.1%] | no detectable difference |
| soybean_oil | 13 | 5 | m2_usd_index | 72 | 0.1010 [0.0750, 0.1204] | -0.8% [-3.7%, +3.0%] | no detectable difference |
| soybean_oil | 13 | 6 | m2_inr_usd | 72 | 0.1016 [0.0751, 0.1212] | -1.4% [-4.1%, +2.7%] | no detectable difference |
| soybean_oil | 13 | 7 | m2_brent | 72 | 0.1020 [0.0753, 0.1221] | -1.8% [-5.5%, +1.9%] | no detectable difference |
| soybean_oil | 13 | 8 | m2_soybeans | 72 | 0.1021 [0.0754, 0.1225] | -2.0% [-4.5%, +0.3%] | no detectable difference |
| soybean_oil | 13 | 9 | m0_random_walk | 72 | 0.1040 [0.0771, 0.1250] | -3.9% [-12.4%, +6.5%] | no detectable difference |
| all | 1 | 1 | m2_corn | 75 | 0.0225 [0.0181, 0.0278] | +2.0% [-1.4%, +5.1%] | no detectable difference |
| all | 1 | 2 | m0_random_walk | 75 | 0.0226 [0.0179, 0.0282] | +1.2% [-3.8%, +6.1%] | no detectable difference |
| all | 1 | 3 | m2_soybeans | 75 | 0.0229 [0.0184, 0.0283] | +0.2% [-2.5%, +2.8%] | no detectable difference |
| all | 1 | 4 | m1_chronos2 | 75 | 0.0229 [0.0185, 0.0283] |  | reference |
| all | 1 | 5 | m2_usdmyr_bnm | 75 | 0.0230 [0.0184, 0.0284] | -0.2% [-4.0%, +4.1%] | no detectable difference |
| all | 1 | 6 | m2_usd_index | 75 | 0.0230 [0.0184, 0.0285] | -0.2% [-3.4%, +2.9%] | no detectable difference |
| all | 1 | 7 | m2_inr_usd | 75 | 0.0230 [0.0186, 0.0283] | -0.4% [-3.4%, +2.9%] | no detectable difference |
| all | 1 | 8 | m2_nino34 | 75 | 0.0230 [0.0185, 0.0285] | -0.5% [-4.4%, +3.8%] | no detectable difference |
| all | 1 | 9 | m2_brent | 75 | 0.0231 [0.0184, 0.0287] | -0.7% [-5.0%, +3.1%] | no detectable difference |
| all | 2 | 1 | m0_random_walk | 75 | 0.0349 [0.0278, 0.0440] | +1.6% [-1.5%, +4.8%] | no detectable difference |
| all | 2 | 2 | m1_chronos2 | 75 | 0.0354 [0.0284, 0.0446] |  | reference |
| all | 2 | 3 | m2_corn | 75 | 0.0355 [0.0283, 0.0447] | -0.2% [-2.2%, +1.7%] | no detectable difference |
| all | 2 | 4 | m2_nino34 | 75 | 0.0356 [0.0284, 0.0448] | -0.4% [-2.7%, +2.1%] | no detectable difference |
| all | 2 | 5 | m2_soybeans | 75 | 0.0358 [0.0285, 0.0452] | -1.1% [-3.1%, +0.7%] | no detectable difference |
| all | 2 | 6 | m2_inr_usd | 75 | 0.0360 [0.0285, 0.0452] | -1.5% [-3.2%, +0.6%] | no detectable difference |
| all | 2 | 7 | m2_usdmyr_bnm | 75 | 0.0360 [0.0285, 0.0452] | -1.5% [-3.8%, +1.4%] | no detectable difference |
| all | 2 | 8 | m2_brent | 75 | 0.0360 [0.0285, 0.0456] | -1.6% [-4.5%, +0.9%] | no detectable difference |
| all | 2 | 9 | m2_usd_index | 75 | 0.0361 [0.0286, 0.0454] | -1.8% [-3.6%, +0.4%] | no detectable difference |
| all | 4 | 1 | m2_corn | 75 | 0.0484 [0.0397, 0.0588] | +0.2% [-1.4%, +1.9%] | no detectable difference |
| all | 4 | 2 | m1_chronos2 | 75 | 0.0485 [0.0399, 0.0589] |  | reference |
| all | 4 | 3 | m2_nino34 | 75 | 0.0486 [0.0397, 0.0590] | -0.1% [-1.7%, +2.2%] | no detectable difference |
| all | 4 | 4 | m0_random_walk | 75 | 0.0487 [0.0404, 0.0588] | -0.5% [-3.8%, +3.7%] | no detectable difference |
| all | 4 | 5 | m2_brent | 75 | 0.0490 [0.0398, 0.0596] | -0.9% [-2.8%, +1.1%] | no detectable difference |
| all | 4 | 6 | m2_inr_usd | 75 | 0.0491 [0.0403, 0.0594] | -1.2% [-2.9%, +1.0%] | no detectable difference |
| all | 4 | 7 | m2_soybeans | 75 | 0.0491 [0.0403, 0.0597] | -1.3% [-2.7%, +0.2%] | no detectable difference |
| all | 4 | 8 | m2_usdmyr_bnm | 75 | 0.0492 [0.0403, 0.0594] | -1.5% [-3.3%, +1.2%] | no detectable difference |
| all | 4 | 9 | m2_usd_index | 75 | 0.0494 [0.0405, 0.0597] | -1.7% [-3.3%, +0.5%] | no detectable difference |
| all | 8 | 1 | m2_corn | 74 | 0.0736 [0.0595, 0.0891] | +1.1% [-0.2%, +2.7%] | no detectable difference |
| all | 8 | 2 | m1_chronos2 | 74 | 0.0745 [0.0602, 0.0903] |  | reference |
| all | 8 | 3 | m2_nino34 | 74 | 0.0745 [0.0599, 0.0901] | -0.1% [-2.0%, +2.2%] | no detectable difference |
| all | 8 | 4 | m2_brent | 74 | 0.0747 [0.0599, 0.0906] | -0.2% [-2.0%, +1.8%] | no detectable difference |
| all | 8 | 5 | m0_random_walk | 74 | 0.0748 [0.0601, 0.0910] | -0.5% [-5.0%, +5.0%] | no detectable difference |
| all | 8 | 6 | m2_soybeans | 74 | 0.0749 [0.0605, 0.0905] | -0.6% [-1.9%, +0.9%] | no detectable difference |
| all | 8 | 7 | m2_usdmyr_bnm | 74 | 0.0751 [0.0604, 0.0909] | -0.9% [-2.9%, +1.8%] | no detectable difference |
| all | 8 | 8 | m2_usd_index | 74 | 0.0753 [0.0605, 0.0912] | -1.1% [-3.0%, +1.2%] | no detectable difference |
| all | 8 | 9 | m2_inr_usd | 74 | 0.0753 [0.0607, 0.0912] | -1.2% [-2.8%, +1.0%] | no detectable difference |
| all | 13 | 1 | m2_corn | 72 | 0.0926 [0.0723, 0.1111] | +0.6% [-1.2%, +2.5%] | no detectable difference |
| all | 13 | 2 | m1_chronos2 | 72 | 0.0932 [0.0731, 0.1114] |  | reference |
| all | 13 | 3 | m2_nino34 | 72 | 0.0940 [0.0739, 0.1126] | -0.9% [-3.0%, +1.5%] | no detectable difference |
| all | 13 | 4 | m2_soybeans | 72 | 0.0942 [0.0737, 0.1127] | -1.1% [-3.0%, +0.8%] | no detectable difference |
| all | 13 | 5 | m2_brent | 72 | 0.0942 [0.0737, 0.1124] | -1.1% [-3.4%, +1.2%] | no detectable difference |
| all | 13 | 6 | m2_usd_index | 72 | 0.0947 [0.0745, 0.1132] | -1.6% [-3.9%, +1.1%] | no detectable difference |
| all | 13 | 7 | m2_usdmyr_bnm | 72 | 0.0947 [0.0746, 0.1131] | -1.7% [-4.2%, +1.4%] | no detectable difference |
| all | 13 | 8 | m2_inr_usd | 72 | 0.0949 [0.0746, 0.1134] | -1.9% [-4.2%, +0.8%] | no detectable difference |
| all | 13 | 9 | m0_random_walk | 72 | 0.0951 [0.0744, 0.1150] | -2.1% [-8.1%, +4.7%] | no detectable difference |

## Scores

| series_id | horizon | model | n | CRPS | cover 80% | cover 90% | PIT bottom 10% | PIT top 10% |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | 75 | 0.0233 [0.0170, 0.0311] | 0.77 [0.64, 0.88] | 0.91 [0.81, 0.97] | 0.09 [0.03, 0.17] | 0.13 [0.05, 0.24] |
| palm_oil_usd | 1 | m1_chronos2 | 75 | 0.0237 [0.0176, 0.0310] | 0.77 [0.67, 0.87] | 0.89 [0.83, 0.96] | 0.12 [0.05, 0.19] | 0.11 [0.04, 0.20] |
| palm_oil_usd | 1 | m2_brent | 75 | 0.0231 [0.0172, 0.0303] | 0.79 [0.71, 0.88] | 0.89 [0.83, 0.96] | 0.11 [0.04, 0.17] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 1 | m2_corn | 75 | 0.0229 [0.0171, 0.0300] | 0.77 [0.68, 0.87] | 0.87 [0.79, 0.95] | 0.11 [0.04, 0.17] | 0.12 [0.05, 0.21] |
| palm_oil_usd | 1 | m2_inr_usd | 75 | 0.0237 [0.0177, 0.0309] | 0.81 [0.73, 0.91] | 0.88 [0.81, 0.96] | 0.09 [0.03, 0.15] | 0.09 [0.03, 0.17] |
| palm_oil_usd | 1 | m2_nino34 | 75 | 0.0237 [0.0176, 0.0310] | 0.76 [0.65, 0.85] | 0.87 [0.79, 0.95] | 0.11 [0.04, 0.17] | 0.13 [0.07, 0.23] |
| palm_oil_usd | 1 | m2_soybeans | 75 | 0.0232 [0.0173, 0.0303] | 0.76 [0.67, 0.85] | 0.87 [0.79, 0.95] | 0.12 [0.05, 0.19] | 0.12 [0.05, 0.21] |
| palm_oil_usd | 1 | m2_usd_index | 75 | 0.0239 [0.0176, 0.0316] | 0.81 [0.71, 0.91] | 0.88 [0.80, 0.95] | 0.08 [0.03, 0.13] | 0.11 [0.04, 0.20] |
| palm_oil_usd | 1 | m2_usdmyr_bnm | 75 | 0.0236 [0.0175, 0.0310] | 0.83 [0.73, 0.91] | 0.91 [0.84, 0.96] | 0.07 [0.01, 0.12] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 2 | m0_random_walk | 75 | 0.0343 [0.0250, 0.0464] | 0.79 [0.67, 0.88] | 0.85 [0.76, 0.93] | 0.09 [0.03, 0.19] | 0.12 [0.05, 0.21] |
| palm_oil_usd | 2 | m1_chronos2 | 75 | 0.0344 [0.0253, 0.0460] | 0.76 [0.64, 0.87] | 0.85 [0.77, 0.91] | 0.11 [0.04, 0.17] | 0.13 [0.05, 0.24] |
| palm_oil_usd | 2 | m2_brent | 75 | 0.0348 [0.0256, 0.0465] | 0.76 [0.63, 0.85] | 0.87 [0.79, 0.93] | 0.09 [0.04, 0.16] | 0.15 [0.05, 0.27] |
| palm_oil_usd | 2 | m2_corn | 75 | 0.0345 [0.0256, 0.0461] | 0.76 [0.63, 0.85] | 0.87 [0.80, 0.92] | 0.09 [0.04, 0.16] | 0.15 [0.05, 0.27] |
| palm_oil_usd | 2 | m2_inr_usd | 75 | 0.0348 [0.0259, 0.0464] | 0.75 [0.63, 0.85] | 0.88 [0.79, 0.95] | 0.11 [0.04, 0.17] | 0.15 [0.07, 0.25] |
| palm_oil_usd | 2 | m2_nino34 | 75 | 0.0349 [0.0261, 0.0461] | 0.76 [0.64, 0.87] | 0.87 [0.81, 0.93] | 0.09 [0.03, 0.15] | 0.15 [0.07, 0.25] |
| palm_oil_usd | 2 | m2_soybeans | 75 | 0.0347 [0.0258, 0.0463] | 0.75 [0.63, 0.85] | 0.85 [0.77, 0.92] | 0.11 [0.04, 0.17] | 0.15 [0.05, 0.27] |
| palm_oil_usd | 2 | m2_usd_index | 75 | 0.0352 [0.0261, 0.0470] | 0.76 [0.64, 0.85] | 0.89 [0.83, 0.95] | 0.09 [0.04, 0.16] | 0.15 [0.05, 0.24] |
| palm_oil_usd | 2 | m2_usdmyr_bnm | 75 | 0.0350 [0.0259, 0.0466] | 0.77 [0.64, 0.87] | 0.89 [0.81, 0.96] | 0.09 [0.04, 0.16] | 0.13 [0.05, 0.24] |
| palm_oil_usd | 4 | m0_random_walk | 75 | 0.0456 [0.0347, 0.0610] | 0.81 [0.71, 0.89] | 0.91 [0.81, 0.97] | 0.08 [0.03, 0.15] | 0.11 [0.05, 0.17] |
| palm_oil_usd | 4 | m1_chronos2 | 75 | 0.0451 [0.0337, 0.0611] | 0.80 [0.71, 0.87] | 0.87 [0.79, 0.93] | 0.09 [0.04, 0.16] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 4 | m2_brent | 75 | 0.0449 [0.0332, 0.0613] | 0.79 [0.69, 0.88] | 0.88 [0.80, 0.95] | 0.08 [0.03, 0.15] | 0.13 [0.05, 0.23] |
| palm_oil_usd | 4 | m2_corn | 75 | 0.0446 [0.0333, 0.0603] | 0.76 [0.65, 0.85] | 0.84 [0.75, 0.91] | 0.09 [0.04, 0.17] | 0.15 [0.07, 0.24] |
| palm_oil_usd | 4 | m2_inr_usd | 75 | 0.0455 [0.0342, 0.0614] | 0.80 [0.71, 0.89] | 0.87 [0.77, 0.93] | 0.08 [0.03, 0.15] | 0.12 [0.04, 0.19] |
| palm_oil_usd | 4 | m2_nino34 | 75 | 0.0450 [0.0336, 0.0606] | 0.79 [0.69, 0.88] | 0.88 [0.80, 0.95] | 0.08 [0.03, 0.15] | 0.13 [0.05, 0.20] |
| palm_oil_usd | 4 | m2_soybeans | 75 | 0.0451 [0.0336, 0.0611] | 0.76 [0.65, 0.87] | 0.84 [0.75, 0.91] | 0.08 [0.03, 0.15] | 0.16 [0.07, 0.27] |
| palm_oil_usd | 4 | m2_usd_index | 75 | 0.0460 [0.0343, 0.0622] | 0.79 [0.68, 0.88] | 0.88 [0.80, 0.95] | 0.08 [0.03, 0.15] | 0.13 [0.05, 0.23] |
| palm_oil_usd | 4 | m2_usdmyr_bnm | 75 | 0.0457 [0.0342, 0.0619] | 0.80 [0.71, 0.89] | 0.89 [0.81, 0.96] | 0.08 [0.03, 0.15] | 0.12 [0.04, 0.19] |
| palm_oil_usd | 8 | m0_random_walk | 74 | 0.0681 [0.0516, 0.0936] | 0.85 [0.76, 0.92] | 0.92 [0.84, 0.97] | 0.08 [0.03, 0.16] | 0.07 [0.01, 0.14] |
| palm_oil_usd | 8 | m1_chronos2 | 74 | 0.0689 [0.0519, 0.0946] | 0.81 [0.72, 0.88] | 0.86 [0.77, 0.93] | 0.08 [0.03, 0.15] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 8 | m2_brent | 74 | 0.0682 [0.0508, 0.0940] | 0.81 [0.72, 0.89] | 0.88 [0.80, 0.95] | 0.08 [0.03, 0.16] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 8 | m2_corn | 74 | 0.0677 [0.0505, 0.0927] | 0.82 [0.74, 0.89] | 0.86 [0.77, 0.93] | 0.07 [0.01, 0.14] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 8 | m2_inr_usd | 74 | 0.0695 [0.0520, 0.0957] | 0.80 [0.70, 0.88] | 0.88 [0.80, 0.95] | 0.08 [0.03, 0.16] | 0.12 [0.05, 0.20] |
| palm_oil_usd | 8 | m2_nino34 | 74 | 0.0692 [0.0520, 0.0945] | 0.78 [0.69, 0.88] | 0.88 [0.80, 0.95] | 0.08 [0.03, 0.16] | 0.14 [0.05, 0.20] |
| palm_oil_usd | 8 | m2_soybeans | 74 | 0.0683 [0.0510, 0.0939] | 0.82 [0.74, 0.89] | 0.85 [0.76, 0.92] | 0.07 [0.01, 0.14] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 8 | m2_usd_index | 74 | 0.0699 [0.0522, 0.0963] | 0.78 [0.69, 0.88] | 0.88 [0.80, 0.95] | 0.08 [0.03, 0.16] | 0.14 [0.05, 0.20] |
| palm_oil_usd | 8 | m2_usdmyr_bnm | 74 | 0.0696 [0.0522, 0.0958] | 0.78 [0.69, 0.88] | 0.88 [0.80, 0.95] | 0.08 [0.03, 0.16] | 0.14 [0.05, 0.20] |
| palm_oil_usd | 13 | m0_random_walk | 72 | 0.0862 [0.0620, 0.1245] | 0.85 [0.72, 0.94] | 0.94 [0.86, 1.00] | 0.07 [0.00, 0.18] | 0.08 [0.01, 0.17] |
| palm_oil_usd | 13 | m1_chronos2 | 72 | 0.0862 [0.0638, 0.1199] | 0.82 [0.71, 0.92] | 0.90 [0.81, 0.97] | 0.04 [0.00, 0.12] | 0.14 [0.06, 0.24] |
| palm_oil_usd | 13 | m2_brent | 72 | 0.0864 [0.0633, 0.1202] | 0.81 [0.68, 0.92] | 0.92 [0.82, 0.99] | 0.04 [0.00, 0.12] | 0.15 [0.06, 0.26] |
| palm_oil_usd | 13 | m2_corn | 72 | 0.0860 [0.0631, 0.1198] | 0.81 [0.68, 0.92] | 0.89 [0.78, 0.97] | 0.04 [0.00, 0.12] | 0.15 [0.06, 0.26] |
| palm_oil_usd | 13 | m2_inr_usd | 72 | 0.0882 [0.0647, 0.1236] | 0.82 [0.71, 0.92] | 0.93 [0.83, 1.00] | 0.04 [0.00, 0.12] | 0.14 [0.06, 0.24] |
| palm_oil_usd | 13 | m2_nino34 | 72 | 0.0878 [0.0648, 0.1216] | 0.82 [0.71, 0.92] | 0.90 [0.81, 0.97] | 0.04 [0.00, 0.12] | 0.14 [0.06, 0.24] |
| palm_oil_usd | 13 | m2_soybeans | 72 | 0.0862 [0.0632, 0.1202] | 0.82 [0.71, 0.92] | 0.89 [0.78, 0.97] | 0.04 [0.00, 0.12] | 0.14 [0.04, 0.24] |
| palm_oil_usd | 13 | m2_usd_index | 72 | 0.0884 [0.0648, 0.1236] | 0.82 [0.71, 0.92] | 0.90 [0.79, 0.99] | 0.04 [0.00, 0.12] | 0.14 [0.06, 0.24] |
| palm_oil_usd | 13 | m2_usdmyr_bnm | 72 | 0.0888 [0.0652, 0.1237] | 0.82 [0.71, 0.92] | 0.90 [0.79, 0.99] | 0.04 [0.00, 0.12] | 0.14 [0.06, 0.24] |
| soybean_oil | 1 | m0_random_walk | 75 | 0.0219 [0.0178, 0.0268] | 0.77 [0.65, 0.88] | 0.87 [0.77, 0.93] | 0.11 [0.05, 0.19] | 0.12 [0.04, 0.20] |
| soybean_oil | 1 | m1_chronos2 | 75 | 0.0222 [0.0184, 0.0268] | 0.85 [0.77, 0.92] | 0.92 [0.87, 0.97] | 0.08 [0.04, 0.13] | 0.07 [0.03, 0.12] |
| soybean_oil | 1 | m2_brent | 75 | 0.0230 [0.0188, 0.0286] | 0.84 [0.75, 0.92] | 0.93 [0.88, 0.97] | 0.07 [0.03, 0.12] | 0.09 [0.04, 0.16] |
| soybean_oil | 1 | m2_corn | 75 | 0.0220 [0.0181, 0.0268] | 0.83 [0.73, 0.89] | 0.91 [0.84, 0.96] | 0.08 [0.04, 0.13] | 0.09 [0.04, 0.17] |
| soybean_oil | 1 | m2_inr_usd | 75 | 0.0224 [0.0186, 0.0271] | 0.87 [0.79, 0.93] | 0.92 [0.87, 0.96] | 0.08 [0.04, 0.13] | 0.05 [0.01, 0.11] |
| soybean_oil | 1 | m2_nino34 | 75 | 0.0224 [0.0184, 0.0273] | 0.79 [0.67, 0.88] | 0.89 [0.83, 0.95] | 0.11 [0.05, 0.19] | 0.11 [0.04, 0.19] |
| soybean_oil | 1 | m2_soybeans | 75 | 0.0226 [0.0185, 0.0274] | 0.80 [0.69, 0.88] | 0.91 [0.84, 0.96] | 0.08 [0.04, 0.13] | 0.12 [0.05, 0.20] |
| soybean_oil | 1 | m2_usd_index | 75 | 0.0221 [0.0183, 0.0268] | 0.84 [0.76, 0.91] | 0.93 [0.88, 0.97] | 0.08 [0.04, 0.13] | 0.08 [0.03, 0.15] |
| soybean_oil | 1 | m2_usdmyr_bnm | 75 | 0.0223 [0.0184, 0.0272] | 0.79 [0.71, 0.87] | 0.92 [0.87, 0.96] | 0.08 [0.04, 0.13] | 0.13 [0.07, 0.20] |
| soybean_oil | 2 | m0_random_walk | 75 | 0.0355 [0.0287, 0.0436] | 0.69 [0.59, 0.79] | 0.84 [0.76, 0.92] | 0.11 [0.05, 0.19] | 0.20 [0.11, 0.31] |
| soybean_oil | 2 | m1_chronos2 | 75 | 0.0365 [0.0295, 0.0452] | 0.73 [0.63, 0.83] | 0.84 [0.75, 0.91] | 0.07 [0.03, 0.12] | 0.20 [0.12, 0.29] |
| soybean_oil | 2 | m2_brent | 75 | 0.0373 [0.0294, 0.0473] | 0.72 [0.61, 0.81] | 0.89 [0.81, 0.95] | 0.09 [0.04, 0.15] | 0.19 [0.09, 0.29] |
| soybean_oil | 2 | m2_corn | 75 | 0.0364 [0.0289, 0.0457] | 0.72 [0.61, 0.81] | 0.83 [0.73, 0.89] | 0.08 [0.03, 0.13] | 0.20 [0.12, 0.29] |
| soybean_oil | 2 | m2_inr_usd | 75 | 0.0371 [0.0294, 0.0463] | 0.69 [0.59, 0.80] | 0.89 [0.80, 0.96] | 0.11 [0.05, 0.17] | 0.20 [0.09, 0.29] |
| soybean_oil | 2 | m2_nino34 | 75 | 0.0363 [0.0289, 0.0455] | 0.69 [0.59, 0.79] | 0.84 [0.73, 0.92] | 0.11 [0.05, 0.17] | 0.20 [0.12, 0.29] |
| soybean_oil | 2 | m2_soybeans | 75 | 0.0370 [0.0292, 0.0465] | 0.71 [0.60, 0.80] | 0.84 [0.75, 0.92] | 0.08 [0.03, 0.13] | 0.21 [0.13, 0.31] |
| soybean_oil | 2 | m2_usd_index | 75 | 0.0369 [0.0292, 0.0463] | 0.71 [0.60, 0.81] | 0.88 [0.79, 0.95] | 0.09 [0.04, 0.16] | 0.20 [0.09, 0.29] |
| soybean_oil | 2 | m2_usdmyr_bnm | 75 | 0.0370 [0.0292, 0.0465] | 0.71 [0.60, 0.81] | 0.89 [0.81, 0.96] | 0.09 [0.04, 0.16] | 0.20 [0.09, 0.29] |
| soybean_oil | 4 | m0_random_walk | 75 | 0.0519 [0.0426, 0.0610] | 0.67 [0.57, 0.76] | 0.80 [0.71, 0.88] | 0.16 [0.09, 0.24] | 0.17 [0.08, 0.25] |
| soybean_oil | 4 | m1_chronos2 | 75 | 0.0519 [0.0432, 0.0606] | 0.67 [0.56, 0.77] | 0.79 [0.69, 0.88] | 0.11 [0.05, 0.17] | 0.23 [0.12, 0.33] |
| soybean_oil | 4 | m2_brent | 75 | 0.0530 [0.0438, 0.0622] | 0.69 [0.59, 0.80] | 0.81 [0.72, 0.89] | 0.11 [0.05, 0.17] | 0.20 [0.09, 0.29] |
| soybean_oil | 4 | m2_corn | 75 | 0.0522 [0.0432, 0.0612] | 0.67 [0.56, 0.77] | 0.77 [0.67, 0.87] | 0.11 [0.05, 0.17] | 0.23 [0.12, 0.33] |
| soybean_oil | 4 | m2_inr_usd | 75 | 0.0527 [0.0437, 0.0612] | 0.71 [0.61, 0.81] | 0.80 [0.72, 0.89] | 0.11 [0.05, 0.17] | 0.19 [0.09, 0.27] |
| soybean_oil | 4 | m2_nino34 | 75 | 0.0521 [0.0432, 0.0609] | 0.68 [0.59, 0.79] | 0.79 [0.68, 0.88] | 0.11 [0.05, 0.17] | 0.21 [0.12, 0.31] |
| soybean_oil | 4 | m2_soybeans | 75 | 0.0531 [0.0440, 0.0623] | 0.65 [0.55, 0.76] | 0.77 [0.67, 0.87] | 0.11 [0.05, 0.17] | 0.24 [0.13, 0.35] |
| soybean_oil | 4 | m2_usd_index | 75 | 0.0527 [0.0436, 0.0613] | 0.69 [0.59, 0.80] | 0.80 [0.71, 0.91] | 0.11 [0.05, 0.17] | 0.20 [0.09, 0.29] |
| soybean_oil | 4 | m2_usdmyr_bnm | 75 | 0.0527 [0.0435, 0.0613] | 0.72 [0.63, 0.83] | 0.81 [0.72, 0.92] | 0.11 [0.05, 0.17] | 0.17 [0.08, 0.25] |
| soybean_oil | 8 | m0_random_walk | 74 | 0.0816 [0.0622, 0.0987] | 0.64 [0.50, 0.78] | 0.78 [0.68, 0.91] | 0.12 [0.05, 0.22] | 0.24 [0.11, 0.38] |
| soybean_oil | 8 | m1_chronos2 | 74 | 0.0801 [0.0632, 0.0943] | 0.65 [0.53, 0.77] | 0.73 [0.61, 0.85] | 0.12 [0.05, 0.20] | 0.23 [0.11, 0.35] |
| soybean_oil | 8 | m2_brent | 74 | 0.0811 [0.0641, 0.0950] | 0.66 [0.54, 0.78] | 0.81 [0.72, 0.91] | 0.11 [0.05, 0.18] | 0.23 [0.11, 0.35] |
| soybean_oil | 8 | m2_corn | 74 | 0.0796 [0.0626, 0.0934] | 0.65 [0.53, 0.77] | 0.73 [0.61, 0.85] | 0.12 [0.07, 0.20] | 0.23 [0.11, 0.35] |
| soybean_oil | 8 | m2_inr_usd | 74 | 0.0812 [0.0638, 0.0953] | 0.66 [0.54, 0.78] | 0.80 [0.70, 0.91] | 0.11 [0.05, 0.18] | 0.23 [0.11, 0.35] |
| soybean_oil | 8 | m2_nino34 | 74 | 0.0799 [0.0629, 0.0941] | 0.66 [0.54, 0.78] | 0.76 [0.65, 0.86] | 0.11 [0.05, 0.18] | 0.23 [0.11, 0.35] |
| soybean_oil | 8 | m2_soybeans | 74 | 0.0815 [0.0642, 0.0959] | 0.65 [0.53, 0.77] | 0.72 [0.59, 0.84] | 0.12 [0.05, 0.20] | 0.23 [0.11, 0.35] |
| soybean_oil | 8 | m2_usd_index | 74 | 0.0807 [0.0638, 0.0947] | 0.66 [0.54, 0.78] | 0.80 [0.69, 0.91] | 0.11 [0.05, 0.18] | 0.23 [0.11, 0.35] |
| soybean_oil | 8 | m2_usdmyr_bnm | 74 | 0.0807 [0.0638, 0.0946] | 0.66 [0.54, 0.78] | 0.82 [0.73, 0.93] | 0.11 [0.05, 0.18] | 0.23 [0.11, 0.35] |
| soybean_oil | 13 | m0_random_walk | 72 | 0.1040 [0.0771, 0.1250] | 0.64 [0.49, 0.79] | 0.76 [0.65, 0.89] | 0.19 [0.08, 0.35] | 0.17 [0.04, 0.28] |
| soybean_oil | 13 | m1_chronos2 | 72 | 0.1002 [0.0739, 0.1202] | 0.75 [0.64, 0.86] | 0.83 [0.72, 0.94] | 0.08 [0.03, 0.17] | 0.17 [0.06, 0.28] |
| soybean_oil | 13 | m2_brent | 72 | 0.1020 [0.0753, 0.1221] | 0.75 [0.62, 0.88] | 0.88 [0.81, 0.96] | 0.08 [0.03, 0.17] | 0.17 [0.04, 0.29] |
| soybean_oil | 13 | m2_corn | 72 | 0.0992 [0.0729, 0.1192] | 0.72 [0.58, 0.86] | 0.83 [0.72, 0.94] | 0.11 [0.03, 0.22] | 0.17 [0.04, 0.29] |
| soybean_oil | 13 | m2_inr_usd | 72 | 0.1016 [0.0751, 0.1212] | 0.74 [0.61, 0.86] | 0.89 [0.81, 0.99] | 0.11 [0.03, 0.22] | 0.15 [0.04, 0.26] |
| soybean_oil | 13 | m2_nino34 | 72 | 0.1002 [0.0737, 0.1203] | 0.72 [0.60, 0.86] | 0.88 [0.79, 0.97] | 0.10 [0.03, 0.18] | 0.18 [0.06, 0.32] |
| soybean_oil | 13 | m2_soybeans | 72 | 0.1021 [0.0754, 0.1225] | 0.71 [0.58, 0.83] | 0.85 [0.75, 0.94] | 0.12 [0.04, 0.24] | 0.17 [0.04, 0.29] |
| soybean_oil | 13 | m2_usd_index | 72 | 0.1010 [0.0750, 0.1204] | 0.74 [0.61, 0.86] | 0.88 [0.79, 0.97] | 0.11 [0.04, 0.21] | 0.15 [0.04, 0.26] |
| soybean_oil | 13 | m2_usdmyr_bnm | 72 | 0.1007 [0.0748, 0.1197] | 0.76 [0.64, 0.89] | 0.88 [0.79, 0.97] | 0.08 [0.03, 0.17] | 0.15 [0.04, 0.26] |
| all | 1 | m0_random_walk | 75 | 0.0226 [0.0179, 0.0282] | 0.77 [0.66, 0.87] | 0.89 [0.81, 0.95] | 0.10 [0.05, 0.17] | 0.13 [0.06, 0.21] |
| all | 1 | m1_chronos2 | 75 | 0.0229 [0.0185, 0.0283] | 0.81 [0.73, 0.89] | 0.91 [0.86, 0.95] | 0.10 [0.05, 0.15] | 0.09 [0.04, 0.15] |
| all | 1 | m2_brent | 75 | 0.0231 [0.0184, 0.0287] | 0.81 [0.74, 0.88] | 0.91 [0.87, 0.96] | 0.09 [0.05, 0.13] | 0.10 [0.05, 0.16] |
| all | 1 | m2_corn | 75 | 0.0225 [0.0181, 0.0278] | 0.80 [0.73, 0.87] | 0.89 [0.83, 0.93] | 0.09 [0.05, 0.15] | 0.11 [0.06, 0.17] |
| all | 1 | m2_inr_usd | 75 | 0.0230 [0.0186, 0.0283] | 0.84 [0.77, 0.91] | 0.90 [0.85, 0.95] | 0.09 [0.05, 0.13] | 0.07 [0.03, 0.13] |
| all | 1 | m2_nino34 | 75 | 0.0230 [0.0185, 0.0285] | 0.77 [0.69, 0.85] | 0.88 [0.83, 0.93] | 0.11 [0.05, 0.17] | 0.12 [0.07, 0.19] |
| all | 1 | m2_soybeans | 75 | 0.0229 [0.0184, 0.0283] | 0.78 [0.70, 0.85] | 0.89 [0.83, 0.93] | 0.10 [0.05, 0.15] | 0.12 [0.07, 0.19] |
| all | 1 | m2_usd_index | 75 | 0.0230 [0.0184, 0.0285] | 0.83 [0.75, 0.89] | 0.91 [0.85, 0.95] | 0.08 [0.04, 0.13] | 0.09 [0.05, 0.15] |
| all | 1 | m2_usdmyr_bnm | 75 | 0.0230 [0.0184, 0.0284] | 0.81 [0.74, 0.87] | 0.91 [0.86, 0.95] | 0.07 [0.03, 0.11] | 0.12 [0.07, 0.17] |
| all | 2 | m0_random_walk | 75 | 0.0349 [0.0278, 0.0440] | 0.74 [0.64, 0.82] | 0.85 [0.77, 0.91] | 0.10 [0.05, 0.17] | 0.16 [0.09, 0.24] |
| all | 2 | m1_chronos2 | 75 | 0.0354 [0.0284, 0.0446] | 0.75 [0.65, 0.82] | 0.85 [0.78, 0.89] | 0.09 [0.05, 0.13] | 0.17 [0.10, 0.26] |
| all | 2 | m2_brent | 75 | 0.0360 [0.0285, 0.0456] | 0.74 [0.63, 0.81] | 0.88 [0.81, 0.93] | 0.09 [0.05, 0.15] | 0.17 [0.09, 0.27] |
| all | 2 | m2_corn | 75 | 0.0355 [0.0283, 0.0447] | 0.74 [0.65, 0.81] | 0.85 [0.78, 0.89] | 0.09 [0.05, 0.14] | 0.17 [0.11, 0.27] |
| all | 2 | m2_inr_usd | 75 | 0.0360 [0.0285, 0.0452] | 0.72 [0.63, 0.80] | 0.89 [0.81, 0.94] | 0.11 [0.06, 0.16] | 0.17 [0.09, 0.27] |
| all | 2 | m2_nino34 | 75 | 0.0356 [0.0284, 0.0448] | 0.73 [0.63, 0.81] | 0.85 [0.79, 0.91] | 0.10 [0.05, 0.15] | 0.17 [0.11, 0.27] |
| all | 2 | m2_soybeans | 75 | 0.0358 [0.0285, 0.0452] | 0.73 [0.63, 0.80] | 0.85 [0.77, 0.90] | 0.09 [0.05, 0.14] | 0.18 [0.11, 0.27] |
| all | 2 | m2_usd_index | 75 | 0.0361 [0.0286, 0.0454] | 0.73 [0.64, 0.81] | 0.89 [0.82, 0.94] | 0.09 [0.05, 0.15] | 0.17 [0.09, 0.26] |
| all | 2 | m2_usdmyr_bnm | 75 | 0.0360 [0.0285, 0.0452] | 0.74 [0.64, 0.82] | 0.89 [0.82, 0.95] | 0.09 [0.05, 0.15] | 0.17 [0.09, 0.26] |
| all | 4 | m0_random_walk | 75 | 0.0487 [0.0404, 0.0588] | 0.74 [0.66, 0.81] | 0.85 [0.78, 0.91] | 0.12 [0.08, 0.18] | 0.14 [0.08, 0.20] |
| all | 4 | m1_chronos2 | 75 | 0.0485 [0.0399, 0.0589] | 0.73 [0.65, 0.81] | 0.83 [0.75, 0.89] | 0.10 [0.07, 0.15] | 0.17 [0.09, 0.25] |
| all | 4 | m2_brent | 75 | 0.0490 [0.0398, 0.0596] | 0.74 [0.66, 0.83] | 0.85 [0.78, 0.91] | 0.09 [0.06, 0.14] | 0.17 [0.09, 0.24] |
| all | 4 | m2_corn | 75 | 0.0484 [0.0397, 0.0588] | 0.71 [0.62, 0.80] | 0.81 [0.73, 0.87] | 0.10 [0.07, 0.15] | 0.19 [0.11, 0.27] |
| all | 4 | m2_inr_usd | 75 | 0.0491 [0.0403, 0.0594] | 0.75 [0.68, 0.83] | 0.83 [0.77, 0.89] | 0.09 [0.06, 0.14] | 0.15 [0.08, 0.22] |
| all | 4 | m2_nino34 | 75 | 0.0486 [0.0397, 0.0590] | 0.73 [0.66, 0.81] | 0.83 [0.77, 0.89] | 0.09 [0.06, 0.14] | 0.17 [0.10, 0.24] |
| all | 4 | m2_soybeans | 75 | 0.0491 [0.0403, 0.0597] | 0.71 [0.61, 0.80] | 0.81 [0.73, 0.87] | 0.09 [0.06, 0.14] | 0.20 [0.11, 0.29] |
| all | 4 | m2_usd_index | 75 | 0.0494 [0.0405, 0.0597] | 0.74 [0.65, 0.83] | 0.84 [0.77, 0.91] | 0.09 [0.06, 0.14] | 0.17 [0.09, 0.25] |
| all | 4 | m2_usdmyr_bnm | 75 | 0.0492 [0.0403, 0.0594] | 0.76 [0.69, 0.83] | 0.85 [0.79, 0.92] | 0.09 [0.06, 0.14] | 0.15 [0.08, 0.21] |
| all | 8 | m0_random_walk | 74 | 0.0748 [0.0601, 0.0910] | 0.74 [0.64, 0.84] | 0.85 [0.78, 0.93] | 0.10 [0.05, 0.18] | 0.16 [0.07, 0.24] |
| all | 8 | m1_chronos2 | 74 | 0.0745 [0.0602, 0.0903] | 0.73 [0.64, 0.82] | 0.80 [0.70, 0.89] | 0.10 [0.05, 0.16] | 0.17 [0.09, 0.26] |
| all | 8 | m2_brent | 74 | 0.0747 [0.0599, 0.0906] | 0.74 [0.64, 0.82] | 0.84 [0.76, 0.92] | 0.09 [0.05, 0.16] | 0.17 [0.09, 0.26] |
| all | 8 | m2_corn | 74 | 0.0736 [0.0595, 0.0891] | 0.74 [0.65, 0.82] | 0.80 [0.70, 0.89] | 0.09 [0.05, 0.16] | 0.17 [0.09, 0.26] |
| all | 8 | m2_inr_usd | 74 | 0.0753 [0.0607, 0.0912] | 0.73 [0.64, 0.81] | 0.84 [0.76, 0.91] | 0.09 [0.05, 0.16] | 0.18 [0.09, 0.26] |
| all | 8 | m2_nino34 | 74 | 0.0745 [0.0599, 0.0901] | 0.72 [0.64, 0.81] | 0.82 [0.73, 0.90] | 0.09 [0.05, 0.16] | 0.18 [0.09, 0.26] |
| all | 8 | m2_soybeans | 74 | 0.0749 [0.0605, 0.0905] | 0.74 [0.64, 0.82] | 0.78 [0.69, 0.87] | 0.09 [0.05, 0.16] | 0.17 [0.09, 0.26] |
| all | 8 | m2_usd_index | 74 | 0.0753 [0.0605, 0.0912] | 0.72 [0.64, 0.81] | 0.84 [0.75, 0.92] | 0.09 [0.05, 0.16] | 0.18 [0.09, 0.26] |
| all | 8 | m2_usdmyr_bnm | 74 | 0.0751 [0.0604, 0.0909] | 0.72 [0.64, 0.81] | 0.85 [0.77, 0.93] | 0.09 [0.05, 0.16] | 0.18 [0.09, 0.26] |
| all | 13 | m0_random_walk | 72 | 0.0951 [0.0744, 0.1150] | 0.74 [0.63, 0.85] | 0.85 [0.78, 0.93] | 0.13 [0.06, 0.24] | 0.12 [0.05, 0.21] |
| all | 13 | m1_chronos2 | 72 | 0.0932 [0.0731, 0.1114] | 0.78 [0.69, 0.88] | 0.87 [0.79, 0.94] | 0.06 [0.02, 0.12] | 0.15 [0.06, 0.24] |
| all | 13 | m2_brent | 72 | 0.0942 [0.0737, 0.1124] | 0.78 [0.67, 0.88] | 0.90 [0.83, 0.96] | 0.06 [0.02, 0.12] | 0.16 [0.06, 0.26] |
| all | 13 | m2_corn | 72 | 0.0926 [0.0723, 0.1111] | 0.76 [0.66, 0.86] | 0.86 [0.78, 0.94] | 0.08 [0.03, 0.15] | 0.16 [0.06, 0.26] |
| all | 13 | m2_inr_usd | 72 | 0.0949 [0.0746, 0.1134] | 0.78 [0.69, 0.87] | 0.91 [0.85, 0.97] | 0.08 [0.03, 0.15] | 0.15 [0.06, 0.24] |
| all | 13 | m2_nino34 | 72 | 0.0940 [0.0739, 0.1126] | 0.77 [0.67, 0.88] | 0.89 [0.82, 0.96] | 0.07 [0.02, 0.15] | 0.16 [0.06, 0.26] |
| all | 13 | m2_soybeans | 72 | 0.0942 [0.0737, 0.1127] | 0.76 [0.67, 0.86] | 0.87 [0.78, 0.94] | 0.08 [0.03, 0.15] | 0.15 [0.06, 0.26] |
| all | 13 | m2_usd_index | 72 | 0.0947 [0.0745, 0.1132] | 0.78 [0.68, 0.88] | 0.89 [0.81, 0.97] | 0.08 [0.02, 0.15] | 0.15 [0.06, 0.24] |
| all | 13 | m2_usdmyr_bnm | 72 | 0.0947 [0.0746, 0.1131] | 0.79 [0.69, 0.89] | 0.89 [0.81, 0.96] | 0.06 [0.01, 0.14] | 0.15 [0.06, 0.24] |

## Interval width by horizon

Mean width of the central 80% and 90% forecast intervals, in h-week log-return units (0.10 is roughly a 10% price range), over scored origins, with 95% block-bootstrap CIs. Narrower is better only when coverage (above) stays near the nominal level.

| series_id | model | interval | h = 1 | h = 2 | h = 4 | h = 8 | h = 13 |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | m0_random_walk | 80% | 0.0860 [0.0858, 0.0864] | 0.1343 [0.1333, 0.1357] | 0.2140 [0.2127, 0.2155] | 0.3118 [0.3097, 0.3146] | 0.3846 [0.3807, 0.3894] |
| palm_oil_usd | m0_random_walk | 90% | 0.1213 [0.1201, 0.1227] | 0.1881 [0.1866, 0.1897] | 0.2861 [0.2833, 0.2893] | 0.4083 [0.4061, 0.4110] | 0.5643 [0.5572, 0.5731] |
| palm_oil_usd | m1_chronos2 | 80% | 0.0912 [0.0811, 0.1047] | 0.1276 [0.1138, 0.1471] | 0.1877 [0.1659, 0.2179] | 0.2822 [0.2517, 0.3244] | 0.3867 [0.3489, 0.4368] |
| palm_oil_usd | m1_chronos2 | 90% | 0.1273 [0.1139, 0.1456] | 0.1754 [0.1568, 0.2019] | 0.2531 [0.2237, 0.2941] | 0.3807 [0.3395, 0.4379] | 0.5191 [0.4674, 0.5891] |
| palm_oil_usd | m2_brent | 80% | 0.0918 [0.0822, 0.1042] | 0.1293 [0.1167, 0.1460] | 0.1901 [0.1711, 0.2151] | 0.2844 [0.2583, 0.3185] | 0.3902 [0.3577, 0.4314] |
| palm_oil_usd | m2_brent | 90% | 0.1299 [0.1165, 0.1474] | 0.1793 [0.1618, 0.2024] | 0.2577 [0.2319, 0.2917] | 0.3864 [0.3506, 0.4331] | 0.5286 [0.4836, 0.5873] |
| palm_oil_usd | m2_corn | 80% | 0.0881 [0.0788, 0.1000] | 0.1237 [0.1117, 0.1396] | 0.1810 [0.1622, 0.2046] | 0.2740 [0.2470, 0.3069] | 0.3823 [0.3496, 0.4223] |
| palm_oil_usd | m2_corn | 90% | 0.1241 [0.1116, 0.1405] | 0.1711 [0.1546, 0.1928] | 0.2451 [0.2198, 0.2771] | 0.3725 [0.3363, 0.4172] | 0.5184 [0.4743, 0.5738] |
| palm_oil_usd | m2_inr_usd | 80% | 0.0948 [0.0860, 0.1061] | 0.1321 [0.1207, 0.1470] | 0.1946 [0.1769, 0.2180] | 0.2900 [0.2661, 0.3218] | 0.3958 [0.3665, 0.4350] |
| palm_oil_usd | m2_inr_usd | 90% | 0.1341 [0.1218, 0.1499] | 0.1832 [0.1677, 0.2041] | 0.2641 [0.2402, 0.2957] | 0.3947 [0.3624, 0.4377] | 0.5379 [0.4981, 0.5929] |
| palm_oil_usd | m2_nino34 | 80% | 0.0868 [0.0786, 0.0968] | 0.1264 [0.1154, 0.1404] | 0.1912 [0.1730, 0.2146] | 0.2926 [0.2667, 0.3267] | 0.4011 [0.3684, 0.4429] |
| palm_oil_usd | m2_nino34 | 90% | 0.1222 [0.1106, 0.1369] | 0.1745 [0.1591, 0.1945] | 0.2578 [0.2330, 0.2899] | 0.3947 [0.3594, 0.4413] | 0.5395 [0.4947, 0.5978] |
| palm_oil_usd | m2_soybeans | 80% | 0.0869 [0.0778, 0.0985] | 0.1230 [0.1112, 0.1381] | 0.1800 [0.1618, 0.2035] | 0.2729 [0.2464, 0.3067] | 0.3789 [0.3466, 0.4189] |
| palm_oil_usd | m2_soybeans | 90% | 0.1224 [0.1100, 0.1383] | 0.1698 [0.1536, 0.1909] | 0.2436 [0.2188, 0.2756] | 0.3707 [0.3351, 0.4161] | 0.5136 [0.4694, 0.5700] |
| palm_oil_usd | m2_usd_index | 80% | 0.0952 [0.0860, 0.1068] | 0.1335 [0.1216, 0.1486] | 0.1978 [0.1794, 0.2218] | 0.2944 [0.2694, 0.3274] | 0.4037 [0.3724, 0.4445] |
| palm_oil_usd | m2_usd_index | 90% | 0.1341 [0.1215, 0.1501] | 0.1847 [0.1684, 0.2057] | 0.2677 [0.2432, 0.3001] | 0.3990 [0.3657, 0.4434] | 0.5451 [0.5032, 0.6013] |
| palm_oil_usd | m2_usdmyr_bnm | 80% | 0.0967 [0.0871, 0.1091] | 0.1370 [0.1243, 0.1536] | 0.2035 [0.1834, 0.2293] | 0.3023 [0.2753, 0.3378] | 0.4115 [0.3777, 0.4555] |
| palm_oil_usd | m2_usdmyr_bnm | 90% | 0.1367 [0.1232, 0.1539] | 0.1898 [0.1723, 0.2128] | 0.2758 [0.2486, 0.3107] | 0.4100 [0.3730, 0.4581] | 0.5562 [0.5103, 0.6169] |
| soybean_oil | m0_random_walk | 80% | 0.0873 [0.0864, 0.0883] | 0.1212 [0.1204, 0.1220] | 0.1755 [0.1736, 0.1775] | 0.2567 [0.2532, 0.2603] | 0.3414 [0.3356, 0.3474] |
| soybean_oil | m0_random_walk | 90% | 0.1135 [0.1122, 0.1149] | 0.1585 [0.1571, 0.1598] | 0.2311 [0.2286, 0.2337] | 0.3502 [0.3473, 0.3533] | 0.4616 [0.4531, 0.4706] |
| soybean_oil | m1_chronos2 | 80% | 0.1038 [0.0943, 0.1153] | 0.1332 [0.1247, 0.1434] | 0.1827 [0.1733, 0.1940] | 0.2657 [0.2527, 0.2814] | 0.3565 [0.3368, 0.3800] |
| soybean_oil | m1_chronos2 | 90% | 0.1403 [0.1280, 0.1557] | 0.1798 [0.1679, 0.1947] | 0.2431 [0.2301, 0.2591] | 0.3544 [0.3360, 0.3771] | 0.4740 [0.4468, 0.5071] |
| soybean_oil | m2_brent | 80% | 0.1045 [0.0953, 0.1159] | 0.1376 [0.1284, 0.1484] | 0.1909 [0.1802, 0.2028] | 0.2812 [0.2662, 0.2966] | 0.3830 [0.3603, 0.4063] |
| soybean_oil | m2_brent | 90% | 0.1440 [0.1319, 0.1596] | 0.1884 [0.1755, 0.2040] | 0.2564 [0.2412, 0.2732] | 0.3794 [0.3585, 0.4016] | 0.5153 [0.4852, 0.5472] |
| soybean_oil | m2_corn | 80% | 0.1012 [0.0919, 0.1124] | 0.1309 [0.1222, 0.1411] | 0.1790 [0.1687, 0.1901] | 0.2632 [0.2480, 0.2785] | 0.3588 [0.3361, 0.3811] |
| soybean_oil | m2_corn | 90% | 0.1375 [0.1257, 0.1521] | 0.1775 [0.1655, 0.1913] | 0.2388 [0.2247, 0.2539] | 0.3530 [0.3321, 0.3742] | 0.4802 [0.4501, 0.5101] |
| soybean_oil | m2_inr_usd | 80% | 0.1036 [0.0967, 0.1122] | 0.1372 [0.1293, 0.1462] | 0.1915 [0.1820, 0.2022] | 0.2813 [0.2677, 0.2963] | 0.3824 [0.3615, 0.4059] |
| soybean_oil | m2_inr_usd | 90% | 0.1425 [0.1332, 0.1542] | 0.1872 [0.1762, 0.1999] | 0.2566 [0.2435, 0.2713] | 0.3783 [0.3599, 0.3993] | 0.5128 [0.4853, 0.5446] |
| soybean_oil | m2_nino34 | 80% | 0.0947 [0.0881, 0.1036] | 0.1281 [0.1218, 0.1360] | 0.1817 [0.1739, 0.1908] | 0.2733 [0.2621, 0.2855] | 0.3735 [0.3563, 0.3907] |
| soybean_oil | m2_nino34 | 90% | 0.1293 [0.1206, 0.1410] | 0.1740 [0.1653, 0.1850] | 0.2423 [0.2317, 0.2547] | 0.3659 [0.3508, 0.3825] | 0.4981 [0.4757, 0.5214] |
| soybean_oil | m2_soybeans | 80% | 0.1014 [0.0925, 0.1125] | 0.1319 [0.1235, 0.1420] | 0.1805 [0.1703, 0.1918] | 0.2650 [0.2502, 0.2805] | 0.3602 [0.3378, 0.3829] |
| soybean_oil | m2_soybeans | 90% | 0.1380 [0.1264, 0.1526] | 0.1788 [0.1671, 0.1931] | 0.2408 [0.2267, 0.2566] | 0.3558 [0.3354, 0.3778] | 0.4831 [0.4535, 0.5139] |
| soybean_oil | m2_usd_index | 80% | 0.1025 [0.0954, 0.1113] | 0.1373 [0.1301, 0.1456] | 0.1941 [0.1851, 0.2038] | 0.2870 [0.2733, 0.3003] | 0.3934 [0.3734, 0.4137] |
| soybean_oil | m2_usd_index | 90% | 0.1415 [0.1324, 0.1529] | 0.1881 [0.1782, 0.1993] | 0.2609 [0.2485, 0.2738] | 0.3864 [0.3681, 0.4045] | 0.5276 [0.5014, 0.5552] |
| soybean_oil | m2_usdmyr_bnm | 80% | 0.1013 [0.0940, 0.1103] | 0.1384 [0.1309, 0.1474] | 0.1975 [0.1881, 0.2079] | 0.2933 [0.2791, 0.3083] | 0.4032 [0.3816, 0.4267] |
| soybean_oil | m2_usdmyr_bnm | 90% | 0.1410 [0.1312, 0.1534] | 0.1904 [0.1797, 0.2033] | 0.2661 [0.2528, 0.2805] | 0.3957 [0.3764, 0.4164] | 0.5411 [0.5129, 0.5730] |

## CRPS comparisons

`diff` = baseline CRPS - candidate CRPS per origin (positive = candidate better); `relative` = diff / baseline mean CRPS. `n_eff` is the AR(1) effective sample size of the differences.

### All pairs and horizons (secondary)

#### m2_brent vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 75.0000 | 0.0005 [-0.0003, 0.0015] | +2.3% [-1.5%, +6.2%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 75.0000 | -0.0004 [-0.0014, 0.0005] | -1.1% [-4.0%, +1.5%] | no detectable difference at this power |
| palm_oil_usd | 4 | 75 | 75.0000 | 0.0002 [-0.0007, 0.0012] | +0.4% [-1.6%, +2.7%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 49.0000 | 0.0007 [-0.0007, 0.0023] | +1.0% [-1.0%, +3.3%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 44.7000 | -0.0002 [-0.0030, 0.0026] | -0.2% [-3.4%, +3.0%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 51.8000 | -0.0009 [-0.0027, 0.0005] | -4.0% [-12.4%, +2.4%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 43.8000 | -0.0008 [-0.0029, 0.0008] | -2.1% [-7.8%, +2.2%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 54.4000 | -0.0011 [-0.0031, 0.0007] | -2.1% [-6.0%, +1.4%] | no detectable difference at this power |
| soybean_oil | 8 | 74 | 45.7000 | -0.0010 [-0.0037, 0.0017] | -1.3% [-4.6%, +2.2%] | no detectable difference at this power |
| soybean_oil | 13 | 72 | 33.2000 | -0.0018 [-0.0055, 0.0019] | -1.8% [-5.5%, +1.9%] | no detectable difference at this power |
| all | 1 | 75 | 70.5000 | -0.0002 [-0.0012, 0.0007] | -0.7% [-5.0%, +3.1%] | no detectable difference at this power |
| all | 2 | 75 | 75.0000 | -0.0006 [-0.0016, 0.0003] | -1.6% [-4.5%, +0.9%] | no detectable difference at this power |
| all | 4 | 75 | 75.0000 | -0.0004 [-0.0013, 0.0005] | -0.9% [-2.8%, +1.1%] | no detectable difference at this power |
| all | 8 | 74 | 60.4000 | -0.0002 [-0.0015, 0.0013] | -0.2% [-2.0%, +1.8%] | no detectable difference at this power |
| all | 13 | 72 | 39.3000 | -0.0010 [-0.0032, 0.0012] | -1.1% [-3.4%, +1.2%] | no detectable difference at this power |

#### m2_corn vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 75.0000 | 0.0008 [-0.0002, 0.0016] | +3.2% [-1.0%, +6.9%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 75.0000 | -0.0002 [-0.0010, 0.0005] | -0.5% [-3.0%, +1.5%] | no detectable difference at this power |
| palm_oil_usd | 4 | 75 | 75.0000 | 0.0005 [-0.0003, 0.0013] | +1.1% [-0.6%, +2.9%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 47.4000 | 0.0012 [-0.0002, 0.0028] | +1.7% [-0.2%, +4.1%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 39.7000 | 0.0002 [-0.0028, 0.0029] | +0.2% [-3.2%, +3.4%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 65.4000 | 0.0001 [-0.0009, 0.0011] | +0.6% [-3.9%, +5.2%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 60.5000 | 0.0000 [-0.0012, 0.0011] | +0.1% [-3.3%, +3.1%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 50.2000 | -0.0003 [-0.0017, 0.0010] | -0.5% [-3.2%, +2.0%] | no detectable difference at this power |
| soybean_oil | 8 | 74 | 74.0000 | 0.0005 [-0.0008, 0.0020] | +0.6% [-1.0%, +2.5%] | no detectable difference at this power |
| soybean_oil | 13 | 72 | 72.0000 | 0.0010 [-0.0005, 0.0026] | +1.0% [-0.5%, +2.6%] | no detectable difference at this power |
| all | 1 | 75 | 64.2000 | 0.0005 [-0.0003, 0.0012] | +2.0% [-1.4%, +5.1%] | no detectable difference at this power |
| all | 2 | 75 | 75.0000 | -0.0001 [-0.0008, 0.0006] | -0.2% [-2.2%, +1.7%] | no detectable difference at this power |
| all | 4 | 75 | 68.6000 | 0.0001 [-0.0007, 0.0009] | +0.2% [-1.4%, +1.9%] | no detectable difference at this power |
| all | 8 | 74 | 71.8000 | 0.0009 [-0.0002, 0.0020] | +1.1% [-0.2%, +2.7%] | no detectable difference at this power |
| all | 13 | 72 | 49.1000 | 0.0006 [-0.0011, 0.0023] | +0.6% [-1.2%, +2.5%] | no detectable difference at this power |

#### m2_inr_usd vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 75.0000 | 0.0000 [-0.0010, 0.0011] | +0.1% [-4.4%, +4.6%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 75.0000 | -0.0004 [-0.0015, 0.0005] | -1.3% [-4.4%, +1.4%] | no detectable difference at this power |
| palm_oil_usd | 4 | 75 | 65.0000 | -0.0004 [-0.0016, 0.0008] | -0.8% [-3.6%, +1.9%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 59.6000 | -0.0006 [-0.0026, 0.0013] | -0.9% [-3.7%, +1.9%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 39.7000 | -0.0021 [-0.0059, 0.0016] | -2.4% [-6.9%, +1.8%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 53.9000 | -0.0002 [-0.0012, 0.0009] | -0.9% [-5.5%, +4.0%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 61.1000 | -0.0006 [-0.0017, 0.0008] | -1.6% [-4.6%, +2.3%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 60.4000 | -0.0008 [-0.0019, 0.0011] | -1.6% [-3.7%, +2.1%] | no detectable difference at this power |
| soybean_oil | 8 | 74 | 53.6000 | -0.0011 [-0.0030, 0.0018] | -1.4% [-3.8%, +2.2%] | no detectable difference at this power |
| soybean_oil | 13 | 72 | 30.0000 | -0.0014 [-0.0041, 0.0027] | -1.4% [-4.1%, +2.7%] | no detectable difference at this power |
| all | 1 | 75 | 75.0000 | -0.0001 [-0.0008, 0.0007] | -0.4% [-3.4%, +2.9%] | no detectable difference at this power |
| all | 2 | 75 | 75.0000 | -0.0005 [-0.0011, 0.0002] | -1.5% [-3.2%, +0.6%] | no detectable difference at this power |
| all | 4 | 75 | 70.9000 | -0.0006 [-0.0014, 0.0005] | -1.2% [-2.9%, +1.0%] | no detectable difference at this power |
| all | 8 | 74 | 62.0000 | -0.0009 [-0.0021, 0.0008] | -1.2% [-2.8%, +1.0%] | no detectable difference at this power |
| all | 13 | 72 | 33.9000 | -0.0017 [-0.0039, 0.0008] | -1.9% [-4.2%, +0.8%] | no detectable difference at this power |

#### m2_nino34 vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 74.9000 | -0.0000 [-0.0011, 0.0013] | -0.1% [-4.5%, +5.4%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 75.0000 | -0.0005 [-0.0014, 0.0006] | -1.5% [-4.1%, +1.7%] | no detectable difference at this power |
| palm_oil_usd | 4 | 75 | 75.0000 | 0.0001 [-0.0008, 0.0014] | +0.3% [-1.8%, +3.0%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 57.6000 | -0.0003 [-0.0019, 0.0017] | -0.4% [-2.7%, +2.5%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 36.8000 | -0.0016 [-0.0053, 0.0020] | -1.9% [-6.1%, +2.3%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 61.3000 | -0.0002 [-0.0013, 0.0009] | -1.0% [-5.9%, +4.1%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 75.0000 | 0.0002 [-0.0011, 0.0014] | +0.6% [-2.9%, +3.7%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 62.5000 | -0.0002 [-0.0014, 0.0013] | -0.4% [-2.8%, +2.6%] | no detectable difference at this power |
| soybean_oil | 8 | 74 | 57.3000 | 0.0002 [-0.0021, 0.0030] | +0.2% [-2.7%, +3.8%] | no detectable difference at this power |
| soybean_oil | 13 | 72 | 38.0000 | -0.0000 [-0.0034, 0.0037] | 0.0% [-3.4%, +3.7%] | no detectable difference at this power |
| all | 1 | 75 | 71.6000 | -0.0001 [-0.0010, 0.0009] | -0.5% [-4.4%, +3.8%] | no detectable difference at this power |
| all | 2 | 75 | 75.0000 | -0.0002 [-0.0010, 0.0007] | -0.4% [-2.7%, +2.1%] | no detectable difference at this power |
| all | 4 | 75 | 75.0000 | -0.0000 [-0.0008, 0.0011] | -0.1% [-1.7%, +2.2%] | no detectable difference at this power |
| all | 8 | 74 | 68.1000 | -0.0001 [-0.0015, 0.0017] | -0.1% [-2.0%, +2.2%] | no detectable difference at this power |
| all | 13 | 72 | 45.1000 | -0.0008 [-0.0028, 0.0014] | -0.9% [-3.0%, +1.5%] | no detectable difference at this power |

#### m2_soybeans vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 75.0000 | 0.0005 [-0.0004, 0.0014] | +2.1% [-1.6%, +5.7%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 75.0000 | -0.0003 [-0.0011, 0.0003] | -1.0% [-3.2%, +0.9%] | no detectable difference at this power |
| palm_oil_usd | 4 | 75 | 75.0000 | -0.0000 [-0.0006, 0.0007] | -0.1% [-1.4%, +1.5%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 57.2000 | 0.0005 [-0.0007, 0.0018] | +0.7% [-0.9%, +2.7%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 45.6000 | -0.0000 [-0.0027, 0.0024] | 0.0% [-3.2%, +2.7%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 56.7000 | -0.0004 [-0.0013, 0.0004] | -1.8% [-5.9%, +1.9%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 53.8000 | -0.0005 [-0.0016, 0.0006] | -1.3% [-4.4%, +1.6%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 55.4000 | -0.0012 [-0.0025, -0.0000] | -2.3% [-4.8%, 0.0%] | m1_chronos2 better |
| soybean_oil | 8 | 74 | 74.0000 | -0.0014 [-0.0029, -0.0000] | -1.7% [-3.6%, 0.0%] | m1_chronos2 better |
| soybean_oil | 13 | 72 | 49.6000 | -0.0020 [-0.0045, 0.0003] | -2.0% [-4.5%, +0.3%] | no detectable difference at this power |
| all | 1 | 75 | 74.5000 | 0.0001 [-0.0006, 0.0006] | +0.2% [-2.5%, +2.8%] | no detectable difference at this power |
| all | 2 | 75 | 75.0000 | -0.0004 [-0.0011, 0.0003] | -1.1% [-3.1%, +0.7%] | no detectable difference at this power |
| all | 4 | 75 | 70.8000 | -0.0006 [-0.0013, 0.0001] | -1.3% [-2.7%, +0.2%] | no detectable difference at this power |
| all | 8 | 74 | 72.3000 | -0.0004 [-0.0014, 0.0007] | -0.6% [-1.9%, +0.9%] | no detectable difference at this power |
| all | 13 | 72 | 49.2000 | -0.0010 [-0.0028, 0.0007] | -1.1% [-3.0%, +0.8%] | no detectable difference at this power |

#### m2_usd_index vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 67.6000 | -0.0002 [-0.0014, 0.0009] | -0.8% [-5.8%, +3.8%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 75.0000 | -0.0008 [-0.0019, 0.0000] | -2.4% [-5.4%, +0.1%] | no detectable difference at this power |
| palm_oil_usd | 4 | 75 | 67.7000 | -0.0009 [-0.0020, 0.0003] | -1.9% [-4.3%, +0.7%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 61.7000 | -0.0011 [-0.0029, 0.0008] | -1.6% [-4.2%, +1.2%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 41.9000 | -0.0022 [-0.0056, 0.0011] | -2.6% [-6.5%, +1.2%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 60.3000 | 0.0001 [-0.0010, 0.0011] | +0.4% [-4.3%, +5.1%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 71.0000 | -0.0005 [-0.0016, 0.0011] | -1.2% [-4.4%, +2.9%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 58.7000 | -0.0008 [-0.0021, 0.0012] | -1.6% [-4.0%, +2.2%] | no detectable difference at this power |
| soybean_oil | 8 | 74 | 67.1000 | -0.0006 [-0.0026, 0.0023] | -0.8% [-3.2%, +2.8%] | no detectable difference at this power |
| soybean_oil | 13 | 72 | 40.0000 | -0.0008 [-0.0037, 0.0030] | -0.8% [-3.7%, +3.0%] | no detectable difference at this power |
| all | 1 | 75 | 75.0000 | -0.0001 [-0.0008, 0.0007] | -0.2% [-3.4%, +2.9%] | no detectable difference at this power |
| all | 2 | 75 | 75.0000 | -0.0006 [-0.0013, 0.0001] | -1.8% [-3.6%, +0.4%] | no detectable difference at this power |
| all | 4 | 75 | 75.0000 | -0.0008 [-0.0016, 0.0002] | -1.7% [-3.3%, +0.5%] | no detectable difference at this power |
| all | 8 | 74 | 72.8000 | -0.0009 [-0.0022, 0.0009] | -1.1% [-3.0%, +1.2%] | no detectable difference at this power |
| all | 13 | 72 | 38.8000 | -0.0015 [-0.0037, 0.0010] | -1.6% [-3.9%, +1.1%] | no detectable difference at this power |

#### m2_usdmyr_bnm vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 73.1000 | 0.0000 [-0.0013, 0.0013] | +0.2% [-5.4%, +5.5%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 71.5000 | -0.0006 [-0.0020, 0.0006] | -1.7% [-5.7%, +1.6%] | no detectable difference at this power |
| palm_oil_usd | 4 | 75 | 64.9000 | -0.0006 [-0.0019, 0.0008] | -1.4% [-4.3%, +1.8%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 56.5000 | -0.0007 [-0.0026, 0.0013] | -1.0% [-3.7%, +1.9%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 42.3000 | -0.0026 [-0.0061, 0.0011] | -3.0% [-7.1%, +1.3%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 44.8000 | -0.0001 [-0.0015, 0.0013] | -0.6% [-7.0%, +6.0%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 60.8000 | -0.0005 [-0.0019, 0.0014] | -1.3% [-5.3%, +3.8%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 53.3000 | -0.0008 [-0.0023, 0.0016] | -1.6% [-4.4%, +3.0%] | no detectable difference at this power |
| soybean_oil | 8 | 74 | 55.2000 | -0.0006 [-0.0027, 0.0028] | -0.8% [-3.4%, +3.6%] | no detectable difference at this power |
| soybean_oil | 13 | 72 | 33.4000 | -0.0005 [-0.0036, 0.0041] | -0.5% [-3.6%, +4.1%] | no detectable difference at this power |
| all | 1 | 75 | 71.2000 | -0.0000 [-0.0009, 0.0009] | -0.2% [-4.0%, +4.1%] | no detectable difference at this power |
| all | 2 | 75 | 75.0000 | -0.0005 [-0.0013, 0.0005] | -1.5% [-3.8%, +1.4%] | no detectable difference at this power |
| all | 4 | 75 | 75.0000 | -0.0007 [-0.0016, 0.0006] | -1.5% [-3.3%, +1.2%] | no detectable difference at this power |
| all | 8 | 74 | 61.5000 | -0.0007 [-0.0021, 0.0014] | -0.9% [-2.9%, +1.8%] | no detectable difference at this power |
| all | 13 | 72 | 33.7000 | -0.0015 [-0.0039, 0.0013] | -1.7% [-4.2%, +1.4%] | no detectable difference at this power |

#### m1_chronos2 vs m0_random_walk

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 69.4000 | -0.0003 [-0.0014, 0.0008] | -1.4% [-5.9%, +3.4%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 75.0000 | -0.0001 [-0.0014, 0.0013] | -0.4% [-4.1%, +3.8%] | no detectable difference at this power |
| palm_oil_usd | 4 | 75 | 47.7000 | 0.0005 [-0.0013, 0.0023] | +1.1% [-2.9%, +5.1%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 74.0000 | -0.0008 [-0.0037, 0.0020] | -1.2% [-5.5%, +2.9%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 26.0000 | 0.0000 [-0.0053, 0.0063] | 0.0% [-6.2%, +7.3%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 54.9000 | -0.0002 [-0.0022, 0.0019] | -1.1% [-9.9%, +8.5%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 75.0000 | -0.0010 [-0.0031, 0.0009] | -2.8% [-8.7%, +2.4%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 62.4000 | -0.0001 [-0.0036, 0.0031] | -0.1% [-7.0%, +6.1%] | no detectable difference at this power |
| soybean_oil | 8 | 74 | 32.4000 | 0.0015 [-0.0056, 0.0082] | +1.9% [-6.9%, +10.1%] | no detectable difference at this power |
| soybean_oil | 13 | 72 | 25.1000 | 0.0039 [-0.0065, 0.0125] | +3.7% [-6.3%, +12.0%] | no detectable difference at this power |
| all | 1 | 75 | 42.5000 | -0.0003 [-0.0014, 0.0009] | -1.3% [-6.2%, +3.9%] | no detectable difference at this power |
| all | 2 | 75 | 75.0000 | -0.0006 [-0.0017, 0.0005] | -1.6% [-4.8%, +1.5%] | no detectable difference at this power |
| all | 4 | 75 | 56.2000 | 0.0002 [-0.0018, 0.0019] | +0.5% [-3.7%, +3.8%] | no detectable difference at this power |
| all | 8 | 74 | 37.7000 | 0.0004 [-0.0038, 0.0037] | +0.5% [-5.0%, +5.0%] | no detectable difference at this power |
| all | 13 | 72 | 24.8000 | 0.0019 [-0.0044, 0.0076] | +2.0% [-4.6%, +8.0%] | no detectable difference at this power |

## Calibration comparisons

Coverage of the central 80% and 90% intervals, paired on the same origins: `candidate - baseline` > 0 means the candidate's interval holds the outcome more often. Which is better depends on where each sits against the nominal level, so read it with the per-model coverage CIs above.

### m2_brent vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.77 | 0.79 | 0.013 [-0.053, 0.080] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 75 | 0.89 | 0.89 | 0.000 [-0.040, 0.040] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 75 | 0.76 | 0.76 | 0.000 [-0.040, 0.013] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 75 | 0.85 | 0.87 | 0.013 [-0.027, 0.053] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 75 | 0.80 | 0.79 | -0.013 [-0.040, 0.040] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 75 | 0.87 | 0.88 | 0.013 [-0.027, 0.067] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 74 | 0.81 | 0.81 | 0.000 [-0.041, 0.041] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 74 | 0.86 | 0.88 | 0.014 [0.000, 0.041] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 72 | 0.82 | 0.81 | -0.014 [-0.083, 0.042] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 72 | 0.90 | 0.92 | 0.014 [0.000, 0.042] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 75 | 0.85 | 0.84 | -0.013 [-0.080, 0.040] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.92 | 0.93 | 0.013 [-0.027, 0.067] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.73 | 0.72 | -0.013 [-0.080, 0.053] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 75 | 0.84 | 0.89 | 0.053 [-0.013, 0.133] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 75 | 0.67 | 0.69 | 0.027 [0.000, 0.067] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 75 | 0.79 | 0.81 | 0.027 [0.000, 0.067] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 74 | 0.65 | 0.66 | 0.014 [-0.041, 0.081] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 74 | 0.73 | 0.81 | 0.081 [0.000, 0.176] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 72 | 0.75 | 0.75 | 0.000 [-0.042, 0.042] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 72 | 0.83 | 0.88 | 0.042 [0.000, 0.083] | no detectable difference at this power |
| all | 1 | 80% | 75 | 0.81 | 0.81 | 0.000 [-0.047, 0.047] | no detectable difference at this power |
| all | 1 | 90% | 75 | 0.91 | 0.91 | 0.007 [-0.020, 0.040] | no detectable difference at this power |
| all | 2 | 80% | 75 | 0.75 | 0.74 | -0.007 [-0.053, 0.027] | no detectable difference at this power |
| all | 2 | 90% | 75 | 0.85 | 0.88 | 0.033 [0.000, 0.073] | no detectable difference at this power |
| all | 4 | 80% | 75 | 0.73 | 0.74 | 0.007 [-0.013, 0.033] | no detectable difference at this power |
| all | 4 | 90% | 75 | 0.83 | 0.85 | 0.020 [0.000, 0.047] | no detectable difference at this power |
| all | 8 | 80% | 74 | 0.73 | 0.74 | 0.007 [-0.027, 0.041] | no detectable difference at this power |
| all | 8 | 90% | 74 | 0.80 | 0.84 | 0.047 [0.000, 0.101] | no detectable difference at this power |
| all | 13 | 80% | 72 | 0.78 | 0.78 | -0.007 [-0.049, 0.028] | no detectable difference at this power |
| all | 13 | 90% | 72 | 0.87 | 0.90 | 0.028 [0.007, 0.056] | m2_brent covers more |

### m2_corn vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.77 | 0.77 | 0.000 [-0.080, 0.067] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 75 | 0.89 | 0.87 | -0.027 [-0.067, 0.000] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 75 | 0.76 | 0.76 | 0.000 [-0.040, 0.013] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 75 | 0.85 | 0.87 | 0.013 [0.000, 0.040] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 75 | 0.80 | 0.76 | -0.040 [-0.093, 0.013] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 75 | 0.87 | 0.84 | -0.027 [-0.067, 0.000] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 74 | 0.81 | 0.82 | 0.014 [0.000, 0.041] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 74 | 0.86 | 0.86 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 72 | 0.82 | 0.81 | -0.014 [-0.083, 0.042] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 72 | 0.90 | 0.89 | -0.014 [-0.042, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 75 | 0.85 | 0.83 | -0.027 [-0.080, 0.027] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.92 | 0.91 | -0.013 [-0.040, 0.000] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.73 | 0.72 | -0.013 [-0.040, 0.000] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 75 | 0.84 | 0.83 | -0.013 [-0.067, 0.027] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 75 | 0.67 | 0.67 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 75 | 0.79 | 0.77 | -0.013 [-0.040, 0.000] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 74 | 0.65 | 0.65 | 0.000 [-0.054, 0.068] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 74 | 0.73 | 0.73 | 0.000 [-0.041, 0.041] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 72 | 0.75 | 0.72 | -0.028 [-0.097, 0.028] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 72 | 0.83 | 0.83 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| all | 1 | 80% | 75 | 0.81 | 0.80 | -0.013 [-0.067, 0.033] | no detectable difference at this power |
| all | 1 | 90% | 75 | 0.91 | 0.89 | -0.020 [-0.047, 0.000] | no detectable difference at this power |
| all | 2 | 80% | 75 | 0.75 | 0.74 | -0.007 [-0.033, 0.007] | no detectable difference at this power |
| all | 2 | 90% | 75 | 0.85 | 0.85 | 0.000 [-0.027, 0.027] | no detectable difference at this power |
| all | 4 | 80% | 75 | 0.73 | 0.71 | -0.020 [-0.047, 0.007] | no detectable difference at this power |
| all | 4 | 90% | 75 | 0.83 | 0.81 | -0.020 [-0.047, 0.000] | no detectable difference at this power |
| all | 8 | 80% | 74 | 0.73 | 0.74 | 0.007 [-0.027, 0.041] | no detectable difference at this power |
| all | 8 | 90% | 74 | 0.80 | 0.80 | 0.000 [-0.020, 0.020] | no detectable difference at this power |
| all | 13 | 80% | 72 | 0.78 | 0.76 | -0.021 [-0.069, 0.021] | no detectable difference at this power |
| all | 13 | 90% | 72 | 0.87 | 0.86 | -0.007 [-0.021, 0.000] | no detectable difference at this power |

### m2_inr_usd vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.77 | 0.81 | 0.040 [-0.027, 0.107] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 75 | 0.89 | 0.88 | -0.013 [-0.080, 0.040] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 75 | 0.76 | 0.75 | -0.013 [-0.040, 0.000] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 75 | 0.85 | 0.88 | 0.027 [-0.027, 0.080] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 75 | 0.80 | 0.80 | 0.000 [-0.040, 0.053] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 75 | 0.87 | 0.87 | 0.000 [-0.040, 0.040] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 74 | 0.81 | 0.80 | -0.014 [-0.068, 0.027] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 74 | 0.86 | 0.88 | 0.014 [0.000, 0.041] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 72 | 0.82 | 0.82 | 0.000 [-0.042, 0.042] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 72 | 0.90 | 0.93 | 0.028 [0.000, 0.069] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 75 | 0.85 | 0.87 | 0.013 [-0.027, 0.067] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.92 | 0.92 | 0.000 [-0.040, 0.040] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.73 | 0.69 | -0.040 [-0.093, 0.027] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 75 | 0.84 | 0.89 | 0.053 [0.013, 0.120] | m2_inr_usd covers more |
| soybean_oil | 4 | 80% | 75 | 0.67 | 0.71 | 0.040 [0.000, 0.093] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 75 | 0.79 | 0.80 | 0.013 [-0.027, 0.067] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 74 | 0.65 | 0.66 | 0.014 [-0.041, 0.081] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 74 | 0.73 | 0.80 | 0.068 [0.000, 0.149] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 72 | 0.75 | 0.74 | -0.014 [-0.069, 0.028] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 72 | 0.83 | 0.89 | 0.056 [0.014, 0.111] | m2_inr_usd covers more |
| all | 1 | 80% | 75 | 0.81 | 0.84 | 0.027 [-0.020, 0.073] | no detectable difference at this power |
| all | 1 | 90% | 75 | 0.91 | 0.90 | -0.007 [-0.040, 0.020] | no detectable difference at this power |
| all | 2 | 80% | 75 | 0.75 | 0.72 | -0.027 [-0.053, 0.007] | no detectable difference at this power |
| all | 2 | 90% | 75 | 0.85 | 0.89 | 0.040 [0.007, 0.080] | m2_inr_usd covers more |
| all | 4 | 80% | 75 | 0.73 | 0.75 | 0.020 [-0.007, 0.060] | no detectable difference at this power |
| all | 4 | 90% | 75 | 0.83 | 0.83 | 0.007 [-0.013, 0.040] | no detectable difference at this power |
| all | 8 | 80% | 74 | 0.73 | 0.73 | 0.000 [-0.041, 0.041] | no detectable difference at this power |
| all | 8 | 90% | 74 | 0.80 | 0.84 | 0.041 [0.007, 0.088] | m2_inr_usd covers more |
| all | 13 | 80% | 72 | 0.78 | 0.78 | -0.007 [-0.042, 0.021] | no detectable difference at this power |
| all | 13 | 90% | 72 | 0.87 | 0.91 | 0.042 [0.014, 0.076] | m2_inr_usd covers more |

### m2_nino34 vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.77 | 0.76 | -0.013 [-0.080, 0.053] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 75 | 0.89 | 0.87 | -0.027 [-0.093, 0.027] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 75 | 0.76 | 0.76 | 0.000 [-0.040, 0.040] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 75 | 0.85 | 0.87 | 0.013 [-0.013, 0.067] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 75 | 0.80 | 0.79 | -0.013 [-0.040, 0.040] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 75 | 0.87 | 0.88 | 0.013 [0.000, 0.040] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 74 | 0.81 | 0.78 | -0.027 [-0.081, 0.027] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 74 | 0.86 | 0.88 | 0.014 [0.000, 0.041] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 72 | 0.82 | 0.82 | 0.000 [-0.042, 0.042] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 72 | 0.90 | 0.90 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 75 | 0.85 | 0.79 | -0.067 [-0.147, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.92 | 0.89 | -0.027 [-0.067, 0.000] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.73 | 0.69 | -0.040 [-0.093, 0.013] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 75 | 0.84 | 0.84 | 0.000 [-0.053, 0.053] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 75 | 0.67 | 0.68 | 0.013 [0.000, 0.040] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 75 | 0.79 | 0.79 | 0.000 [-0.040, 0.040] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 74 | 0.65 | 0.66 | 0.014 [-0.041, 0.081] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 74 | 0.73 | 0.76 | 0.027 [-0.041, 0.095] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 72 | 0.75 | 0.72 | -0.028 [-0.083, 0.014] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 72 | 0.83 | 0.88 | 0.042 [0.000, 0.097] | no detectable difference at this power |
| all | 1 | 80% | 75 | 0.81 | 0.77 | -0.040 [-0.093, 0.007] | no detectable difference at this power |
| all | 1 | 90% | 75 | 0.91 | 0.88 | -0.027 [-0.060, 0.007] | no detectable difference at this power |
| all | 2 | 80% | 75 | 0.75 | 0.73 | -0.020 [-0.053, 0.007] | no detectable difference at this power |
| all | 2 | 90% | 75 | 0.85 | 0.85 | 0.007 [-0.020, 0.047] | no detectable difference at this power |
| all | 4 | 80% | 75 | 0.73 | 0.73 | 0.000 [-0.020, 0.027] | no detectable difference at this power |
| all | 4 | 90% | 75 | 0.83 | 0.83 | 0.007 [-0.013, 0.033] | no detectable difference at this power |
| all | 8 | 80% | 74 | 0.73 | 0.72 | -0.007 [-0.041, 0.041] | no detectable difference at this power |
| all | 8 | 90% | 74 | 0.80 | 0.82 | 0.020 [-0.020, 0.068] | no detectable difference at this power |
| all | 13 | 80% | 72 | 0.78 | 0.77 | -0.014 [-0.049, 0.021] | no detectable difference at this power |
| all | 13 | 90% | 72 | 0.87 | 0.89 | 0.021 [0.000, 0.049] | no detectable difference at this power |

### m2_soybeans vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.77 | 0.76 | -0.013 [-0.067, 0.040] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 75 | 0.89 | 0.87 | -0.027 [-0.067, 0.000] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 75 | 0.76 | 0.75 | -0.013 [-0.040, 0.000] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 75 | 0.85 | 0.85 | 0.000 [-0.040, 0.040] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 75 | 0.80 | 0.76 | -0.040 [-0.080, 0.013] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 75 | 0.87 | 0.84 | -0.027 [-0.067, 0.000] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 74 | 0.81 | 0.82 | 0.014 [0.000, 0.041] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 74 | 0.86 | 0.85 | -0.014 [-0.041, 0.000] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 72 | 0.82 | 0.82 | 0.000 [-0.042, 0.042] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 72 | 0.90 | 0.89 | -0.014 [-0.042, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 75 | 0.85 | 0.80 | -0.053 [-0.120, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.92 | 0.91 | -0.013 [-0.040, 0.000] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.73 | 0.71 | -0.027 [-0.067, 0.000] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 75 | 0.84 | 0.84 | 0.000 [-0.053, 0.053] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 75 | 0.67 | 0.65 | -0.013 [-0.040, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 75 | 0.79 | 0.77 | -0.013 [-0.040, 0.000] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 74 | 0.65 | 0.65 | 0.000 [-0.068, 0.068] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 74 | 0.73 | 0.72 | -0.014 [-0.068, 0.027] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 72 | 0.75 | 0.71 | -0.042 [-0.111, 0.014] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 72 | 0.83 | 0.85 | 0.014 [0.000, 0.042] | no detectable difference at this power |
| all | 1 | 80% | 75 | 0.81 | 0.78 | -0.033 [-0.087, 0.007] | no detectable difference at this power |
| all | 1 | 90% | 75 | 0.91 | 0.89 | -0.020 [-0.047, 0.000] | no detectable difference at this power |
| all | 2 | 80% | 75 | 0.75 | 0.73 | -0.020 [-0.053, 0.000] | no detectable difference at this power |
| all | 2 | 90% | 75 | 0.85 | 0.85 | 0.000 [-0.033, 0.033] | no detectable difference at this power |
| all | 4 | 80% | 75 | 0.73 | 0.71 | -0.027 [-0.060, 0.007] | no detectable difference at this power |
| all | 4 | 90% | 75 | 0.83 | 0.81 | -0.020 [-0.053, 0.000] | no detectable difference at this power |
| all | 8 | 80% | 74 | 0.73 | 0.74 | 0.007 [-0.027, 0.047] | no detectable difference at this power |
| all | 8 | 90% | 74 | 0.80 | 0.78 | -0.014 [-0.041, 0.014] | no detectable difference at this power |
| all | 13 | 80% | 72 | 0.78 | 0.76 | -0.021 [-0.062, 0.014] | no detectable difference at this power |
| all | 13 | 90% | 72 | 0.87 | 0.87 | 0.000 [-0.021, 0.021] | no detectable difference at this power |

### m2_usd_index vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.77 | 0.81 | 0.040 [-0.013, 0.093] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 75 | 0.89 | 0.88 | -0.013 [-0.093, 0.027] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 75 | 0.76 | 0.76 | 0.000 [-0.040, 0.040] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 75 | 0.85 | 0.89 | 0.040 [0.000, 0.093] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 75 | 0.80 | 0.79 | -0.013 [-0.053, 0.053] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 75 | 0.87 | 0.88 | 0.013 [-0.027, 0.067] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 74 | 0.81 | 0.78 | -0.027 [-0.081, 0.027] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 74 | 0.86 | 0.88 | 0.014 [0.000, 0.041] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 72 | 0.82 | 0.82 | 0.000 [-0.042, 0.042] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 72 | 0.90 | 0.90 | 0.000 [-0.042, 0.042] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 75 | 0.85 | 0.84 | -0.013 [-0.067, 0.040] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.92 | 0.93 | 0.013 [-0.027, 0.067] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.73 | 0.71 | -0.027 [-0.067, 0.040] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 75 | 0.84 | 0.88 | 0.040 [-0.013, 0.107] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 75 | 0.67 | 0.69 | 0.027 [0.000, 0.067] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 75 | 0.79 | 0.80 | 0.013 [-0.013, 0.067] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 74 | 0.65 | 0.66 | 0.014 [-0.041, 0.081] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 74 | 0.73 | 0.80 | 0.068 [-0.014, 0.149] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 72 | 0.75 | 0.74 | -0.014 [-0.056, 0.028] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 72 | 0.83 | 0.88 | 0.042 [0.000, 0.097] | no detectable difference at this power |
| all | 1 | 80% | 75 | 0.81 | 0.83 | 0.013 [-0.033, 0.060] | no detectable difference at this power |
| all | 1 | 90% | 75 | 0.91 | 0.91 | 0.000 [-0.047, 0.033] | no detectable difference at this power |
| all | 2 | 80% | 75 | 0.75 | 0.73 | -0.013 [-0.040, 0.020] | no detectable difference at this power |
| all | 2 | 90% | 75 | 0.85 | 0.89 | 0.040 [0.007, 0.080] | m2_usd_index covers more |
| all | 4 | 80% | 75 | 0.73 | 0.74 | 0.007 [-0.020, 0.040] | no detectable difference at this power |
| all | 4 | 90% | 75 | 0.83 | 0.84 | 0.013 [0.000, 0.040] | no detectable difference at this power |
| all | 8 | 80% | 74 | 0.73 | 0.72 | -0.007 [-0.041, 0.041] | no detectable difference at this power |
| all | 8 | 90% | 74 | 0.80 | 0.84 | 0.041 [0.000, 0.088] | no detectable difference at this power |
| all | 13 | 80% | 72 | 0.78 | 0.78 | -0.007 [-0.035, 0.021] | no detectable difference at this power |
| all | 13 | 90% | 72 | 0.87 | 0.89 | 0.021 [0.000, 0.049] | no detectable difference at this power |

### m2_usdmyr_bnm vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.77 | 0.83 | 0.053 [-0.013, 0.133] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 75 | 0.89 | 0.91 | 0.013 [-0.053, 0.067] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 75 | 0.76 | 0.77 | 0.013 [0.000, 0.027] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 75 | 0.85 | 0.89 | 0.040 [-0.013, 0.093] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 75 | 0.80 | 0.80 | 0.000 [-0.040, 0.053] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 75 | 0.87 | 0.89 | 0.027 [-0.027, 0.080] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 74 | 0.81 | 0.78 | -0.027 [-0.081, 0.027] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 74 | 0.86 | 0.88 | 0.014 [0.000, 0.041] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 72 | 0.82 | 0.82 | 0.000 [-0.042, 0.042] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 72 | 0.90 | 0.90 | 0.000 [-0.042, 0.042] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 75 | 0.85 | 0.79 | -0.067 [-0.120, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.92 | 0.92 | 0.000 [-0.040, 0.040] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.73 | 0.71 | -0.027 [-0.067, 0.040] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 75 | 0.84 | 0.89 | 0.053 [-0.013, 0.133] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 75 | 0.67 | 0.72 | 0.053 [0.000, 0.133] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 75 | 0.79 | 0.81 | 0.027 [0.000, 0.080] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 74 | 0.65 | 0.66 | 0.014 [-0.041, 0.081] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 74 | 0.73 | 0.82 | 0.095 [0.000, 0.203] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 72 | 0.75 | 0.76 | 0.014 [-0.028, 0.056] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 72 | 0.83 | 0.88 | 0.042 [0.000, 0.097] | no detectable difference at this power |
| all | 1 | 80% | 75 | 0.81 | 0.81 | -0.007 [-0.053, 0.053] | no detectable difference at this power |
| all | 1 | 90% | 75 | 0.91 | 0.91 | 0.007 [-0.033, 0.040] | no detectable difference at this power |
| all | 2 | 80% | 75 | 0.75 | 0.74 | -0.007 [-0.033, 0.020] | no detectable difference at this power |
| all | 2 | 90% | 75 | 0.85 | 0.89 | 0.047 [0.007, 0.093] | m2_usdmyr_bnm covers more |
| all | 4 | 80% | 75 | 0.73 | 0.76 | 0.027 [-0.007, 0.073] | no detectable difference at this power |
| all | 4 | 90% | 75 | 0.83 | 0.85 | 0.027 [0.007, 0.067] | m2_usdmyr_bnm covers more |
| all | 8 | 80% | 74 | 0.73 | 0.72 | -0.007 [-0.041, 0.041] | no detectable difference at this power |
| all | 8 | 90% | 74 | 0.80 | 0.85 | 0.054 [0.007, 0.108] | m2_usdmyr_bnm covers more |
| all | 13 | 80% | 72 | 0.78 | 0.79 | 0.007 [-0.021, 0.035] | no detectable difference at this power |
| all | 13 | 90% | 72 | 0.87 | 0.89 | 0.021 [0.000, 0.049] | no detectable difference at this power |

### m1_chronos2 vs m0_random_walk

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.77 | 0.77 | 0.000 [-0.067, 0.080] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 75 | 0.91 | 0.89 | -0.013 [-0.093, 0.093] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 75 | 0.79 | 0.76 | -0.027 [-0.093, 0.080] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 75 | 0.85 | 0.85 | 0.000 [-0.067, 0.067] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 75 | 0.81 | 0.80 | -0.013 [-0.067, 0.040] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 75 | 0.91 | 0.87 | -0.040 [-0.120, 0.027] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 74 | 0.85 | 0.81 | -0.041 [-0.108, 0.041] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 74 | 0.92 | 0.86 | -0.054 [-0.135, 0.014] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 72 | 0.85 | 0.82 | -0.028 [-0.097, 0.056] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 72 | 0.94 | 0.90 | -0.042 [-0.097, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 75 | 0.77 | 0.85 | 0.080 [0.000, 0.160] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.87 | 0.92 | 0.053 [-0.013, 0.133] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.69 | 0.73 | 0.040 [-0.040, 0.133] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 75 | 0.84 | 0.84 | 0.000 [-0.067, 0.053] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 75 | 0.67 | 0.67 | 0.000 [-0.067, 0.067] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 75 | 0.80 | 0.79 | -0.013 [-0.080, 0.053] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 74 | 0.64 | 0.65 | 0.014 [-0.081, 0.095] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 74 | 0.78 | 0.73 | -0.054 [-0.135, 0.000] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 72 | 0.64 | 0.75 | 0.111 [0.014, 0.222] | m1_chronos2 covers more |
| soybean_oil | 13 | 90% | 72 | 0.76 | 0.83 | 0.069 [-0.042, 0.181] | no detectable difference at this power |
| all | 1 | 80% | 75 | 0.77 | 0.81 | 0.040 [-0.020, 0.100] | no detectable difference at this power |
| all | 1 | 90% | 75 | 0.89 | 0.91 | 0.020 [-0.027, 0.087] | no detectable difference at this power |
| all | 2 | 80% | 75 | 0.74 | 0.75 | 0.007 [-0.040, 0.073] | no detectable difference at this power |
| all | 2 | 90% | 75 | 0.85 | 0.85 | 0.000 [-0.047, 0.040] | no detectable difference at this power |
| all | 4 | 80% | 75 | 0.74 | 0.73 | -0.007 [-0.053, 0.033] | no detectable difference at this power |
| all | 4 | 90% | 75 | 0.85 | 0.83 | -0.027 [-0.080, 0.020] | no detectable difference at this power |
| all | 8 | 80% | 74 | 0.74 | 0.73 | -0.014 [-0.068, 0.034] | no detectable difference at this power |
| all | 8 | 90% | 74 | 0.85 | 0.80 | -0.054 [-0.101, -0.020] | m1_chronos2 covers less |
| all | 13 | 80% | 72 | 0.74 | 0.78 | 0.042 [-0.028, 0.125] | no detectable difference at this power |
| all | 13 | 90% | 72 | 0.85 | 0.87 | 0.014 [-0.056, 0.076] | no detectable difference at this power |

## By regime

Mean CRPS by window, with origins assigned by their date (at long horizons an origin near a boundary resolves in the next window). `origins` gives the first and last origin each row covers; windows are cut at the bounds of the test period, so a window's name can span more years than its rows. The post-release windows are the only ones where Chronos-2's pretraining cannot have seen the outcomes; they are small, so read them as a check, not a verdict.

| series_id | horizon | model | window | origins | n | CRPS [95% CI] |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0397 [0.0307, 0.0540] |
| palm_oil_usd | 1 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0396 [0.0317, 0.0523] |
| palm_oil_usd | 1 | m2_brent | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0386 [0.0313, 0.0511] |
| palm_oil_usd | 1 | m2_corn | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0381 [0.0309, 0.0506] |
| palm_oil_usd | 1 | m2_inr_usd | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0393 [0.0320, 0.0518] |
| palm_oil_usd | 1 | m2_nino34 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0387 [0.0303, 0.0524] |
| palm_oil_usd | 1 | m2_soybeans | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0383 [0.0311, 0.0510] |
| palm_oil_usd | 1 | m2_usd_index | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0406 [0.0334, 0.0536] |
| palm_oil_usd | 1 | m2_usdmyr_bnm | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0398 [0.0327, 0.0522] |
| palm_oil_usd | 2 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0544 [0.0373, 0.0801] |
| palm_oil_usd | 2 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0547 [0.0393, 0.0788] |
| palm_oil_usd | 2 | m2_brent | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0555 [0.0398, 0.0801] |
| palm_oil_usd | 2 | m2_corn | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0545 [0.0393, 0.0786] |
| palm_oil_usd | 2 | m2_inr_usd | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0549 [0.0395, 0.0790] |
| palm_oil_usd | 2 | m2_nino34 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0544 [0.0388, 0.0783] |
| palm_oil_usd | 2 | m2_soybeans | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0549 [0.0397, 0.0789] |
| palm_oil_usd | 2 | m2_usd_index | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0562 [0.0408, 0.0801] |
| palm_oil_usd | 2 | m2_usdmyr_bnm | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0557 [0.0404, 0.0796] |
| palm_oil_usd | 4 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0688 [0.0495, 0.1032] |
| palm_oil_usd | 4 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0709 [0.0518, 0.1061] |
| palm_oil_usd | 4 | m2_brent | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0716 [0.0519, 0.1077] |
| palm_oil_usd | 4 | m2_corn | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0698 [0.0511, 0.1044] |
| palm_oil_usd | 4 | m2_inr_usd | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0712 [0.0514, 0.1062] |
| palm_oil_usd | 4 | m2_nino34 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0704 [0.0503, 0.1051] |
| palm_oil_usd | 4 | m2_soybeans | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0712 [0.0522, 0.1060] |
| palm_oil_usd | 4 | m2_usd_index | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0728 [0.0529, 0.1079] |
| palm_oil_usd | 4 | m2_usdmyr_bnm | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0724 [0.0518, 0.1077] |
| palm_oil_usd | 8 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1016 [0.0714, 0.1649] |
| palm_oil_usd | 8 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1059 [0.0766, 0.1673] |
| palm_oil_usd | 8 | m2_brent | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1064 [0.0765, 0.1672] |
| palm_oil_usd | 8 | m2_corn | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1042 [0.0758, 0.1639] |
| palm_oil_usd | 8 | m2_inr_usd | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1074 [0.0770, 0.1696] |
| palm_oil_usd | 8 | m2_nino34 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1071 [0.0782, 0.1668] |
| palm_oil_usd | 8 | m2_soybeans | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1060 [0.0773, 0.1661] |
| palm_oil_usd | 8 | m2_usd_index | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1091 [0.0788, 0.1712] |
| palm_oil_usd | 8 | m2_usdmyr_bnm | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1082 [0.0779, 0.1689] |
| palm_oil_usd | 13 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1346 [0.0838, 0.2217] |
| palm_oil_usd | 13 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1345 [0.0900, 0.2092] |
| palm_oil_usd | 13 | m2_brent | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1371 [0.0923, 0.2108] |
| palm_oil_usd | 13 | m2_corn | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1355 [0.0910, 0.2093] |
| palm_oil_usd | 13 | m2_inr_usd | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1401 [0.0939, 0.2173] |
| palm_oil_usd | 13 | m2_nino34 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1400 [0.0953, 0.2131] |
| palm_oil_usd | 13 | m2_soybeans | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1366 [0.0919, 0.2109] |
| palm_oil_usd | 13 | m2_usd_index | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1403 [0.0939, 0.2172] |
| palm_oil_usd | 13 | m2_usdmyr_bnm | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1409 [0.0947, 0.2169] |
| soybean_oil | 1 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0307 [0.0235, 0.0375] |
| soybean_oil | 1 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0297 [0.0255, 0.0347] |
| soybean_oil | 1 | m2_brent | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0322 [0.0262, 0.0413] |
| soybean_oil | 1 | m2_corn | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0302 [0.0257, 0.0362] |
| soybean_oil | 1 | m2_inr_usd | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0302 [0.0245, 0.0373] |
| soybean_oil | 1 | m2_nino34 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0302 [0.0244, 0.0372] |
| soybean_oil | 1 | m2_soybeans | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0311 [0.0263, 0.0377] |
| soybean_oil | 1 | m2_usd_index | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0299 [0.0243, 0.0370] |
| soybean_oil | 1 | m2_usdmyr_bnm | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0305 [0.0248, 0.0383] |
| soybean_oil | 2 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0505 [0.0360, 0.0635] |
| soybean_oil | 2 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0523 [0.0380, 0.0664] |
| soybean_oil | 2 | m2_brent | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0547 [0.0384, 0.0729] |
| soybean_oil | 2 | m2_corn | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0528 [0.0379, 0.0681] |
| soybean_oil | 2 | m2_inr_usd | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0543 [0.0376, 0.0703] |
| soybean_oil | 2 | m2_nino34 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0529 [0.0375, 0.0683] |
| soybean_oil | 2 | m2_soybeans | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0538 [0.0380, 0.0698] |
| soybean_oil | 2 | m2_usd_index | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0541 [0.0373, 0.0701] |
| soybean_oil | 2 | m2_usdmyr_bnm | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0545 [0.0382, 0.0706] |
| soybean_oil | 4 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0627 [0.0449, 0.0804] |
| soybean_oil | 4 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0635 [0.0515, 0.0754] |
| soybean_oil | 4 | m2_brent | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0660 [0.0516, 0.0811] |
| soybean_oil | 4 | m2_corn | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0643 [0.0514, 0.0777] |
| soybean_oil | 4 | m2_inr_usd | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0645 [0.0491, 0.0782] |
| soybean_oil | 4 | m2_nino34 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0635 [0.0492, 0.0772] |
| soybean_oil | 4 | m2_soybeans | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0662 [0.0526, 0.0796] |
| soybean_oil | 4 | m2_usd_index | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0641 [0.0484, 0.0781] |
| soybean_oil | 4 | m2_usdmyr_bnm | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0646 [0.0491, 0.0786] |
| soybean_oil | 8 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1034 [0.0630, 0.1396] |
| soybean_oil | 8 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1013 [0.0709, 0.1240] |
| soybean_oil | 8 | m2_brent | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1050 [0.0731, 0.1291] |
| soybean_oil | 8 | m2_corn | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1013 [0.0706, 0.1245] |
| soybean_oil | 8 | m2_inr_usd | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1030 [0.0698, 0.1270] |
| soybean_oil | 8 | m2_nino34 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1010 [0.0698, 0.1248] |
| soybean_oil | 8 | m2_soybeans | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1050 [0.0737, 0.1281] |
| soybean_oil | 8 | m2_usd_index | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1023 [0.0687, 0.1259] |
| soybean_oil | 8 | m2_usdmyr_bnm | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1028 [0.0704, 0.1263] |
| soybean_oil | 13 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1322 [0.0793, 0.1677] |
| soybean_oil | 13 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1267 [0.0741, 0.1566] |
| soybean_oil | 13 | m2_brent | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1318 [0.0773, 0.1621] |
| soybean_oil | 13 | m2_corn | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1269 [0.0731, 0.1577] |
| soybean_oil | 13 | m2_inr_usd | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1280 [0.0758, 0.1578] |
| soybean_oil | 13 | m2_nino34 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1262 [0.0734, 0.1570] |
| soybean_oil | 13 | m2_soybeans | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1316 [0.0761, 0.1624] |
| soybean_oil | 13 | m2_usd_index | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1280 [0.0755, 0.1575] |
| soybean_oil | 13 | m2_usdmyr_bnm | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1286 [0.0776, 0.1574] |
| palm_oil_usd | 1 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0147 [0.0122, 0.0172] |
| palm_oil_usd | 1 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0152 [0.0126, 0.0174] |
| palm_oil_usd | 1 | m2_brent | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0149 [0.0124, 0.0172] |
| palm_oil_usd | 1 | m2_corn | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0149 [0.0122, 0.0172] |
| palm_oil_usd | 1 | m2_inr_usd | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0154 [0.0128, 0.0177] |
| palm_oil_usd | 1 | m2_nino34 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0157 [0.0131, 0.0179] |
| palm_oil_usd | 1 | m2_soybeans | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0151 [0.0124, 0.0175] |
| palm_oil_usd | 1 | m2_usd_index | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0150 [0.0124, 0.0174] |
| palm_oil_usd | 1 | m2_usdmyr_bnm | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0151 [0.0124, 0.0178] |
| palm_oil_usd | 2 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0236 [0.0191, 0.0294] |
| palm_oil_usd | 2 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0236 [0.0189, 0.0290] |
| palm_oil_usd | 2 | m2_brent | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0238 [0.0190, 0.0296] |
| palm_oil_usd | 2 | m2_corn | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0240 [0.0192, 0.0300] |
| palm_oil_usd | 2 | m2_inr_usd | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0242 [0.0194, 0.0304] |
| palm_oil_usd | 2 | m2_nino34 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0246 [0.0199, 0.0302] |
| palm_oil_usd | 2 | m2_soybeans | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0240 [0.0192, 0.0299] |
| palm_oil_usd | 2 | m2_usd_index | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0241 [0.0194, 0.0302] |
| palm_oil_usd | 2 | m2_usdmyr_bnm | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0240 [0.0192, 0.0303] |
| palm_oil_usd | 4 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0333 [0.0276, 0.0417] |
| palm_oil_usd | 4 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0315 [0.0259, 0.0394] |
| palm_oil_usd | 4 | m2_brent | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0308 [0.0253, 0.0386] |
| palm_oil_usd | 4 | m2_corn | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0312 [0.0256, 0.0394] |
| palm_oil_usd | 4 | m2_inr_usd | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0319 [0.0263, 0.0400] |
| palm_oil_usd | 4 | m2_nino34 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0315 [0.0257, 0.0395] |
| palm_oil_usd | 4 | m2_soybeans | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0313 [0.0257, 0.0395] |
| palm_oil_usd | 4 | m2_usd_index | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0318 [0.0261, 0.0401] |
| palm_oil_usd | 4 | m2_usdmyr_bnm | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0316 [0.0262, 0.0393] |
| palm_oil_usd | 8 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0499 [0.0424, 0.0602] |
| palm_oil_usd | 8 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0488 [0.0411, 0.0592] |
| palm_oil_usd | 8 | m2_brent | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0475 [0.0393, 0.0582] |
| palm_oil_usd | 8 | m2_corn | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0479 [0.0396, 0.0591] |
| palm_oil_usd | 8 | m2_inr_usd | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0490 [0.0406, 0.0601] |
| palm_oil_usd | 8 | m2_nino34 | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0486 [0.0402, 0.0596] |
| palm_oil_usd | 8 | m2_soybeans | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0480 [0.0399, 0.0589] |
| palm_oil_usd | 8 | m2_usd_index | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0487 [0.0403, 0.0598] |
| palm_oil_usd | 8 | m2_usdmyr_bnm | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0487 [0.0403, 0.0595] |
| palm_oil_usd | 13 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0589 [0.0504, 0.0692] |
| palm_oil_usd | 13 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0589 [0.0501, 0.0698] |
| palm_oil_usd | 13 | m2_brent | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0577 [0.0491, 0.0683] |
| palm_oil_usd | 13 | m2_corn | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0580 [0.0489, 0.0695] |
| palm_oil_usd | 13 | m2_inr_usd | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0589 [0.0501, 0.0700] |
| palm_oil_usd | 13 | m2_nino34 | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0583 [0.0497, 0.0689] |
| palm_oil_usd | 13 | m2_soybeans | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0577 [0.0490, 0.0686] |
| palm_oil_usd | 13 | m2_usd_index | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0591 [0.0508, 0.0694] |
| palm_oil_usd | 13 | m2_usdmyr_bnm | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0593 [0.0506, 0.0700] |
| soybean_oil | 1 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0173 [0.0140, 0.0217] |
| soybean_oil | 1 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0182 [0.0144, 0.0235] |
| soybean_oil | 1 | m2_brent | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0182 [0.0146, 0.0234] |
| soybean_oil | 1 | m2_corn | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0177 [0.0140, 0.0228] |
| soybean_oil | 1 | m2_inr_usd | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0182 [0.0147, 0.0231] |
| soybean_oil | 1 | m2_nino34 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0183 [0.0144, 0.0233] |
| soybean_oil | 1 | m2_soybeans | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0180 [0.0143, 0.0232] |
| soybean_oil | 1 | m2_usd_index | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0180 [0.0145, 0.0230] |
| soybean_oil | 1 | m2_usdmyr_bnm | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0180 [0.0144, 0.0227] |
| soybean_oil | 2 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0275 [0.0229, 0.0340] |
| soybean_oil | 2 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0281 [0.0229, 0.0353] |
| soybean_oil | 2 | m2_brent | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0280 [0.0226, 0.0355] |
| soybean_oil | 2 | m2_corn | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0278 [0.0220, 0.0355] |
| soybean_oil | 2 | m2_inr_usd | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0279 [0.0231, 0.0345] |
| soybean_oil | 2 | m2_nino34 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0274 [0.0225, 0.0344] |
| soybean_oil | 2 | m2_soybeans | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0280 [0.0225, 0.0353] |
| soybean_oil | 2 | m2_usd_index | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0279 [0.0227, 0.0348] |
| soybean_oil | 2 | m2_usdmyr_bnm | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0277 [0.0225, 0.0346] |
| soybean_oil | 4 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0461 [0.0377, 0.0565] |
| soybean_oil | 4 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0458 [0.0367, 0.0574] |
| soybean_oil | 4 | m2_brent | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0461 [0.0372, 0.0574] |
| soybean_oil | 4 | m2_corn | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0458 [0.0366, 0.0576] |
| soybean_oil | 4 | m2_inr_usd | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0465 [0.0378, 0.0575] |
| soybean_oil | 4 | m2_nino34 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0461 [0.0372, 0.0576] |
| soybean_oil | 4 | m2_soybeans | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0462 [0.0371, 0.0580] |
| soybean_oil | 4 | m2_usd_index | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0467 [0.0380, 0.0579] |
| soybean_oil | 4 | m2_usdmyr_bnm | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0464 [0.0377, 0.0577] |
| soybean_oil | 8 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0698 [0.0535, 0.0893] |
| soybean_oil | 8 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0686 [0.0528, 0.0879] |
| soybean_oil | 8 | m2_brent | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0682 [0.0533, 0.0862] |
| soybean_oil | 8 | m2_corn | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0678 [0.0526, 0.0856] |
| soybean_oil | 8 | m2_inr_usd | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0694 [0.0536, 0.0881] |
| soybean_oil | 8 | m2_nino34 | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0685 [0.0530, 0.0875] |
| soybean_oil | 8 | m2_soybeans | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0687 [0.0532, 0.0870] |
| soybean_oil | 8 | m2_usd_index | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0691 [0.0540, 0.0872] |
| soybean_oil | 8 | m2_usdmyr_bnm | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0688 [0.0537, 0.0870] |
| soybean_oil | 13 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0881 [0.0629, 0.1166] |
| soybean_oil | 13 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0852 [0.0609, 0.1147] |
| soybean_oil | 13 | m2_brent | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0852 [0.0611, 0.1135] |
| soybean_oil | 13 | m2_corn | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0835 [0.0598, 0.1119] |
| soybean_oil | 13 | m2_inr_usd | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0866 [0.0621, 0.1159] |
| soybean_oil | 13 | m2_nino34 | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0856 [0.0613, 0.1158] |
| soybean_oil | 13 | m2_soybeans | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0855 [0.0610, 0.1142] |
| soybean_oil | 13 | m2_usd_index | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0857 [0.0622, 0.1138] |
| soybean_oil | 13 | m2_usdmyr_bnm | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0849 [0.0614, 0.1132] |
| palm_oil_usd | 1 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0138 [0.0112, 0.0153] |
| palm_oil_usd | 1 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0141 [0.0100, 0.0155] |
| palm_oil_usd | 1 | m2_brent | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0133 [0.0102, 0.0146] |
| palm_oil_usd | 1 | m2_corn | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0133 [0.0098, 0.0156] |
| palm_oil_usd | 1 | m2_inr_usd | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0139 [0.0109, 0.0156] |
| palm_oil_usd | 1 | m2_nino34 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0149 [0.0118, 0.0162] |
| palm_oil_usd | 1 | m2_soybeans | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0136 [0.0100, 0.0154] |
| palm_oil_usd | 1 | m2_usd_index | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0128 [0.0095, 0.0155] |
| palm_oil_usd | 1 | m2_usdmyr_bnm | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0128 [0.0095, 0.0153] |
| palm_oil_usd | 2 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0189 [0.0139, 0.0250] |
| palm_oil_usd | 2 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0192 [0.0122, 0.0262] |
| palm_oil_usd | 2 | m2_brent | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0185 [0.0124, 0.0261] |
| palm_oil_usd | 2 | m2_corn | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0186 [0.0120, 0.0269] |
| palm_oil_usd | 2 | m2_inr_usd | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0189 [0.0127, 0.0265] |
| palm_oil_usd | 2 | m2_nino34 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0198 [0.0137, 0.0270] |
| palm_oil_usd | 2 | m2_soybeans | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0188 [0.0122, 0.0266] |
| palm_oil_usd | 2 | m2_usd_index | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0179 [0.0115, 0.0265] |
| palm_oil_usd | 2 | m2_usdmyr_bnm | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0179 [0.0115, 0.0264] |
| palm_oil_usd | 4 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0254 [0.0198, 0.0336] |
| palm_oil_usd | 4 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0250 [0.0167, 0.0355] |
| palm_oil_usd | 4 | m2_brent | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0243 [0.0168, 0.0368] |
| palm_oil_usd | 4 | m2_corn | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0246 [0.0166, 0.0377] |
| palm_oil_usd | 4 | m2_inr_usd | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0243 [0.0169, 0.0361] |
| palm_oil_usd | 4 | m2_nino34 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0242 [0.0167, 0.0363] |
| palm_oil_usd | 4 | m2_soybeans | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0247 [0.0166, 0.0373] |
| palm_oil_usd | 4 | m2_usd_index | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0240 [0.0163, 0.0373] |
| palm_oil_usd | 4 | m2_usdmyr_bnm | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0241 [0.0165, 0.0372] |
| palm_oil_usd | 8 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0412 [0.0299, 0.0597] |
| palm_oil_usd | 8 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0431 [0.0248, 0.0693] |
| palm_oil_usd | 8 | m2_brent | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0418 [0.0256, 0.0690] |
| palm_oil_usd | 8 | m2_corn | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0424 [0.0249, 0.0713] |
| palm_oil_usd | 8 | m2_inr_usd | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0410 [0.0249, 0.0671] |
| palm_oil_usd | 8 | m2_nino34 | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0410 [0.0249, 0.0684] |
| palm_oil_usd | 8 | m2_soybeans | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0422 [0.0251, 0.0698] |
| palm_oil_usd | 8 | m2_usd_index | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0410 [0.0243, 0.0690] |
| palm_oil_usd | 8 | m2_usdmyr_bnm | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0409 [0.0245, 0.0686] |
| palm_oil_usd | 13 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0493 [0.0383, 0.0698] |
| palm_oil_usd | 13 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0520 [0.0304, 0.0884] |
| palm_oil_usd | 13 | m2_brent | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0517 [0.0350, 0.0834] |
| palm_oil_usd | 13 | m2_corn | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0524 [0.0326, 0.0881] |
| palm_oil_usd | 13 | m2_inr_usd | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0497 [0.0333, 0.0805] |
| palm_oil_usd | 13 | m2_nino34 | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0502 [0.0344, 0.0804] |
| palm_oil_usd | 13 | m2_soybeans | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0512 [0.0322, 0.0853] |
| palm_oil_usd | 13 | m2_usd_index | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0500 [0.0340, 0.0800] |
| palm_oil_usd | 13 | m2_usdmyr_bnm | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0500 [0.0341, 0.0797] |
| soybean_oil | 1 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0149 [0.0127, 0.0195] |
| soybean_oil | 1 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0173 [0.0144, 0.0233] |
| soybean_oil | 1 | m2_brent | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0185 [0.0145, 0.0261] |
| soybean_oil | 1 | m2_corn | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0192 [0.0146, 0.0276] |
| soybean_oil | 1 | m2_inr_usd | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0172 [0.0139, 0.0235] |
| soybean_oil | 1 | m2_nino34 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0176 [0.0136, 0.0247] |
| soybean_oil | 1 | m2_soybeans | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0180 [0.0140, 0.0257] |
| soybean_oil | 1 | m2_usd_index | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0175 [0.0140, 0.0248] |
| soybean_oil | 1 | m2_usdmyr_bnm | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0183 [0.0143, 0.0264] |
| soybean_oil | 2 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0246 [0.0187, 0.0366] |
| soybean_oil | 2 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0267 [0.0199, 0.0409] |
| soybean_oil | 2 | m2_brent | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0273 [0.0196, 0.0431] |
| soybean_oil | 2 | m2_corn | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0284 [0.0198, 0.0458] |
| soybean_oil | 2 | m2_inr_usd | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0263 [0.0193, 0.0401] |
| soybean_oil | 2 | m2_nino34 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0257 [0.0181, 0.0413] |
| soybean_oil | 2 | m2_soybeans | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0278 [0.0200, 0.0443] |
| soybean_oil | 2 | m2_usd_index | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0274 [0.0199, 0.0426] |
| soybean_oil | 2 | m2_usdmyr_bnm | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0277 [0.0200, 0.0426] |
| soybean_oil | 4 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0544 [0.0392, 0.0778] |
| soybean_oil | 4 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0562 [0.0406, 0.0824] |
| soybean_oil | 4 | m2_brent | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0569 [0.0439, 0.0795] |
| soybean_oil | 4 | m2_corn | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0590 [0.0462, 0.0831] |
| soybean_oil | 4 | m2_inr_usd | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0564 [0.0415, 0.0805] |
| soybean_oil | 4 | m2_nino34 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0566 [0.0419, 0.0798] |
| soybean_oil | 4 | m2_soybeans | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0584 [0.0439, 0.0837] |
| soybean_oil | 4 | m2_usd_index | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0572 [0.0429, 0.0810] |
| soybean_oil | 4 | m2_usdmyr_bnm | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0578 [0.0428, 0.0828] |
| soybean_oil | 8 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0882 [0.0600, 0.1375] |
| soybean_oil | 8 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0905 [0.0676, 0.1350] |
| soybean_oil | 8 | m2_brent | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0861 [0.0658, 0.1238] |
| soybean_oil | 8 | m2_corn | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0903 [0.0704, 0.1294] |
| soybean_oil | 8 | m2_inr_usd | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0883 [0.0643, 0.1324] |
| soybean_oil | 8 | m2_nino34 | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0860 [0.0646, 0.1266] |
| soybean_oil | 8 | m2_soybeans | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0897 [0.0677, 0.1323] |
| soybean_oil | 8 | m2_usd_index | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0866 [0.0649, 0.1283] |
| soybean_oil | 8 | m2_usdmyr_bnm | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0873 [0.0651, 0.1295] |
| soybean_oil | 13 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1109 [0.0646, 0.1926] |
| soybean_oil | 13 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1173 [0.0620, 0.2094] |
| soybean_oil | 13 | m2_brent | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1122 [0.0599, 0.1959] |
| soybean_oil | 13 | m2_corn | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1158 [0.0609, 0.2032] |
| soybean_oil | 13 | m2_inr_usd | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1182 [0.0667, 0.2084] |
| soybean_oil | 13 | m2_nino34 | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1134 [0.0613, 0.1991] |
| soybean_oil | 13 | m2_soybeans | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1146 [0.0617, 0.2025] |
| soybean_oil | 13 | m2_usd_index | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1142 [0.0646, 0.2003] |
| soybean_oil | 13 | m2_usdmyr_bnm | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1147 [0.0642, 0.2013] |
| palm_oil_usd | 1 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0137 [0.0112, 0.0152] |
| palm_oil_usd | 1 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0133 [0.0096, 0.0140] |
| palm_oil_usd | 1 | m2_brent | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0131 [0.0098, 0.0140] |
| palm_oil_usd | 1 | m2_corn | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0130 [0.0094, 0.0147] |
| palm_oil_usd | 1 | m2_inr_usd | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0137 [0.0106, 0.0149] |
| palm_oil_usd | 1 | m2_nino34 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0148 [0.0114, 0.0156] |
| palm_oil_usd | 1 | m2_soybeans | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0132 [0.0095, 0.0143] |
| palm_oil_usd | 1 | m2_usd_index | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0126 [0.0091, 0.0154] |
| palm_oil_usd | 1 | m2_usdmyr_bnm | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0126 [0.0091, 0.0152] |
| palm_oil_usd | 2 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0177 [0.0138, 0.0231] |
| palm_oil_usd | 2 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0170 [0.0121, 0.0232] |
| palm_oil_usd | 2 | m2_brent | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0172 [0.0121, 0.0248] |
| palm_oil_usd | 2 | m2_corn | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0171 [0.0119, 0.0254] |
| palm_oil_usd | 2 | m2_inr_usd | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0176 [0.0126, 0.0250] |
| palm_oil_usd | 2 | m2_nino34 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0187 [0.0137, 0.0257] |
| palm_oil_usd | 2 | m2_soybeans | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0172 [0.0120, 0.0248] |
| palm_oil_usd | 2 | m2_usd_index | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0167 [0.0112, 0.0257] |
| palm_oil_usd | 2 | m2_usdmyr_bnm | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0167 [0.0113, 0.0256] |
| palm_oil_usd | 4 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0251 [0.0197, 0.0346] |
| palm_oil_usd | 4 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0239 [0.0167, 0.0368] |
| palm_oil_usd | 4 | m2_brent | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0240 [0.0167, 0.0381] |
| palm_oil_usd | 4 | m2_corn | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0244 [0.0164, 0.0391] |
| palm_oil_usd | 4 | m2_inr_usd | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0240 [0.0166, 0.0373] |
| palm_oil_usd | 4 | m2_nino34 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0241 [0.0167, 0.0374] |
| palm_oil_usd | 4 | m2_soybeans | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0243 [0.0165, 0.0387] |
| palm_oil_usd | 4 | m2_usd_index | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0238 [0.0160, 0.0385] |
| palm_oil_usd | 4 | m2_usdmyr_bnm | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0239 [0.0162, 0.0385] |
| palm_oil_usd | 8 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0412 [0.0296, 0.0615] |
| palm_oil_usd | 8 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0419 [0.0243, 0.0728] |
| palm_oil_usd | 8 | m2_brent | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0417 [0.0252, 0.0726] |
| palm_oil_usd | 8 | m2_corn | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0424 [0.0244, 0.0755] |
| palm_oil_usd | 8 | m2_inr_usd | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0409 [0.0244, 0.0708] |
| palm_oil_usd | 8 | m2_nino34 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0414 [0.0242, 0.0718] |
| palm_oil_usd | 8 | m2_soybeans | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0420 [0.0246, 0.0739] |
| palm_oil_usd | 8 | m2_usd_index | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0410 [0.0238, 0.0726] |
| palm_oil_usd | 8 | m2_usdmyr_bnm | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0410 [0.0240, 0.0723] |
| palm_oil_usd | 13 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0508 [0.0380, 0.0681] |
| palm_oil_usd | 13 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0546 [0.0297, 0.0881] |
| palm_oil_usd | 13 | m2_brent | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0546 [0.0338, 0.0836] |
| palm_oil_usd | 13 | m2_corn | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0556 [0.0311, 0.0899] |
| palm_oil_usd | 13 | m2_inr_usd | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0524 [0.0324, 0.0805] |
| palm_oil_usd | 13 | m2_nino34 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0530 [0.0329, 0.0815] |
| palm_oil_usd | 13 | m2_soybeans | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0543 [0.0309, 0.0868] |
| palm_oil_usd | 13 | m2_usd_index | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0529 [0.0329, 0.0811] |
| palm_oil_usd | 13 | m2_usdmyr_bnm | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0529 [0.0332, 0.0808] |
| soybean_oil | 1 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0149 [0.0136, 0.0198] |
| soybean_oil | 1 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0175 [0.0164, 0.0236] |
| soybean_oil | 1 | m2_brent | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0189 [0.0166, 0.0263] |
| soybean_oil | 1 | m2_corn | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0197 [0.0173, 0.0278] |
| soybean_oil | 1 | m2_inr_usd | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0174 [0.0153, 0.0242] |
| soybean_oil | 1 | m2_nino34 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0180 [0.0156, 0.0255] |
| soybean_oil | 1 | m2_soybeans | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0184 [0.0163, 0.0262] |
| soybean_oil | 1 | m2_usd_index | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0179 [0.0160, 0.0251] |
| soybean_oil | 1 | m2_usdmyr_bnm | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0188 [0.0169, 0.0270] |
| soybean_oil | 2 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0250 [0.0212, 0.0360] |
| soybean_oil | 2 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0274 [0.0238, 0.0408] |
| soybean_oil | 2 | m2_brent | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0281 [0.0233, 0.0439] |
| soybean_oil | 2 | m2_corn | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0295 [0.0240, 0.0474] |
| soybean_oil | 2 | m2_inr_usd | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0269 [0.0224, 0.0399] |
| soybean_oil | 2 | m2_nino34 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0266 [0.0214, 0.0413] |
| soybean_oil | 2 | m2_soybeans | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0288 [0.0241, 0.0448] |
| soybean_oil | 2 | m2_usd_index | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0283 [0.0238, 0.0427] |
| soybean_oil | 2 | m2_usdmyr_bnm | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0286 [0.0243, 0.0422] |
| soybean_oil | 4 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0575 [0.0369, 0.0790] |
| soybean_oil | 4 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0598 [0.0381, 0.0832] |
| soybean_oil | 4 | m2_brent | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0606 [0.0410, 0.0797] |
| soybean_oil | 4 | m2_corn | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0630 [0.0437, 0.0833] |
| soybean_oil | 4 | m2_inr_usd | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0600 [0.0386, 0.0814] |
| soybean_oil | 4 | m2_nino34 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0602 [0.0391, 0.0802] |
| soybean_oil | 4 | m2_soybeans | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0623 [0.0411, 0.0839] |
| soybean_oil | 4 | m2_usd_index | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0609 [0.0400, 0.0812] |
| soybean_oil | 4 | m2_usdmyr_bnm | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0615 [0.0397, 0.0829] |
| soybean_oil | 8 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0894 [0.0574, 0.1403] |
| soybean_oil | 8 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0912 [0.0658, 0.1377] |
| soybean_oil | 8 | m2_brent | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0867 [0.0649, 0.1261] |
| soybean_oil | 8 | m2_corn | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0915 [0.0702, 0.1312] |
| soybean_oil | 8 | m2_inr_usd | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0894 [0.0639, 0.1344] |
| soybean_oil | 8 | m2_nino34 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0872 [0.0635, 0.1276] |
| soybean_oil | 8 | m2_soybeans | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0906 [0.0665, 0.1342] |
| soybean_oil | 8 | m2_usd_index | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0875 [0.0636, 0.1304] |
| soybean_oil | 8 | m2_usdmyr_bnm | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0881 [0.0640, 0.1315] |
| soybean_oil | 13 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1194 [0.0616, 0.1970] |
| soybean_oil | 13 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1271 [0.0607, 0.2143] |
| soybean_oil | 13 | m2_brent | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1213 [0.0590, 0.2005] |
| soybean_oil | 13 | m2_corn | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1253 [0.0608, 0.2075] |
| soybean_oil | 13 | m2_inr_usd | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1276 [0.0638, 0.2113] |
| soybean_oil | 13 | m2_nino34 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1222 [0.0594, 0.2036] |
| soybean_oil | 13 | m2_soybeans | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1240 [0.0606, 0.2069] |
| soybean_oil | 13 | m2_usd_index | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1233 [0.0620, 0.2032] |
| soybean_oil | 13 | m2_usdmyr_bnm | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1238 [0.0619, 0.2055] |

