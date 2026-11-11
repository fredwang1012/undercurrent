# Evaluation: shortlist_bps (validation period: origins up to 2020-12-31)

This report covers the validation period: origins up to 2020-12-31. Every table, ranking, interval and figure below uses these origins only. The split is by origin date, so at h = 8 and 13 the outcomes of the last 2020 origins are prices from early 2021.

Models: m0_random_walk, m1_chronos2, m2_chronos2_shortlist, m3_driver, m4_bps, m5_linear_pool. Horizons (weeks): 1, 2, 4, 8, 13. Scored origins 2017-12-29 to 2020-12-25.

Target: h-week log return. CRPS is twice the mean pinball loss over 99 quantiles (lower is better). Coverage is the share of outcomes inside the central interval (nominal 0.80 / 0.90). PIT tails are the shares of outcomes in the bottom and top decile of the forecast (nominal 0.10 each).

Every number is shown as `value [95% CI]`: a moving-block bootstrap over origins (block 4 origins, 5000 resamples, seed 20261016), which keeps the serial dependence between neighbouring origins. `all` averages the series at each origin and resamples them together. Fewer than 8 origins give no interval.

## Headline: h = 4 weeks

Per-model CIs say how precisely each score is known. To compare two models use the paired differences below: they share origins, so they are much tighter than the overlap of two separate intervals suggests.

| model | palm_oil_usd CRPS | palm_oil_usd cover 90% | soybean_oil CRPS | soybean_oil cover 90% | all CRPS | all cover 90% |
|---|---|---|---|---|---|---|
| m0_random_walk | 0.0480 [0.0353, 0.0646] | 0.88 [0.72, 0.97] | 0.0316 [0.0223, 0.0421] | 0.95 [0.88, 1.00] | 0.0398 [0.0291, 0.0532] | 0.91 [0.81, 0.99] |
| m1_chronos2 | 0.0444 [0.0314, 0.0618] | 0.80 [0.62, 0.93] | 0.0300 [0.0195, 0.0426] | 0.82 [0.68, 0.95] | 0.0372 [0.0257, 0.0524] | 0.81 [0.65, 0.94] |
| m2_chronos2_shortlist | 0.0441 [0.0316, 0.0609] | 0.85 [0.70, 0.95] | 0.0294 [0.0198, 0.0426] | 0.88 [0.75, 0.97] | 0.0368 [0.0259, 0.0517] | 0.86 [0.74, 0.95] |
| m3_driver | 0.0482 [0.0352, 0.0646] | 0.85 [0.68, 0.97] | 0.0325 [0.0235, 0.0430] | 0.93 [0.82, 1.00] | 0.0404 [0.0295, 0.0538] | 0.89 [0.76, 0.97] |
| m4_bps | 0.0468 [0.0341, 0.0637] | 0.80 [0.62, 0.93] | 0.0310 [0.0202, 0.0434] | 0.88 [0.72, 0.97] | 0.0389 [0.0275, 0.0534] | 0.84 [0.68, 0.95] |
| m5_linear_pool | 0.0454 [0.0324, 0.0624] | 0.82 [0.65, 0.95] | 0.0301 [0.0195, 0.0426] | 0.85 [0.70, 0.97] | 0.0378 [0.0262, 0.0526] | 0.84 [0.68, 0.96] |

## Chronos-2's rank

Rank of m1_chronos2 (Chronos-2 on the target alone, zero-shot) by mean CRPS, out of the number of models scored at that series and horizon (1 = lowest CRPS). A rank orders the means only; whether a gap is larger than chance is in the paired column of the model ranking below.

| series_id | h = 1 | h = 2 | h = 4 | h = 8 | h = 13 |
|---|---|---|---|---|---|
| palm_oil_usd | 2 of 6 | 2 of 6 | 2 of 6 | 2 of 6 | 5 of 6 |
| soybean_oil | 2 of 6 | 5 of 6 | 2 of 6 | 2 of 6 | 5 of 6 |
| all | 1 of 6 | 2 of 6 | 2 of 6 | 2 of 6 | 6 of 6 |

## Forecast figures

Each figure shows forecasts of the h-week log return, log P(t+h) - log P(t), by forecast origin t: the median line, the 80% and 90% bands, and the realised return as dots. The bands join forecasts made 4 weeks apart. A return of 0.10 is about a 10% price change. The figures show returns only, not prices.

![Chronos-2 zero-shot (no drivers), palm oil, 1-week forecasts](figures/shortlist_bps_validation/m1_chronos2_palm_oil_usd_h1.png)

![Chronos-2 zero-shot (no drivers), palm oil, 4-week forecasts](figures/shortlist_bps_validation/m1_chronos2_palm_oil_usd_h4.png)

![Chronos-2 zero-shot (no drivers), palm oil, 13-week forecasts](figures/shortlist_bps_validation/m1_chronos2_palm_oil_usd_h13.png)

![m1_chronos2, m2_chronos2_shortlist, m4_bps, palm oil, 4-week forecasts](figures/shortlist_bps_validation/compare_palm_oil_usd_h4.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 1-week forecasts](figures/shortlist_bps_validation/m1_chronos2_soybean_oil_h1.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 4-week forecasts](figures/shortlist_bps_validation/m1_chronos2_soybean_oil_h4.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 13-week forecasts](figures/shortlist_bps_validation/m1_chronos2_soybean_oil_h13.png)

![m1_chronos2, m2_chronos2_shortlist, m4_bps, soybean oil, 4-week forecasts](figures/shortlist_bps_validation/compare_soybean_oil_h4.png)

## Model ranking

Per series and horizon, models sorted by mean CRPS (rank 1 = lowest). `CRPS gain vs m1_chronos2` is the paired difference against m1_chronos2 on the origins scored for both, (m1_chronos2 CRPS - model CRPS) / m1_chronos2 mean CRPS: positive = lower CRPS than m1_chronos2. `better` / `worse` mean the 95% CI excludes 0; otherwise there is no detectable difference at this power. Each verdict is a separate comparison, not adjusted for the 75 comparisons in this table, so about 5% of them (about 4) may read better or worse by chance alone.

