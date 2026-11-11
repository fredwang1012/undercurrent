# Evaluation: shortlist_bps (test period: origins from 2021-01-01)

This report covers the test period: origins from 2021-01-01. Every table, ranking, interval and figure below uses these origins only. The split is by origin date, so at h = 8 and 13 the outcomes of the last 2020 origins are prices from early 2021.

Models: m0_random_walk, m1_chronos2, m2_chronos2_shortlist, m3_driver, m4_bps, m5_linear_pool. Horizons (weeks): 1, 2, 4, 8, 13. Scored origins 2021-01-22 to 2026-09-25.

Target: h-week log return. CRPS is twice the mean pinball loss over 99 quantiles (lower is better). Coverage is the share of outcomes inside the central interval (nominal 0.80 / 0.90). PIT tails are the shares of outcomes in the bottom and top decile of the forecast (nominal 0.10 each).

Every number is shown as `value [95% CI]`: a moving-block bootstrap over origins (block 4 origins, 5000 resamples, seed 20261016), which keeps the serial dependence between neighbouring origins. `all` averages the series at each origin and resamples them together. Fewer than 8 origins give no interval.

## Headline: h = 4 weeks

Per-model CIs say how precisely each score is known. To compare two models use the paired differences below: they share origins, so they are much tighter than the overlap of two separate intervals suggests.

| model | palm_oil_usd CRPS | palm_oil_usd cover 90% | soybean_oil CRPS | soybean_oil cover 90% | all CRPS | all cover 90% |
|---|---|---|---|---|---|---|
| m0_random_walk | 0.0456 [0.0347, 0.0610] | 0.91 [0.81, 0.97] | 0.0519 [0.0426, 0.0610] | 0.80 [0.71, 0.88] | 0.0487 [0.0404, 0.0588] | 0.85 [0.78, 0.91] |
| m1_chronos2 | 0.0451 [0.0337, 0.0611] | 0.87 [0.79, 0.93] | 0.0519 [0.0432, 0.0606] | 0.79 [0.69, 0.88] | 0.0485 [0.0399, 0.0589] | 0.83 [0.75, 0.89] |
| m2_chronos2_shortlist | 0.0457 [0.0338, 0.0609] | 0.88 [0.79, 0.95] | 0.0535 [0.0436, 0.0625] | 0.81 [0.72, 0.92] | 0.0496 [0.0402, 0.0597] | 0.85 [0.78, 0.91] |
| m3_driver | 0.0469 [0.0361, 0.0621] | 0.88 [0.79, 0.95] | 0.0519 [0.0429, 0.0607] | 0.83 [0.75, 0.92] | 0.0494 [0.0408, 0.0594] | 0.85 [0.78, 0.92] |
| m4_bps | 0.0469 [0.0362, 0.0630] | 0.97 [0.93, 1.00] | 0.0517 [0.0438, 0.0593] | 0.85 [0.76, 0.93] | 0.0493 [0.0413, 0.0594] | 0.91 [0.86, 0.96] |
| m5_linear_pool | 0.0452 [0.0340, 0.0610] | 0.88 [0.80, 0.93] | 0.0517 [0.0432, 0.0600] | 0.80 [0.71, 0.88] | 0.0484 [0.0399, 0.0588] | 0.84 [0.77, 0.90] |

## Chronos-2's rank

Rank of m1_chronos2 (Chronos-2 on the target alone, zero-shot) by mean CRPS, out of the number of models scored at that series and horizon (1 = lowest CRPS). A rank orders the means only; whether a gap is larger than chance is in the paired column of the model ranking below.

| series_id | h = 1 | h = 2 | h = 4 | h = 8 | h = 13 |
|---|---|---|---|---|---|
| palm_oil_usd | 5 of 6 | 2 of 6 | 1 of 6 | 3 of 6 | 2 of 6 |
| soybean_oil | 5 of 6 | 4 of 6 | 5 of 6 | 1 of 6 | 1 of 6 |
| all | 5 of 6 | 3 of 6 | 2 of 6 | 2 of 6 | 1 of 6 |

## Forecast figures

Each figure shows forecasts of the h-week log return, log P(t+h) - log P(t), by forecast origin t: the median line, the 80% and 90% bands, and the realised return as dots. The bands join forecasts made 4 weeks apart. A return of 0.10 is about a 10% price change. The figures show returns only, not prices.

![Chronos-2 zero-shot (no drivers), palm oil, 1-week forecasts](figures/shortlist_bps_test/m1_chronos2_palm_oil_usd_h1.png)

![Chronos-2 zero-shot (no drivers), palm oil, 4-week forecasts](figures/shortlist_bps_test/m1_chronos2_palm_oil_usd_h4.png)

![Chronos-2 zero-shot (no drivers), palm oil, 13-week forecasts](figures/shortlist_bps_test/m1_chronos2_palm_oil_usd_h13.png)

![m1_chronos2, m2_chronos2_shortlist, m4_bps, palm oil, 4-week forecasts](figures/shortlist_bps_test/compare_palm_oil_usd_h4.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 1-week forecasts](figures/shortlist_bps_test/m1_chronos2_soybean_oil_h1.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 4-week forecasts](figures/shortlist_bps_test/m1_chronos2_soybean_oil_h4.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 13-week forecasts](figures/shortlist_bps_test/m1_chronos2_soybean_oil_h13.png)

![m1_chronos2, m2_chronos2_shortlist, m4_bps, soybean oil, 4-week forecasts](figures/shortlist_bps_test/compare_soybean_oil_h4.png)

## Model ranking

Per series and horizon, models sorted by mean CRPS (rank 1 = lowest). `CRPS gain vs m1_chronos2` is the paired difference against m1_chronos2 on the origins scored for both, (m1_chronos2 CRPS - model CRPS) / m1_chronos2 mean CRPS: positive = lower CRPS than m1_chronos2. `better` / `worse` mean the 95% CI excludes 0; otherwise there is no detectable difference at this power. Each verdict is a separate comparison, not adjusted for the 75 comparisons in this table, so about 5% of them (about 4) may read better or worse by chance alone.