| series_id | horizon | rank | model | n | CRPS [95% CI] | CRPS gain vs m1_chronos2 [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 1 | m2_chronos2_shortlist | 40 | 0.0224 [0.0144, 0.0340] | +1.0% [-5.5%, +6.2%] | no detectable difference |
| palm_oil_usd | 1 | 2 | m1_chronos2 | 40 | 0.0227 [0.0143, 0.0342] |  | reference |
| palm_oil_usd | 1 | 3 | m5_linear_pool | 40 | 0.0236 [0.0150, 0.0353] | -4.1% [-6.5%, -0.8%] | worse |
| palm_oil_usd | 1 | 4 | m4_bps | 40 | 0.0236 [0.0155, 0.0347] | -4.3% [-7.8%, +0.2%] | no detectable difference |
| palm_oil_usd | 1 | 5 | m0_random_walk | 40 | 0.0242 [0.0155, 0.0357] | -7.0% [-12.5%, -0.1%] | worse |
| palm_oil_usd | 1 | 6 | m3_driver | 40 | 0.0253 [0.0162, 0.0379] | -11.8% [-20.1%, -4.0%] | worse |
| palm_oil_usd | 2 | 1 | m2_chronos2_shortlist | 40 | 0.0305 [0.0218, 0.0398] | +2.0% [-3.7%, +7.1%] | no detectable difference |
| palm_oil_usd | 2 | 2 | m1_chronos2 | 40 | 0.0312 [0.0219, 0.0406] |  | reference |
| palm_oil_usd | 2 | 3 | m5_linear_pool | 40 | 0.0314 [0.0221, 0.0409] | -0.6% [-1.3%, -0.2%] | worse |
| palm_oil_usd | 2 | 4 | m4_bps | 40 | 0.0321 [0.0231, 0.0416] | -3.1% [-8.6%, +0.2%] | no detectable difference |
| palm_oil_usd | 2 | 5 | m3_driver | 40 | 0.0329 [0.0244, 0.0412] | -5.5% [-13.3%, +3.9%] | no detectable difference |
| palm_oil_usd | 2 | 6 | m0_random_walk | 40 | 0.0344 [0.0248, 0.0437] | -10.5% [-15.0%, -5.3%] | worse |
| palm_oil_usd | 4 | 1 | m2_chronos2_shortlist | 40 | 0.0441 [0.0316, 0.0609] | +0.7% [-3.2%, +6.0%] | no detectable difference |
| palm_oil_usd | 4 | 2 | m1_chronos2 | 40 | 0.0444 [0.0314, 0.0618] |  | reference |
| palm_oil_usd | 4 | 3 | m5_linear_pool | 40 | 0.0454 [0.0324, 0.0624] | -2.2% [-3.4%, -0.4%] | worse |
| palm_oil_usd | 4 | 4 | m4_bps | 40 | 0.0468 [0.0341, 0.0637] | -5.3% [-8.1%, -2.5%] | worse |
| palm_oil_usd | 4 | 5 | m0_random_walk | 40 | 0.0480 [0.0353, 0.0646] | -7.9% [-11.6%, -3.8%] | worse |
| palm_oil_usd | 4 | 6 | m3_driver | 40 | 0.0482 [0.0352, 0.0646] | -8.4% [-13.4%, -3.2%] | worse |
| palm_oil_usd | 8 | 1 | m2_chronos2_shortlist | 40 | 0.0711 [0.0506, 0.1004] | +2.1% [-3.1%, +9.9%] | no detectable difference |
| palm_oil_usd | 8 | 2 | m1_chronos2 | 40 | 0.0727 [0.0507, 0.1023] |  | reference |
| palm_oil_usd | 8 | 3 | m5_linear_pool | 40 | 0.0730 [0.0502, 0.1035] | -0.5% [-2.9%, +1.9%] | no detectable difference |
| palm_oil_usd | 8 | 4 | m0_random_walk | 40 | 0.0740 [0.0535, 0.1008] | -1.8% [-5.8%, +3.7%] | no detectable difference |
| palm_oil_usd | 8 | 5 | m4_bps | 40 | 0.0748 [0.0530, 0.1041] | -2.9% [-6.9%, +2.3%] | no detectable difference |
| palm_oil_usd | 8 | 6 | m3_driver | 40 | 0.0758 [0.0517, 0.1076] | -4.3% [-11.2%, +2.7%] | no detectable difference |
| palm_oil_usd | 13 | 1 | m5_linear_pool | 40 | 0.0939 [0.0677, 0.1278] | +7.4% [-1.5%, +18.3%] | no detectable difference |
| palm_oil_usd | 13 | 2 | m4_bps | 40 | 0.0965 [0.0705, 0.1320] | +4.8% [-4.0%, +16.8%] | no detectable difference |
| palm_oil_usd | 13 | 3 | m3_driver | 40 | 0.0967 [0.0711, 0.1308] | +4.6% [-10.7%, +20.7%] | no detectable difference |
| palm_oil_usd | 13 | 4 | m2_chronos2_shortlist | 40 | 0.0983 [0.0723, 0.1317] | +3.0% [-2.5%, +10.5%] | no detectable difference |
| palm_oil_usd | 13 | 5 | m1_chronos2 | 40 | 0.1014 [0.0718, 0.1395] |  | reference |
| palm_oil_usd | 13 | 6 | m0_random_walk | 40 | 0.1021 [0.0756, 0.1358] | -0.7% [-7.6%, +7.0%] | no detectable difference |
| soybean_oil | 1 | 1 | m0_random_walk | 40 | 0.0172 [0.0131, 0.0211] | +0.6% [-4.2%, +9.4%] | no detectable difference |
| soybean_oil | 1 | 2 | m1_chronos2 | 40 | 0.0173 [0.0128, 0.0220] |  | reference |
| soybean_oil | 1 | 3 | m4_bps | 40 | 0.0175 [0.0131, 0.0218] | -1.1% [-5.5%, +6.5%] | no detectable difference |
| soybean_oil | 1 | 4 | m5_linear_pool | 40 | 0.0176 [0.0131, 0.0226] | -1.8% [-5.7%, +2.3%] | no detectable difference |
| soybean_oil | 1 | 5 | m3_driver | 40 | 0.0183 [0.0139, 0.0233] | -5.9% [-14.2%, +4.4%] | no detectable difference |
| soybean_oil | 1 | 6 | m2_chronos2_shortlist | 40 | 0.0184 [0.0135, 0.0234] | -6.0% [-10.5%, -0.5%] | worse |
| soybean_oil | 2 | 1 | m4_bps | 40 | 0.0217 [0.0159, 0.0272] | +0.9% [-2.8%, +6.0%] | no detectable difference |
| soybean_oil | 2 | 2 | m2_chronos2_shortlist | 40 | 0.0218 [0.0163, 0.0281] | +0.7% [-6.6%, +4.9%] | no detectable difference |
| soybean_oil | 2 | 3 | m5_linear_pool | 40 | 0.0218 [0.0162, 0.0270] | +0.5% [-2.4%, +4.5%] | no detectable difference |
| soybean_oil | 2 | 4 | m3_driver | 40 | 0.0218 [0.0171, 0.0257] | +0.2% [-9.0%, +13.6%] | no detectable difference |
| soybean_oil | 2 | 5 | m1_chronos2 | 40 | 0.0219 [0.0161, 0.0276] |  | reference |
| soybean_oil | 2 | 6 | m0_random_walk | 40 | 0.0225 [0.0171, 0.0270] | -2.7% [-7.4%, +5.3%] | no detectable difference |
| soybean_oil | 4 | 1 | m2_chronos2_shortlist | 40 | 0.0294 [0.0198, 0.0426] | +2.0% [-4.6%, +6.5%] | no detectable difference |
| soybean_oil | 4 | 2 | m1_chronos2 | 40 | 0.0300 [0.0195, 0.0426] |  | reference |
| soybean_oil | 4 | 3 | m5_linear_pool | 40 | 0.0301 [0.0195, 0.0426] | -0.2% [-0.4%, +0.1%] | no detectable difference |
| soybean_oil | 4 | 4 | m4_bps | 40 | 0.0310 [0.0202, 0.0434] | -3.1% [-5.9%, -0.1%] | worse |
| soybean_oil | 4 | 5 | m0_random_walk | 40 | 0.0316 [0.0223, 0.0421] | -5.0% [-10.0%, +2.3%] | no detectable difference |
| soybean_oil | 4 | 6 | m3_driver | 40 | 0.0325 [0.0235, 0.0430] | -8.3% [-15.0%, 0.0%] | no detectable difference |
| soybean_oil | 8 | 1 | m2_chronos2_shortlist | 40 | 0.0476 [0.0300, 0.0633] | +1.0% [-2.9%, +7.8%] | no detectable difference |
| soybean_oil | 8 | 2 | m1_chronos2 | 40 | 0.0481 [0.0301, 0.0649] |  | reference |
| soybean_oil | 8 | 3 | m5_linear_pool | 40 | 0.0481 [0.0301, 0.0649] | 0.0% [0.0%, 0.0%] | no detectable difference |
| soybean_oil | 8 | 4 | m4_bps | 40 | 0.0497 [0.0313, 0.0675] | -3.2% [-7.2%, 0.0%] | no detectable difference |
| soybean_oil | 8 | 5 | m0_random_walk | 40 | 0.0505 [0.0329, 0.0658] | -5.0% [-9.2%, +2.1%] | no detectable difference |
| soybean_oil | 8 | 6 | m3_driver | 40 | 0.0533 [0.0362, 0.0683] | -10.8% [-18.0%, +0.7%] | no detectable difference |
| soybean_oil | 13 | 1 | m5_linear_pool | 40 | 0.0793 [0.0492, 0.1017] | +2.3% [-4.5%, +8.2%] | no detectable difference |
| soybean_oil | 13 | 2 | m2_chronos2_shortlist | 40 | 0.0799 [0.0457, 0.1058] | +1.5% [-1.6%, +6.8%] | no detectable difference |
| soybean_oil | 13 | 3 | m4_bps | 40 | 0.0802 [0.0486, 0.1040] | +1.1% [-4.7%, +6.2%] | no detectable difference |
| soybean_oil | 13 | 4 | m0_random_walk | 40 | 0.0804 [0.0479, 0.1049] | +1.0% [-3.1%, +6.4%] | no detectable difference |
| soybean_oil | 13 | 5 | m1_chronos2 | 40 | 0.0812 [0.0472, 0.1073] |  | reference |
| soybean_oil | 13 | 6 | m3_driver | 40 | 0.0813 [0.0600, 0.0959] | -0.1% [-27.3%, +22.0%] | no detectable difference |
| all | 1 | 1 | m1_chronos2 | 40 | 0.0200 [0.0141, 0.0279] |  | reference |
| all | 1 | 2 | m2_chronos2_shortlist | 40 | 0.0204 [0.0145, 0.0285] | -2.0% [-6.3%, +1.8%] | no detectable difference |
| all | 1 | 3 | m4_bps | 40 | 0.0206 [0.0147, 0.0279] | -2.9% [-5.7%, +1.5%] | no detectable difference |
| all | 1 | 4 | m5_linear_pool | 40 | 0.0206 [0.0145, 0.0286] | -3.1% [-5.4%, -0.3%] | worse |
| all | 1 | 5 | m0_random_walk | 40 | 0.0207 [0.0147, 0.0280] | -3.7% [-6.9%, +1.7%] | no detectable difference |
| all | 1 | 6 | m3_driver | 40 | 0.0218 [0.0154, 0.0303] | -9.3% [-16.4%, -2.6%] | worse |
| all | 2 | 1 | m2_chronos2_shortlist | 40 | 0.0261 [0.0194, 0.0335] | +1.5% [-3.5%, +5.0%] | no detectable difference |
| all | 2 | 2 | m1_chronos2 | 40 | 0.0265 [0.0196, 0.0336] |  | reference |
| all | 2 | 3 | m5_linear_pool | 40 | 0.0266 [0.0196, 0.0335] | -0.2% [-1.6%, +1.6%] | no detectable difference |
| all | 2 | 4 | m4_bps | 40 | 0.0269 [0.0203, 0.0338] | -1.5% [-4.2%, +1.2%] | no detectable difference |
| all | 2 | 5 | m3_driver | 40 | 0.0274 [0.0213, 0.0330] | -3.2% [-10.2%, +7.2%] | no detectable difference |
| all | 2 | 6 | m0_random_walk | 40 | 0.0284 [0.0215, 0.0348] | -7.2% [-10.4%, -2.2%] | worse |
| all | 4 | 1 | m2_chronos2_shortlist | 40 | 0.0368 [0.0259, 0.0517] | +1.2% [-2.9%, +5.4%] | no detectable difference |
| all | 4 | 2 | m1_chronos2 | 40 | 0.0372 [0.0257, 0.0524] |  | reference |
| all | 4 | 3 | m5_linear_pool | 40 | 0.0378 [0.0262, 0.0526] | -1.4% [-2.2%, -0.2%] | worse |
| all | 4 | 4 | m4_bps | 40 | 0.0389 [0.0275, 0.0534] | -4.4% [-6.3%, -2.3%] | worse |
| all | 4 | 5 | m0_random_walk | 40 | 0.0398 [0.0291, 0.0532] | -6.8% [-10.0%, -2.0%] | worse |
| all | 4 | 6 | m3_driver | 40 | 0.0404 [0.0295, 0.0538] | -8.4% [-12.7%, -2.9%] | worse |
| all | 8 | 1 | m2_chronos2_shortlist | 40 | 0.0594 [0.0415, 0.0798] | +1.7% [-2.4%, +8.7%] | no detectable difference |
| all | 8 | 2 | m1_chronos2 | 40 | 0.0604 [0.0418, 0.0821] |  | reference |
| all | 8 | 3 | m5_linear_pool | 40 | 0.0606 [0.0415, 0.0825] | -0.3% [-1.7%, +1.1%] | no detectable difference |
| all | 8 | 4 | m4_bps | 40 | 0.0622 [0.0437, 0.0840] | -3.0% [-5.7%, 0.0%] | no detectable difference |
| all | 8 | 5 | m0_random_walk | 40 | 0.0623 [0.0443, 0.0820] | -3.1% [-6.9%, +2.4%] | no detectable difference |
| all | 8 | 6 | m3_driver | 40 | 0.0646 [0.0448, 0.0863] | -6.9% [-12.3%, +0.2%] | no detectable difference |
| all | 13 | 1 | m5_linear_pool | 40 | 0.0866 [0.0601, 0.1101] | +5.1% [-1.3%, +12.3%] | no detectable difference |
| all | 13 | 2 | m4_bps | 40 | 0.0884 [0.0612, 0.1125] | +3.2% [-3.6%, +11.1%] | no detectable difference |
| all | 13 | 3 | m3_driver | 40 | 0.0890 [0.0676, 0.1083] | +2.5% [-14.5%, +19.1%] | no detectable difference |
| all | 13 | 4 | m2_chronos2_shortlist | 40 | 0.0891 [0.0603, 0.1144] | +2.4% [-1.7%, +8.6%] | no detectable difference |
| all | 13 | 5 | m0_random_walk | 40 | 0.0912 [0.0634, 0.1159] | 0.0% [-5.3%, +6.4%] | no detectable difference |
| all | 13 | 6 | m1_chronos2 | 40 | 0.0913 [0.0609, 0.1188] |  | reference |

## Scores

| series_id | horizon | model | n | CRPS | cover 80% | cover 90% | PIT bottom 10% | PIT top 10% |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | 40 | 0.0242 [0.0155, 0.0357] | 0.70 [0.45, 0.90] | 0.75 [0.50, 0.93] | 0.10 [0.00, 0.25] | 0.20 [0.05, 0.35] |
| palm_oil_usd | 1 | m1_chronos2 | 40 | 0.0227 [0.0143, 0.0342] | 0.75 [0.53, 0.93] | 0.80 [0.60, 0.95] | 0.07 [0.00, 0.17] | 0.17 [0.05, 0.35] |
| palm_oil_usd | 1 | m2_chronos2_shortlist | 40 | 0.0224 [0.0144, 0.0340] | 0.75 [0.53, 0.90] | 0.88 [0.72, 0.97] | 0.10 [0.03, 0.20] | 0.15 [0.05, 0.30] |
| palm_oil_usd | 1 | m3_driver | 40 | 0.0253 [0.0162, 0.0379] | 0.70 [0.45, 0.90] | 0.78 [0.55, 0.95] | 0.10 [0.00, 0.25] | 0.20 [0.05, 0.35] |
| palm_oil_usd | 1 | m4_bps | 40 | 0.0236 [0.0155, 0.0347] | 0.75 [0.53, 0.93] | 0.85 [0.70, 0.97] | 0.07 [0.00, 0.17] | 0.17 [0.05, 0.35] |
| palm_oil_usd | 1 | m5_linear_pool | 40 | 0.0236 [0.0150, 0.0353] | 0.72 [0.53, 0.90] | 0.80 [0.60, 0.95] | 0.07 [0.00, 0.17] | 0.20 [0.05, 0.35] |
| palm_oil_usd | 2 | m0_random_walk | 40 | 0.0344 [0.0248, 0.0437] | 0.70 [0.53, 0.85] | 0.80 [0.65, 0.95] | 0.07 [0.03, 0.15] | 0.23 [0.07, 0.38] |
| palm_oil_usd | 2 | m1_chronos2 | 40 | 0.0312 [0.0219, 0.0406] | 0.70 [0.55, 0.88] | 0.82 [0.65, 0.95] | 0.07 [0.03, 0.15] | 0.23 [0.07, 0.35] |
| palm_oil_usd | 2 | m2_chronos2_shortlist | 40 | 0.0305 [0.0218, 0.0398] | 0.75 [0.60, 0.93] | 0.88 [0.78, 0.97] | 0.05 [0.00, 0.12] | 0.20 [0.05, 0.33] |
| palm_oil_usd | 2 | m3_driver | 40 | 0.0329 [0.0244, 0.0412] | 0.80 [0.65, 0.95] | 0.88 [0.75, 0.97] | 0.05 [0.00, 0.12] | 0.15 [0.03, 0.30] |
| palm_oil_usd | 2 | m4_bps | 40 | 0.0321 [0.0231, 0.0416] | 0.72 [0.53, 0.88] | 0.88 [0.75, 0.97] | 0.10 [0.03, 0.20] | 0.17 [0.05, 0.35] |
| palm_oil_usd | 2 | m5_linear_pool | 40 | 0.0314 [0.0221, 0.0409] | 0.68 [0.50, 0.88] | 0.82 [0.65, 0.95] | 0.10 [0.03, 0.20] | 0.23 [0.07, 0.35] |
| palm_oil_usd | 4 | m0_random_walk | 40 | 0.0480 [0.0353, 0.0646] | 0.75 [0.55, 0.90] | 0.88 [0.72, 0.97] | 0.10 [0.00, 0.25] | 0.15 [0.03, 0.33] |
| palm_oil_usd | 4 | m1_chronos2 | 40 | 0.0444 [0.0314, 0.0618] | 0.72 [0.55, 0.85] | 0.80 [0.62, 0.93] | 0.07 [0.00, 0.17] | 0.20 [0.10, 0.35] |
| palm_oil_usd | 4 | m2_chronos2_shortlist | 40 | 0.0441 [0.0316, 0.0609] | 0.78 [0.60, 0.90] | 0.85 [0.70, 0.95] | 0.07 [0.00, 0.17] | 0.15 [0.03, 0.33] |
| palm_oil_usd | 4 | m3_driver | 40 | 0.0482 [0.0352, 0.0646] | 0.78 [0.60, 0.90] | 0.85 [0.68, 0.97] | 0.05 [0.00, 0.15] | 0.17 [0.07, 0.35] |
| palm_oil_usd | 4 | m4_bps | 40 | 0.0468 [0.0341, 0.0637] | 0.75 [0.55, 0.90] | 0.80 [0.62, 0.93] | 0.07 [0.00, 0.17] | 0.17 [0.05, 0.35] |
| palm_oil_usd | 4 | m5_linear_pool | 40 | 0.0454 [0.0324, 0.0624] | 0.72 [0.55, 0.85] | 0.82 [0.65, 0.95] | 0.07 [0.00, 0.17] | 0.20 [0.10, 0.35] |
| palm_oil_usd | 8 | m0_random_walk | 40 | 0.0740 [0.0535, 0.1008] | 0.72 [0.53, 0.88] | 0.82 [0.65, 0.95] | 0.07 [0.00, 0.20] | 0.20 [0.07, 0.38] |
| palm_oil_usd | 8 | m1_chronos2 | 40 | 0.0727 [0.0507, 0.1023] | 0.57 [0.35, 0.72] | 0.75 [0.57, 0.88] | 0.17 [0.07, 0.33] | 0.25 [0.10, 0.45] |
| palm_oil_usd | 8 | m2_chronos2_shortlist | 40 | 0.0711 [0.0506, 0.1004] | 0.70 [0.50, 0.85] | 0.88 [0.72, 0.97] | 0.15 [0.05, 0.33] | 0.15 [0.05, 0.30] |
| palm_oil_usd | 8 | m3_driver | 40 | 0.0758 [0.0517, 0.1076] | 0.78 [0.57, 0.93] | 0.85 [0.68, 0.97] | 0.05 [0.00, 0.15] | 0.17 [0.05, 0.35] |
| palm_oil_usd | 8 | m4_bps | 40 | 0.0748 [0.0530, 0.1041] | 0.75 [0.55, 0.90] | 0.85 [0.68, 0.97] | 0.10 [0.00, 0.23] | 0.15 [0.05, 0.33] |
| palm_oil_usd | 8 | m5_linear_pool | 40 | 0.0730 [0.0502, 0.1035] | 0.70 [0.50, 0.85] | 0.78 [0.57, 0.93] | 0.10 [0.00, 0.23] | 0.20 [0.07, 0.38] |
| palm_oil_usd | 13 | m0_random_walk | 40 | 0.1021 [0.0756, 0.1358] | 0.70 [0.47, 0.85] | 0.88 [0.75, 0.95] | 0.10 [0.00, 0.25] | 0.20 [0.05, 0.40] |
| palm_oil_usd | 13 | m1_chronos2 | 40 | 0.1014 [0.0718, 0.1395] | 0.62 [0.42, 0.80] | 0.80 [0.65, 0.90] | 0.12 [0.00, 0.28] | 0.25 [0.07, 0.45] |
| palm_oil_usd | 13 | m2_chronos2_shortlist | 40 | 0.0983 [0.0723, 0.1317] | 0.70 [0.50, 0.85] | 0.82 [0.70, 0.93] | 0.12 [0.00, 0.28] | 0.17 [0.05, 0.38] |
| palm_oil_usd | 13 | m3_driver | 40 | 0.0967 [0.0711, 0.1308] | 0.72 [0.53, 0.88] | 0.88 [0.75, 0.97] | 0.05 [0.00, 0.15] | 0.23 [0.07, 0.42] |
| palm_oil_usd | 13 | m4_bps | 40 | 0.0965 [0.0705, 0.1320] | 0.70 [0.50, 0.85] | 0.82 [0.62, 0.97] | 0.12 [0.00, 0.28] | 0.17 [0.05, 0.38] |
| palm_oil_usd | 13 | m5_linear_pool | 40 | 0.0939 [0.0677, 0.1278] | 0.75 [0.55, 0.90] | 0.85 [0.72, 0.95] | 0.10 [0.00, 0.25] | 0.15 [0.03, 0.30] |
| soybean_oil | 1 | m0_random_walk | 40 | 0.0172 [0.0131, 0.0211] | 0.80 [0.62, 0.93] | 0.90 [0.82, 0.97] | 0.10 [0.00, 0.25] | 0.10 [0.03, 0.17] |
| soybean_oil | 1 | m1_chronos2 | 40 | 0.0173 [0.0128, 0.0220] | 0.68 [0.53, 0.82] | 0.80 [0.70, 0.90] | 0.12 [0.03, 0.28] | 0.20 [0.07, 0.33] |
| soybean_oil | 1 | m2_chronos2_shortlist | 40 | 0.0184 [0.0135, 0.0234] | 0.70 [0.50, 0.88] | 0.85 [0.75, 0.95] | 0.10 [0.00, 0.25] | 0.20 [0.07, 0.33] |
| soybean_oil | 1 | m3_driver | 40 | 0.0183 [0.0139, 0.0233] | 0.82 [0.68, 0.95] | 0.88 [0.78, 0.97] | 0.05 [0.00, 0.12] | 0.12 [0.03, 0.23] |
| soybean_oil | 1 | m4_bps | 40 | 0.0175 [0.0131, 0.0218] | 0.72 [0.55, 0.88] | 0.88 [0.80, 0.97] | 0.10 [0.00, 0.25] | 0.17 [0.07, 0.28] |
| soybean_oil | 1 | m5_linear_pool | 40 | 0.0176 [0.0131, 0.0226] | 0.72 [0.55, 0.88] | 0.90 [0.82, 0.97] | 0.07 [0.00, 0.17] | 0.20 [0.07, 0.33] |
| soybean_oil | 2 | m0_random_walk | 40 | 0.0225 [0.0171, 0.0270] | 0.90 [0.78, 1.00] | 0.95 [0.90, 1.00] | 0.05 [0.00, 0.12] | 0.05 [0.00, 0.10] |
| soybean_oil | 2 | m1_chronos2 | 40 | 0.0219 [0.0161, 0.0276] | 0.80 [0.75, 0.88] | 0.90 [0.82, 0.97] | 0.10 [0.03, 0.20] | 0.10 [0.03, 0.17] |
| soybean_oil | 2 | m2_chronos2_shortlist | 40 | 0.0218 [0.0163, 0.0281] | 0.78 [0.62, 0.90] | 0.88 [0.80, 0.95] | 0.12 [0.03, 0.28] | 0.10 [0.03, 0.17] |
| soybean_oil | 2 | m3_driver | 40 | 0.0218 [0.0171, 0.0257] | 0.90 [0.80, 1.00] | 0.93 [0.88, 1.00] | 0.05 [0.00, 0.12] | 0.05 [0.00, 0.10] |
| soybean_oil | 2 | m4_bps | 40 | 0.0217 [0.0159, 0.0272] | 0.82 [0.68, 0.95] | 0.90 [0.82, 0.97] | 0.07 [0.00, 0.17] | 0.10 [0.00, 0.20] |
| soybean_oil | 2 | m5_linear_pool | 40 | 0.0218 [0.0162, 0.0270] | 0.80 [0.70, 0.90] | 0.93 [0.88, 1.00] | 0.10 [0.03, 0.20] | 0.10 [0.03, 0.17] |
| soybean_oil | 4 | m0_random_walk | 40 | 0.0316 [0.0223, 0.0421] | 0.82 [0.70, 0.95] | 0.95 [0.88, 1.00] | 0.05 [0.00, 0.15] | 0.12 [0.03, 0.23] |
| soybean_oil | 4 | m1_chronos2 | 40 | 0.0300 [0.0195, 0.0426] | 0.78 [0.62, 0.90] | 0.82 [0.68, 0.95] | 0.07 [0.00, 0.17] | 0.15 [0.05, 0.28] |
| soybean_oil | 4 | m2_chronos2_shortlist | 40 | 0.0294 [0.0198, 0.0426] | 0.80 [0.65, 0.93] | 0.88 [0.75, 0.97] | 0.07 [0.00, 0.17] | 0.12 [0.03, 0.25] |
| soybean_oil | 4 | m3_driver | 40 | 0.0325 [0.0235, 0.0430] | 0.82 [0.65, 0.95] | 0.93 [0.82, 1.00] | 0.05 [0.00, 0.15] | 0.12 [0.03, 0.25] |
| soybean_oil | 4 | m4_bps | 40 | 0.0310 [0.0202, 0.0434] | 0.78 [0.62, 0.90] | 0.88 [0.72, 0.97] | 0.07 [0.00, 0.17] | 0.15 [0.05, 0.28] |
| soybean_oil | 4 | m5_linear_pool | 40 | 0.0301 [0.0195, 0.0426] | 0.78 [0.62, 0.90] | 0.85 [0.70, 0.97] | 0.07 [0.00, 0.17] | 0.15 [0.05, 0.28] |
| soybean_oil | 8 | m0_random_walk | 40 | 0.0505 [0.0329, 0.0658] | 0.75 [0.57, 0.95] | 0.90 [0.80, 1.00] | 0.07 [0.00, 0.23] | 0.17 [0.00, 0.35] |
| soybean_oil | 8 | m1_chronos2 | 40 | 0.0481 [0.0301, 0.0649] | 0.68 [0.50, 0.88] | 0.80 [0.65, 0.95] | 0.07 [0.00, 0.23] | 0.25 [0.07, 0.40] |
| soybean_oil | 8 | m2_chronos2_shortlist | 40 | 0.0476 [0.0300, 0.0633] | 0.72 [0.53, 0.90] | 0.90 [0.80, 1.00] | 0.07 [0.00, 0.23] | 0.20 [0.05, 0.35] |
| soybean_oil | 8 | m3_driver | 40 | 0.0533 [0.0362, 0.0683] | 0.82 [0.65, 0.97] | 0.93 [0.88, 1.00] | 0.07 [0.00, 0.23] | 0.10 [0.00, 0.23] |
| soybean_oil | 8 | m4_bps | 40 | 0.0497 [0.0313, 0.0675] | 0.72 [0.53, 0.90] | 0.85 [0.70, 1.00] | 0.07 [0.00, 0.23] | 0.20 [0.05, 0.35] |
| soybean_oil | 8 | m5_linear_pool | 40 | 0.0481 [0.0301, 0.0649] | 0.68 [0.50, 0.88] | 0.80 [0.65, 0.95] | 0.07 [0.00, 0.23] | 0.25 [0.07, 0.40] |
| soybean_oil | 13 | m0_random_walk | 40 | 0.0804 [0.0479, 0.1049] | 0.75 [0.57, 0.93] | 0.82 [0.68, 0.97] | 0.07 [0.00, 0.23] | 0.17 [0.03, 0.33] |
| soybean_oil | 13 | m1_chronos2 | 40 | 0.0812 [0.0472, 0.1073] | 0.57 [0.42, 0.75] | 0.72 [0.55, 0.90] | 0.15 [0.05, 0.30] | 0.28 [0.07, 0.45] |
| soybean_oil | 13 | m2_chronos2_shortlist | 40 | 0.0799 [0.0457, 0.1058] | 0.62 [0.47, 0.80] | 0.75 [0.57, 0.93] | 0.12 [0.02, 0.28] | 0.25 [0.07, 0.42] |
| soybean_oil | 13 | m3_driver | 40 | 0.0813 [0.0600, 0.0959] | 0.78 [0.65, 0.93] | 0.85 [0.75, 0.97] | 0.07 [0.00, 0.23] | 0.15 [0.05, 0.25] |
| soybean_oil | 13 | m4_bps | 40 | 0.0802 [0.0486, 0.1040] | 0.68 [0.50, 0.88] | 0.75 [0.57, 0.93] | 0.07 [0.00, 0.23] | 0.25 [0.07, 0.42] |
| soybean_oil | 13 | m5_linear_pool | 40 | 0.0793 [0.0492, 0.1017] | 0.68 [0.50, 0.88] | 0.80 [0.68, 0.95] | 0.07 [0.00, 0.23] | 0.25 [0.07, 0.42] |
| all | 1 | m0_random_walk | 40 | 0.0207 [0.0147, 0.0280] | 0.75 [0.56, 0.90] | 0.82 [0.70, 0.93] | 0.10 [0.03, 0.24] | 0.15 [0.06, 0.23] |
| all | 1 | m1_chronos2 | 40 | 0.0200 [0.0141, 0.0279] | 0.71 [0.54, 0.85] | 0.80 [0.68, 0.90] | 0.10 [0.03, 0.21] | 0.19 [0.09, 0.30] |
| all | 1 | m2_chronos2_shortlist | 40 | 0.0204 [0.0145, 0.0285] | 0.72 [0.53, 0.86] | 0.86 [0.75, 0.95] | 0.10 [0.03, 0.21] | 0.17 [0.07, 0.29] |
| all | 1 | m3_driver | 40 | 0.0218 [0.0154, 0.0303] | 0.76 [0.57, 0.91] | 0.82 [0.68, 0.94] | 0.07 [0.00, 0.19] | 0.16 [0.06, 0.25] |
| all | 1 | m4_bps | 40 | 0.0206 [0.0147, 0.0279] | 0.74 [0.55, 0.88] | 0.86 [0.76, 0.95] | 0.09 [0.01, 0.20] | 0.17 [0.09, 0.28] |
| all | 1 | m5_linear_pool | 40 | 0.0206 [0.0145, 0.0286] | 0.72 [0.56, 0.86] | 0.85 [0.74, 0.94] | 0.07 [0.01, 0.16] | 0.20 [0.09, 0.31] |
| all | 2 | m0_random_walk | 40 | 0.0284 [0.0215, 0.0348] | 0.80 [0.68, 0.93] | 0.88 [0.78, 0.97] | 0.06 [0.01, 0.14] | 0.14 [0.04, 0.21] |
| all | 2 | m1_chronos2 | 40 | 0.0265 [0.0196, 0.0336] | 0.75 [0.66, 0.85] | 0.86 [0.76, 0.95] | 0.09 [0.04, 0.15] | 0.16 [0.06, 0.23] |
| all | 2 | m2_chronos2_shortlist | 40 | 0.0261 [0.0194, 0.0335] | 0.76 [0.64, 0.89] | 0.88 [0.81, 0.95] | 0.09 [0.03, 0.17] | 0.15 [0.05, 0.23] |
| all | 2 | m3_driver | 40 | 0.0274 [0.0213, 0.0330] | 0.85 [0.74, 0.96] | 0.90 [0.82, 0.97] | 0.05 [0.00, 0.12] | 0.10 [0.01, 0.17] |
| all | 2 | m4_bps | 40 | 0.0269 [0.0203, 0.0338] | 0.78 [0.62, 0.89] | 0.89 [0.81, 0.96] | 0.09 [0.04, 0.16] | 0.14 [0.04, 0.25] |
| all | 2 | m5_linear_pool | 40 | 0.0266 [0.0196, 0.0335] | 0.74 [0.61, 0.86] | 0.88 [0.79, 0.96] | 0.10 [0.04, 0.19] | 0.16 [0.06, 0.24] |
| all | 4 | m0_random_walk | 40 | 0.0398 [0.0291, 0.0532] | 0.79 [0.62, 0.93] | 0.91 [0.81, 0.99] | 0.07 [0.00, 0.19] | 0.14 [0.03, 0.25] |
| all | 4 | m1_chronos2 | 40 | 0.0372 [0.0257, 0.0524] | 0.75 [0.60, 0.86] | 0.81 [0.65, 0.94] | 0.07 [0.01, 0.17] | 0.17 [0.07, 0.31] |
| all | 4 | m2_chronos2_shortlist | 40 | 0.0368 [0.0259, 0.0517] | 0.79 [0.64, 0.91] | 0.86 [0.74, 0.95] | 0.07 [0.01, 0.17] | 0.14 [0.03, 0.28] |
| all | 4 | m3_driver | 40 | 0.0404 [0.0295, 0.0538] | 0.80 [0.64, 0.93] | 0.89 [0.76, 0.97] | 0.05 [0.00, 0.15] | 0.15 [0.06, 0.28] |
| all | 4 | m4_bps | 40 | 0.0389 [0.0275, 0.0534] | 0.76 [0.61, 0.88] | 0.84 [0.68, 0.95] | 0.07 [0.01, 0.17] | 0.16 [0.06, 0.30] |
| all | 4 | m5_linear_pool | 40 | 0.0378 [0.0262, 0.0526] | 0.75 [0.60, 0.86] | 0.84 [0.68, 0.96] | 0.07 [0.01, 0.17] | 0.17 [0.07, 0.31] |
| all | 8 | m0_random_walk | 40 | 0.0623 [0.0443, 0.0820] | 0.74 [0.57, 0.89] | 0.86 [0.75, 0.96] | 0.07 [0.00, 0.20] | 0.19 [0.05, 0.34] |
| all | 8 | m1_chronos2 | 40 | 0.0604 [0.0418, 0.0821] | 0.62 [0.45, 0.78] | 0.78 [0.64, 0.90] | 0.12 [0.04, 0.26] | 0.25 [0.11, 0.41] |
| all | 8 | m2_chronos2_shortlist | 40 | 0.0594 [0.0415, 0.0798] | 0.71 [0.54, 0.85] | 0.89 [0.79, 0.97] | 0.11 [0.03, 0.26] | 0.17 [0.06, 0.30] |
| all | 8 | m3_driver | 40 | 0.0646 [0.0448, 0.0863] | 0.80 [0.62, 0.94] | 0.89 [0.79, 0.97] | 0.06 [0.00, 0.19] | 0.14 [0.04, 0.28] |
| all | 8 | m4_bps | 40 | 0.0622 [0.0437, 0.0840] | 0.74 [0.57, 0.88] | 0.85 [0.72, 0.95] | 0.09 [0.00, 0.21] | 0.17 [0.06, 0.31] |
| all | 8 | m5_linear_pool | 40 | 0.0606 [0.0415, 0.0825] | 0.69 [0.51, 0.85] | 0.79 [0.65, 0.91] | 0.09 [0.00, 0.21] | 0.23 [0.09, 0.38] |
| all | 13 | m0_random_walk | 40 | 0.0912 [0.0634, 0.1159] | 0.72 [0.56, 0.89] | 0.85 [0.74, 0.95] | 0.09 [0.00, 0.23] | 0.19 [0.05, 0.34] |
| all | 13 | m1_chronos2 | 40 | 0.0913 [0.0609, 0.1188] | 0.60 [0.45, 0.75] | 0.76 [0.62, 0.90] | 0.14 [0.05, 0.28] | 0.26 [0.09, 0.44] |
| all | 13 | m2_chronos2_shortlist | 40 | 0.0891 [0.0603, 0.1144] | 0.66 [0.51, 0.80] | 0.79 [0.65, 0.93] | 0.12 [0.03, 0.28] | 0.21 [0.06, 0.36] |
| all | 13 | m3_driver | 40 | 0.0890 [0.0676, 0.1083] | 0.75 [0.61, 0.89] | 0.86 [0.78, 0.95] | 0.06 [0.00, 0.19] | 0.19 [0.07, 0.31] |
| all | 13 | m4_bps | 40 | 0.0884 [0.0612, 0.1125] | 0.69 [0.53, 0.84] | 0.79 [0.64, 0.94] | 0.10 [0.00, 0.25] | 0.21 [0.06, 0.36] |
| all | 13 | m5_linear_pool | 40 | 0.0866 [0.0601, 0.1101] | 0.71 [0.55, 0.86] | 0.82 [0.71, 0.94] | 0.09 [0.00, 0.23] | 0.20 [0.06, 0.34] |

## Interval width by horizon

Mean width of the central 80% and 90% forecast intervals, in h-week log-return units (0.10 is roughly a 10% price range), over scored origins, with 95% block-bootstrap CIs. Narrower is better only when coverage (above) stays near the nominal level.

| series_id | model | interval | h = 1 | h = 2 | h = 4 | h = 8 | h = 13 |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | m0_random_walk | 80% | 0.0815 [0.0804, 0.0823] | 0.1265 [0.1254, 0.1274] | 0.2050 [0.2025, 0.2069] | 0.2920 [0.2874, 0.2960] | 0.3417 [0.3332, 0.3490] |
| palm_oil_usd | m0_random_walk | 90% | 0.1109 [0.1087, 0.1130] | 0.1755 [0.1732, 0.1774] | 0.2690 [0.2671, 0.2707] | 0.3905 [0.3850, 0.3951] | 0.5176 [0.5013, 0.5300] |
| palm_oil_usd | m1_chronos2 | 80% | 0.0824 [0.0748, 0.0912] | 0.1086 [0.0971, 0.1223] | 0.1553 [0.1361, 0.1774] | 0.2292 [0.1991, 0.2642] | 0.3004 [0.2611, 0.3473] |
| palm_oil_usd | m1_chronos2 | 90% | 0.1103 [0.0991, 0.1235] | 0.1426 [0.1262, 0.1620] | 0.2055 [0.1795, 0.2359] | 0.3031 [0.2619, 0.3517] | 0.4002 [0.3475, 0.4647] |
| palm_oil_usd | m2_chronos2_shortlist | 80% | 0.0896 [0.0838, 0.0979] | 0.1196 [0.1094, 0.1341] | 0.1754 [0.1560, 0.2000] | 0.2556 [0.2235, 0.2961] | 0.3320 [0.2909, 0.3837] |
| palm_oil_usd | m2_chronos2_shortlist | 90% | 0.1218 [0.1130, 0.1349] | 0.1573 [0.1424, 0.1776] | 0.2325 [0.2057, 0.2667] | 0.3374 [0.2940, 0.3921] | 0.4410 [0.3866, 0.5099] |
| palm_oil_usd | m3_driver | 80% | 0.0920 [0.0910, 0.0928] | 0.1424 [0.1406, 0.1438] | 0.2066 [0.2031, 0.2092] | 0.3137 [0.3071, 0.3188] | 0.3844 [0.3758, 0.3908] |
| palm_oil_usd | m3_driver | 90% | 0.1180 [0.1167, 0.1191] | 0.1827 [0.1805, 0.1847] | 0.2658 [0.2615, 0.2692] | 0.4040 [0.3958, 0.4112] | 0.4943 [0.4837, 0.5029] |
| palm_oil_usd | m4_bps | 80% | 0.0951 [0.0844, 0.1063] | 0.1213 [0.1075, 0.1352] | 0.1939 [0.1726, 0.2154] | 0.2863 [0.2484, 0.3273] | 0.3422 [0.2924, 0.3933] |
| palm_oil_usd | m4_bps | 90% | 0.1251 [0.1102, 0.1413] | 0.1588 [0.1403, 0.1776] | 0.2528 [0.2246, 0.2815] | 0.3736 [0.3235, 0.4279] | 0.4469 [0.3817, 0.5136] |
| palm_oil_usd | m5_linear_pool | 80% | 0.0894 [0.0854, 0.0944] | 0.1107 [0.0996, 0.1238] | 0.1794 [0.1672, 0.1926] | 0.2585 [0.2353, 0.2845] | 0.3662 [0.3356, 0.4065] |
| palm_oil_usd | m5_linear_pool | 90% | 0.1196 [0.1134, 0.1281] | 0.1473 [0.1318, 0.1653] | 0.2410 [0.2257, 0.2586] | 0.3505 [0.3220, 0.3835] | 0.4805 [0.4420, 0.5318] |
| soybean_oil | m0_random_walk | 80% | 0.0827 [0.0819, 0.0834] | 0.1188 [0.1175, 0.1200] | 0.1619 [0.1589, 0.1646] | 0.2241 [0.2192, 0.2277] | 0.2942 [0.2894, 0.2979] |
| soybean_oil | m0_random_walk | 90% | 0.1078 [0.1073, 0.1083] | 0.1522 [0.1512, 0.1532] | 0.2179 [0.2161, 0.2196] | 0.3136 [0.3083, 0.3180] | 0.3935 [0.3875, 0.3979] |
| soybean_oil | m1_chronos2 | 80% | 0.0652 [0.0589, 0.0717] | 0.0850 [0.0747, 0.0952] | 0.1141 [0.0989, 0.1284] | 0.1620 [0.1385, 0.1842] | 0.2100 [0.1796, 0.2388] |
| soybean_oil | m1_chronos2 | 90% | 0.0874 [0.0773, 0.0979] | 0.1118 [0.0967, 0.1266] | 0.1518 [0.1308, 0.1722] | 0.2157 [0.1830, 0.2472] | 0.2824 [0.2404, 0.3241] |
| soybean_oil | m2_chronos2_shortlist | 80% | 0.0694 [0.0639, 0.0756] | 0.0893 [0.0798, 0.0990] | 0.1226 [0.1083, 0.1365] | 0.1698 [0.1488, 0.1905] | 0.2153 [0.1902, 0.2397] |
| soybean_oil | m2_chronos2_shortlist | 90% | 0.0919 [0.0834, 0.1006] | 0.1153 [0.1019, 0.1283] | 0.1608 [0.1417, 0.1795] | 0.2222 [0.1945, 0.2494] | 0.2847 [0.2518, 0.3171] |
| soybean_oil | m3_driver | 80% | 0.0871 [0.0863, 0.0878] | 0.1231 [0.1219, 0.1243] | 0.1689 [0.1668, 0.1706] | 0.2491 [0.2458, 0.2520] | 0.3140 [0.3109, 0.3161] |
| soybean_oil | m3_driver | 90% | 0.1118 [0.1106, 0.1126] | 0.1586 [0.1569, 0.1599] | 0.2171 [0.2141, 0.2194] | 0.3206 [0.3159, 0.3242] | 0.4046 [0.3998, 0.4074] |
| soybean_oil | m4_bps | 80% | 0.0746 [0.0705, 0.0788] | 0.0899 [0.0841, 0.0947] | 0.1259 [0.1082, 0.1419] | 0.1768 [0.1516, 0.1987] | 0.2336 [0.2057, 0.2591] |
| soybean_oil | m4_bps | 90% | 0.0974 [0.0918, 0.1029] | 0.1169 [0.1092, 0.1234] | 0.1643 [0.1406, 0.1856] | 0.2315 [0.1987, 0.2600] | 0.3051 [0.2686, 0.3375] |
| soybean_oil | m5_linear_pool | 80% | 0.0747 [0.0700, 0.0786] | 0.0901 [0.0784, 0.1022] | 0.1151 [0.0992, 0.1295] | 0.1620 [0.1385, 0.1842] | 0.2477 [0.2150, 0.2753] |
| soybean_oil | m5_linear_pool | 90% | 0.1023 [0.0967, 0.1071] | 0.1209 [0.1050, 0.1377] | 0.1539 [0.1315, 0.1742] | 0.2157 [0.1830, 0.2472] | 0.3381 [0.2964, 0.3755] |

## CRPS comparisons

`diff` = baseline CRPS - candidate CRPS per origin (positive = candidate better); `relative` = diff / baseline mean CRPS. `n_eff` is the AR(1) effective sample size of the differences.

### Primary: m4_bps vs m2_chronos2_shortlist, h = 4 weeks

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 4 | 40 | 40.0000 | -0.0027 [-0.0048, -0.0007] | -6.0% [-10.9%, -1.7%] | m2_chronos2_shortlist better |
| soybean_oil | 4 | 40 | 22.1000 | -0.0015 [-0.0033, 0.0011] | -5.2% [-11.2%, +3.7%] | no detectable difference at this power |
| all | 4 | 40 | 40.0000 | -0.0021 [-0.0036, -0.0004] | -5.7% [-9.7%, -1.1%] | m2_chronos2_shortlist better |

### All pairs and horizons (secondary)

#### m4_bps vs m2_chronos2_shortlist

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 40.0000 | -0.0012 [-0.0026, 0.0006] | -5.3% [-11.5%, +2.6%] | no detectable difference at this power |
| palm_oil_usd | 2 | 40 | 40.0000 | -0.0016 [-0.0041, 0.0006] | -5.3% [-13.4%, +1.8%] | no detectable difference at this power |
| palm_oil_usd | 4 | 40 | 40.0000 | -0.0027 [-0.0048, -0.0007] | -6.0% [-10.9%, -1.7%] | m2_chronos2_shortlist better |
| palm_oil_usd | 8 | 40 | 40.0000 | -0.0036 [-0.0065, -0.0010] | -5.1% [-9.2%, -1.5%] | m2_chronos2_shortlist better |
| palm_oil_usd | 13 | 40 | 21.6000 | 0.0018 [-0.0058, 0.0094] | +1.8% [-5.9%, +9.6%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 40.0000 | 0.0008 [-0.0001, 0.0022] | +4.6% [-0.4%, +11.8%] | no detectable difference at this power |
| soybean_oil | 2 | 40 | 40.0000 | 0.0000 [-0.0012, 0.0023] | +0.2% [-5.7%, +10.3%] | no detectable difference at this power |
| soybean_oil | 4 | 40 | 22.1000 | -0.0015 [-0.0033, 0.0011] | -5.2% [-11.2%, +3.7%] | no detectable difference at this power |
| soybean_oil | 8 | 40 | 27.9000 | -0.0020 [-0.0062, 0.0002] | -4.2% [-13.1%, +0.5%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 12.7000 | -0.0003 [-0.0068, 0.0046] | -0.4% [-8.5%, +5.7%] | no detectable difference at this power |
| all | 1 | 40 | 40.0000 | -0.0002 [-0.0011, 0.0012] | -0.9% [-5.6%, +5.8%] | no detectable difference at this power |
| all | 2 | 40 | 40.0000 | -0.0008 [-0.0022, 0.0010] | -3.0% [-8.3%, +3.9%] | no detectable difference at this power |
| all | 4 | 40 | 40.0000 | -0.0021 [-0.0036, -0.0004] | -5.7% [-9.7%, -1.1%] | m2_chronos2_shortlist better |
| all | 8 | 40 | 34.6000 | -0.0028 [-0.0060, -0.0009] | -4.8% [-10.1%, -1.6%] | m2_chronos2_shortlist better |
| all | 13 | 40 | 16.7000 | 0.0007 [-0.0050, 0.0058] | +0.8% [-5.6%, +6.5%] | no detectable difference at this power |

#### m4_bps vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 40.0000 | -0.0010 [-0.0018, 0.0000] | -4.3% [-7.8%, +0.2%] | no detectable difference at this power |
| palm_oil_usd | 2 | 40 | 40.0000 | -0.0010 [-0.0027, 0.0001] | -3.1% [-8.6%, +0.2%] | no detectable difference at this power |
| palm_oil_usd | 4 | 40 | 40.0000 | -0.0023 [-0.0036, -0.0011] | -5.3% [-8.1%, -2.5%] | m1_chronos2 better |
| palm_oil_usd | 8 | 40 | 32.2000 | -0.0021 [-0.0050, 0.0017] | -2.9% [-6.9%, +2.3%] | no detectable difference at this power |
| palm_oil_usd | 13 | 40 | 16.5000 | 0.0049 [-0.0040, 0.0170] | +4.8% [-4.0%, +16.8%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 25.4000 | -0.0002 [-0.0010, 0.0011] | -1.1% [-5.5%, +6.5%] | no detectable difference at this power |
| soybean_oil | 2 | 40 | 35.0000 | 0.0002 [-0.0006, 0.0013] | +0.9% [-2.8%, +6.0%] | no detectable difference at this power |
| soybean_oil | 4 | 40 | 40.0000 | -0.0009 [-0.0018, -0.0000] | -3.1% [-5.9%, -0.1%] | m1_chronos2 better |
| soybean_oil | 8 | 40 | 40.0000 | -0.0016 [-0.0035, 0.0000] | -3.2% [-7.2%, 0.0%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 22.6000 | 0.0009 [-0.0038, 0.0050] | +1.1% [-4.7%, +6.2%] | no detectable difference at this power |
| all | 1 | 40 | 39.0000 | -0.0006 [-0.0011, 0.0003] | -2.9% [-5.7%, +1.5%] | no detectable difference at this power |
| all | 2 | 40 | 40.0000 | -0.0004 [-0.0011, 0.0003] | -1.5% [-4.2%, +1.2%] | no detectable difference at this power |
| all | 4 | 40 | 40.0000 | -0.0016 [-0.0023, -0.0008] | -4.4% [-6.3%, -2.3%] | m1_chronos2 better |
| all | 8 | 40 | 40.0000 | -0.0018 [-0.0035, 0.0000] | -3.0% [-5.7%, 0.0%] | no detectable difference at this power |
| all | 13 | 40 | 15.9000 | 0.0029 [-0.0033, 0.0101] | +3.2% [-3.6%, +11.1%] | no detectable difference at this power |

#### m4_bps vs m5_linear_pool

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 40.0000 | -0.0000 [-0.0008, 0.0007] | -0.2% [-3.3%, +2.9%] | no detectable difference at this power |
| palm_oil_usd | 2 | 40 | 40.0000 | -0.0008 [-0.0025, 0.0004] | -2.5% [-8.0%, +1.1%] | no detectable difference at this power |
| palm_oil_usd | 4 | 40 | 40.0000 | -0.0014 [-0.0025, -0.0005] | -3.0% [-5.5%, -1.0%] | m5_linear_pool better |
| palm_oil_usd | 8 | 40 | 28.2000 | -0.0017 [-0.0045, 0.0018] | -2.4% [-6.2%, +2.5%] | no detectable difference at this power |
| palm_oil_usd | 13 | 40 | 19.4000 | -0.0026 [-0.0082, 0.0020] | -2.8% [-8.7%, +2.1%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 39.2000 | 0.0001 [-0.0005, 0.0012] | +0.6% [-3.0%, +6.6%] | no detectable difference at this power |
| soybean_oil | 2 | 40 | 40.0000 | 0.0001 [-0.0007, 0.0010] | +0.4% [-3.4%, +4.8%] | no detectable difference at this power |
| soybean_oil | 4 | 40 | 40.0000 | -0.0009 [-0.0017, -0.0000] | -2.9% [-5.8%, 0.0%] | m5_linear_pool better |
| soybean_oil | 8 | 40 | 40.0000 | -0.0016 [-0.0035, 0.0000] | -3.2% [-7.2%, 0.0%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 36.6000 | -0.0009 [-0.0035, 0.0014] | -1.2% [-4.4%, +1.8%] | no detectable difference at this power |
| all | 1 | 40 | 40.0000 | 0.0000 [-0.0005, 0.0008] | +0.2% [-2.4%, +3.9%] | no detectable difference at this power |
| all | 2 | 40 | 40.0000 | -0.0003 [-0.0011, 0.0003] | -1.3% [-4.1%, +1.0%] | no detectable difference at this power |
| all | 4 | 40 | 40.0000 | -0.0011 [-0.0017, -0.0006] | -3.0% [-4.6%, -1.5%] | m5_linear_pool better |
| all | 8 | 40 | 40.0000 | -0.0017 [-0.0033, 0.0000] | -2.7% [-5.4%, +0.1%] | no detectable difference at this power |
| all | 13 | 40 | 28.4000 | -0.0018 [-0.0045, 0.0004] | -2.1% [-5.2%, +0.5%] | no detectable difference at this power |

#### m2_chronos2_shortlist vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 40.0000 | 0.0002 [-0.0012, 0.0014] | +1.0% [-5.5%, +6.2%] | no detectable difference at this power |
| palm_oil_usd | 2 | 40 | 40.0000 | 0.0006 [-0.0012, 0.0022] | +2.0% [-3.7%, +7.1%] | no detectable difference at this power |
| palm_oil_usd | 4 | 40 | 40.0000 | 0.0003 [-0.0014, 0.0026] | +0.7% [-3.2%, +6.0%] | no detectable difference at this power |
| palm_oil_usd | 8 | 40 | 19.1000 | 0.0015 [-0.0022, 0.0072] | +2.1% [-3.1%, +9.9%] | no detectable difference at this power |
| palm_oil_usd | 13 | 40 | 15.8000 | 0.0031 [-0.0025, 0.0106] | +3.0% [-2.5%, +10.5%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 40.0000 | -0.0010 [-0.0018, -0.0001] | -6.0% [-10.5%, -0.5%] | m1_chronos2 better |
| soybean_oil | 2 | 40 | 40.0000 | 0.0001 [-0.0014, 0.0011] | +0.7% [-6.6%, +4.9%] | no detectable difference at this power |
| soybean_oil | 4 | 40 | 25.2000 | 0.0006 [-0.0014, 0.0019] | +2.0% [-4.6%, +6.5%] | no detectable difference at this power |
| soybean_oil | 8 | 40 | 36.2000 | 0.0005 [-0.0014, 0.0038] | +1.0% [-2.9%, +7.8%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 18.3000 | 0.0012 [-0.0013, 0.0055] | +1.5% [-1.6%, +6.8%] | no detectable difference at this power |
| all | 1 | 40 | 40.0000 | -0.0004 [-0.0013, 0.0004] | -2.0% [-6.3%, +1.8%] | no detectable difference at this power |
| all | 2 | 40 | 40.0000 | 0.0004 [-0.0009, 0.0013] | +1.5% [-3.5%, +5.0%] | no detectable difference at this power |
| all | 4 | 40 | 36.4000 | 0.0005 [-0.0011, 0.0020] | +1.2% [-2.9%, +5.4%] | no detectable difference at this power |
| all | 8 | 40 | 19.8000 | 0.0010 [-0.0015, 0.0053] | +1.7% [-2.4%, +8.7%] | no detectable difference at this power |
| all | 13 | 40 | 16.2000 | 0.0022 [-0.0015, 0.0079] | +2.4% [-1.7%, +8.6%] | no detectable difference at this power |

#### m1_chronos2 vs m0_random_walk

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 40.0000 | 0.0016 [0.0000, 0.0028] | +6.5% [+0.1%, +11.7%] | m1_chronos2 better |
| palm_oil_usd | 2 | 40 | 40.0000 | 0.0033 [0.0016, 0.0047] | +9.5% [+4.8%, +13.6%] | m1_chronos2 better |
| palm_oil_usd | 4 | 40 | 40.0000 | 0.0035 [0.0017, 0.0052] | +7.3% [+3.5%, +10.8%] | m1_chronos2 better |
| palm_oil_usd | 8 | 40 | 37.8000 | 0.0013 [-0.0027, 0.0042] | +1.8% [-3.6%, +5.7%] | no detectable difference at this power |
| palm_oil_usd | 13 | 40 | 18.8000 | 0.0007 [-0.0071, 0.0077] | +0.7% [-6.9%, +7.5%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 27.9000 | -0.0001 [-0.0016, 0.0007] | -0.6% [-9.5%, +4.2%] | no detectable difference at this power |
| soybean_oil | 2 | 40 | 34.6000 | 0.0006 [-0.0012, 0.0016] | +2.6% [-5.1%, +7.3%] | no detectable difference at this power |
| soybean_oil | 4 | 40 | 40.0000 | 0.0015 [-0.0007, 0.0030] | +4.8% [-2.2%, +9.5%] | no detectable difference at this power |
| soybean_oil | 8 | 40 | 34.2000 | 0.0024 [-0.0010, 0.0044] | +4.8% [-2.0%, +8.8%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 40.0000 | -0.0008 [-0.0052, 0.0025] | -1.0% [-6.5%, +3.1%] | no detectable difference at this power |
| all | 1 | 40 | 40.0000 | 0.0007 [-0.0003, 0.0014] | +3.5% [-1.7%, +6.6%] | no detectable difference at this power |
| all | 2 | 40 | 40.0000 | 0.0019 [0.0006, 0.0028] | +6.8% [+2.0%, +9.7%] | m1_chronos2 better |
| all | 4 | 40 | 40.0000 | 0.0025 [0.0008, 0.0037] | +6.3% [+1.9%, +9.3%] | m1_chronos2 better |
| all | 8 | 40 | 27.6000 | 0.0019 [-0.0015, 0.0041] | +3.0% [-2.3%, +6.6%] | no detectable difference at this power |
| all | 13 | 40 | 20.8000 | -0.0000 [-0.0059, 0.0048] | 0.0% [-6.4%, +5.3%] | no detectable difference at this power |

#### m3_driver vs m0_random_walk

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 37.4000 | -0.0011 [-0.0029, -0.0002] | -4.6% [-12.0%, -0.6%] | m0_random_walk better |
| palm_oil_usd | 2 | 40 | 40.0000 | 0.0015 [-0.0005, 0.0037] | +4.5% [-1.3%, +10.8%] | no detectable difference at this power |
| palm_oil_usd | 4 | 40 | 40.0000 | -0.0002 [-0.0016, 0.0014] | -0.5% [-3.3%, +3.0%] | no detectable difference at this power |
| palm_oil_usd | 8 | 40 | 16.7000 | -0.0018 [-0.0084, 0.0042] | -2.5% [-11.4%, +5.7%] | no detectable difference at this power |
| palm_oil_usd | 13 | 40 | 20.7000 | 0.0054 [-0.0076, 0.0183] | +5.3% [-7.4%, +17.9%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 40.0000 | -0.0011 [-0.0024, -0.0004] | -6.6% [-13.9%, -2.4%] | m0_random_walk better |
| soybean_oil | 2 | 40 | 40.0000 | 0.0006 [-0.0009, 0.0022] | +2.8% [-3.8%, +9.9%] | no detectable difference at this power |
| soybean_oil | 4 | 40 | 40.0000 | -0.0010 [-0.0025, 0.0006] | -3.1% [-7.9%, +1.8%] | no detectable difference at this power |
| soybean_oil | 8 | 40 | 18.7000 | -0.0028 [-0.0082, 0.0038] | -5.5% [-16.3%, +7.5%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 11.5000 | -0.0009 [-0.0210, 0.0148] | -1.1% [-26.1%, +18.4%] | no detectable difference at this power |
| all | 1 | 40 | 37.8000 | -0.0011 [-0.0026, -0.0003] | -5.4% [-12.7%, -1.6%] | m0_random_walk better |
| all | 2 | 40 | 40.0000 | 0.0011 [-0.0004, 0.0028] | +3.8% [-1.5%, +9.9%] | no detectable difference at this power |
| all | 4 | 40 | 40.0000 | -0.0006 [-0.0019, 0.0008] | -1.5% [-4.8%, +2.1%] | no detectable difference at this power |
| all | 8 | 40 | 15.7000 | -0.0023 [-0.0075, 0.0031] | -3.7% [-12.1%, +5.0%] | no detectable difference at this power |
| all | 13 | 40 | 19.0000 | 0.0023 [-0.0102, 0.0136] | +2.5% [-11.2%, +14.9%] | no detectable difference at this power |

## Calibration comparisons

Coverage of the central 80% and 90% intervals, paired on the same origins: `candidate - baseline` > 0 means the candidate's interval holds the outcome more often. Which is better depends on where each sits against the nominal level, so read it with the per-model coverage CIs above.

### m4_bps vs m2_chronos2_shortlist

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.75 | 0.75 | 0.000 [-0.075, 0.075] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.88 | 0.85 | -0.025 [-0.100, 0.025] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.75 | 0.72 | -0.025 [-0.175, 0.075] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 40 | 0.88 | 0.88 | 0.000 [-0.100, 0.050] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 40 | 0.78 | 0.75 | -0.025 [-0.150, 0.075] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.85 | 0.80 | -0.050 [-0.150, 0.000] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.70 | 0.75 | 0.050 [-0.050, 0.150] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 40 | 0.88 | 0.85 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 40 | 0.70 | 0.70 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.82 | 0.82 | 0.000 [-0.100, 0.100] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 40 | 0.70 | 0.72 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 40 | 0.85 | 0.88 | 0.025 [-0.050, 0.100] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 40 | 0.78 | 0.82 | 0.050 [-0.025, 0.150] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 40 | 0.88 | 0.90 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.80 | 0.78 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.88 | 0.88 | 0.000 [-0.075, 0.050] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 40 | 0.72 | 0.72 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.90 | 0.85 | -0.050 [-0.175, 0.026] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 40 | 0.62 | 0.68 | 0.050 [0.000, 0.150] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 40 | 0.75 | 0.75 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| all | 1 | 80% | 40 | 0.72 | 0.74 | 0.013 [-0.025, 0.062] | no detectable difference at this power |
| all | 1 | 90% | 40 | 0.86 | 0.86 | 0.000 [-0.050, 0.050] | no detectable difference at this power |
| all | 2 | 80% | 40 | 0.76 | 0.78 | 0.013 [-0.087, 0.075] | no detectable difference at this power |
| all | 2 | 90% | 40 | 0.88 | 0.89 | 0.013 [-0.037, 0.050] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.79 | 0.76 | -0.025 [-0.087, 0.025] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.86 | 0.84 | -0.025 [-0.087, 0.025] | no detectable difference at this power |
| all | 8 | 80% | 40 | 0.71 | 0.74 | 0.025 [-0.025, 0.075] | no detectable difference at this power |
| all | 8 | 90% | 40 | 0.89 | 0.85 | -0.037 [-0.100, 0.013] | no detectable difference at this power |
| all | 13 | 80% | 40 | 0.66 | 0.69 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| all | 13 | 90% | 40 | 0.79 | 0.79 | 0.000 [-0.050, 0.050] | no detectable difference at this power |

### m4_bps vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.75 | 0.75 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.80 | 0.85 | 0.050 [-0.050, 0.175] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.70 | 0.72 | 0.025 [-0.100, 0.100] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 40 | 0.82 | 0.88 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 40 | 0.72 | 0.75 | 0.025 [-0.050, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.80 | 0.80 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.57 | 0.75 | 0.175 [0.100, 0.275] | m4_bps covers more |
| palm_oil_usd | 8 | 90% | 40 | 0.75 | 0.85 | 0.100 [0.025, 0.225] | m4_bps covers more |
| palm_oil_usd | 13 | 80% | 40 | 0.62 | 0.70 | 0.075 [0.000, 0.150] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.80 | 0.82 | 0.025 [-0.075, 0.125] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 40 | 0.68 | 0.72 | 0.050 [-0.025, 0.125] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 40 | 0.80 | 0.88 | 0.075 [0.025, 0.150] | m4_bps covers more |
| soybean_oil | 2 | 80% | 40 | 0.80 | 0.82 | 0.025 [-0.100, 0.150] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 40 | 0.90 | 0.90 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.78 | 0.78 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.82 | 0.88 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 40 | 0.68 | 0.72 | 0.050 [0.000, 0.100] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.80 | 0.85 | 0.050 [-0.050, 0.125] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 40 | 0.57 | 0.68 | 0.100 [0.025, 0.201] | m4_bps covers more |
| soybean_oil | 13 | 90% | 40 | 0.72 | 0.75 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| all | 1 | 80% | 40 | 0.71 | 0.74 | 0.025 [-0.013, 0.062] | no detectable difference at this power |
| all | 1 | 90% | 40 | 0.80 | 0.86 | 0.062 [0.013, 0.125] | m4_bps covers more |
| all | 2 | 80% | 40 | 0.75 | 0.78 | 0.025 [-0.087, 0.087] | no detectable difference at this power |
| all | 2 | 90% | 40 | 0.86 | 0.89 | 0.025 [0.000, 0.062] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.75 | 0.76 | 0.013 [-0.025, 0.062] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.81 | 0.84 | 0.025 [0.000, 0.062] | no detectable difference at this power |
| all | 8 | 80% | 40 | 0.62 | 0.74 | 0.113 [0.075, 0.163] | m4_bps covers more |
| all | 8 | 90% | 40 | 0.78 | 0.85 | 0.075 [0.000, 0.163] | no detectable difference at this power |
| all | 13 | 80% | 40 | 0.60 | 0.69 | 0.087 [0.037, 0.150] | m4_bps covers more |
| all | 13 | 90% | 40 | 0.76 | 0.79 | 0.025 [-0.025, 0.087] | no detectable difference at this power |

### m4_bps vs m5_linear_pool

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.72 | 0.75 | 0.025 [0.000, 0.050] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.80 | 0.85 | 0.050 [-0.050, 0.175] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.68 | 0.72 | 0.050 [-0.050, 0.101] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 40 | 0.82 | 0.88 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 40 | 0.72 | 0.75 | 0.025 [-0.050, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.82 | 0.80 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.70 | 0.75 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 40 | 0.78 | 0.85 | 0.075 [0.000, 0.175] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 40 | 0.75 | 0.70 | -0.050 [-0.125, 0.000] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.85 | 0.82 | -0.025 [-0.150, 0.100] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 40 | 0.72 | 0.72 | 0.000 [-0.100, 0.100] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 40 | 0.90 | 0.88 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 40 | 0.80 | 0.82 | 0.025 [-0.050, 0.100] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 40 | 0.93 | 0.90 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.78 | 0.78 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.85 | 0.88 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 40 | 0.68 | 0.72 | 0.050 [0.000, 0.100] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.80 | 0.85 | 0.050 [-0.050, 0.125] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 40 | 0.68 | 0.68 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 40 | 0.80 | 0.75 | -0.050 [-0.125, 0.000] | no detectable difference at this power |
| all | 1 | 80% | 40 | 0.72 | 0.74 | 0.013 [-0.050, 0.050] | no detectable difference at this power |
| all | 1 | 90% | 40 | 0.85 | 0.86 | 0.013 [-0.037, 0.075] | no detectable difference at this power |
| all | 2 | 80% | 40 | 0.74 | 0.78 | 0.037 [-0.037, 0.075] | no detectable difference at this power |
| all | 2 | 90% | 40 | 0.88 | 0.89 | 0.013 [-0.025, 0.050] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.75 | 0.76 | 0.013 [-0.025, 0.062] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.84 | 0.84 | 0.000 [-0.037, 0.037] | no detectable difference at this power |
| all | 8 | 80% | 40 | 0.69 | 0.74 | 0.050 [0.013, 0.100] | m4_bps covers more |
| all | 8 | 90% | 40 | 0.79 | 0.85 | 0.062 [0.000, 0.138] | no detectable difference at this power |
| all | 13 | 80% | 40 | 0.71 | 0.69 | -0.025 [-0.062, 0.000] | no detectable difference at this power |
| all | 13 | 90% | 40 | 0.82 | 0.79 | -0.037 [-0.100, 0.025] | no detectable difference at this power |

### m2_chronos2_shortlist vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.75 | 0.75 | 0.000 [-0.075, 0.075] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.80 | 0.88 | 0.075 [-0.025, 0.200] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.70 | 0.75 | 0.050 [0.000, 0.150] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 40 | 0.82 | 0.88 | 0.050 [0.000, 0.150] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 40 | 0.72 | 0.78 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.80 | 0.85 | 0.050 [0.000, 0.150] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.57 | 0.70 | 0.125 [0.025, 0.250] | m2_chronos2_shortlist covers more |
| palm_oil_usd | 8 | 90% | 40 | 0.75 | 0.88 | 0.125 [0.050, 0.250] | m2_chronos2_shortlist covers more |
| palm_oil_usd | 13 | 80% | 40 | 0.62 | 0.70 | 0.075 [0.000, 0.150] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 40 | 0.68 | 0.70 | 0.025 [-0.050, 0.125] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 40 | 0.80 | 0.85 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 40 | 0.80 | 0.78 | -0.025 [-0.150, 0.075] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 40 | 0.90 | 0.88 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.78 | 0.80 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.82 | 0.88 | 0.050 [0.000, 0.150] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 40 | 0.68 | 0.72 | 0.050 [0.000, 0.100] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.80 | 0.90 | 0.100 [0.000, 0.250] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 40 | 0.57 | 0.62 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 40 | 0.72 | 0.75 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| all | 1 | 80% | 40 | 0.71 | 0.72 | 0.013 [-0.050, 0.075] | no detectable difference at this power |
| all | 1 | 90% | 40 | 0.80 | 0.86 | 0.062 [0.000, 0.150] | no detectable difference at this power |
| all | 2 | 80% | 40 | 0.75 | 0.76 | 0.013 [-0.062, 0.075] | no detectable difference at this power |
| all | 2 | 90% | 40 | 0.86 | 0.88 | 0.013 [-0.025, 0.075] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.75 | 0.79 | 0.037 [0.000, 0.100] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.81 | 0.86 | 0.050 [0.000, 0.113] | no detectable difference at this power |
| all | 8 | 80% | 40 | 0.62 | 0.71 | 0.087 [0.037, 0.138] | m2_chronos2_shortlist covers more |
| all | 8 | 90% | 40 | 0.78 | 0.89 | 0.113 [0.037, 0.237] | m2_chronos2_shortlist covers more |
| all | 13 | 80% | 40 | 0.60 | 0.66 | 0.062 [0.013, 0.113] | m2_chronos2_shortlist covers more |
| all | 13 | 90% | 40 | 0.76 | 0.79 | 0.025 [0.000, 0.062] | no detectable difference at this power |

### m1_chronos2 vs m0_random_walk

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.70 | 0.75 | 0.050 [0.000, 0.100] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.75 | 0.80 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.70 | 0.70 | 0.000 [-0.050, 0.075] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 40 | 0.80 | 0.82 | 0.025 [-0.100, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 40 | 0.75 | 0.72 | -0.025 [-0.125, 0.050] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.88 | 0.80 | -0.075 [-0.175, 0.000] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.72 | 0.57 | -0.150 [-0.250, -0.075] | m1_chronos2 covers less |
| palm_oil_usd | 8 | 90% | 40 | 0.82 | 0.75 | -0.075 [-0.175, 0.025] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 40 | 0.70 | 0.62 | -0.075 [-0.150, 0.000] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.88 | 0.80 | -0.075 [-0.150, -0.025] | m1_chronos2 covers less |
| soybean_oil | 1 | 80% | 40 | 0.80 | 0.68 | -0.125 [-0.250, -0.025] | m1_chronos2 covers less |
| soybean_oil | 1 | 90% | 40 | 0.90 | 0.80 | -0.100 [-0.200, -0.025] | m1_chronos2 covers less |
| soybean_oil | 2 | 80% | 40 | 0.90 | 0.80 | -0.100 [-0.200, 0.000] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 40 | 0.95 | 0.90 | -0.050 [-0.125, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.82 | 0.78 | -0.050 [-0.175, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.95 | 0.82 | -0.125 [-0.225, -0.050] | m1_chronos2 covers less |
| soybean_oil | 8 | 80% | 40 | 0.75 | 0.68 | -0.075 [-0.175, 0.000] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.90 | 0.80 | -0.100 [-0.175, -0.025] | m1_chronos2 covers less |
| soybean_oil | 13 | 80% | 40 | 0.75 | 0.57 | -0.175 [-0.325, -0.075] | m1_chronos2 covers less |
| soybean_oil | 13 | 90% | 40 | 0.82 | 0.72 | -0.100 [-0.225, -0.025] | m1_chronos2 covers less |
| all | 1 | 80% | 40 | 0.75 | 0.71 | -0.037 [-0.113, 0.013] | no detectable difference at this power |
| all | 1 | 90% | 40 | 0.82 | 0.80 | -0.025 [-0.087, 0.025] | no detectable difference at this power |
| all | 2 | 80% | 40 | 0.80 | 0.75 | -0.050 [-0.100, 0.025] | no detectable difference at this power |
| all | 2 | 90% | 40 | 0.88 | 0.86 | -0.013 [-0.100, 0.050] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.79 | 0.75 | -0.037 [-0.125, 0.013] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.91 | 0.81 | -0.100 [-0.175, -0.037] | m1_chronos2 covers less |
| all | 8 | 80% | 40 | 0.74 | 0.62 | -0.113 [-0.200, -0.050] | m1_chronos2 covers less |
| all | 8 | 90% | 40 | 0.86 | 0.78 | -0.087 [-0.163, -0.025] | m1_chronos2 covers less |
| all | 13 | 80% | 40 | 0.72 | 0.60 | -0.125 [-0.212, -0.062] | m1_chronos2 covers less |
| all | 13 | 90% | 40 | 0.85 | 0.76 | -0.087 [-0.175, -0.025] | m1_chronos2 covers less |

### m3_driver vs m0_random_walk

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.70 | 0.70 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.75 | 0.78 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.70 | 0.80 | 0.100 [0.025, 0.200] | m3_driver covers more |
| palm_oil_usd | 2 | 90% | 40 | 0.80 | 0.88 | 0.075 [0.000, 0.175] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 40 | 0.75 | 0.78 | 0.025 [-0.025, 0.100] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.88 | 0.85 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.72 | 0.78 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 40 | 0.82 | 0.85 | 0.025 [-0.100, 0.150] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 40 | 0.70 | 0.72 | 0.025 [-0.100, 0.125] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.88 | 0.88 | 0.000 [-0.100, 0.100] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 40 | 0.80 | 0.82 | 0.025 [-0.050, 0.100] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 40 | 0.90 | 0.88 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 40 | 0.90 | 0.90 | 0.000 [-0.050, 0.050] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 40 | 0.95 | 0.93 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.82 | 0.82 | 0.000 [-0.075, 0.025] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.95 | 0.93 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 40 | 0.75 | 0.82 | 0.075 [0.000, 0.200] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.90 | 0.93 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 40 | 0.75 | 0.78 | 0.025 [-0.050, 0.100] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 40 | 0.82 | 0.85 | 0.025 [-0.100, 0.150] | no detectable difference at this power |
| all | 1 | 80% | 40 | 0.75 | 0.76 | 0.013 [-0.025, 0.050] | no detectable difference at this power |
| all | 1 | 90% | 40 | 0.82 | 0.82 | 0.000 [-0.037, 0.037] | no detectable difference at this power |
| all | 2 | 80% | 40 | 0.80 | 0.85 | 0.050 [0.000, 0.113] | no detectable difference at this power |
| all | 2 | 90% | 40 | 0.88 | 0.90 | 0.025 [-0.025, 0.075] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.79 | 0.80 | 0.013 [-0.025, 0.037] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.91 | 0.89 | -0.025 [-0.062, 0.000] | no detectable difference at this power |
| all | 8 | 80% | 40 | 0.74 | 0.80 | 0.062 [0.000, 0.150] | no detectable difference at this power |
| all | 8 | 90% | 40 | 0.86 | 0.89 | 0.025 [-0.038, 0.113] | no detectable difference at this power |
| all | 13 | 80% | 40 | 0.72 | 0.75 | 0.025 [-0.037, 0.087] | no detectable difference at this power |
| all | 13 | 90% | 40 | 0.85 | 0.86 | 0.013 [-0.062, 0.100] | no detectable difference at this power |

## By regime

Mean CRPS by window, with origins assigned by their date (at long horizons an origin near a boundary resolves in the next window). `origins` gives the first and last origin each row covers; windows are cut at the bounds of the validation period, so a window's name can span more years than its rows. The post-release windows are the only ones where Chronos-2's pretraining cannot have seen the outcomes; they are small, so read them as a check, not a verdict.

| series_id | horizon | model | window | origins | n | CRPS [95% CI] |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0183 [0.0115, 0.0237] |
| palm_oil_usd | 1 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0170 [0.0110, 0.0217] |
| palm_oil_usd | 1 | m2_chronos2_shortlist | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0167 [0.0110, 0.0209] |
| palm_oil_usd | 1 | m3_driver | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0190 [0.0123, 0.0245] |
| palm_oil_usd | 1 | m4_bps | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0181 [0.0120, 0.0233] |
| palm_oil_usd | 1 | m5_linear_pool | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0179 [0.0118, 0.0229] |
| palm_oil_usd | 2 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0291 [0.0186, 0.0375] |
| palm_oil_usd | 2 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0260 [0.0164, 0.0334] |
| palm_oil_usd | 2 | m2_chronos2_shortlist | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0259 [0.0165, 0.0329] |
| palm_oil_usd | 2 | m3_driver | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0283 [0.0192, 0.0356] |
| palm_oil_usd | 2 | m4_bps | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0280 [0.0180, 0.0367] |
| palm_oil_usd | 2 | m5_linear_pool | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0261 [0.0165, 0.0335] |
| palm_oil_usd | 4 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0379 [0.0270, 0.0497] |
| palm_oil_usd | 4 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0335 [0.0240, 0.0442] |
| palm_oil_usd | 4 | m2_chronos2_shortlist | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0345 [0.0246, 0.0449] |
| palm_oil_usd | 4 | m3_driver | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0375 [0.0267, 0.0490] |
| palm_oil_usd | 4 | m4_bps | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0367 [0.0264, 0.0485] |
| palm_oil_usd | 4 | m5_linear_pool | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0345 [0.0247, 0.0455] |
| palm_oil_usd | 8 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0606 [0.0398, 0.0856] |
| palm_oil_usd | 8 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0593 [0.0368, 0.0855] |
| palm_oil_usd | 8 | m2_chronos2_shortlist | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0611 [0.0385, 0.0872] |
| palm_oil_usd | 8 | m3_driver | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0622 [0.0376, 0.0940] |
| palm_oil_usd | 8 | m4_bps | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0633 [0.0393, 0.0917] |
| palm_oil_usd | 8 | m5_linear_pool | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0595 [0.0361, 0.0874] |
| palm_oil_usd | 13 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0838 [0.0547, 0.1202] |
| palm_oil_usd | 13 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0817 [0.0489, 0.1235] |
| palm_oil_usd | 13 | m2_chronos2_shortlist | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0819 [0.0519, 0.1205] |
| palm_oil_usd | 13 | m3_driver | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0788 [0.0540, 0.1165] |
| palm_oil_usd | 13 | m4_bps | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0827 [0.0519, 0.1263] |
| palm_oil_usd | 13 | m5_linear_pool | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0766 [0.0494, 0.1164] |
| soybean_oil | 1 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0151 [0.0123, 0.0183] |
| soybean_oil | 1 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0154 [0.0119, 0.0186] |
| soybean_oil | 1 | m2_chronos2_shortlist | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0160 [0.0121, 0.0197] |
| soybean_oil | 1 | m3_driver | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0157 [0.0129, 0.0194] |
| soybean_oil | 1 | m4_bps | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0152 [0.0120, 0.0192] |
| soybean_oil | 1 | m5_linear_pool | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0154 [0.0122, 0.0187] |
| soybean_oil | 2 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0167 [0.0156, 0.0182] |
| soybean_oil | 2 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0160 [0.0141, 0.0187] |
| soybean_oil | 2 | m2_chronos2_shortlist | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0169 [0.0145, 0.0198] |
| soybean_oil | 2 | m3_driver | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0166 [0.0155, 0.0181] |
| soybean_oil | 2 | m4_bps | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0155 [0.0141, 0.0178] |
| soybean_oil | 2 | m5_linear_pool | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0160 [0.0141, 0.0187] |
| soybean_oil | 4 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0230 [0.0186, 0.0279] |
| soybean_oil | 4 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0204 [0.0147, 0.0266] |
| soybean_oil | 4 | m2_chronos2_shortlist | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0210 [0.0158, 0.0271] |
| soybean_oil | 4 | m3_driver | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0247 [0.0193, 0.0296] |
| soybean_oil | 4 | m4_bps | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0215 [0.0153, 0.0282] |
| soybean_oil | 4 | m5_linear_pool | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0205 [0.0148, 0.0267] |
| soybean_oil | 8 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0316 [0.0271, 0.0345] |
| soybean_oil | 8 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0288 [0.0232, 0.0329] |
| soybean_oil | 8 | m2_chronos2_shortlist | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0287 [0.0240, 0.0320] |
| soybean_oil | 8 | m3_driver | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0364 [0.0295, 0.0415] |
| soybean_oil | 8 | m4_bps | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0303 [0.0247, 0.0335] |
| soybean_oil | 8 | m5_linear_pool | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0288 [0.0232, 0.0329] |
| soybean_oil | 13 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0484 [0.0370, 0.0568] |
| soybean_oil | 13 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0475 [0.0332, 0.0593] |
| soybean_oil | 13 | m2_chronos2_shortlist | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0460 [0.0325, 0.0568] |
| soybean_oil | 13 | m3_driver | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0632 [0.0495, 0.0778] |
| soybean_oil | 13 | m4_bps | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0495 [0.0367, 0.0596] |
| soybean_oil | 13 | m5_linear_pool | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0497 [0.0380, 0.0597] |
| palm_oil_usd | 1 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0354 [0.0166, 0.0535] |
| palm_oil_usd | 1 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0339 [0.0146, 0.0525] |
| palm_oil_usd | 1 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0345 [0.0171, 0.0515] |
| palm_oil_usd | 1 | m3_driver | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0376 [0.0172, 0.0601] |
| palm_oil_usd | 1 | m4_bps | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0345 [0.0164, 0.0518] |
| palm_oil_usd | 1 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0343 [0.0146, 0.0537] |
| palm_oil_usd | 2 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0451 [0.0293, 0.0606] |
| palm_oil_usd | 2 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0417 [0.0249, 0.0583] |
| palm_oil_usd | 2 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0410 [0.0263, 0.0546] |
| palm_oil_usd | 2 | m3_driver | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0425 [0.0296, 0.0562] |
| palm_oil_usd | 2 | m4_bps | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0405 [0.0254, 0.0570] |
| palm_oil_usd | 2 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0422 [0.0254, 0.0588] |
| palm_oil_usd | 4 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0691 [0.0464, 0.0917] |
| palm_oil_usd | 4 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0678 [0.0419, 0.0911] |
| palm_oil_usd | 4 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0655 [0.0434, 0.0850] |
| palm_oil_usd | 4 | m3_driver | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0706 [0.0498, 0.0908] |
| palm_oil_usd | 4 | m4_bps | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0683 [0.0434, 0.0908] |
| palm_oil_usd | 4 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0682 [0.0435, 0.0909] |
| palm_oil_usd | 8 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1033 [0.0786, 0.1219] |
| palm_oil_usd | 8 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1027 [0.0717, 0.1268] |
| palm_oil_usd | 8 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0947 [0.0692, 0.1142] |
| palm_oil_usd | 8 | m3_driver | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1065 [0.0732, 0.1286] |
| palm_oil_usd | 8 | m4_bps | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1007 [0.0735, 0.1210] |
| palm_oil_usd | 8 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1035 [0.0722, 0.1267] |
| palm_oil_usd | 13 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1438 [0.1212, 0.1652] |
| palm_oil_usd | 13 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1465 [0.1173, 0.1739] |
| palm_oil_usd | 13 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1367 [0.1136, 0.1551] |
| palm_oil_usd | 13 | m3_driver | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1367 [0.1018, 0.1657] |
| palm_oil_usd | 13 | m4_bps | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1294 [0.1015, 0.1489] |
| palm_oil_usd | 13 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1332 [0.1083, 0.1537] |
| soybean_oil | 1 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0222 [0.0105, 0.0293] |
| soybean_oil | 1 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0220 [0.0101, 0.0296] |
| soybean_oil | 1 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0241 [0.0120, 0.0317] |
| soybean_oil | 1 | m3_driver | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0245 [0.0120, 0.0346] |
| soybean_oil | 1 | m4_bps | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0229 [0.0109, 0.0301] |
| soybean_oil | 1 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0229 [0.0104, 0.0317] |
| soybean_oil | 2 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0347 [0.0219, 0.0407] |
| soybean_oil | 2 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0346 [0.0214, 0.0420] |
| soybean_oil | 2 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0325 [0.0190, 0.0425] |
| soybean_oil | 2 | m3_driver | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0331 [0.0216, 0.0370] |
| soybean_oil | 2 | m4_bps | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0350 [0.0205, 0.0421] |
| soybean_oil | 2 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0343 [0.0216, 0.0400] |
| soybean_oil | 4 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0495 [0.0326, 0.0616] |
| soybean_oil | 4 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0503 [0.0314, 0.0651] |
| soybean_oil | 4 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0469 [0.0295, 0.0644] |
| soybean_oil | 4 | m3_driver | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0491 [0.0335, 0.0617] |
| soybean_oil | 4 | m4_bps | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0509 [0.0330, 0.0650] |
| soybean_oil | 4 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0504 [0.0315, 0.0651] |
| soybean_oil | 8 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0897 [0.0617, 0.0969] |
| soybean_oil | 8 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0882 [0.0595, 0.0941] |
| soybean_oil | 8 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0864 [0.0569, 0.0917] |
| soybean_oil | 8 | m3_driver | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0859 [0.0508, 0.0953] |
| soybean_oil | 8 | m4_bps | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0897 [0.0619, 0.0961] |
| soybean_oil | 8 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0882 [0.0595, 0.0941] |
| soybean_oil | 13 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1476 [0.0903, 0.1877] |
| soybean_oil | 13 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1522 [0.0930, 0.1878] |
| soybean_oil | 13 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1509 [0.0870, 0.1934] |
| soybean_oil | 13 | m3_driver | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1206 [0.0761, 0.1415] |
| soybean_oil | 13 | m4_bps | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1452 [0.0937, 0.1767] |
| soybean_oil | 13 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1419 [0.0887, 0.1723] |