| series_id | horizon | rank | model | n | CRPS [95% CI] | CRPS gain vs m1_chronos2 [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 1 | m3_driver | 75 | 0.0233 [0.0175, 0.0306] | +1.5% [-3.7%, +6.6%] | no detectable difference |
| palm_oil_usd | 1 | 2 | m0_random_walk | 75 | 0.0233 [0.0170, 0.0311] | +1.4% [-3.3%, +5.8%] | no detectable difference |
| palm_oil_usd | 1 | 3 | m5_linear_pool | 75 | 0.0235 [0.0174, 0.0309] | +0.7% [-0.8%, +1.9%] | no detectable difference |
| palm_oil_usd | 1 | 4 | m2_chronos2_shortlist | 75 | 0.0236 [0.0174, 0.0309] | +0.2% [-5.1%, +6.1%] | no detectable difference |
| palm_oil_usd | 1 | 5 | m1_chronos2 | 75 | 0.0237 [0.0176, 0.0310] |  | reference |
| palm_oil_usd | 1 | 6 | m4_bps | 75 | 0.0239 [0.0182, 0.0310] | -1.0% [-4.9%, +2.8%] | no detectable difference |
| palm_oil_usd | 2 | 1 | m0_random_walk | 75 | 0.0343 [0.0250, 0.0464] | +0.4% [-3.8%, +4.1%] | no detectable difference |
| palm_oil_usd | 2 | 2 | m1_chronos2 | 75 | 0.0344 [0.0253, 0.0460] |  | reference |
| palm_oil_usd | 2 | 3 | m5_linear_pool | 75 | 0.0344 [0.0254, 0.0460] | -0.1% [-0.7%, +0.4%] | no detectable difference |
| palm_oil_usd | 2 | 4 | m2_chronos2_shortlist | 75 | 0.0351 [0.0258, 0.0468] | -1.9% [-6.1%, +2.1%] | no detectable difference |
| palm_oil_usd | 2 | 5 | m3_driver | 75 | 0.0353 [0.0266, 0.0469] | -2.8% [-7.7%, +1.5%] | no detectable difference |
| palm_oil_usd | 2 | 6 | m4_bps | 75 | 0.0360 [0.0276, 0.0474] | -4.7% [-9.2%, -0.1%] | worse |
| palm_oil_usd | 4 | 1 | m1_chronos2 | 75 | 0.0451 [0.0337, 0.0611] |  | reference |
| palm_oil_usd | 4 | 2 | m5_linear_pool | 75 | 0.0452 [0.0340, 0.0610] | -0.2% [-1.2%, +0.9%] | no detectable difference |
| palm_oil_usd | 4 | 3 | m0_random_walk | 75 | 0.0456 [0.0347, 0.0610] | -1.1% [-5.2%, +2.9%] | no detectable difference |
| palm_oil_usd | 4 | 4 | m2_chronos2_shortlist | 75 | 0.0457 [0.0338, 0.0609] | -1.2% [-4.1%, +3.2%] | no detectable difference |
| palm_oil_usd | 4 | 5 | m4_bps | 75 | 0.0469 [0.0362, 0.0630] | -3.9% [-8.2%, +0.3%] | no detectable difference |
| palm_oil_usd | 4 | 6 | m3_driver | 75 | 0.0469 [0.0361, 0.0621] | -4.0% [-8.3%, +0.8%] | no detectable difference |
| palm_oil_usd | 8 | 1 | m0_random_walk | 74 | 0.0681 [0.0516, 0.0936] | +1.1% [-2.9%, +5.4%] | no detectable difference |
| palm_oil_usd | 8 | 2 | m5_linear_pool | 74 | 0.0686 [0.0517, 0.0945] | +0.4% [-1.1%, +1.9%] | no detectable difference |
| palm_oil_usd | 8 | 3 | m1_chronos2 | 74 | 0.0689 [0.0519, 0.0946] |  | reference |
| palm_oil_usd | 8 | 4 | m2_chronos2_shortlist | 74 | 0.0695 [0.0520, 0.0946] | -0.9% [-3.7%, +2.9%] | no detectable difference |
| palm_oil_usd | 8 | 5 | m3_driver | 74 | 0.0700 [0.0532, 0.0963] | -1.7% [-7.0%, +4.0%] | no detectable difference |
| palm_oil_usd | 8 | 6 | m4_bps | 74 | 0.0708 [0.0544, 0.0974] | -2.8% [-9.7%, +4.3%] | no detectable difference |
| palm_oil_usd | 13 | 1 | m5_linear_pool | 72 | 0.0856 [0.0633, 0.1189] | +0.7% [-4.2%, +7.2%] | no detectable difference |
| palm_oil_usd | 13 | 2 | m1_chronos2 | 72 | 0.0862 [0.0638, 0.1199] |  | reference |
| palm_oil_usd | 13 | 3 | m0_random_walk | 72 | 0.0862 [0.0620, 0.1245] | 0.0% [-7.3%, +6.2%] | no detectable difference |
| palm_oil_usd | 13 | 4 | m4_bps | 72 | 0.0882 [0.0648, 0.1283] | -2.4% [-14.7%, +9.6%] | no detectable difference |
| palm_oil_usd | 13 | 5 | m2_chronos2_shortlist | 72 | 0.0884 [0.0648, 0.1220] | -2.6% [-7.9%, +2.6%] | no detectable difference |
| palm_oil_usd | 13 | 6 | m3_driver | 72 | 0.0903 [0.0667, 0.1230] | -4.7% [-15.9%, +8.8%] | no detectable difference |
| soybean_oil | 1 | 1 | m4_bps | 75 | 0.0218 [0.0182, 0.0261] | +1.8% [-3.7%, +7.7%] | no detectable difference |
| soybean_oil | 1 | 2 | m5_linear_pool | 75 | 0.0218 [0.0182, 0.0263] | +1.8% [-0.3%, +4.3%] | no detectable difference |
| soybean_oil | 1 | 3 | m3_driver | 75 | 0.0218 [0.0179, 0.0265] | +1.5% [-7.3%, +10.7%] | no detectable difference |
| soybean_oil | 1 | 4 | m0_random_walk | 75 | 0.0219 [0.0178, 0.0268] | +1.1% [-8.4%, +9.8%] | no detectable difference |
| soybean_oil | 1 | 5 | m1_chronos2 | 75 | 0.0222 [0.0184, 0.0268] |  | reference |
| soybean_oil | 1 | 6 | m2_chronos2_shortlist | 75 | 0.0228 [0.0186, 0.0281] | -2.9% [-11.4%, +5.3%] | no detectable difference |
| soybean_oil | 2 | 1 | m0_random_walk | 75 | 0.0355 [0.0287, 0.0436] | +2.7% [-2.4%, +8.5%] | no detectable difference |
| soybean_oil | 2 | 2 | m5_linear_pool | 75 | 0.0362 [0.0293, 0.0448] | +0.8% [-2.3%, +4.2%] | no detectable difference |
| soybean_oil | 2 | 3 | m3_driver | 75 | 0.0362 [0.0295, 0.0446] | +0.7% [-5.3%, +7.7%] | no detectable difference |
| soybean_oil | 2 | 4 | m1_chronos2 | 75 | 0.0365 [0.0295, 0.0452] |  | reference |
| soybean_oil | 2 | 5 | m4_bps | 75 | 0.0365 [0.0300, 0.0450] | -0.1% [-6.4%, +6.8%] | no detectable difference |
| soybean_oil | 2 | 6 | m2_chronos2_shortlist | 75 | 0.0378 [0.0295, 0.0474] | -3.6% [-7.9%, +2.4%] | no detectable difference |
| soybean_oil | 4 | 1 | m5_linear_pool | 75 | 0.0517 [0.0432, 0.0600] | +0.5% [-0.5%, +1.7%] | no detectable difference |
| soybean_oil | 4 | 2 | m4_bps | 75 | 0.0517 [0.0438, 0.0593] | +0.4% [-3.2%, +5.1%] | no detectable difference |
| soybean_oil | 4 | 3 | m0_random_walk | 75 | 0.0519 [0.0426, 0.0610] | +0.1% [-6.1%, +7.0%] | no detectable difference |
| soybean_oil | 4 | 4 | m3_driver | 75 | 0.0519 [0.0429, 0.0607] | +0.1% [-6.2%, +7.8%] | no detectable difference |
| soybean_oil | 4 | 5 | m1_chronos2 | 75 | 0.0519 [0.0432, 0.0606] |  | reference |
| soybean_oil | 4 | 6 | m2_chronos2_shortlist | 75 | 0.0535 [0.0436, 0.0625] | -3.0% [-6.5%, +2.3%] | no detectable difference |
| soybean_oil | 8 | 1 | m1_chronos2 | 74 | 0.0801 [0.0632, 0.0943] |  | reference |
| soybean_oil | 8 | 2 | m5_linear_pool | 74 | 0.0802 [0.0633, 0.0945] | -0.1% [-0.6%, +0.3%] | no detectable difference |
| soybean_oil | 8 | 3 | m3_driver | 74 | 0.0807 [0.0631, 0.0967] | -0.7% [-9.4%, +9.4%] | no detectable difference |
| soybean_oil | 8 | 4 | m4_bps | 74 | 0.0807 [0.0656, 0.0933] | -0.8% [-5.5%, +5.7%] | no detectable difference |
| soybean_oil | 8 | 5 | m0_random_walk | 74 | 0.0816 [0.0622, 0.0987] | -1.9% [-10.2%, +7.0%] | no detectable difference |
| soybean_oil | 8 | 6 | m2_chronos2_shortlist | 74 | 0.0821 [0.0639, 0.0970] | -2.4% [-6.7%, +2.9%] | no detectable difference |
| soybean_oil | 13 | 1 | m1_chronos2 | 72 | 0.1002 [0.0739, 0.1202] |  | reference |
| soybean_oil | 13 | 2 | m5_linear_pool | 72 | 0.1009 [0.0746, 0.1212] | -0.7% [-5.2%, +4.2%] | no detectable difference |
| soybean_oil | 13 | 3 | m2_chronos2_shortlist | 72 | 0.1028 [0.0756, 0.1232] | -2.6% [-6.7%, +2.7%] | no detectable difference |
| soybean_oil | 13 | 4 | m0_random_walk | 72 | 0.1040 [0.0771, 0.1250] | -3.9% [-12.4%, +6.5%] | no detectable difference |
| soybean_oil | 13 | 5 | m4_bps | 72 | 0.1056 [0.0814, 0.1244] | -5.4% [-14.2%, +4.8%] | no detectable difference |
| soybean_oil | 13 | 6 | m3_driver | 72 | 0.1074 [0.0800, 0.1306] | -7.2% [-19.5%, +6.2%] | no detectable difference |
| all | 1 | 1 | m3_driver | 75 | 0.0226 [0.0182, 0.0278] | +1.5% [-3.4%, +6.7%] | no detectable difference |
| all | 1 | 2 | m0_random_walk | 75 | 0.0226 [0.0179, 0.0282] | +1.2% [-3.8%, +6.1%] | no detectable difference |
| all | 1 | 3 | m5_linear_pool | 75 | 0.0227 [0.0183, 0.0280] | +1.2% [-0.1%, +2.5%] | no detectable difference |
| all | 1 | 4 | m4_bps | 75 | 0.0228 [0.0186, 0.0279] | +0.3% [-2.8%, +4.0%] | no detectable difference |
| all | 1 | 5 | m1_chronos2 | 75 | 0.0229 [0.0185, 0.0283] |  | reference |
| all | 1 | 6 | m2_chronos2_shortlist | 75 | 0.0232 [0.0184, 0.0289] | -1.3% [-6.2%, +4.2%] | no detectable difference |
| all | 2 | 1 | m0_random_walk | 75 | 0.0349 [0.0278, 0.0440] | +1.6% [-1.5%, +4.8%] | no detectable difference |
| all | 2 | 2 | m5_linear_pool | 75 | 0.0353 [0.0284, 0.0443] | +0.3% [-1.3%, +2.1%] | no detectable difference |
| all | 2 | 3 | m1_chronos2 | 75 | 0.0354 [0.0284, 0.0446] |  | reference |
| all | 2 | 4 | m3_driver | 75 | 0.0358 [0.0290, 0.0445] | -1.0% [-4.7%, +3.1%] | no detectable difference |
| all | 2 | 5 | m4_bps | 75 | 0.0363 [0.0298, 0.0451] | -2.3% [-6.7%, +2.7%] | no detectable difference |
| all | 2 | 6 | m2_chronos2_shortlist | 75 | 0.0364 [0.0287, 0.0458] | -2.8% [-5.7%, +1.1%] | no detectable difference |
| all | 4 | 1 | m5_linear_pool | 75 | 0.0484 [0.0399, 0.0588] | +0.2% [-0.6%, +1.0%] | no detectable difference |
| all | 4 | 2 | m1_chronos2 | 75 | 0.0485 [0.0399, 0.0589] |  | reference |
| all | 4 | 3 | m0_random_walk | 75 | 0.0487 [0.0404, 0.0588] | -0.5% [-3.8%, +3.7%] | no detectable difference |
| all | 4 | 4 | m4_bps | 75 | 0.0493 [0.0413, 0.0594] | -1.6% [-5.1%, +2.3%] | no detectable difference |
| all | 4 | 5 | m3_driver | 75 | 0.0494 [0.0408, 0.0594] | -1.8% [-5.8%, +3.2%] | no detectable difference |
| all | 4 | 6 | m2_chronos2_shortlist | 75 | 0.0496 [0.0402, 0.0597] | -2.2% [-4.4%, +1.4%] | no detectable difference |
| all | 8 | 1 | m5_linear_pool | 74 | 0.0744 [0.0600, 0.0904] | +0.1% [-0.7%, +0.9%] | no detectable difference |
| all | 8 | 2 | m1_chronos2 | 74 | 0.0745 [0.0602, 0.0903] |  | reference |
| all | 8 | 3 | m0_random_walk | 74 | 0.0748 [0.0601, 0.0910] | -0.5% [-5.0%, +5.0%] | no detectable difference |
| all | 8 | 4 | m3_driver | 74 | 0.0754 [0.0606, 0.0920] | -1.2% [-6.4%, +5.1%] | no detectable difference |
| all | 8 | 5 | m4_bps | 74 | 0.0757 [0.0625, 0.0916] | -1.7% [-6.4%, +3.7%] | no detectable difference |
| all | 8 | 6 | m2_chronos2_shortlist | 74 | 0.0758 [0.0606, 0.0913] | -1.7% [-4.4%, +1.8%] | no detectable difference |
| all | 13 | 1 | m1_chronos2 | 72 | 0.0932 [0.0731, 0.1114] |  | reference |
| all | 13 | 2 | m5_linear_pool | 72 | 0.0932 [0.0729, 0.1114] | -0.1% [-3.4%, +4.4%] | no detectable difference |
| all | 13 | 3 | m0_random_walk | 72 | 0.0951 [0.0744, 0.1150] | -2.1% [-8.1%, +4.7%] | no detectable difference |
| all | 13 | 4 | m2_chronos2_shortlist | 72 | 0.0956 [0.0748, 0.1138] | -2.6% [-5.5%, +1.0%] | no detectable difference |
| all | 13 | 5 | m4_bps | 72 | 0.0969 [0.0767, 0.1180] | -4.0% [-12.7%, +5.6%] | no detectable difference |
| all | 13 | 6 | m3_driver | 72 | 0.0988 [0.0775, 0.1174] | -6.0% [-14.8%, +4.9%] | no detectable difference |

## Scores

| series_id | horizon | model | n | CRPS | cover 80% | cover 90% | PIT bottom 10% | PIT top 10% |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | 75 | 0.0233 [0.0170, 0.0311] | 0.77 [0.64, 0.88] | 0.91 [0.81, 0.97] | 0.09 [0.03, 0.17] | 0.13 [0.05, 0.24] |
| palm_oil_usd | 1 | m1_chronos2 | 75 | 0.0237 [0.0176, 0.0310] | 0.77 [0.67, 0.87] | 0.89 [0.83, 0.96] | 0.12 [0.05, 0.19] | 0.11 [0.04, 0.20] |
| palm_oil_usd | 1 | m2_chronos2_shortlist | 75 | 0.0236 [0.0174, 0.0309] | 0.79 [0.67, 0.89] | 0.87 [0.79, 0.95] | 0.07 [0.01, 0.12] | 0.15 [0.05, 0.27] |
| palm_oil_usd | 1 | m3_driver | 75 | 0.0233 [0.0175, 0.0306] | 0.83 [0.71, 0.92] | 0.91 [0.81, 0.97] | 0.07 [0.03, 0.13] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 1 | m4_bps | 75 | 0.0239 [0.0182, 0.0310] | 0.89 [0.83, 0.96] | 0.95 [0.89, 0.99] | 0.07 [0.01, 0.12] | 0.04 [0.00, 0.08] |
| palm_oil_usd | 1 | m5_linear_pool | 75 | 0.0235 [0.0174, 0.0309] | 0.80 [0.69, 0.91] | 0.92 [0.85, 0.97] | 0.09 [0.03, 0.16] | 0.11 [0.04, 0.20] |
| palm_oil_usd | 2 | m0_random_walk | 75 | 0.0343 [0.0250, 0.0464] | 0.79 [0.67, 0.88] | 0.85 [0.76, 0.93] | 0.09 [0.03, 0.19] | 0.12 [0.05, 0.21] |
| palm_oil_usd | 2 | m1_chronos2 | 75 | 0.0344 [0.0253, 0.0460] | 0.76 [0.64, 0.87] | 0.85 [0.77, 0.91] | 0.11 [0.04, 0.17] | 0.13 [0.05, 0.24] |
| palm_oil_usd | 2 | m2_chronos2_shortlist | 75 | 0.0351 [0.0258, 0.0468] | 0.76 [0.64, 0.87] | 0.84 [0.73, 0.92] | 0.09 [0.04, 0.16] | 0.15 [0.05, 0.25] |
| palm_oil_usd | 2 | m3_driver | 75 | 0.0353 [0.0266, 0.0469] | 0.83 [0.72, 0.91] | 0.89 [0.83, 0.95] | 0.07 [0.01, 0.13] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 2 | m4_bps | 75 | 0.0360 [0.0276, 0.0474] | 0.88 [0.79, 0.95] | 0.93 [0.87, 0.99] | 0.07 [0.01, 0.13] | 0.05 [0.01, 0.11] |
| palm_oil_usd | 2 | m5_linear_pool | 75 | 0.0344 [0.0254, 0.0460] | 0.76 [0.64, 0.87] | 0.88 [0.81, 0.93] | 0.11 [0.04, 0.17] | 0.13 [0.05, 0.24] |
| palm_oil_usd | 4 | m0_random_walk | 75 | 0.0456 [0.0347, 0.0610] | 0.81 [0.71, 0.89] | 0.91 [0.81, 0.97] | 0.08 [0.03, 0.15] | 0.11 [0.05, 0.17] |
| palm_oil_usd | 4 | m1_chronos2 | 75 | 0.0451 [0.0337, 0.0611] | 0.80 [0.71, 0.87] | 0.87 [0.79, 0.93] | 0.09 [0.04, 0.16] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 4 | m2_chronos2_shortlist | 75 | 0.0457 [0.0338, 0.0609] | 0.76 [0.65, 0.85] | 0.88 [0.79, 0.95] | 0.08 [0.03, 0.15] | 0.16 [0.07, 0.25] |
| palm_oil_usd | 4 | m3_driver | 75 | 0.0469 [0.0361, 0.0621] | 0.85 [0.76, 0.92] | 0.88 [0.79, 0.95] | 0.08 [0.03, 0.15] | 0.07 [0.01, 0.13] |
| palm_oil_usd | 4 | m4_bps | 75 | 0.0469 [0.0362, 0.0630] | 0.88 [0.80, 0.95] | 0.97 [0.93, 1.00] | 0.08 [0.03, 0.15] | 0.04 [0.00, 0.09] |
| palm_oil_usd | 4 | m5_linear_pool | 75 | 0.0452 [0.0340, 0.0610] | 0.81 [0.71, 0.89] | 0.88 [0.80, 0.93] | 0.08 [0.03, 0.15] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 8 | m0_random_walk | 74 | 0.0681 [0.0516, 0.0936] | 0.85 [0.76, 0.92] | 0.92 [0.84, 0.97] | 0.08 [0.03, 0.16] | 0.07 [0.01, 0.14] |
| palm_oil_usd | 8 | m1_chronos2 | 74 | 0.0689 [0.0519, 0.0946] | 0.81 [0.72, 0.88] | 0.86 [0.77, 0.93] | 0.08 [0.03, 0.15] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 8 | m2_chronos2_shortlist | 74 | 0.0695 [0.0520, 0.0946] | 0.78 [0.69, 0.88] | 0.88 [0.78, 0.95] | 0.08 [0.03, 0.16] | 0.14 [0.05, 0.20] |
| palm_oil_usd | 8 | m3_driver | 74 | 0.0700 [0.0532, 0.0963] | 0.86 [0.77, 0.95] | 0.91 [0.82, 0.97] | 0.07 [0.01, 0.15] | 0.07 [0.01, 0.14] |
| palm_oil_usd | 8 | m4_bps | 74 | 0.0708 [0.0544, 0.0974] | 0.89 [0.81, 0.96] | 0.97 [0.92, 1.00] | 0.07 [0.01, 0.14] | 0.04 [0.00, 0.11] |
| palm_oil_usd | 8 | m5_linear_pool | 74 | 0.0686 [0.0517, 0.0945] | 0.82 [0.74, 0.89] | 0.93 [0.86, 0.99] | 0.07 [0.01, 0.14] | 0.11 [0.04, 0.19] |
| palm_oil_usd | 13 | m0_random_walk | 72 | 0.0862 [0.0620, 0.1245] | 0.85 [0.72, 0.94] | 0.94 [0.86, 1.00] | 0.07 [0.00, 0.18] | 0.08 [0.01, 0.17] |
| palm_oil_usd | 13 | m1_chronos2 | 72 | 0.0862 [0.0638, 0.1199] | 0.82 [0.71, 0.92] | 0.90 [0.81, 0.97] | 0.04 [0.00, 0.12] | 0.14 [0.06, 0.24] |
| palm_oil_usd | 13 | m2_chronos2_shortlist | 72 | 0.0884 [0.0648, 0.1220] | 0.81 [0.68, 0.92] | 0.89 [0.78, 0.97] | 0.04 [0.00, 0.12] | 0.15 [0.06, 0.26] |
| palm_oil_usd | 13 | m3_driver | 72 | 0.0903 [0.0667, 0.1230] | 0.86 [0.76, 0.96] | 0.93 [0.85, 1.00] | 0.04 [0.00, 0.12] | 0.10 [0.01, 0.17] |
| palm_oil_usd | 13 | m4_bps | 72 | 0.0882 [0.0648, 0.1283] | 0.94 [0.86, 1.00] | 0.96 [0.88, 1.00] | 0.04 [0.00, 0.12] | 0.01 [0.00, 0.04] |
| palm_oil_usd | 13 | m5_linear_pool | 72 | 0.0856 [0.0633, 0.1189] | 0.89 [0.79, 0.97] | 0.94 [0.86, 1.00] | 0.04 [0.00, 0.12] | 0.07 [0.00, 0.15] |
| soybean_oil | 1 | m0_random_walk | 75 | 0.0219 [0.0178, 0.0268] | 0.77 [0.65, 0.88] | 0.87 [0.77, 0.93] | 0.11 [0.05, 0.19] | 0.12 [0.04, 0.20] |
| soybean_oil | 1 | m1_chronos2 | 75 | 0.0222 [0.0184, 0.0268] | 0.85 [0.77, 0.92] | 0.92 [0.87, 0.97] | 0.08 [0.04, 0.13] | 0.07 [0.03, 0.12] |
| soybean_oil | 1 | m2_chronos2_shortlist | 75 | 0.0228 [0.0186, 0.0281] | 0.79 [0.69, 0.88] | 0.91 [0.84, 0.96] | 0.09 [0.04, 0.16] | 0.12 [0.05, 0.19] |
| soybean_oil | 1 | m3_driver | 75 | 0.0218 [0.0179, 0.0265] | 0.76 [0.63, 0.88] | 0.88 [0.80, 0.95] | 0.11 [0.05, 0.19] | 0.13 [0.04, 0.24] |
| soybean_oil | 1 | m4_bps | 75 | 0.0218 [0.0182, 0.0261] | 0.83 [0.75, 0.91] | 0.93 [0.88, 0.97] | 0.08 [0.04, 0.13] | 0.09 [0.03, 0.16] |
| soybean_oil | 1 | m5_linear_pool | 75 | 0.0218 [0.0182, 0.0263] | 0.87 [0.79, 0.93] | 0.92 [0.87, 0.97] | 0.08 [0.04, 0.13] | 0.05 [0.01, 0.11] |
| soybean_oil | 2 | m0_random_walk | 75 | 0.0355 [0.0287, 0.0436] | 0.69 [0.59, 0.79] | 0.84 [0.76, 0.92] | 0.11 [0.05, 0.19] | 0.20 [0.11, 0.31] |
| soybean_oil | 2 | m1_chronos2 | 75 | 0.0365 [0.0295, 0.0452] | 0.73 [0.63, 0.83] | 0.84 [0.75, 0.91] | 0.07 [0.03, 0.12] | 0.20 [0.12, 0.29] |
| soybean_oil | 2 | m2_chronos2_shortlist | 75 | 0.0378 [0.0295, 0.0474] | 0.72 [0.61, 0.84] | 0.85 [0.77, 0.93] | 0.08 [0.03, 0.15] | 0.20 [0.09, 0.29] |
| soybean_oil | 2 | m3_driver | 75 | 0.0362 [0.0295, 0.0446] | 0.76 [0.65, 0.85] | 0.85 [0.77, 0.92] | 0.08 [0.03, 0.15] | 0.16 [0.08, 0.25] |
| soybean_oil | 2 | m4_bps | 75 | 0.0365 [0.0300, 0.0450] | 0.84 [0.76, 0.91] | 0.91 [0.84, 0.97] | 0.05 [0.01, 0.11] | 0.11 [0.04, 0.17] |
| soybean_oil | 2 | m5_linear_pool | 75 | 0.0362 [0.0293, 0.0448] | 0.77 [0.67, 0.87] | 0.87 [0.79, 0.93] | 0.05 [0.01, 0.11] | 0.17 [0.08, 0.27] |
| soybean_oil | 4 | m0_random_walk | 75 | 0.0519 [0.0426, 0.0610] | 0.67 [0.57, 0.76] | 0.80 [0.71, 0.88] | 0.16 [0.09, 0.24] | 0.17 [0.08, 0.25] |
| soybean_oil | 4 | m1_chronos2 | 75 | 0.0519 [0.0432, 0.0606] | 0.67 [0.56, 0.77] | 0.79 [0.69, 0.88] | 0.11 [0.05, 0.17] | 0.23 [0.12, 0.33] |
| soybean_oil | 4 | m2_chronos2_shortlist | 75 | 0.0535 [0.0436, 0.0625] | 0.71 [0.61, 0.80] | 0.81 [0.72, 0.92] | 0.11 [0.05, 0.17] | 0.19 [0.09, 0.27] |
| soybean_oil | 4 | m3_driver | 75 | 0.0519 [0.0429, 0.0607] | 0.71 [0.61, 0.81] | 0.83 [0.75, 0.92] | 0.12 [0.07, 0.19] | 0.17 [0.08, 0.25] |
| soybean_oil | 4 | m4_bps | 75 | 0.0517 [0.0438, 0.0593] | 0.76 [0.67, 0.85] | 0.85 [0.76, 0.93] | 0.11 [0.05, 0.17] | 0.13 [0.05, 0.21] |
| soybean_oil | 4 | m5_linear_pool | 75 | 0.0517 [0.0432, 0.0600] | 0.68 [0.59, 0.79] | 0.80 [0.71, 0.88] | 0.11 [0.05, 0.17] | 0.21 [0.12, 0.31] |
| soybean_oil | 8 | m0_random_walk | 74 | 0.0816 [0.0622, 0.0987] | 0.64 [0.50, 0.78] | 0.78 [0.68, 0.91] | 0.12 [0.05, 0.22] | 0.24 [0.11, 0.38] |
| soybean_oil | 8 | m1_chronos2 | 74 | 0.0801 [0.0632, 0.0943] | 0.65 [0.53, 0.77] | 0.73 [0.61, 0.85] | 0.12 [0.05, 0.20] | 0.23 [0.11, 0.35] |
| soybean_oil | 8 | m2_chronos2_shortlist | 74 | 0.0821 [0.0639, 0.0970] | 0.70 [0.58, 0.82] | 0.85 [0.77, 0.95] | 0.07 [0.01, 0.14] | 0.23 [0.11, 0.35] |
| soybean_oil | 8 | m3_driver | 74 | 0.0807 [0.0631, 0.0967] | 0.72 [0.61, 0.84] | 0.80 [0.69, 0.91] | 0.09 [0.04, 0.18] | 0.19 [0.07, 0.30] |
| soybean_oil | 8 | m4_bps | 74 | 0.0807 [0.0656, 0.0933] | 0.77 [0.66, 0.88] | 0.91 [0.84, 0.99] | 0.07 [0.01, 0.14] | 0.16 [0.05, 0.26] |
| soybean_oil | 8 | m5_linear_pool | 74 | 0.0802 [0.0633, 0.0945] | 0.66 [0.54, 0.78] | 0.74 [0.62, 0.86] | 0.11 [0.05, 0.18] | 0.23 [0.11, 0.35] |
| soybean_oil | 13 | m0_random_walk | 72 | 0.1040 [0.0771, 0.1250] | 0.64 [0.49, 0.79] | 0.76 [0.65, 0.89] | 0.19 [0.08, 0.35] | 0.17 [0.04, 0.28] |
| soybean_oil | 13 | m1_chronos2 | 72 | 0.1002 [0.0739, 0.1202] | 0.75 [0.64, 0.86] | 0.83 [0.72, 0.94] | 0.08 [0.03, 0.17] | 0.17 [0.06, 0.28] |
| soybean_oil | 13 | m2_chronos2_shortlist | 72 | 0.1028 [0.0756, 0.1232] | 0.81 [0.68, 0.93] | 0.89 [0.81, 0.99] | 0.03 [0.00, 0.07] | 0.17 [0.04, 0.29] |
| soybean_oil | 13 | m3_driver | 72 | 0.1074 [0.0800, 0.1306] | 0.68 [0.53, 0.83] | 0.81 [0.69, 0.93] | 0.14 [0.04, 0.28] | 0.18 [0.04, 0.31] |
| soybean_oil | 13 | m4_bps | 72 | 0.1056 [0.0814, 0.1244] | 0.85 [0.75, 0.94] | 0.93 [0.88, 1.00] | 0.04 [0.00, 0.10] | 0.11 [0.01, 0.19] |
| soybean_oil | 13 | m5_linear_pool | 72 | 0.1009 [0.0746, 0.1212] | 0.72 [0.60, 0.85] | 0.83 [0.72, 0.94] | 0.12 [0.04, 0.24] | 0.15 [0.04, 0.26] |
| all | 1 | m0_random_walk | 75 | 0.0226 [0.0179, 0.0282] | 0.77 [0.66, 0.87] | 0.89 [0.81, 0.95] | 0.10 [0.05, 0.17] | 0.13 [0.06, 0.21] |
| all | 1 | m1_chronos2 | 75 | 0.0229 [0.0185, 0.0283] | 0.81 [0.73, 0.89] | 0.91 [0.86, 0.95] | 0.10 [0.05, 0.15] | 0.09 [0.04, 0.15] |
| all | 1 | m2_chronos2_shortlist | 75 | 0.0232 [0.0184, 0.0289] | 0.79 [0.69, 0.87] | 0.89 [0.83, 0.94] | 0.08 [0.03, 0.13] | 0.13 [0.07, 0.21] |
| all | 1 | m3_driver | 75 | 0.0226 [0.0182, 0.0278] | 0.79 [0.68, 0.89] | 0.89 [0.83, 0.95] | 0.09 [0.05, 0.15] | 0.12 [0.05, 0.20] |
| all | 1 | m4_bps | 75 | 0.0228 [0.0186, 0.0279] | 0.86 [0.79, 0.93] | 0.94 [0.89, 0.97] | 0.07 [0.03, 0.11] | 0.07 [0.03, 0.11] |
| all | 1 | m5_linear_pool | 75 | 0.0227 [0.0183, 0.0280] | 0.83 [0.75, 0.91] | 0.92 [0.87, 0.95] | 0.09 [0.04, 0.13] | 0.08 [0.04, 0.14] |
| all | 2 | m0_random_walk | 75 | 0.0349 [0.0278, 0.0440] | 0.74 [0.64, 0.82] | 0.85 [0.77, 0.91] | 0.10 [0.05, 0.17] | 0.16 [0.09, 0.24] |
| all | 2 | m1_chronos2 | 75 | 0.0354 [0.0284, 0.0446] | 0.75 [0.65, 0.82] | 0.85 [0.78, 0.89] | 0.09 [0.05, 0.13] | 0.17 [0.10, 0.26] |
| all | 2 | m2_chronos2_shortlist | 75 | 0.0364 [0.0287, 0.0458] | 0.74 [0.64, 0.83] | 0.85 [0.76, 0.91] | 0.09 [0.05, 0.14] | 0.17 [0.09, 0.26] |
| all | 2 | m3_driver | 75 | 0.0358 [0.0290, 0.0445] | 0.79 [0.71, 0.86] | 0.87 [0.81, 0.93] | 0.07 [0.03, 0.13] | 0.13 [0.08, 0.21] |
| all | 2 | m4_bps | 75 | 0.0363 [0.0298, 0.0451] | 0.86 [0.79, 0.91] | 0.92 [0.86, 0.97] | 0.06 [0.02, 0.11] | 0.08 [0.04, 0.12] |
| all | 2 | m5_linear_pool | 75 | 0.0353 [0.0284, 0.0443] | 0.77 [0.67, 0.85] | 0.87 [0.81, 0.92] | 0.08 [0.04, 0.13] | 0.15 [0.08, 0.25] |
| all | 4 | m0_random_walk | 75 | 0.0487 [0.0404, 0.0588] | 0.74 [0.66, 0.81] | 0.85 [0.78, 0.91] | 0.12 [0.08, 0.18] | 0.14 [0.08, 0.20] |
| all | 4 | m1_chronos2 | 75 | 0.0485 [0.0399, 0.0589] | 0.73 [0.65, 0.81] | 0.83 [0.75, 0.89] | 0.10 [0.07, 0.15] | 0.17 [0.09, 0.25] |
| all | 4 | m2_chronos2_shortlist | 75 | 0.0496 [0.0402, 0.0597] | 0.73 [0.66, 0.81] | 0.85 [0.78, 0.91] | 0.09 [0.06, 0.14] | 0.17 [0.10, 0.24] |
| all | 4 | m3_driver | 75 | 0.0494 [0.0408, 0.0594] | 0.78 [0.71, 0.85] | 0.85 [0.78, 0.92] | 0.10 [0.07, 0.15] | 0.12 [0.07, 0.17] |
| all | 4 | m4_bps | 75 | 0.0493 [0.0413, 0.0594] | 0.82 [0.75, 0.89] | 0.91 [0.86, 0.96] | 0.09 [0.06, 0.14] | 0.09 [0.03, 0.14] |
| all | 4 | m5_linear_pool | 75 | 0.0484 [0.0399, 0.0588] | 0.75 [0.67, 0.83] | 0.84 [0.77, 0.90] | 0.09 [0.06, 0.14] | 0.16 [0.09, 0.23] |
| all | 8 | m0_random_walk | 74 | 0.0748 [0.0601, 0.0910] | 0.74 [0.64, 0.84] | 0.85 [0.78, 0.93] | 0.10 [0.05, 0.18] | 0.16 [0.07, 0.24] |
| all | 8 | m1_chronos2 | 74 | 0.0745 [0.0602, 0.0903] | 0.73 [0.64, 0.82] | 0.80 [0.70, 0.89] | 0.10 [0.05, 0.16] | 0.17 [0.09, 0.26] |
| all | 8 | m2_chronos2_shortlist | 74 | 0.0758 [0.0606, 0.0913] | 0.74 [0.65, 0.84] | 0.86 [0.79, 0.94] | 0.07 [0.03, 0.14] | 0.18 [0.09, 0.26] |
| all | 8 | m3_driver | 74 | 0.0754 [0.0606, 0.0920] | 0.79 [0.70, 0.88] | 0.85 [0.78, 0.93] | 0.08 [0.03, 0.15] | 0.13 [0.05, 0.20] |
| all | 8 | m4_bps | 74 | 0.0757 [0.0625, 0.0916] | 0.83 [0.75, 0.91] | 0.94 [0.89, 0.99] | 0.07 [0.03, 0.13] | 0.10 [0.03, 0.17] |
| all | 8 | m5_linear_pool | 74 | 0.0744 [0.0600, 0.0904] | 0.74 [0.65, 0.82] | 0.84 [0.76, 0.91] | 0.09 [0.05, 0.15] | 0.17 [0.09, 0.26] |
| all | 13 | m0_random_walk | 72 | 0.0951 [0.0744, 0.1150] | 0.74 [0.63, 0.85] | 0.85 [0.78, 0.93] | 0.13 [0.06, 0.24] | 0.12 [0.05, 0.21] |
| all | 13 | m1_chronos2 | 72 | 0.0932 [0.0731, 0.1114] | 0.78 [0.69, 0.88] | 0.87 [0.79, 0.94] | 0.06 [0.02, 0.12] | 0.15 [0.06, 0.24] |
| all | 13 | m2_chronos2_shortlist | 72 | 0.0956 [0.0748, 0.1138] | 0.81 [0.71, 0.90] | 0.89 [0.81, 0.96] | 0.03 [0.01, 0.08] | 0.16 [0.06, 0.26] |
| all | 13 | m3_driver | 72 | 0.0988 [0.0775, 0.1174] | 0.77 [0.67, 0.89] | 0.87 [0.80, 0.94] | 0.09 [0.03, 0.19] | 0.14 [0.04, 0.22] |
| all | 13 | m4_bps | 72 | 0.0969 [0.0767, 0.1180] | 0.90 [0.84, 0.96] | 0.94 [0.90, 0.99] | 0.04 [0.01, 0.08] | 0.06 [0.01, 0.10] |
| all | 13 | m5_linear_pool | 72 | 0.0932 [0.0729, 0.1114] | 0.81 [0.72, 0.90] | 0.89 [0.83, 0.95] | 0.08 [0.03, 0.17] | 0.11 [0.03, 0.19] |

## Interval width by horizon

Mean width of the central 80% and 90% forecast intervals, in h-week log-return units (0.10 is roughly a 10% price range), over scored origins, with 95% block-bootstrap CIs. Narrower is better only when coverage (above) stays near the nominal level.

| series_id | model | interval | h = 1 | h = 2 | h = 4 | h = 8 | h = 13 |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | m0_random_walk | 80% | 0.0860 [0.0858, 0.0864] | 0.1343 [0.1333, 0.1357] | 0.2140 [0.2127, 0.2155] | 0.3118 [0.3097, 0.3146] | 0.3846 [0.3807, 0.3894] |
| palm_oil_usd | m0_random_walk | 90% | 0.1213 [0.1201, 0.1227] | 0.1881 [0.1866, 0.1897] | 0.2861 [0.2833, 0.2893] | 0.4083 [0.4061, 0.4110] | 0.5643 [0.5572, 0.5731] |
| palm_oil_usd | m1_chronos2 | 80% | 0.0912 [0.0811, 0.1047] | 0.1276 [0.1138, 0.1471] | 0.1877 [0.1659, 0.2179] | 0.2822 [0.2517, 0.3244] | 0.3867 [0.3489, 0.4368] |
| palm_oil_usd | m1_chronos2 | 90% | 0.1273 [0.1139, 0.1456] | 0.1754 [0.1568, 0.2019] | 0.2531 [0.2237, 0.2941] | 0.3807 [0.3395, 0.4379] | 0.5191 [0.4674, 0.5891] |
| palm_oil_usd | m2_chronos2_shortlist | 80% | 0.0913 [0.0807, 0.1049] | 0.1315 [0.1179, 0.1491] | 0.1971 [0.1764, 0.2233] | 0.2976 [0.2696, 0.3332] | 0.4052 [0.3707, 0.4478] |
| palm_oil_usd | m2_chronos2_shortlist | 90% | 0.1291 [0.1138, 0.1485] | 0.1820 [0.1631, 0.2066] | 0.2664 [0.2384, 0.3020] | 0.4027 [0.3650, 0.4513] | 0.5467 [0.5007, 0.6056] |
| palm_oil_usd | m3_driver | 80% | 0.0982 [0.0969, 0.0994] | 0.1511 [0.1492, 0.1532] | 0.2248 [0.2213, 0.2287] | 0.3377 [0.3329, 0.3431] | 0.4240 [0.4185, 0.4306] |
| palm_oil_usd | m3_driver | 90% | 0.1261 [0.1246, 0.1279] | 0.1945 [0.1921, 0.1971] | 0.2891 [0.2845, 0.2941] | 0.4342 [0.4280, 0.4412] | 0.5455 [0.5382, 0.5539] |
| palm_oil_usd | m4_bps | 80% | 0.1221 [0.1121, 0.1355] | 0.1882 [0.1716, 0.2122] | 0.2582 [0.2358, 0.2892] | 0.3852 [0.3535, 0.4265] | 0.4909 [0.4532, 0.5409] |
| palm_oil_usd | m4_bps | 90% | 0.1623 [0.1489, 0.1805] | 0.2475 [0.2252, 0.2797] | 0.3388 [0.3090, 0.3805] | 0.5019 [0.4608, 0.5560] | 0.6398 [0.5901, 0.7059] |
| palm_oil_usd | m5_linear_pool | 80% | 0.0960 [0.0896, 0.1045] | 0.1327 [0.1209, 0.1499] | 0.1965 [0.1796, 0.2191] | 0.3025 [0.2803, 0.3327] | 0.4221 [0.4045, 0.4427] |
| palm_oil_usd | m5_linear_pool | 90% | 0.1332 [0.1246, 0.1452] | 0.1851 [0.1697, 0.2077] | 0.2711 [0.2492, 0.3012] | 0.4136 [0.3848, 0.4542] | 0.5556 [0.5313, 0.5863] |
| soybean_oil | m0_random_walk | 80% | 0.0873 [0.0864, 0.0883] | 0.1212 [0.1204, 0.1220] | 0.1755 [0.1736, 0.1775] | 0.2567 [0.2532, 0.2603] | 0.3414 [0.3356, 0.3474] |
| soybean_oil | m0_random_walk | 90% | 0.1135 [0.1122, 0.1149] | 0.1585 [0.1571, 0.1598] | 0.2311 [0.2286, 0.2337] | 0.3502 [0.3473, 0.3533] | 0.4616 [0.4531, 0.4706] |
| soybean_oil | m1_chronos2 | 80% | 0.1038 [0.0943, 0.1153] | 0.1332 [0.1247, 0.1434] | 0.1827 [0.1733, 0.1940] | 0.2657 [0.2527, 0.2814] | 0.3565 [0.3368, 0.3800] |
| soybean_oil | m1_chronos2 | 90% | 0.1403 [0.1280, 0.1557] | 0.1798 [0.1679, 0.1947] | 0.2431 [0.2301, 0.2591] | 0.3544 [0.3360, 0.3771] | 0.4740 [0.4468, 0.5071] |
| soybean_oil | m2_chronos2_shortlist | 80% | 0.0978 [0.0917, 0.1057] | 0.1363 [0.1286, 0.1448] | 0.1990 [0.1889, 0.2096] | 0.3078 [0.2922, 0.3239] | 0.4273 [0.4004, 0.4575] |
| soybean_oil | m2_chronos2_shortlist | 90% | 0.1375 [0.1292, 0.1482] | 0.1896 [0.1789, 0.2017] | 0.2695 [0.2557, 0.2841] | 0.4154 [0.3948, 0.4375] | 0.5715 [0.5376, 0.6108] |
| soybean_oil | m3_driver | 80% | 0.0912 [0.0905, 0.0920] | 0.1324 [0.1308, 0.1341] | 0.1840 [0.1823, 0.1860] | 0.2793 [0.2765, 0.2826] | 0.3640 [0.3604, 0.3681] |
| soybean_oil | m3_driver | 90% | 0.1170 [0.1162, 0.1180] | 0.1699 [0.1681, 0.1720] | 0.2363 [0.2342, 0.2388] | 0.3592 [0.3555, 0.3633] | 0.4672 [0.4627, 0.4721] |
| soybean_oil | m4_bps | 80% | 0.1031 [0.0985, 0.1085] | 0.1603 [0.1554, 0.1671] | 0.2210 [0.2151, 0.2281] | 0.3462 [0.3339, 0.3611] | 0.4940 [0.4711, 0.5253] |
| soybean_oil | m4_bps | 90% | 0.1354 [0.1292, 0.1429] | 0.2099 [0.2033, 0.2190] | 0.2891 [0.2809, 0.2992] | 0.4518 [0.4347, 0.4728] | 0.6462 [0.6141, 0.6893] |
| soybean_oil | m5_linear_pool | 80% | 0.1034 [0.0954, 0.1141] | 0.1358 [0.1306, 0.1427] | 0.1865 [0.1782, 0.1968] | 0.2687 [0.2559, 0.2839] | 0.3718 [0.3579, 0.3879] |
| soybean_oil | m5_linear_pool | 90% | 0.1384 [0.1274, 0.1533] | 0.1803 [0.1731, 0.1903] | 0.2481 [0.2368, 0.2626] | 0.3589 [0.3410, 0.3807] | 0.4911 [0.4729, 0.5132] |

## CRPS comparisons

`diff` = baseline CRPS - candidate CRPS per origin (positive = candidate better); `relative` = diff / baseline mean CRPS. `n_eff` is the AR(1) effective sample size of the differences.

### Primary: m4_bps vs m2_chronos2_shortlist, h = 4 weeks

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 4 | 75 | 64.6000 | -0.0012 [-0.0038, 0.0007] | -2.6% [-8.4%, +1.6%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 56.6000 | 0.0018 [-0.0012, 0.0042] | +3.3% [-2.2%, +7.9%] | no detectable difference at this power |
| all | 4 | 75 | 63.0000 | 0.0003 [-0.0022, 0.0021] | +0.6% [-4.4%, +4.3%] | no detectable difference at this power |

### All pairs and horizons (secondary)

#### m4_bps vs m2_chronos2_shortlist

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 56.7000 | -0.0003 [-0.0020, 0.0013] | -1.2% [-8.3%, +5.4%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 58.4000 | -0.0010 [-0.0032, 0.0013] | -2.7% [-9.0%, +3.7%] | no detectable difference at this power |
| palm_oil_usd | 4 | 75 | 64.6000 | -0.0012 [-0.0038, 0.0007] | -2.6% [-8.4%, +1.6%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 35.3000 | -0.0013 [-0.0069, 0.0039] | -1.9% [-10.0%, +5.6%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 17.2000 | 0.0002 [-0.0122, 0.0130] | +0.2% [-13.8%, +14.7%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 42.2000 | 0.0010 [-0.0008, 0.0034] | +4.6% [-3.5%, +14.8%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 46.7000 | 0.0013 [-0.0019, 0.0039] | +3.4% [-4.9%, +10.2%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 56.6000 | 0.0018 [-0.0012, 0.0042] | +3.3% [-2.2%, +7.9%] | no detectable difference at this power |
| soybean_oil | 8 | 74 | 63.6000 | 0.0014 [-0.0038, 0.0058] | +1.6% [-4.6%, +7.1%] | no detectable difference at this power |
| soybean_oil | 13 | 72 | 36.1000 | -0.0028 [-0.0119, 0.0061] | -2.7% [-11.6%, +5.9%] | no detectable difference at this power |
| all | 1 | 75 | 57.8000 | 0.0004 [-0.0010, 0.0017] | +1.6% [-4.4%, +7.3%] | no detectable difference at this power |
| all | 2 | 75 | 60.6000 | 0.0002 [-0.0020, 0.0020] | +0.4% [-5.6%, +5.5%] | no detectable difference at this power |
| all | 4 | 75 | 63.0000 | 0.0003 [-0.0022, 0.0021] | +0.6% [-4.4%, +4.3%] | no detectable difference at this power |
| all | 8 | 74 | 42.9000 | 0.0000 [-0.0047, 0.0041] | 0.0% [-6.3%, +5.4%] | no detectable difference at this power |
| all | 13 | 72 | 19.5000 | -0.0013 [-0.0103, 0.0077] | -1.4% [-10.8%, +8.0%] | no detectable difference at this power |

#### m4_bps vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 67.2000 | -0.0002 [-0.0012, 0.0007] | -1.0% [-4.9%, +2.8%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 69.1000 | -0.0016 [-0.0032, -0.0000] | -4.7% [-9.2%, -0.1%] | m1_chronos2 better |
| palm_oil_usd | 4 | 75 | 50.5000 | -0.0017 [-0.0037, 0.0001] | -3.9% [-8.2%, +0.3%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 31.9000 | -0.0019 [-0.0066, 0.0029] | -2.8% [-9.7%, +4.3%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 18.0000 | -0.0020 [-0.0126, 0.0082] | -2.4% [-14.7%, +9.6%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 49.4000 | 0.0004 [-0.0008, 0.0017] | +1.8% [-3.7%, +7.7%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 64.3000 | -0.0000 [-0.0024, 0.0025] | -0.1% [-6.4%, +6.8%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 57.4000 | 0.0002 [-0.0017, 0.0026] | +0.4% [-3.2%, +5.1%] | no detectable difference at this power |
| soybean_oil | 8 | 74 | 42.1000 | -0.0006 [-0.0044, 0.0046] | -0.8% [-5.5%, +5.7%] | no detectable difference at this power |
| soybean_oil | 13 | 72 | 20.8000 | -0.0054 [-0.0142, 0.0048] | -5.4% [-14.2%, +4.8%] | no detectable difference at this power |
| all | 1 | 75 | 48.4000 | 0.0001 [-0.0007, 0.0009] | +0.3% [-2.8%, +4.0%] | no detectable difference at this power |
| all | 2 | 75 | 60.1000 | -0.0008 [-0.0024, 0.0010] | -2.3% [-6.7%, +2.7%] | no detectable difference at this power |
| all | 4 | 75 | 41.6000 | -0.0008 [-0.0025, 0.0011] | -1.6% [-5.1%, +2.3%] | no detectable difference at this power |
| all | 8 | 74 | 32.6000 | -0.0013 [-0.0047, 0.0028] | -1.7% [-6.4%, +3.7%] | no detectable difference at this power |
| all | 13 | 72 | 15.9000 | -0.0037 [-0.0119, 0.0052] | -4.0% [-12.7%, +5.6%] | no detectable difference at this power |

#### m4_bps vs m5_linear_pool

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 62.8000 | -0.0004 [-0.0012, 0.0004] | -1.7% [-5.0%, +1.8%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 70.2000 | -0.0016 [-0.0030, -0.0001] | -4.6% [-8.8%, -0.2%] | m5_linear_pool better |
| palm_oil_usd | 4 | 75 | 47.1000 | -0.0017 [-0.0034, 0.0001] | -3.7% [-7.6%, +0.1%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 32.5000 | -0.0022 [-0.0064, 0.0020] | -3.2% [-9.3%, +2.9%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 12.1000 | -0.0026 [-0.0120, 0.0048] | -3.1% [-14.0%, +5.6%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 52.7000 | 0.0000 [-0.0009, 0.0009] | 0.0% [-4.3%, +4.2%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 55.8000 | -0.0003 [-0.0019, 0.0013] | -0.8% [-5.2%, +3.5%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 57.6000 | -0.0000 [-0.0016, 0.0018] | -0.1% [-3.1%, +3.6%] | no detectable difference at this power |
| soybean_oil | 8 | 74 | 41.2000 | -0.0005 [-0.0043, 0.0047] | -0.6% [-5.3%, +5.8%] | no detectable difference at this power |
| soybean_oil | 13 | 72 | 22.7000 | -0.0047 [-0.0120, 0.0033] | -4.7% [-11.9%, +3.3%] | no detectable difference at this power |
| all | 1 | 75 | 44.0000 | -0.0002 [-0.0008, 0.0005] | -0.9% [-3.4%, +2.2%] | no detectable difference at this power |
| all | 2 | 75 | 59.5000 | -0.0009 [-0.0022, 0.0003] | -2.7% [-6.1%, +0.9%] | no detectable difference at this power |
| all | 4 | 75 | 37.2000 | -0.0009 [-0.0024, 0.0008] | -1.8% [-4.9%, +1.6%] | no detectable difference at this power |
| all | 8 | 74 | 30.0000 | -0.0014 [-0.0046, 0.0024] | -1.8% [-6.2%, +3.2%] | no detectable difference at this power |
| all | 13 | 72 | 19.5000 | -0.0037 [-0.0097, 0.0021] | -3.9% [-10.4%, +2.2%] | no detectable difference at this power |

#### m2_chronos2_shortlist vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 73.9000 | 0.0001 [-0.0012, 0.0014] | +0.2% [-5.1%, +6.1%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 75.0000 | -0.0007 [-0.0021, 0.0007] | -1.9% [-6.1%, +2.1%] | no detectable difference at this power |
| palm_oil_usd | 4 | 75 | 75.0000 | -0.0005 [-0.0019, 0.0014] | -1.2% [-4.1%, +3.2%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 60.2000 | -0.0006 [-0.0025, 0.0020] | -0.9% [-3.7%, +2.9%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 33.5000 | -0.0022 [-0.0068, 0.0023] | -2.6% [-7.9%, +2.6%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 50.8000 | -0.0007 [-0.0025, 0.0012] | -2.9% [-11.4%, +5.3%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 71.1000 | -0.0013 [-0.0029, 0.0009] | -3.6% [-7.9%, +2.4%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 52.1000 | -0.0016 [-0.0034, 0.0012] | -3.0% [-6.5%, +2.3%] | no detectable difference at this power |
| soybean_oil | 8 | 74 | 49.2000 | -0.0020 [-0.0054, 0.0024] | -2.4% [-6.7%, +2.9%] | no detectable difference at this power |
| soybean_oil | 13 | 72 | 46.3000 | -0.0026 [-0.0067, 0.0027] | -2.6% [-6.7%, +2.7%] | no detectable difference at this power |
| all | 1 | 75 | 72.8000 | -0.0003 [-0.0014, 0.0010] | -1.3% [-6.2%, +4.2%] | no detectable difference at this power |
| all | 2 | 75 | 75.0000 | -0.0010 [-0.0020, 0.0004] | -2.8% [-5.7%, +1.1%] | no detectable difference at this power |
| all | 4 | 75 | 74.2000 | -0.0011 [-0.0021, 0.0007] | -2.2% [-4.4%, +1.4%] | no detectable difference at this power |
| all | 8 | 74 | 56.5000 | -0.0013 [-0.0033, 0.0013] | -1.7% [-4.4%, +1.8%] | no detectable difference at this power |
| all | 13 | 72 | 40.6000 | -0.0024 [-0.0051, 0.0009] | -2.6% [-5.5%, +1.0%] | no detectable difference at this power |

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

#### m3_driver vs m0_random_walk

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 75 | 75.0000 | 0.0000 [-0.0007, 0.0007] | +0.1% [-3.1%, +3.2%] | no detectable difference at this power |
| palm_oil_usd | 2 | 75 | 75.0000 | -0.0011 [-0.0020, -0.0001] | -3.2% [-5.9%, -0.3%] | m0_random_walk better |
| palm_oil_usd | 4 | 75 | 72.5000 | -0.0013 [-0.0023, 0.0001] | -2.9% [-5.1%, +0.1%] | no detectable difference at this power |
| palm_oil_usd | 8 | 74 | 51.4000 | -0.0020 [-0.0048, 0.0013] | -2.9% [-7.0%, +2.0%] | no detectable difference at this power |
| palm_oil_usd | 13 | 72 | 31.2000 | -0.0040 [-0.0126, 0.0073] | -4.7% [-14.7%, +8.4%] | no detectable difference at this power |
| soybean_oil | 1 | 75 | 75.0000 | 0.0001 [-0.0004, 0.0006] | +0.4% [-1.7%, +2.9%] | no detectable difference at this power |
| soybean_oil | 2 | 75 | 75.0000 | -0.0007 [-0.0017, 0.0003] | -2.1% [-4.9%, +0.9%] | no detectable difference at this power |
| soybean_oil | 4 | 75 | 75.0000 | -0.0000 [-0.0015, 0.0015] | 0.0% [-2.9%, +3.0%] | no detectable difference at this power |
| soybean_oil | 8 | 74 | 45.1000 | 0.0010 [-0.0037, 0.0051] | +1.2% [-4.5%, +6.2%] | no detectable difference at this power |
| soybean_oil | 13 | 72 | 22.7000 | -0.0033 [-0.0124, 0.0065] | -3.2% [-11.9%, +6.3%] | no detectable difference at this power |
| all | 1 | 75 | 75.0000 | 0.0001 [-0.0005, 0.0006] | +0.3% [-2.1%, +2.7%] | no detectable difference at this power |
| all | 2 | 75 | 75.0000 | -0.0009 [-0.0017, -0.0000] | -2.6% [-5.0%, 0.0%] | m0_random_walk better |
| all | 4 | 75 | 75.0000 | -0.0007 [-0.0016, 0.0004] | -1.4% [-3.3%, +0.8%] | no detectable difference at this power |
| all | 8 | 74 | 50.7000 | -0.0005 [-0.0031, 0.0018] | -0.7% [-4.2%, +2.3%] | no detectable difference at this power |
| all | 13 | 72 | 27.5000 | -0.0037 [-0.0101, 0.0037] | -3.9% [-10.6%, +3.9%] | no detectable difference at this power |

## Calibration comparisons

Coverage of the central 80% and 90% intervals, paired on the same origins: `candidate - baseline` > 0 means the candidate's interval holds the outcome more often. Which is better depends on where each sits against the nominal level, so read it with the per-model coverage CIs above.

### m4_bps vs m2_chronos2_shortlist

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.79 | 0.89 | 0.107 [0.027, 0.213] | m4_bps covers more |
| palm_oil_usd | 1 | 90% | 75 | 0.87 | 0.95 | 0.080 [0.013, 0.147] | m4_bps covers more |
| palm_oil_usd | 2 | 80% | 75 | 0.76 | 0.88 | 0.120 [0.053, 0.200] | m4_bps covers more |
| palm_oil_usd | 2 | 90% | 75 | 0.84 | 0.93 | 0.093 [0.040, 0.173] | m4_bps covers more |
| palm_oil_usd | 4 | 80% | 75 | 0.76 | 0.88 | 0.120 [0.040, 0.200] | m4_bps covers more |
| palm_oil_usd | 4 | 90% | 75 | 0.88 | 0.97 | 0.093 [0.040, 0.173] | m4_bps covers more |
| palm_oil_usd | 8 | 80% | 74 | 0.78 | 0.89 | 0.108 [0.041, 0.176] | m4_bps covers more |
| palm_oil_usd | 8 | 90% | 74 | 0.88 | 0.97 | 0.095 [0.027, 0.176] | m4_bps covers more |
| palm_oil_usd | 13 | 80% | 72 | 0.81 | 0.94 | 0.139 [0.042, 0.236] | m4_bps covers more |
| palm_oil_usd | 13 | 90% | 72 | 0.89 | 0.96 | 0.069 [0.014, 0.167] | m4_bps covers more |
| soybean_oil | 1 | 80% | 75 | 0.79 | 0.83 | 0.040 [-0.040, 0.120] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.91 | 0.93 | 0.027 [0.000, 0.067] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.72 | 0.84 | 0.120 [0.053, 0.200] | m4_bps covers more |
| soybean_oil | 2 | 90% | 75 | 0.85 | 0.91 | 0.053 [0.000, 0.107] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 75 | 0.71 | 0.76 | 0.053 [0.013, 0.107] | m4_bps covers more |
| soybean_oil | 4 | 90% | 75 | 0.81 | 0.85 | 0.040 [-0.027, 0.080] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 74 | 0.70 | 0.77 | 0.068 [-0.014, 0.176] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 74 | 0.85 | 0.91 | 0.054 [-0.014, 0.122] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 72 | 0.81 | 0.85 | 0.042 [-0.014, 0.111] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 72 | 0.89 | 0.93 | 0.042 [-0.014, 0.111] | no detectable difference at this power |
| all | 1 | 80% | 75 | 0.79 | 0.86 | 0.073 [0.007, 0.153] | m4_bps covers more |
| all | 1 | 90% | 75 | 0.89 | 0.94 | 0.053 [0.020, 0.093] | m4_bps covers more |
| all | 2 | 80% | 75 | 0.74 | 0.86 | 0.120 [0.060, 0.180] | m4_bps covers more |
| all | 2 | 90% | 75 | 0.85 | 0.92 | 0.073 [0.033, 0.120] | m4_bps covers more |
| all | 4 | 80% | 75 | 0.73 | 0.82 | 0.087 [0.033, 0.147] | m4_bps covers more |
| all | 4 | 90% | 75 | 0.85 | 0.91 | 0.067 [0.020, 0.113] | m4_bps covers more |
| all | 8 | 80% | 74 | 0.74 | 0.83 | 0.088 [0.041, 0.142] | m4_bps covers more |
| all | 8 | 90% | 74 | 0.86 | 0.94 | 0.074 [0.020, 0.142] | m4_bps covers more |
| all | 13 | 80% | 72 | 0.81 | 0.90 | 0.090 [0.035, 0.153] | m4_bps covers more |
| all | 13 | 90% | 72 | 0.89 | 0.94 | 0.056 [0.000, 0.132] | no detectable difference at this power |

### m4_bps vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.77 | 0.89 | 0.120 [0.053, 0.213] | m4_bps covers more |
| palm_oil_usd | 1 | 90% | 75 | 0.89 | 0.95 | 0.053 [0.000, 0.107] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 75 | 0.76 | 0.88 | 0.120 [0.053, 0.187] | m4_bps covers more |
| palm_oil_usd | 2 | 90% | 75 | 0.85 | 0.93 | 0.080 [0.027, 0.147] | m4_bps covers more |
| palm_oil_usd | 4 | 80% | 75 | 0.80 | 0.88 | 0.080 [0.027, 0.147] | m4_bps covers more |
| palm_oil_usd | 4 | 90% | 75 | 0.87 | 0.97 | 0.107 [0.053, 0.173] | m4_bps covers more |
| palm_oil_usd | 8 | 80% | 74 | 0.81 | 0.89 | 0.081 [0.027, 0.135] | m4_bps covers more |
| palm_oil_usd | 8 | 90% | 74 | 0.86 | 0.97 | 0.108 [0.041, 0.189] | m4_bps covers more |
| palm_oil_usd | 13 | 80% | 72 | 0.82 | 0.94 | 0.125 [0.042, 0.208] | m4_bps covers more |
| palm_oil_usd | 13 | 90% | 72 | 0.90 | 0.96 | 0.056 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 75 | 0.85 | 0.83 | -0.027 [-0.067, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.92 | 0.93 | 0.013 [-0.027, 0.053] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.73 | 0.84 | 0.107 [0.040, 0.187] | m4_bps covers more |
| soybean_oil | 2 | 90% | 75 | 0.84 | 0.91 | 0.067 [0.013, 0.160] | m4_bps covers more |
| soybean_oil | 4 | 80% | 75 | 0.67 | 0.76 | 0.093 [0.027, 0.200] | m4_bps covers more |
| soybean_oil | 4 | 90% | 75 | 0.79 | 0.85 | 0.067 [0.013, 0.133] | m4_bps covers more |
| soybean_oil | 8 | 80% | 74 | 0.65 | 0.77 | 0.122 [0.041, 0.243] | m4_bps covers more |
| soybean_oil | 8 | 90% | 74 | 0.73 | 0.91 | 0.176 [0.095, 0.284] | m4_bps covers more |
| soybean_oil | 13 | 80% | 72 | 0.75 | 0.85 | 0.097 [0.028, 0.181] | m4_bps covers more |
| soybean_oil | 13 | 90% | 72 | 0.83 | 0.93 | 0.097 [0.014, 0.208] | m4_bps covers more |
| all | 1 | 80% | 75 | 0.81 | 0.86 | 0.047 [0.007, 0.100] | m4_bps covers more |
| all | 1 | 90% | 75 | 0.91 | 0.94 | 0.033 [0.000, 0.060] | no detectable difference at this power |
| all | 2 | 80% | 75 | 0.75 | 0.86 | 0.113 [0.067, 0.173] | m4_bps covers more |
| all | 2 | 90% | 75 | 0.85 | 0.92 | 0.073 [0.033, 0.127] | m4_bps covers more |
| all | 4 | 80% | 75 | 0.73 | 0.82 | 0.087 [0.033, 0.167] | m4_bps covers more |
| all | 4 | 90% | 75 | 0.83 | 0.91 | 0.087 [0.047, 0.133] | m4_bps covers more |
| all | 8 | 80% | 74 | 0.73 | 0.83 | 0.101 [0.054, 0.162] | m4_bps covers more |
| all | 8 | 90% | 74 | 0.80 | 0.94 | 0.142 [0.081, 0.230] | m4_bps covers more |
| all | 13 | 80% | 72 | 0.78 | 0.90 | 0.111 [0.062, 0.167] | m4_bps covers more |
| all | 13 | 90% | 72 | 0.87 | 0.94 | 0.076 [0.021, 0.153] | m4_bps covers more |

### m4_bps vs m5_linear_pool

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.80 | 0.89 | 0.093 [0.027, 0.187] | m4_bps covers more |
| palm_oil_usd | 1 | 90% | 75 | 0.92 | 0.95 | 0.027 [0.000, 0.067] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 75 | 0.76 | 0.88 | 0.120 [0.053, 0.187] | m4_bps covers more |
| palm_oil_usd | 2 | 90% | 75 | 0.88 | 0.93 | 0.053 [0.013, 0.107] | m4_bps covers more |
| palm_oil_usd | 4 | 80% | 75 | 0.81 | 0.88 | 0.067 [0.013, 0.133] | m4_bps covers more |
| palm_oil_usd | 4 | 90% | 75 | 0.88 | 0.97 | 0.093 [0.040, 0.147] | m4_bps covers more |
| palm_oil_usd | 8 | 80% | 74 | 0.82 | 0.89 | 0.068 [0.027, 0.122] | m4_bps covers more |
| palm_oil_usd | 8 | 90% | 74 | 0.93 | 0.97 | 0.041 [0.000, 0.095] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 72 | 0.89 | 0.94 | 0.056 [0.000, 0.139] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 72 | 0.94 | 0.96 | 0.014 [0.000, 0.042] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 75 | 0.87 | 0.83 | -0.040 [-0.093, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.92 | 0.93 | 0.013 [-0.027, 0.053] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.77 | 0.84 | 0.067 [0.013, 0.147] | m4_bps covers more |
| soybean_oil | 2 | 90% | 75 | 0.87 | 0.91 | 0.040 [0.000, 0.107] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 75 | 0.68 | 0.76 | 0.080 [0.027, 0.160] | m4_bps covers more |
| soybean_oil | 4 | 90% | 75 | 0.80 | 0.85 | 0.053 [0.013, 0.107] | m4_bps covers more |
| soybean_oil | 8 | 80% | 74 | 0.66 | 0.77 | 0.108 [0.027, 0.216] | m4_bps covers more |
| soybean_oil | 8 | 90% | 74 | 0.74 | 0.91 | 0.162 [0.081, 0.270] | m4_bps covers more |
| soybean_oil | 13 | 80% | 72 | 0.72 | 0.85 | 0.125 [0.042, 0.236] | m4_bps covers more |
| soybean_oil | 13 | 90% | 72 | 0.83 | 0.93 | 0.097 [0.014, 0.208] | m4_bps covers more |
| all | 1 | 80% | 75 | 0.83 | 0.86 | 0.027 [-0.013, 0.080] | no detectable difference at this power |
| all | 1 | 90% | 75 | 0.92 | 0.94 | 0.020 [0.000, 0.047] | no detectable difference at this power |
| all | 2 | 80% | 75 | 0.77 | 0.86 | 0.093 [0.040, 0.160] | m4_bps covers more |
| all | 2 | 90% | 75 | 0.87 | 0.92 | 0.047 [0.020, 0.087] | m4_bps covers more |
| all | 4 | 80% | 75 | 0.75 | 0.82 | 0.073 [0.020, 0.147] | m4_bps covers more |
| all | 4 | 90% | 75 | 0.84 | 0.91 | 0.073 [0.040, 0.120] | m4_bps covers more |
| all | 8 | 80% | 74 | 0.74 | 0.83 | 0.088 [0.047, 0.142] | m4_bps covers more |
| all | 8 | 90% | 74 | 0.84 | 0.94 | 0.101 [0.054, 0.169] | m4_bps covers more |
| all | 13 | 80% | 72 | 0.81 | 0.90 | 0.090 [0.035, 0.153] | m4_bps covers more |
| all | 13 | 90% | 72 | 0.89 | 0.94 | 0.056 [0.014, 0.111] | m4_bps covers more |

### m2_chronos2_shortlist vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.77 | 0.79 | 0.013 [-0.093, 0.107] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 75 | 0.89 | 0.87 | -0.027 [-0.067, 0.000] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 75 | 0.76 | 0.76 | 0.000 [-0.013, 0.013] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 75 | 0.85 | 0.84 | -0.013 [-0.080, 0.053] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 75 | 0.80 | 0.76 | -0.040 [-0.080, 0.013] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 75 | 0.87 | 0.88 | 0.013 [-0.027, 0.067] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 74 | 0.81 | 0.78 | -0.027 [-0.081, 0.027] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 74 | 0.86 | 0.88 | 0.014 [0.000, 0.041] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 72 | 0.82 | 0.81 | -0.014 [-0.083, 0.042] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 72 | 0.90 | 0.89 | -0.014 [-0.042, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 75 | 0.85 | 0.79 | -0.067 [-0.133, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.92 | 0.91 | -0.013 [-0.080, 0.040] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.73 | 0.72 | -0.013 [-0.067, 0.053] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 75 | 0.84 | 0.85 | 0.013 [-0.040, 0.093] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 75 | 0.67 | 0.71 | 0.040 [0.000, 0.120] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 75 | 0.79 | 0.81 | 0.027 [0.000, 0.080] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 74 | 0.65 | 0.70 | 0.054 [0.014, 0.122] | m2_chronos2_shortlist covers more |
| soybean_oil | 8 | 90% | 74 | 0.73 | 0.85 | 0.122 [0.054, 0.216] | m2_chronos2_shortlist covers more |
| soybean_oil | 13 | 80% | 72 | 0.75 | 0.81 | 0.056 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 72 | 0.83 | 0.89 | 0.056 [0.014, 0.111] | m2_chronos2_shortlist covers more |
| all | 1 | 80% | 75 | 0.81 | 0.79 | -0.027 [-0.100, 0.040] | no detectable difference at this power |
| all | 1 | 90% | 75 | 0.91 | 0.89 | -0.020 [-0.053, 0.007] | no detectable difference at this power |
| all | 2 | 80% | 75 | 0.75 | 0.74 | -0.007 [-0.033, 0.027] | no detectable difference at this power |
| all | 2 | 90% | 75 | 0.85 | 0.85 | 0.000 [-0.040, 0.047] | no detectable difference at this power |
| all | 4 | 80% | 75 | 0.73 | 0.73 | 0.000 [-0.027, 0.040] | no detectable difference at this power |
| all | 4 | 90% | 75 | 0.83 | 0.85 | 0.020 [0.000, 0.060] | no detectable difference at this power |
| all | 8 | 80% | 74 | 0.73 | 0.74 | 0.014 [-0.020, 0.068] | no detectable difference at this power |
| all | 8 | 90% | 74 | 0.80 | 0.86 | 0.068 [0.034, 0.115] | m2_chronos2_shortlist covers more |
| all | 13 | 80% | 72 | 0.78 | 0.81 | 0.021 [-0.021, 0.062] | no detectable difference at this power |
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

### m3_driver vs m0_random_walk

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 75 | 0.77 | 0.83 | 0.053 [0.013, 0.107] | m3_driver covers more |
| palm_oil_usd | 1 | 90% | 75 | 0.91 | 0.91 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 75 | 0.79 | 0.83 | 0.040 [0.000, 0.093] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 75 | 0.85 | 0.89 | 0.040 [0.000, 0.093] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 75 | 0.81 | 0.85 | 0.040 [0.000, 0.093] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 75 | 0.91 | 0.88 | -0.027 [-0.067, 0.000] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 74 | 0.85 | 0.86 | 0.014 [-0.041, 0.081] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 74 | 0.92 | 0.91 | -0.014 [-0.068, 0.027] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 72 | 0.85 | 0.86 | 0.014 [-0.028, 0.097] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 72 | 0.94 | 0.93 | -0.014 [-0.042, 0.042] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 75 | 0.77 | 0.76 | -0.013 [-0.040, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 75 | 0.87 | 0.88 | 0.013 [0.000, 0.040] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 75 | 0.69 | 0.76 | 0.067 [0.013, 0.133] | m3_driver covers more |
| soybean_oil | 2 | 90% | 75 | 0.84 | 0.85 | 0.013 [0.000, 0.040] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 75 | 0.67 | 0.71 | 0.040 [-0.013, 0.107] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 75 | 0.80 | 0.83 | 0.027 [-0.027, 0.107] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 74 | 0.64 | 0.72 | 0.081 [0.014, 0.162] | m3_driver covers more |
| soybean_oil | 8 | 90% | 74 | 0.78 | 0.80 | 0.014 [-0.027, 0.068] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 72 | 0.64 | 0.68 | 0.042 [-0.028, 0.125] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 72 | 0.76 | 0.81 | 0.042 [-0.014, 0.111] | no detectable difference at this power |
| all | 1 | 80% | 75 | 0.77 | 0.79 | 0.020 [-0.007, 0.047] | no detectable difference at this power |
| all | 1 | 90% | 75 | 0.89 | 0.89 | 0.007 [0.000, 0.020] | no detectable difference at this power |
| all | 2 | 80% | 75 | 0.74 | 0.79 | 0.053 [0.027, 0.093] | m3_driver covers more |
| all | 2 | 90% | 75 | 0.85 | 0.87 | 0.027 [0.000, 0.060] | no detectable difference at this power |
| all | 4 | 80% | 75 | 0.74 | 0.78 | 0.040 [0.007, 0.080] | m3_driver covers more |
| all | 4 | 90% | 75 | 0.85 | 0.85 | 0.000 [-0.033, 0.047] | no detectable difference at this power |
| all | 8 | 80% | 74 | 0.74 | 0.79 | 0.047 [0.007, 0.101] | m3_driver covers more |
| all | 8 | 90% | 74 | 0.85 | 0.85 | 0.000 [-0.034, 0.041] | no detectable difference at this power |
| all | 13 | 80% | 72 | 0.74 | 0.77 | 0.028 [-0.014, 0.090] | no detectable difference at this power |
| all | 13 | 90% | 72 | 0.85 | 0.87 | 0.014 [-0.021, 0.062] | no detectable difference at this power |

## By regime

Mean CRPS by window, with origins assigned by their date (at long horizons an origin near a boundary resolves in the next window). `origins` gives the first and last origin each row covers; windows are cut at the bounds of the test period, so a window's name can span more years than its rows. The post-release windows are the only ones where Chronos-2's pretraining cannot have seen the outcomes; they are small, so read them as a check, not a verdict.

| series_id | horizon | model | window | origins | n | CRPS [95% CI] |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0397 [0.0307, 0.0540] |
| palm_oil_usd | 1 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0396 [0.0317, 0.0523] |
| palm_oil_usd | 1 | m2_chronos2_shortlist | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0401 [0.0327, 0.0520] |
| palm_oil_usd | 1 | m3_driver | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0379 [0.0286, 0.0522] |
| palm_oil_usd | 1 | m4_bps | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0383 [0.0300, 0.0515] |
| palm_oil_usd | 1 | m5_linear_pool | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0393 [0.0314, 0.0522] |
| palm_oil_usd | 2 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0544 [0.0373, 0.0801] |
| palm_oil_usd | 2 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0547 [0.0393, 0.0788] |
| palm_oil_usd | 2 | m2_chronos2_shortlist | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0563 [0.0402, 0.0804] |
| palm_oil_usd | 2 | m3_driver | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0544 [0.0383, 0.0788] |
| palm_oil_usd | 2 | m4_bps | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0543 [0.0381, 0.0796] |
| palm_oil_usd | 2 | m5_linear_pool | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0547 [0.0394, 0.0788] |
| palm_oil_usd | 4 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0688 [0.0495, 0.1032] |
| palm_oil_usd | 4 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0709 [0.0518, 0.1061] |
| palm_oil_usd | 4 | m2_chronos2_shortlist | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0729 [0.0521, 0.1065] |
| palm_oil_usd | 4 | m3_driver | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0704 [0.0504, 0.1046] |
| palm_oil_usd | 4 | m4_bps | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0702 [0.0489, 0.1077] |
| palm_oil_usd | 4 | m5_linear_pool | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0706 [0.0514, 0.1053] |
| palm_oil_usd | 8 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1016 [0.0714, 0.1649] |
| palm_oil_usd | 8 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1059 [0.0766, 0.1673] |
| palm_oil_usd | 8 | m2_chronos2_shortlist | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1090 [0.0794, 0.1668] |
| palm_oil_usd | 8 | m3_driver | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1053 [0.0731, 0.1714] |
| palm_oil_usd | 8 | m4_bps | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1026 [0.0680, 0.1712] |
| palm_oil_usd | 8 | m5_linear_pool | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1054 [0.0755, 0.1680] |
| palm_oil_usd | 13 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1346 [0.0838, 0.2217] |
| palm_oil_usd | 13 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1345 [0.0900, 0.2092] |
| palm_oil_usd | 13 | m2_chronos2_shortlist | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1425 [0.0984, 0.2131] |
| palm_oil_usd | 13 | m3_driver | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1321 [0.0799, 0.2119] |
| palm_oil_usd | 13 | m4_bps | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1332 [0.0762, 0.2319] |
| palm_oil_usd | 13 | m5_linear_pool | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1315 [0.0829, 0.2088] |
| soybean_oil | 1 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0307 [0.0235, 0.0375] |
| soybean_oil | 1 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0297 [0.0255, 0.0347] |
| soybean_oil | 1 | m2_chronos2_shortlist | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0325 [0.0260, 0.0409] |
| soybean_oil | 1 | m3_driver | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0299 [0.0227, 0.0364] |
| soybean_oil | 1 | m4_bps | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0294 [0.0237, 0.0343] |
| soybean_oil | 1 | m5_linear_pool | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0294 [0.0247, 0.0345] |
| soybean_oil | 2 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0505 [0.0360, 0.0635] |
| soybean_oil | 2 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0523 [0.0380, 0.0664] |
| soybean_oil | 2 | m2_chronos2_shortlist | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0559 [0.0390, 0.0721] |
| soybean_oil | 2 | m3_driver | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0510 [0.0359, 0.0629] |
| soybean_oil | 2 | m4_bps | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0515 [0.0373, 0.0653] |
| soybean_oil | 2 | m5_linear_pool | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0515 [0.0367, 0.0644] |
| soybean_oil | 4 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0627 [0.0449, 0.0804] |
| soybean_oil | 4 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0635 [0.0515, 0.0754] |
| soybean_oil | 4 | m2_chronos2_shortlist | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0670 [0.0515, 0.0812] |
| soybean_oil | 4 | m3_driver | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0630 [0.0462, 0.0796] |
| soybean_oil | 4 | m4_bps | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0615 [0.0479, 0.0737] |
| soybean_oil | 4 | m5_linear_pool | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.0630 [0.0506, 0.0749] |
| soybean_oil | 8 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1034 [0.0630, 0.1396] |
| soybean_oil | 8 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1013 [0.0709, 0.1240] |
| soybean_oil | 8 | m2_chronos2_shortlist | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1068 [0.0749, 0.1328] |
| soybean_oil | 8 | m3_driver | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1004 [0.0636, 0.1345] |
| soybean_oil | 8 | m4_bps | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1017 [0.0703, 0.1240] |
| soybean_oil | 8 | m5_linear_pool | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1014 [0.0706, 0.1242] |
| soybean_oil | 13 | m0_random_walk | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1322 [0.0793, 0.1677] |
| soybean_oil | 13 | m1_chronos2 | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1267 [0.0741, 0.1566] |
| soybean_oil | 13 | m2_chronos2_shortlist | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1329 [0.0803, 0.1662] |
| soybean_oil | 13 | m3_driver | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1372 [0.0803, 0.1801] |
| soybean_oil | 13 | m4_bps | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1373 [0.0864, 0.1679] |
| soybean_oil | 13 | m5_linear_pool | volatile 2020-22 | 2021-01-22 to 2022-12-23 | 26 | 0.1281 [0.0754, 0.1612] |
| palm_oil_usd | 1 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0147 [0.0122, 0.0172] |
| palm_oil_usd | 1 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0152 [0.0126, 0.0174] |
| palm_oil_usd | 1 | m2_chronos2_shortlist | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0149 [0.0122, 0.0175] |
| palm_oil_usd | 1 | m3_driver | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0156 [0.0132, 0.0179] |
| palm_oil_usd | 1 | m4_bps | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0163 [0.0139, 0.0185] |
| palm_oil_usd | 1 | m5_linear_pool | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0152 [0.0127, 0.0174] |
| palm_oil_usd | 2 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0236 [0.0191, 0.0294] |
| palm_oil_usd | 2 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0236 [0.0189, 0.0290] |
| palm_oil_usd | 2 | m2_chronos2_shortlist | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0238 [0.0191, 0.0302] |
| palm_oil_usd | 2 | m3_driver | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0252 [0.0209, 0.0310] |
| palm_oil_usd | 2 | m4_bps | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0263 [0.0221, 0.0310] |
| palm_oil_usd | 2 | m5_linear_pool | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0237 [0.0190, 0.0291] |
| palm_oil_usd | 4 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0333 [0.0276, 0.0417] |
| palm_oil_usd | 4 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0315 [0.0259, 0.0394] |
| palm_oil_usd | 4 | m2_chronos2_shortlist | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0312 [0.0259, 0.0385] |
| palm_oil_usd | 4 | m3_driver | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0345 [0.0289, 0.0427] |
| palm_oil_usd | 4 | m4_bps | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0345 [0.0292, 0.0419] |
| palm_oil_usd | 4 | m5_linear_pool | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0317 [0.0262, 0.0397] |
| palm_oil_usd | 8 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0499 [0.0424, 0.0602] |
| palm_oil_usd | 8 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0488 [0.0411, 0.0592] |
| palm_oil_usd | 8 | m2_chronos2_shortlist | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0481 [0.0399, 0.0588] |
| palm_oil_usd | 8 | m3_driver | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0509 [0.0442, 0.0604] |
| palm_oil_usd | 8 | m4_bps | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0535 [0.0459, 0.0634] |
| palm_oil_usd | 8 | m5_linear_pool | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0486 [0.0413, 0.0586] |
| palm_oil_usd | 13 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0589 [0.0504, 0.0692] |
| palm_oil_usd | 13 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0589 [0.0501, 0.0698] |
| palm_oil_usd | 13 | m2_chronos2_shortlist | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0579 [0.0490, 0.0686] |
| palm_oil_usd | 13 | m3_driver | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0666 [0.0588, 0.0752] |
| palm_oil_usd | 13 | m4_bps | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0628 [0.0574, 0.0687] |
| palm_oil_usd | 13 | m5_linear_pool | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0597 [0.0551, 0.0657] |
| soybean_oil | 1 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0173 [0.0140, 0.0217] |
| soybean_oil | 1 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0182 [0.0144, 0.0235] |
| soybean_oil | 1 | m2_chronos2_shortlist | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0177 [0.0144, 0.0223] |
| soybean_oil | 1 | m3_driver | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0175 [0.0143, 0.0216] |
| soybean_oil | 1 | m4_bps | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0178 [0.0145, 0.0223] |
| soybean_oil | 1 | m5_linear_pool | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0178 [0.0143, 0.0226] |
| soybean_oil | 2 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0275 [0.0229, 0.0340] |
| soybean_oil | 2 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0281 [0.0229, 0.0353] |
| soybean_oil | 2 | m2_chronos2_shortlist | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0282 [0.0225, 0.0358] |
| soybean_oil | 2 | m3_driver | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0284 [0.0237, 0.0347] |
| soybean_oil | 2 | m4_bps | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0286 [0.0243, 0.0346] |
| soybean_oil | 2 | m5_linear_pool | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0281 [0.0232, 0.0350] |
| soybean_oil | 4 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0461 [0.0377, 0.0565] |
| soybean_oil | 4 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0458 [0.0367, 0.0574] |
| soybean_oil | 4 | m2_chronos2_shortlist | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0463 [0.0370, 0.0583] |
| soybean_oil | 4 | m3_driver | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0460 [0.0376, 0.0561] |
| soybean_oil | 4 | m4_bps | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0465 [0.0385, 0.0562] |
| soybean_oil | 4 | m5_linear_pool | recent 2023- | 2023-01-20 to 2026-09-25 | 49 | 0.0456 [0.0368, 0.0569] |
| soybean_oil | 8 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0698 [0.0535, 0.0893] |
| soybean_oil | 8 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0686 [0.0528, 0.0879] |
| soybean_oil | 8 | m2_chronos2_shortlist | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0687 [0.0530, 0.0880] |
| soybean_oil | 8 | m3_driver | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0700 [0.0555, 0.0876] |
| soybean_oil | 8 | m4_bps | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0693 [0.0561, 0.0842] |
| soybean_oil | 8 | m5_linear_pool | recent 2023- | 2023-01-20 to 2026-08-28 | 48 | 0.0687 [0.0529, 0.0878] |
| soybean_oil | 13 | m0_random_walk | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0881 [0.0629, 0.1166] |
| soybean_oil | 13 | m1_chronos2 | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0852 [0.0609, 0.1147] |
| soybean_oil | 13 | m2_chronos2_shortlist | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0857 [0.0621, 0.1156] |
| soybean_oil | 13 | m3_driver | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0906 [0.0671, 0.1184] |
| soybean_oil | 13 | m4_bps | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0876 [0.0673, 0.1103] |
| soybean_oil | 13 | m5_linear_pool | recent 2023- | 2023-01-20 to 2026-07-03 | 46 | 0.0855 [0.0617, 0.1145] |
| palm_oil_usd | 1 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0138 [0.0112, 0.0153] |
| palm_oil_usd | 1 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0141 [0.0100, 0.0155] |
| palm_oil_usd | 1 | m2_chronos2_shortlist | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0139 [0.0100, 0.0167] |
| palm_oil_usd | 1 | m3_driver | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0143 [0.0118, 0.0160] |
| palm_oil_usd | 1 | m4_bps | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0144 [0.0115, 0.0156] |
| palm_oil_usd | 1 | m5_linear_pool | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0139 [0.0105, 0.0151] |
| palm_oil_usd | 2 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0189 [0.0139, 0.0250] |
| palm_oil_usd | 2 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0192 [0.0122, 0.0262] |
| palm_oil_usd | 2 | m2_chronos2_shortlist | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0186 [0.0121, 0.0273] |
| palm_oil_usd | 2 | m3_driver | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0204 [0.0159, 0.0265] |
| palm_oil_usd | 2 | m4_bps | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0212 [0.0160, 0.0262] |
| palm_oil_usd | 2 | m5_linear_pool | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0192 [0.0125, 0.0261] |
| palm_oil_usd | 4 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0254 [0.0198, 0.0336] |
| palm_oil_usd | 4 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0250 [0.0167, 0.0355] |
| palm_oil_usd | 4 | m2_chronos2_shortlist | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0251 [0.0169, 0.0395] |
| palm_oil_usd | 4 | m3_driver | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0279 [0.0228, 0.0346] |
| palm_oil_usd | 4 | m4_bps | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0265 [0.0202, 0.0346] |
| palm_oil_usd | 4 | m5_linear_pool | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0250 [0.0174, 0.0351] |
| palm_oil_usd | 8 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0412 [0.0299, 0.0597] |
| palm_oil_usd | 8 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0431 [0.0248, 0.0693] |
| palm_oil_usd | 8 | m2_chronos2_shortlist | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0417 [0.0249, 0.0712] |
| palm_oil_usd | 8 | m3_driver | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0450 [0.0357, 0.0595] |
| palm_oil_usd | 8 | m4_bps | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0425 [0.0324, 0.0575] |
| palm_oil_usd | 8 | m5_linear_pool | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0422 [0.0264, 0.0655] |
| palm_oil_usd | 13 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0493 [0.0383, 0.0698] |
| palm_oil_usd | 13 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0520 [0.0304, 0.0884] |
| palm_oil_usd | 13 | m2_chronos2_shortlist | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0499 [0.0334, 0.0809] |
| palm_oil_usd | 13 | m3_driver | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0824 [0.0671, 0.1085] |
| palm_oil_usd | 13 | m4_bps | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0527 [0.0452, 0.0669] |
| palm_oil_usd | 13 | m5_linear_pool | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.0609 [0.0561, 0.0770] |
| soybean_oil | 1 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0149 [0.0127, 0.0195] |
| soybean_oil | 1 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0173 [0.0144, 0.0233] |
| soybean_oil | 1 | m2_chronos2_shortlist | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0188 [0.0144, 0.0280] |
| soybean_oil | 1 | m3_driver | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0152 [0.0127, 0.0198] |
| soybean_oil | 1 | m4_bps | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0157 [0.0132, 0.0209] |
| soybean_oil | 1 | m5_linear_pool | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0163 [0.0135, 0.0216] |
| soybean_oil | 2 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0246 [0.0187, 0.0366] |
| soybean_oil | 2 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0267 [0.0199, 0.0409] |
| soybean_oil | 2 | m2_chronos2_shortlist | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0289 [0.0203, 0.0458] |
| soybean_oil | 2 | m3_driver | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0256 [0.0196, 0.0378] |
| soybean_oil | 2 | m4_bps | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0259 [0.0201, 0.0378] |
| soybean_oil | 2 | m5_linear_pool | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0260 [0.0194, 0.0394] |
| soybean_oil | 4 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0544 [0.0392, 0.0778] |
| soybean_oil | 4 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0562 [0.0406, 0.0824] |
| soybean_oil | 4 | m2_chronos2_shortlist | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0587 [0.0451, 0.0831] |
| soybean_oil | 4 | m3_driver | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0524 [0.0393, 0.0736] |
| soybean_oil | 4 | m4_bps | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0548 [0.0415, 0.0764] |
| soybean_oil | 4 | m5_linear_pool | post Chronos-2 release | 2025-10-24 to 2026-09-25 | 13 | 0.0551 [0.0401, 0.0801] |
| soybean_oil | 8 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0882 [0.0600, 0.1375] |
| soybean_oil | 8 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0905 [0.0676, 0.1350] |
| soybean_oil | 8 | m2_chronos2_shortlist | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0885 [0.0645, 0.1350] |
| soybean_oil | 8 | m3_driver | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0825 [0.0586, 0.1224] |
| soybean_oil | 8 | m4_bps | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0850 [0.0690, 0.1176] |
| soybean_oil | 8 | m5_linear_pool | post Chronos-2 release | 2025-10-24 to 2026-08-28 | 12 | 0.0898 [0.0666, 0.1343] |
| soybean_oil | 13 | m0_random_walk | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1109 [0.0646, 0.1926] |
| soybean_oil | 13 | m1_chronos2 | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1173 [0.0620, 0.2094] |
| soybean_oil | 13 | m2_chronos2_shortlist | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1196 [0.0662, 0.2092] |
| soybean_oil | 13 | m3_driver | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1182 [0.0823, 0.2038] |
| soybean_oil | 13 | m4_bps | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1050 [0.0620, 0.1757] |
| soybean_oil | 13 | m5_linear_pool | post Chronos-2 release | 2025-10-24 to 2026-07-03 | 10 | 0.1144 [0.0620, 0.2025] |
| palm_oil_usd | 1 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0137 [0.0112, 0.0152] |
| palm_oil_usd | 1 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0133 [0.0096, 0.0140] |
| palm_oil_usd | 1 | m2_chronos2_shortlist | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0138 [0.0097, 0.0164] |
| palm_oil_usd | 1 | m3_driver | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0141 [0.0118, 0.0159] |
| palm_oil_usd | 1 | m4_bps | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0141 [0.0112, 0.0150] |
| palm_oil_usd | 1 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0134 [0.0101, 0.0143] |
| palm_oil_usd | 2 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0177 [0.0138, 0.0231] |
| palm_oil_usd | 2 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0170 [0.0121, 0.0232] |
| palm_oil_usd | 2 | m2_chronos2_shortlist | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0174 [0.0119, 0.0264] |
| palm_oil_usd | 2 | m3_driver | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0195 [0.0158, 0.0250] |
| palm_oil_usd | 2 | m4_bps | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0195 [0.0159, 0.0239] |
| palm_oil_usd | 2 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0171 [0.0124, 0.0233] |
| palm_oil_usd | 4 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0251 [0.0197, 0.0346] |
| palm_oil_usd | 4 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0239 [0.0167, 0.0368] |
| palm_oil_usd | 4 | m2_chronos2_shortlist | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0250 [0.0165, 0.0409] |
| palm_oil_usd | 4 | m3_driver | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0276 [0.0229, 0.0351] |
| palm_oil_usd | 4 | m4_bps | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0258 [0.0203, 0.0356] |
| palm_oil_usd | 4 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0241 [0.0174, 0.0362] |
| palm_oil_usd | 8 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0412 [0.0296, 0.0615] |
| palm_oil_usd | 8 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0419 [0.0243, 0.0728] |
| palm_oil_usd | 8 | m2_chronos2_shortlist | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0420 [0.0248, 0.0749] |
| palm_oil_usd | 8 | m3_driver | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0446 [0.0348, 0.0615] |
| palm_oil_usd | 8 | m4_bps | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0418 [0.0320, 0.0593] |
| palm_oil_usd | 8 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0412 [0.0262, 0.0685] |
| palm_oil_usd | 13 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0508 [0.0380, 0.0681] |
| palm_oil_usd | 13 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0546 [0.0297, 0.0881] |
| palm_oil_usd | 13 | m2_chronos2_shortlist | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0529 [0.0326, 0.0821] |
| palm_oil_usd | 13 | m3_driver | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0854 [0.0698, 0.1090] |
| palm_oil_usd | 13 | m4_bps | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0529 [0.0445, 0.0652] |
| palm_oil_usd | 13 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.0631 [0.0556, 0.0774] |
| soybean_oil | 1 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0149 [0.0136, 0.0198] |
| soybean_oil | 1 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0175 [0.0164, 0.0236] |
| soybean_oil | 1 | m2_chronos2_shortlist | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0194 [0.0163, 0.0286] |
| soybean_oil | 1 | m3_driver | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0153 [0.0136, 0.0204] |
| soybean_oil | 1 | m4_bps | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0157 [0.0144, 0.0211] |
| soybean_oil | 1 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0164 [0.0150, 0.0220] |
| soybean_oil | 2 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0250 [0.0212, 0.0360] |
| soybean_oil | 2 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0274 [0.0238, 0.0408] |
| soybean_oil | 2 | m2_chronos2_shortlist | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0302 [0.0246, 0.0466] |
| soybean_oil | 2 | m3_driver | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0261 [0.0213, 0.0385] |
| soybean_oil | 2 | m4_bps | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0262 [0.0224, 0.0374] |
| soybean_oil | 2 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0266 [0.0227, 0.0390] |
| soybean_oil | 4 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0575 [0.0369, 0.0790] |
| soybean_oil | 4 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0598 [0.0381, 0.0832] |
| soybean_oil | 4 | m2_chronos2_shortlist | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0625 [0.0422, 0.0835] |
| soybean_oil | 4 | m3_driver | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0553 [0.0376, 0.0738] |
| soybean_oil | 4 | m4_bps | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0579 [0.0400, 0.0778] |
| soybean_oil | 4 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-09-25 | 12 | 0.0586 [0.0377, 0.0810] |
| soybean_oil | 8 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0894 [0.0574, 0.1403] |
| soybean_oil | 8 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0912 [0.0658, 0.1377] |
| soybean_oil | 8 | m2_chronos2_shortlist | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0904 [0.0630, 0.1372] |
| soybean_oil | 8 | m3_driver | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0828 [0.0560, 0.1251] |
| soybean_oil | 8 | m4_bps | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0852 [0.0671, 0.1194] |
| soybean_oil | 8 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-08-28 | 11 | 0.0906 [0.0650, 0.1372] |
| soybean_oil | 13 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1194 [0.0616, 0.1970] |
| soybean_oil | 13 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1271 [0.0607, 0.2143] |
| soybean_oil | 13 | m2_chronos2_shortlist | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1287 [0.0634, 0.2130] |
| soybean_oil | 13 | m3_driver | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1276 [0.0748, 0.2090] |
| soybean_oil | 13 | m4_bps | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1129 [0.0616, 0.1825] |
| soybean_oil | 13 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 2025-11-21 to 2026-07-03 | 9 | 0.1238 [0.0598, 0.2098] |

