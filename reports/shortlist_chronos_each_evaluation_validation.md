# Evaluation: shortlist_chronos_each (validation period: origins up to 2020-12-31)

This report covers the validation period: origins up to 2020-12-31. Every table, ranking, interval and figure below uses these origins only. The split is by origin date, so at h = 8 and 13 the outcomes of the last 2020 origins are prices from early 2021.

Models: m0_random_walk, m1_chronos2, m2_brent, m2_corn, m2_inr_usd, m2_nino34, m2_soybeans, m2_usd_index, m2_usdmyr_bnm. Horizons (weeks): 1, 2, 4, 8, 13. Scored origins 2017-12-29 to 2020-12-25.

Target: h-week log return. CRPS is twice the mean pinball loss over 99 quantiles (lower is better). Coverage is the share of outcomes inside the central interval (nominal 0.80 / 0.90). PIT tails are the shares of outcomes in the bottom and top decile of the forecast (nominal 0.10 each).

Every number is shown as `value [95% CI]`: a moving-block bootstrap over origins (block 4 origins, 5000 resamples, seed 20261016), which keeps the serial dependence between neighbouring origins. `all` averages the series at each origin and resamples them together. Fewer than 8 origins give no interval.

## Headline: h = 4 weeks

Per-model CIs say how precisely each score is known. To compare two models use the paired differences below: they share origins, so they are much tighter than the overlap of two separate intervals suggests.

| model | palm_oil_usd CRPS | palm_oil_usd cover 90% | soybean_oil CRPS | soybean_oil cover 90% | all CRPS | all cover 90% |
|---|---|---|---|---|---|---|
| m0_random_walk | 0.0480 [0.0353, 0.0646] | 0.88 [0.72, 0.97] | 0.0316 [0.0223, 0.0421] | 0.95 [0.88, 1.00] | 0.0398 [0.0291, 0.0532] | 0.91 [0.81, 0.99] |
| m1_chronos2 | 0.0444 [0.0314, 0.0618] | 0.80 [0.62, 0.93] | 0.0300 [0.0195, 0.0426] | 0.82 [0.68, 0.95] | 0.0372 [0.0257, 0.0524] | 0.81 [0.65, 0.94] |
| m2_brent | 0.0437 [0.0312, 0.0615] | 0.88 [0.72, 0.97] | 0.0304 [0.0203, 0.0426] | 0.88 [0.75, 0.97] | 0.0371 [0.0259, 0.0521] | 0.88 [0.74, 0.97] |
| m2_corn | 0.0448 [0.0316, 0.0635] | 0.82 [0.65, 0.95] | 0.0300 [0.0197, 0.0427] | 0.85 [0.70, 0.97] | 0.0374 [0.0258, 0.0532] | 0.84 [0.68, 0.96] |
| m2_inr_usd | 0.0443 [0.0311, 0.0620] | 0.88 [0.72, 0.97] | 0.0302 [0.0199, 0.0428] | 0.88 [0.75, 0.97] | 0.0373 [0.0257, 0.0524] | 0.88 [0.74, 0.97] |
| m2_nino34 | 0.0440 [0.0316, 0.0615] | 0.88 [0.72, 0.97] | 0.0301 [0.0196, 0.0434] | 0.82 [0.68, 0.95] | 0.0371 [0.0257, 0.0526] | 0.85 [0.70, 0.96] |
| m2_soybeans | 0.0445 [0.0311, 0.0631] | 0.80 [0.62, 0.93] | 0.0298 [0.0198, 0.0419] | 0.85 [0.70, 0.97] | 0.0372 [0.0256, 0.0527] | 0.82 [0.66, 0.95] |
| m2_usd_index | 0.0450 [0.0324, 0.0623] | 0.88 [0.72, 0.97] | 0.0295 [0.0195, 0.0422] | 0.90 [0.75, 1.00] | 0.0372 [0.0262, 0.0522] | 0.89 [0.75, 0.99] |
| m2_usdmyr_bnm | 0.0449 [0.0323, 0.0621] | 0.82 [0.68, 0.95] | 0.0294 [0.0190, 0.0426] | 0.88 [0.75, 0.97] | 0.0372 [0.0259, 0.0524] | 0.85 [0.71, 0.95] |

## Chronos-2's rank

Rank of m1_chronos2 (Chronos-2 on the target alone, zero-shot) by mean CRPS, out of the number of models scored at that series and horizon (1 = lowest CRPS). A rank orders the means only; whether a gap is larger than chance is in the paired column of the model ranking below.

| series_id | h = 1 | h = 2 | h = 4 | h = 8 | h = 13 |
|---|---|---|---|---|---|
| palm_oil_usd | 1 of 9 | 6 of 9 | 4 of 9 | 4 of 9 | 4 of 9 |
| soybean_oil | 4 of 9 | 7 of 9 | 4 of 9 | 6 of 9 | 8 of 9 |
| all | 1 of 9 | 8 of 9 | 6 of 9 | 3 of 9 | 7 of 9 |

## Forecast figures

Each figure shows forecasts of the h-week log return, log P(t+h) - log P(t), by forecast origin t: the median line, the 80% and 90% bands, and the realised return as dots. The bands join forecasts made 4 weeks apart. A return of 0.10 is about a 10% price change. The figures show returns only, not prices.

![Chronos-2 zero-shot (no drivers), palm oil, 1-week forecasts](figures/shortlist_chronos_each_validation/m1_chronos2_palm_oil_usd_h1.png)

![Chronos-2 zero-shot (no drivers), palm oil, 4-week forecasts](figures/shortlist_chronos_each_validation/m1_chronos2_palm_oil_usd_h4.png)

![Chronos-2 zero-shot (no drivers), palm oil, 13-week forecasts](figures/shortlist_chronos_each_validation/m1_chronos2_palm_oil_usd_h13.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 1-week forecasts](figures/shortlist_chronos_each_validation/m1_chronos2_soybean_oil_h1.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 4-week forecasts](figures/shortlist_chronos_each_validation/m1_chronos2_soybean_oil_h4.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 13-week forecasts](figures/shortlist_chronos_each_validation/m1_chronos2_soybean_oil_h13.png)

## Model ranking

Per series and horizon, models sorted by mean CRPS (rank 1 = lowest). `CRPS gain vs m1_chronos2` is the paired difference against m1_chronos2 on the origins scored for both, (m1_chronos2 CRPS - model CRPS) / m1_chronos2 mean CRPS: positive = lower CRPS than m1_chronos2. `better` / `worse` mean the 95% CI excludes 0; otherwise there is no detectable difference at this power. Each verdict is a separate comparison, not adjusted for the 120 comparisons in this table, so about 5% of them (about 6) may read better or worse by chance alone.

| series_id | horizon | rank | model | n | CRPS [95% CI] | CRPS gain vs m1_chronos2 [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 1 | m1_chronos2 | 40 | 0.0227 [0.0143, 0.0342] |  | reference |
| palm_oil_usd | 1 | 2 | m2_brent | 40 | 0.0230 [0.0148, 0.0347] | -1.3% [-6.3%, +2.3%] | no detectable difference |
| palm_oil_usd | 1 | 3 | m2_nino34 | 40 | 0.0230 [0.0149, 0.0348] | -1.6% [-10.3%, +4.3%] | no detectable difference |
| palm_oil_usd | 1 | 4 | m2_soybeans | 40 | 0.0233 [0.0145, 0.0356] | -2.6% [-7.4%, +0.4%] | no detectable difference |
| palm_oil_usd | 1 | 5 | m2_usd_index | 40 | 0.0233 [0.0152, 0.0349] | -2.9% [-9.0%, +1.9%] | no detectable difference |
| palm_oil_usd | 1 | 6 | m2_inr_usd | 40 | 0.0233 [0.0150, 0.0349] | -2.9% [-7.4%, +0.6%] | no detectable difference |
| palm_oil_usd | 1 | 7 | m2_usdmyr_bnm | 40 | 0.0235 [0.0154, 0.0351] | -3.7% [-9.9%, +1.6%] | no detectable difference |
| palm_oil_usd | 1 | 8 | m2_corn | 40 | 0.0235 [0.0150, 0.0360] | -3.8% [-10.5%, +0.6%] | no detectable difference |
| palm_oil_usd | 1 | 9 | m0_random_walk | 40 | 0.0242 [0.0155, 0.0357] | -7.0% [-12.5%, -0.1%] | worse |
| palm_oil_usd | 2 | 1 | m2_brent | 40 | 0.0302 [0.0218, 0.0391] | +3.2% [-1.8%, +7.7%] | no detectable difference |
| palm_oil_usd | 2 | 2 | m2_nino34 | 40 | 0.0308 [0.0221, 0.0412] | +1.0% [-6.4%, +6.7%] | no detectable difference |
| palm_oil_usd | 2 | 3 | m2_soybeans | 40 | 0.0310 [0.0214, 0.0414] | +0.6% [-4.2%, +3.5%] | no detectable difference |
| palm_oil_usd | 2 | 4 | m2_inr_usd | 40 | 0.0310 [0.0219, 0.0406] | +0.4% [-4.0%, +4.5%] | no detectable difference |
| palm_oil_usd | 2 | 5 | m2_usd_index | 40 | 0.0311 [0.0225, 0.0404] | +0.2% [-4.8%, +4.9%] | no detectable difference |
| palm_oil_usd | 2 | 6 | m1_chronos2 | 40 | 0.0312 [0.0219, 0.0406] |  | reference |
| palm_oil_usd | 2 | 7 | m2_corn | 40 | 0.0313 [0.0222, 0.0417] | -0.3% [-7.1%, +4.7%] | no detectable difference |
| palm_oil_usd | 2 | 8 | m2_usdmyr_bnm | 40 | 0.0314 [0.0224, 0.0413] | -0.8% [-5.5%, +3.5%] | no detectable difference |
| palm_oil_usd | 2 | 9 | m0_random_walk | 40 | 0.0344 [0.0248, 0.0437] | -10.5% [-15.0%, -5.3%] | worse |
| palm_oil_usd | 4 | 1 | m2_brent | 40 | 0.0437 [0.0312, 0.0615] | +1.6% [-2.7%, +5.7%] | no detectable difference |
| palm_oil_usd | 4 | 2 | m2_nino34 | 40 | 0.0440 [0.0316, 0.0615] | +0.9% [-2.8%, +4.5%] | no detectable difference |
| palm_oil_usd | 4 | 3 | m2_inr_usd | 40 | 0.0443 [0.0311, 0.0620] | +0.2% [-3.4%, +4.2%] | no detectable difference |
| palm_oil_usd | 4 | 4 | m1_chronos2 | 40 | 0.0444 [0.0314, 0.0618] |  | reference |
| palm_oil_usd | 4 | 5 | m2_soybeans | 40 | 0.0445 [0.0311, 0.0631] | -0.2% [-3.1%, +1.9%] | no detectable difference |
| palm_oil_usd | 4 | 6 | m2_corn | 40 | 0.0448 [0.0316, 0.0635] | -0.9% [-4.8%, +1.9%] | no detectable difference |
| palm_oil_usd | 4 | 7 | m2_usdmyr_bnm | 40 | 0.0449 [0.0323, 0.0621] | -1.1% [-4.7%, +2.3%] | no detectable difference |
| palm_oil_usd | 4 | 8 | m2_usd_index | 40 | 0.0450 [0.0324, 0.0623] | -1.2% [-4.5%, +2.2%] | no detectable difference |
| palm_oil_usd | 4 | 9 | m0_random_walk | 40 | 0.0480 [0.0353, 0.0646] | -7.9% [-11.6%, -3.8%] | worse |
| palm_oil_usd | 8 | 1 | m2_nino34 | 40 | 0.0720 [0.0515, 0.1007] | +1.0% [-2.6%, +4.6%] | no detectable difference |
| palm_oil_usd | 8 | 2 | m2_soybeans | 40 | 0.0722 [0.0507, 0.1018] | +0.7% [-1.6%, +3.2%] | no detectable difference |
| palm_oil_usd | 8 | 3 | m2_brent | 40 | 0.0724 [0.0512, 0.1024] | +0.4% [-5.4%, +6.1%] | no detectable difference |
| palm_oil_usd | 8 | 4 | m1_chronos2 | 40 | 0.0727 [0.0507, 0.1023] |  | reference |
| palm_oil_usd | 8 | 5 | m2_corn | 40 | 0.0733 [0.0521, 0.1030] | -0.8% [-3.5%, +1.5%] | no detectable difference |
| palm_oil_usd | 8 | 6 | m2_inr_usd | 40 | 0.0738 [0.0522, 0.1033] | -1.5% [-4.4%, +2.1%] | no detectable difference |
| palm_oil_usd | 8 | 7 | m2_usd_index | 40 | 0.0739 [0.0531, 0.1026] | -1.7% [-5.5%, +2.5%] | no detectable difference |
| palm_oil_usd | 8 | 8 | m0_random_walk | 40 | 0.0740 [0.0535, 0.1008] | -1.8% [-5.8%, +3.7%] | no detectable difference |
| palm_oil_usd | 8 | 9 | m2_usdmyr_bnm | 40 | 0.0740 [0.0529, 0.1031] | -1.8% [-6.2%, +3.2%] | no detectable difference |
| palm_oil_usd | 13 | 1 | m2_nino34 | 40 | 0.1001 [0.0729, 0.1358] | +1.3% [-3.2%, +6.0%] | no detectable difference |
| palm_oil_usd | 13 | 2 | m2_brent | 40 | 0.1006 [0.0738, 0.1359] | +0.7% [-5.1%, +6.8%] | no detectable difference |
| palm_oil_usd | 13 | 3 | m2_soybeans | 40 | 0.1008 [0.0724, 0.1385] | +0.6% [-1.9%, +3.3%] | no detectable difference |
| palm_oil_usd | 13 | 4 | m1_chronos2 | 40 | 0.1014 [0.0718, 0.1395] |  | reference |
| palm_oil_usd | 13 | 5 | m2_corn | 40 | 0.1020 [0.0737, 0.1395] | -0.6% [-4.2%, +2.4%] | no detectable difference |
| palm_oil_usd | 13 | 6 | m0_random_walk | 40 | 0.1021 [0.0756, 0.1358] | -0.7% [-7.6%, +7.0%] | no detectable difference |
| palm_oil_usd | 13 | 7 | m2_usd_index | 40 | 0.1026 [0.0748, 0.1393] | -1.2% [-5.3%, +3.5%] | no detectable difference |
| palm_oil_usd | 13 | 8 | m2_usdmyr_bnm | 40 | 0.1027 [0.0751, 0.1387] | -1.3% [-5.5%, +3.4%] | no detectable difference |
| palm_oil_usd | 13 | 9 | m2_inr_usd | 40 | 0.1038 [0.0748, 0.1416] | -2.4% [-5.6%, +1.4%] | no detectable difference |
| soybean_oil | 1 | 1 | m2_corn | 40 | 0.0172 [0.0129, 0.0217] | +0.8% [-1.6%, +3.6%] | no detectable difference |
| soybean_oil | 1 | 2 | m0_random_walk | 40 | 0.0172 [0.0131, 0.0211] | +0.6% [-4.2%, +9.4%] | no detectable difference |
| soybean_oil | 1 | 3 | m2_usd_index | 40 | 0.0172 [0.0130, 0.0217] | +0.6% [-3.5%, +4.5%] | no detectable difference |
| soybean_oil | 1 | 4 | m1_chronos2 | 40 | 0.0173 [0.0128, 0.0220] |  | reference |
| soybean_oil | 1 | 5 | m2_soybeans | 40 | 0.0174 [0.0131, 0.0217] | -0.4% [-3.0%, +2.7%] | no detectable difference |
| soybean_oil | 1 | 6 | m2_inr_usd | 40 | 0.0177 [0.0132, 0.0225] | -1.9% [-5.8%, +1.5%] | no detectable difference |
| soybean_oil | 1 | 7 | m2_nino34 | 40 | 0.0177 [0.0131, 0.0230] | -2.0% [-9.6%, +3.2%] | no detectable difference |
| soybean_oil | 1 | 8 | m2_usdmyr_bnm | 40 | 0.0177 [0.0129, 0.0229] | -2.1% [-7.9%, +3.4%] | no detectable difference |
| soybean_oil | 1 | 9 | m2_brent | 40 | 0.0177 [0.0133, 0.0223] | -2.3% [-5.7%, +1.4%] | no detectable difference |
| soybean_oil | 2 | 1 | m2_usd_index | 40 | 0.0208 [0.0155, 0.0264] | +4.8% [+0.7%, +7.9%] | better |
| soybean_oil | 2 | 2 | m2_usdmyr_bnm | 40 | 0.0214 [0.0154, 0.0278] | +2.3% [-3.4%, +6.6%] | no detectable difference |
| soybean_oil | 2 | 3 | m2_inr_usd | 40 | 0.0216 [0.0159, 0.0273] | +1.4% [-2.4%, +5.1%] | no detectable difference |
| soybean_oil | 2 | 4 | m2_corn | 40 | 0.0216 [0.0161, 0.0272] | +1.2% [-1.7%, +3.3%] | no detectable difference |
| soybean_oil | 2 | 5 | m2_soybeans | 40 | 0.0217 [0.0163, 0.0270] | +0.7% [-2.3%, +3.5%] | no detectable difference |
| soybean_oil | 2 | 6 | m2_nino34 | 40 | 0.0218 [0.0159, 0.0282] | +0.6% [-5.7%, +4.8%] | no detectable difference |
| soybean_oil | 2 | 7 | m1_chronos2 | 40 | 0.0219 [0.0161, 0.0276] |  | reference |
| soybean_oil | 2 | 8 | m2_brent | 40 | 0.0222 [0.0167, 0.0276] | -1.4% [-4.6%, +1.8%] | no detectable difference |
| soybean_oil | 2 | 9 | m0_random_walk | 40 | 0.0225 [0.0171, 0.0270] | -2.7% [-7.4%, +5.3%] | no detectable difference |
| soybean_oil | 4 | 1 | m2_usdmyr_bnm | 40 | 0.0294 [0.0190, 0.0426] | +2.0% [-1.8%, +3.9%] | no detectable difference |
| soybean_oil | 4 | 2 | m2_usd_index | 40 | 0.0295 [0.0195, 0.0422] | +1.9% [-1.8%, +3.9%] | no detectable difference |
| soybean_oil | 4 | 3 | m2_soybeans | 40 | 0.0298 [0.0198, 0.0419] | +0.7% [-2.0%, +3.1%] | no detectable difference |
| soybean_oil | 4 | 4 | m1_chronos2 | 40 | 0.0300 [0.0195, 0.0426] |  | reference |
| soybean_oil | 4 | 5 | m2_corn | 40 | 0.0300 [0.0197, 0.0427] | 0.0% [-2.7%, +1.6%] | no detectable difference |
| soybean_oil | 4 | 6 | m2_nino34 | 40 | 0.0301 [0.0196, 0.0434] | -0.1% [-4.6%, +2.1%] | no detectable difference |
| soybean_oil | 4 | 7 | m2_inr_usd | 40 | 0.0302 [0.0199, 0.0428] | -0.6% [-3.2%, +1.7%] | no detectable difference |
| soybean_oil | 4 | 8 | m2_brent | 40 | 0.0304 [0.0203, 0.0426] | -1.4% [-4.0%, +1.5%] | no detectable difference |
| soybean_oil | 4 | 9 | m0_random_walk | 40 | 0.0316 [0.0223, 0.0421] | -5.0% [-10.0%, +2.3%] | no detectable difference |
| soybean_oil | 8 | 1 | m2_usd_index | 40 | 0.0471 [0.0294, 0.0634] | +2.1% [-0.8%, +5.8%] | no detectable difference |
| soybean_oil | 8 | 2 | m2_nino34 | 40 | 0.0474 [0.0298, 0.0643] | +1.6% [-1.8%, +4.0%] | no detectable difference |
| soybean_oil | 8 | 3 | m2_soybeans | 40 | 0.0476 [0.0303, 0.0638] | +1.1% [-1.1%, +3.0%] | no detectable difference |
| soybean_oil | 8 | 4 | m2_corn | 40 | 0.0477 [0.0302, 0.0644] | +0.9% [-1.9%, +2.7%] | no detectable difference |
| soybean_oil | 8 | 5 | m2_usdmyr_bnm | 40 | 0.0477 [0.0294, 0.0641] | +0.7% [-1.6%, +4.3%] | no detectable difference |
| soybean_oil | 8 | 6 | m1_chronos2 | 40 | 0.0481 [0.0301, 0.0649] |  | reference |
| soybean_oil | 8 | 7 | m2_inr_usd | 40 | 0.0482 [0.0301, 0.0646] | -0.1% [-2.5%, +3.4%] | no detectable difference |
| soybean_oil | 8 | 8 | m2_brent | 40 | 0.0484 [0.0305, 0.0649] | -0.6% [-2.9%, +2.1%] | no detectable difference |
| soybean_oil | 8 | 9 | m0_random_walk | 40 | 0.0505 [0.0329, 0.0658] | -5.0% [-9.2%, +2.1%] | no detectable difference |
| soybean_oil | 13 | 1 | m2_usd_index | 40 | 0.0793 [0.0456, 0.1055] | +2.3% [-0.1%, +5.0%] | no detectable difference |
| soybean_oil | 13 | 2 | m2_nino34 | 40 | 0.0797 [0.0462, 0.1050] | +1.8% [-0.9%, +3.8%] | no detectable difference |
| soybean_oil | 13 | 3 | m2_corn | 40 | 0.0797 [0.0466, 0.1051] | +1.8% [-1.0%, +3.5%] | no detectable difference |
| soybean_oil | 13 | 4 | m2_soybeans | 40 | 0.0801 [0.0469, 0.1053] | +1.4% [-0.4%, +2.8%] | no detectable difference |
| soybean_oil | 13 | 5 | m0_random_walk | 40 | 0.0804 [0.0479, 0.1049] | +1.0% [-3.1%, +6.4%] | no detectable difference |
| soybean_oil | 13 | 6 | m2_usdmyr_bnm | 40 | 0.0807 [0.0459, 0.1076] | +0.5% [-2.0%, +3.6%] | no detectable difference |
| soybean_oil | 13 | 7 | m2_brent | 40 | 0.0810 [0.0467, 0.1073] | +0.2% [-1.8%, +2.5%] | no detectable difference |
| soybean_oil | 13 | 8 | m1_chronos2 | 40 | 0.0812 [0.0472, 0.1073] |  | reference |
| soybean_oil | 13 | 9 | m2_inr_usd | 40 | 0.0816 [0.0469, 0.1083] | -0.5% [-2.4%, +2.0%] | no detectable difference |
| all | 1 | 1 | m1_chronos2 | 40 | 0.0200 [0.0141, 0.0279] |  | reference |
| all | 1 | 2 | m2_usd_index | 40 | 0.0203 [0.0146, 0.0281] | -1.4% [-6.2%, +2.6%] | no detectable difference |
| all | 1 | 3 | m2_soybeans | 40 | 0.0203 [0.0144, 0.0284] | -1.6% [-3.9%, +0.2%] | no detectable difference |
| all | 1 | 4 | m2_brent | 40 | 0.0203 [0.0147, 0.0282] | -1.7% [-5.2%, +1.2%] | no detectable difference |
| all | 1 | 5 | m2_nino34 | 40 | 0.0203 [0.0146, 0.0287] | -1.8% [-9.5%, +3.4%] | no detectable difference |
| all | 1 | 6 | m2_corn | 40 | 0.0204 [0.0145, 0.0286] | -1.8% [-5.8%, +1.3%] | no detectable difference |
| all | 1 | 7 | m2_inr_usd | 40 | 0.0205 [0.0146, 0.0285] | -2.5% [-5.9%, +0.1%] | no detectable difference |
| all | 1 | 8 | m2_usdmyr_bnm | 40 | 0.0206 [0.0146, 0.0287] | -3.0% [-7.8%, +1.5%] | no detectable difference |
| all | 1 | 9 | m0_random_walk | 40 | 0.0207 [0.0147, 0.0280] | -3.7% [-6.9%, +1.7%] | no detectable difference |
| all | 2 | 1 | m2_usd_index | 40 | 0.0260 [0.0193, 0.0330] | +2.1% [-1.6%, +5.2%] | no detectable difference |
| all | 2 | 2 | m2_brent | 40 | 0.0262 [0.0196, 0.0330] | +1.3% [-2.4%, +4.6%] | no detectable difference |
| all | 2 | 3 | m2_nino34 | 40 | 0.0263 [0.0193, 0.0343] | +0.8% [-5.4%, +5.1%] | no detectable difference |
| all | 2 | 4 | m2_inr_usd | 40 | 0.0263 [0.0193, 0.0336] | +0.8% [-2.0%, +3.4%] | no detectable difference |
| all | 2 | 5 | m2_soybeans | 40 | 0.0264 [0.0194, 0.0338] | +0.6% [-2.0%, +2.2%] | no detectable difference |
| all | 2 | 6 | m2_usdmyr_bnm | 40 | 0.0264 [0.0193, 0.0341] | +0.5% [-3.9%, +3.9%] | no detectable difference |
| all | 2 | 7 | m2_corn | 40 | 0.0265 [0.0195, 0.0340] | +0.3% [-3.8%, +3.5%] | no detectable difference |
| all | 2 | 8 | m1_chronos2 | 40 | 0.0265 [0.0196, 0.0336] |  | reference |
| all | 2 | 9 | m0_random_walk | 40 | 0.0284 [0.0215, 0.0348] | -7.2% [-10.4%, -2.2%] | worse |
| all | 4 | 1 | m2_nino34 | 40 | 0.0371 [0.0257, 0.0526] | +0.5% [-2.8%, +2.7%] | no detectable difference |
| all | 4 | 2 | m2_brent | 40 | 0.0371 [0.0259, 0.0521] | +0.4% [-2.7%, +3.5%] | no detectable difference |
| all | 4 | 3 | m2_usdmyr_bnm | 40 | 0.0372 [0.0259, 0.0524] | +0.2% [-2.7%, +2.1%] | no detectable difference |
| all | 4 | 4 | m2_soybeans | 40 | 0.0372 [0.0256, 0.0527] | +0.2% [-1.5%, +1.5%] | no detectable difference |
| all | 4 | 5 | m2_usd_index | 40 | 0.0372 [0.0262, 0.0522] | +0.1% [-2.7%, +2.2%] | no detectable difference |
| all | 4 | 6 | m1_chronos2 | 40 | 0.0372 [0.0257, 0.0524] |  | reference |
| all | 4 | 7 | m2_inr_usd | 40 | 0.0373 [0.0257, 0.0524] | -0.1% [-2.6%, +2.4%] | no detectable difference |
| all | 4 | 8 | m2_corn | 40 | 0.0374 [0.0258, 0.0532] | -0.5% [-3.2%, +1.2%] | no detectable difference |
| all | 4 | 9 | m0_random_walk | 40 | 0.0398 [0.0291, 0.0532] | -6.8% [-10.0%, -2.0%] | worse |
| all | 8 | 1 | m2_nino34 | 40 | 0.0597 [0.0418, 0.0806] | +1.2% [-1.8%, +3.8%] | no detectable difference |
| all | 8 | 2 | m2_soybeans | 40 | 0.0599 [0.0418, 0.0810] | +0.8% [-1.2%, +2.9%] | no detectable difference |
| all | 8 | 3 | m1_chronos2 | 40 | 0.0604 [0.0418, 0.0821] |  | reference |
| all | 8 | 4 | m2_brent | 40 | 0.0604 [0.0423, 0.0819] | 0.0% [-4.0%, +4.2%] | no detectable difference |
| all | 8 | 5 | m2_corn | 40 | 0.0605 [0.0424, 0.0820] | -0.1% [-2.6%, +1.8%] | no detectable difference |
| all | 8 | 6 | m2_usd_index | 40 | 0.0605 [0.0424, 0.0813] | -0.2% [-3.3%, +3.6%] | no detectable difference |
| all | 8 | 7 | m2_usdmyr_bnm | 40 | 0.0609 [0.0424, 0.0816] | -0.8% [-3.8%, +3.2%] | no detectable difference |
| all | 8 | 8 | m2_inr_usd | 40 | 0.0610 [0.0422, 0.0822] | -0.9% [-3.2%, +2.1%] | no detectable difference |
| all | 8 | 9 | m0_random_walk | 40 | 0.0623 [0.0443, 0.0820] | -3.1% [-6.9%, +2.4%] | no detectable difference |
| all | 13 | 1 | m2_nino34 | 40 | 0.0899 [0.0611, 0.1161] | +1.5% [-1.9%, +4.8%] | no detectable difference |
| all | 13 | 2 | m2_soybeans | 40 | 0.0904 [0.0612, 0.1172] | +0.9% [-0.9%, +2.7%] | no detectable difference |
| all | 13 | 3 | m2_brent | 40 | 0.0908 [0.0619, 0.1172] | +0.5% [-3.2%, +4.7%] | no detectable difference |
| all | 13 | 4 | m2_corn | 40 | 0.0909 [0.0617, 0.1181] | +0.4% [-2.4%, +2.7%] | no detectable difference |
| all | 13 | 5 | m2_usd_index | 40 | 0.0910 [0.0616, 0.1178] | +0.3% [-2.7%, +3.9%] | no detectable difference |
| all | 13 | 6 | m0_random_walk | 40 | 0.0912 [0.0634, 0.1159] | 0.0% [-5.3%, +6.4%] | no detectable difference |
| all | 13 | 7 | m1_chronos2 | 40 | 0.0913 [0.0609, 0.1188] |  | reference |
| all | 13 | 8 | m2_usdmyr_bnm | 40 | 0.0917 [0.0618, 0.1185] | -0.5% [-3.3%, +3.1%] | no detectable difference |
| all | 13 | 9 | m2_inr_usd | 40 | 0.0927 [0.0623, 0.1203] | -1.6% [-3.8%, +1.4%] | no detectable difference |

## Scores

| series_id | horizon | model | n | CRPS | cover 80% | cover 90% | PIT bottom 10% | PIT top 10% |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | 40 | 0.0242 [0.0155, 0.0357] | 0.70 [0.45, 0.90] | 0.75 [0.50, 0.93] | 0.10 [0.00, 0.25] | 0.20 [0.05, 0.35] |
| palm_oil_usd | 1 | m1_chronos2 | 40 | 0.0227 [0.0143, 0.0342] | 0.75 [0.53, 0.93] | 0.80 [0.60, 0.95] | 0.07 [0.00, 0.17] | 0.17 [0.05, 0.35] |
| palm_oil_usd | 1 | m2_brent | 40 | 0.0230 [0.0148, 0.0347] | 0.78 [0.55, 0.93] | 0.90 [0.72, 1.00] | 0.07 [0.00, 0.17] | 0.15 [0.05, 0.30] |
| palm_oil_usd | 1 | m2_corn | 40 | 0.0235 [0.0150, 0.0360] | 0.78 [0.55, 0.95] | 0.80 [0.57, 0.95] | 0.07 [0.00, 0.17] | 0.15 [0.03, 0.33] |
| palm_oil_usd | 1 | m2_inr_usd | 40 | 0.0233 [0.0150, 0.0349] | 0.78 [0.55, 0.93] | 0.82 [0.62, 0.97] | 0.07 [0.00, 0.17] | 0.15 [0.05, 0.30] |
| palm_oil_usd | 1 | m2_nino34 | 40 | 0.0230 [0.0149, 0.0348] | 0.78 [0.55, 0.93] | 0.88 [0.72, 1.00] | 0.10 [0.03, 0.20] | 0.12 [0.03, 0.28] |
| palm_oil_usd | 1 | m2_soybeans | 40 | 0.0233 [0.0145, 0.0356] | 0.75 [0.53, 0.93] | 0.82 [0.62, 0.97] | 0.07 [0.00, 0.17] | 0.17 [0.05, 0.35] |
| palm_oil_usd | 1 | m2_usd_index | 40 | 0.0233 [0.0152, 0.0349] | 0.78 [0.55, 0.93] | 0.85 [0.65, 0.97] | 0.07 [0.00, 0.17] | 0.15 [0.05, 0.30] |
| palm_oil_usd | 1 | m2_usdmyr_bnm | 40 | 0.0235 [0.0154, 0.0351] | 0.78 [0.55, 0.93] | 0.85 [0.68, 0.97] | 0.07 [0.00, 0.17] | 0.15 [0.05, 0.30] |
| palm_oil_usd | 2 | m0_random_walk | 40 | 0.0344 [0.0248, 0.0437] | 0.70 [0.53, 0.85] | 0.80 [0.65, 0.95] | 0.07 [0.03, 0.15] | 0.23 [0.07, 0.38] |
| palm_oil_usd | 2 | m1_chronos2 | 40 | 0.0312 [0.0219, 0.0406] | 0.70 [0.55, 0.88] | 0.82 [0.65, 0.95] | 0.07 [0.03, 0.15] | 0.23 [0.07, 0.35] |
| palm_oil_usd | 2 | m2_brent | 40 | 0.0302 [0.0218, 0.0391] | 0.80 [0.65, 0.95] | 0.90 [0.80, 0.97] | 0.03 [0.00, 0.07] | 0.17 [0.03, 0.33] |
| palm_oil_usd | 2 | m2_corn | 40 | 0.0313 [0.0222, 0.0417] | 0.75 [0.57, 0.90] | 0.80 [0.65, 0.95] | 0.07 [0.03, 0.15] | 0.17 [0.03, 0.33] |
| palm_oil_usd | 2 | m2_inr_usd | 40 | 0.0310 [0.0219, 0.0406] | 0.75 [0.60, 0.93] | 0.85 [0.75, 0.95] | 0.05 [0.00, 0.12] | 0.20 [0.05, 0.33] |
| palm_oil_usd | 2 | m2_nino34 | 40 | 0.0308 [0.0221, 0.0412] | 0.78 [0.60, 0.93] | 0.88 [0.78, 0.97] | 0.05 [0.00, 0.12] | 0.17 [0.03, 0.33] |
| palm_oil_usd | 2 | m2_soybeans | 40 | 0.0310 [0.0214, 0.0414] | 0.70 [0.50, 0.88] | 0.85 [0.70, 0.95] | 0.10 [0.03, 0.20] | 0.20 [0.05, 0.35] |
| palm_oil_usd | 2 | m2_usd_index | 40 | 0.0311 [0.0225, 0.0404] | 0.70 [0.55, 0.88] | 0.88 [0.75, 0.97] | 0.07 [0.03, 0.15] | 0.23 [0.07, 0.35] |
| palm_oil_usd | 2 | m2_usdmyr_bnm | 40 | 0.0314 [0.0224, 0.0413] | 0.70 [0.55, 0.88] | 0.85 [0.75, 0.95] | 0.07 [0.03, 0.15] | 0.23 [0.07, 0.35] |
| palm_oil_usd | 4 | m0_random_walk | 40 | 0.0480 [0.0353, 0.0646] | 0.75 [0.55, 0.90] | 0.88 [0.72, 0.97] | 0.10 [0.00, 0.25] | 0.15 [0.03, 0.33] |
| palm_oil_usd | 4 | m1_chronos2 | 40 | 0.0444 [0.0314, 0.0618] | 0.72 [0.55, 0.85] | 0.80 [0.62, 0.93] | 0.07 [0.00, 0.17] | 0.20 [0.10, 0.35] |
| palm_oil_usd | 4 | m2_brent | 40 | 0.0437 [0.0312, 0.0615] | 0.78 [0.60, 0.90] | 0.88 [0.72, 0.97] | 0.07 [0.00, 0.17] | 0.15 [0.03, 0.33] |
| palm_oil_usd | 4 | m2_corn | 40 | 0.0448 [0.0316, 0.0635] | 0.78 [0.60, 0.90] | 0.82 [0.65, 0.95] | 0.07 [0.00, 0.17] | 0.15 [0.03, 0.33] |
| palm_oil_usd | 4 | m2_inr_usd | 40 | 0.0443 [0.0311, 0.0620] | 0.78 [0.60, 0.90] | 0.88 [0.72, 0.97] | 0.07 [0.00, 0.17] | 0.15 [0.03, 0.33] |
| palm_oil_usd | 4 | m2_nino34 | 40 | 0.0440 [0.0316, 0.0615] | 0.80 [0.62, 0.93] | 0.88 [0.72, 0.97] | 0.05 [0.00, 0.15] | 0.15 [0.03, 0.33] |
| palm_oil_usd | 4 | m2_soybeans | 40 | 0.0445 [0.0311, 0.0631] | 0.78 [0.57, 0.93] | 0.80 [0.62, 0.93] | 0.07 [0.00, 0.17] | 0.15 [0.05, 0.33] |
| palm_oil_usd | 4 | m2_usd_index | 40 | 0.0450 [0.0324, 0.0623] | 0.75 [0.57, 0.88] | 0.88 [0.72, 0.97] | 0.07 [0.00, 0.17] | 0.17 [0.07, 0.35] |
| palm_oil_usd | 4 | m2_usdmyr_bnm | 40 | 0.0449 [0.0323, 0.0621] | 0.72 [0.53, 0.88] | 0.82 [0.68, 0.95] | 0.07 [0.00, 0.17] | 0.20 [0.07, 0.38] |
| palm_oil_usd | 8 | m0_random_walk | 40 | 0.0740 [0.0535, 0.1008] | 0.72 [0.53, 0.88] | 0.82 [0.65, 0.95] | 0.07 [0.00, 0.20] | 0.20 [0.07, 0.38] |
| palm_oil_usd | 8 | m1_chronos2 | 40 | 0.0727 [0.0507, 0.1023] | 0.57 [0.35, 0.72] | 0.75 [0.57, 0.88] | 0.17 [0.07, 0.33] | 0.25 [0.10, 0.45] |
| palm_oil_usd | 8 | m2_brent | 40 | 0.0724 [0.0512, 0.1024] | 0.68 [0.47, 0.82] | 0.82 [0.65, 0.95] | 0.15 [0.05, 0.33] | 0.17 [0.07, 0.35] |
| palm_oil_usd | 8 | m2_corn | 40 | 0.0733 [0.0521, 0.1030] | 0.65 [0.42, 0.80] | 0.78 [0.60, 0.90] | 0.15 [0.05, 0.33] | 0.20 [0.07, 0.38] |
| palm_oil_usd | 8 | m2_inr_usd | 40 | 0.0738 [0.0522, 0.1033] | 0.68 [0.45, 0.82] | 0.82 [0.65, 0.95] | 0.12 [0.03, 0.28] | 0.20 [0.07, 0.38] |
| palm_oil_usd | 8 | m2_nino34 | 40 | 0.0720 [0.0515, 0.1007] | 0.68 [0.47, 0.82] | 0.82 [0.65, 0.95] | 0.15 [0.05, 0.33] | 0.17 [0.07, 0.35] |
| palm_oil_usd | 8 | m2_soybeans | 40 | 0.0722 [0.0507, 0.1018] | 0.62 [0.40, 0.78] | 0.78 [0.57, 0.93] | 0.17 [0.07, 0.33] | 0.20 [0.07, 0.38] |
| palm_oil_usd | 8 | m2_usd_index | 40 | 0.0739 [0.0531, 0.1026] | 0.68 [0.47, 0.82] | 0.82 [0.65, 0.95] | 0.15 [0.05, 0.33] | 0.17 [0.07, 0.35] |
| palm_oil_usd | 8 | m2_usdmyr_bnm | 40 | 0.0740 [0.0529, 0.1031] | 0.68 [0.47, 0.82] | 0.80 [0.62, 0.93] | 0.15 [0.05, 0.33] | 0.17 [0.07, 0.35] |
| palm_oil_usd | 13 | m0_random_walk | 40 | 0.1021 [0.0756, 0.1358] | 0.70 [0.47, 0.85] | 0.88 [0.75, 0.95] | 0.10 [0.00, 0.25] | 0.20 [0.05, 0.40] |
| palm_oil_usd | 13 | m1_chronos2 | 40 | 0.1014 [0.0718, 0.1395] | 0.62 [0.42, 0.80] | 0.80 [0.65, 0.90] | 0.12 [0.00, 0.28] | 0.25 [0.07, 0.45] |
| palm_oil_usd | 13 | m2_brent | 40 | 0.1006 [0.0738, 0.1359] | 0.68 [0.47, 0.82] | 0.82 [0.70, 0.93] | 0.17 [0.05, 0.35] | 0.15 [0.03, 0.33] |
| palm_oil_usd | 13 | m2_corn | 40 | 0.1020 [0.0737, 0.1395] | 0.68 [0.47, 0.82] | 0.82 [0.70, 0.93] | 0.15 [0.03, 0.33] | 0.17 [0.05, 0.38] |
| palm_oil_usd | 13 | m2_inr_usd | 40 | 0.1038 [0.0748, 0.1416] | 0.68 [0.47, 0.85] | 0.82 [0.70, 0.93] | 0.10 [0.00, 0.25] | 0.23 [0.05, 0.42] |
| palm_oil_usd | 13 | m2_nino34 | 40 | 0.1001 [0.0729, 0.1358] | 0.70 [0.53, 0.82] | 0.82 [0.70, 0.93] | 0.12 [0.03, 0.25] | 0.17 [0.05, 0.38] |
| palm_oil_usd | 13 | m2_soybeans | 40 | 0.1008 [0.0724, 0.1385] | 0.70 [0.50, 0.85] | 0.80 [0.65, 0.90] | 0.12 [0.00, 0.28] | 0.17 [0.05, 0.38] |
| palm_oil_usd | 13 | m2_usd_index | 40 | 0.1026 [0.0748, 0.1393] | 0.68 [0.47, 0.82] | 0.82 [0.70, 0.93] | 0.15 [0.03, 0.33] | 0.17 [0.05, 0.38] |
| palm_oil_usd | 13 | m2_usdmyr_bnm | 40 | 0.1027 [0.0751, 0.1387] | 0.68 [0.47, 0.82] | 0.82 [0.70, 0.93] | 0.15 [0.03, 0.33] | 0.17 [0.05, 0.38] |
| soybean_oil | 1 | m0_random_walk | 40 | 0.0172 [0.0131, 0.0211] | 0.80 [0.62, 0.93] | 0.90 [0.82, 0.97] | 0.10 [0.00, 0.25] | 0.10 [0.03, 0.17] |
| soybean_oil | 1 | m1_chronos2 | 40 | 0.0173 [0.0128, 0.0220] | 0.68 [0.53, 0.82] | 0.80 [0.70, 0.90] | 0.12 [0.03, 0.28] | 0.20 [0.07, 0.33] |
| soybean_oil | 1 | m2_brent | 40 | 0.0177 [0.0133, 0.0223] | 0.75 [0.60, 0.88] | 0.82 [0.72, 0.93] | 0.12 [0.03, 0.28] | 0.12 [0.03, 0.20] |
| soybean_oil | 1 | m2_corn | 40 | 0.0172 [0.0129, 0.0217] | 0.68 [0.53, 0.82] | 0.82 [0.72, 0.93] | 0.12 [0.03, 0.28] | 0.20 [0.07, 0.33] |
| soybean_oil | 1 | m2_inr_usd | 40 | 0.0177 [0.0132, 0.0225] | 0.70 [0.50, 0.85] | 0.85 [0.75, 0.95] | 0.10 [0.00, 0.25] | 0.20 [0.07, 0.33] |
| soybean_oil | 1 | m2_nino34 | 40 | 0.0177 [0.0131, 0.0230] | 0.68 [0.47, 0.85] | 0.82 [0.75, 0.93] | 0.12 [0.03, 0.28] | 0.20 [0.07, 0.33] |
| soybean_oil | 1 | m2_soybeans | 40 | 0.0174 [0.0131, 0.0217] | 0.70 [0.55, 0.82] | 0.80 [0.68, 0.93] | 0.12 [0.03, 0.28] | 0.17 [0.05, 0.30] |
| soybean_oil | 1 | m2_usd_index | 40 | 0.0172 [0.0130, 0.0217] | 0.70 [0.55, 0.85] | 0.85 [0.78, 0.95] | 0.12 [0.03, 0.28] | 0.17 [0.07, 0.28] |
| soybean_oil | 1 | m2_usdmyr_bnm | 40 | 0.0177 [0.0129, 0.0229] | 0.70 [0.50, 0.85] | 0.82 [0.72, 0.93] | 0.10 [0.00, 0.25] | 0.20 [0.07, 0.33] |
| soybean_oil | 2 | m0_random_walk | 40 | 0.0225 [0.0171, 0.0270] | 0.90 [0.78, 1.00] | 0.95 [0.90, 1.00] | 0.05 [0.00, 0.12] | 0.05 [0.00, 0.10] |
| soybean_oil | 2 | m1_chronos2 | 40 | 0.0219 [0.0161, 0.0276] | 0.80 [0.75, 0.88] | 0.90 [0.82, 0.97] | 0.10 [0.03, 0.20] | 0.10 [0.03, 0.17] |
| soybean_oil | 2 | m2_brent | 40 | 0.0222 [0.0167, 0.0276] | 0.80 [0.75, 0.88] | 0.90 [0.85, 0.97] | 0.10 [0.03, 0.20] | 0.10 [0.03, 0.17] |
| soybean_oil | 2 | m2_corn | 40 | 0.0216 [0.0161, 0.0272] | 0.78 [0.70, 0.85] | 0.88 [0.80, 0.95] | 0.10 [0.03, 0.20] | 0.12 [0.05, 0.20] |
| soybean_oil | 2 | m2_inr_usd | 40 | 0.0216 [0.0159, 0.0273] | 0.85 [0.72, 0.95] | 0.90 [0.82, 0.97] | 0.07 [0.00, 0.17] | 0.07 [0.00, 0.12] |
| soybean_oil | 2 | m2_nino34 | 40 | 0.0218 [0.0159, 0.0282] | 0.70 [0.57, 0.82] | 0.88 [0.80, 0.95] | 0.12 [0.05, 0.23] | 0.17 [0.07, 0.28] |
| soybean_oil | 2 | m2_soybeans | 40 | 0.0217 [0.0163, 0.0270] | 0.80 [0.75, 0.88] | 0.88 [0.80, 0.95] | 0.10 [0.03, 0.20] | 0.10 [0.03, 0.17] |
| soybean_oil | 2 | m2_usd_index | 40 | 0.0208 [0.0155, 0.0264] | 0.82 [0.75, 0.93] | 0.88 [0.80, 0.97] | 0.12 [0.05, 0.23] | 0.05 [0.00, 0.10] |
| soybean_oil | 2 | m2_usdmyr_bnm | 40 | 0.0214 [0.0154, 0.0278] | 0.75 [0.65, 0.85] | 0.90 [0.82, 0.97] | 0.12 [0.05, 0.23] | 0.12 [0.05, 0.20] |
| soybean_oil | 4 | m0_random_walk | 40 | 0.0316 [0.0223, 0.0421] | 0.82 [0.70, 0.95] | 0.95 [0.88, 1.00] | 0.05 [0.00, 0.15] | 0.12 [0.03, 0.23] |
| soybean_oil | 4 | m1_chronos2 | 40 | 0.0300 [0.0195, 0.0426] | 0.78 [0.62, 0.90] | 0.82 [0.68, 0.95] | 0.07 [0.00, 0.17] | 0.15 [0.05, 0.28] |
| soybean_oil | 4 | m2_brent | 40 | 0.0304 [0.0203, 0.0426] | 0.80 [0.65, 0.93] | 0.88 [0.75, 0.97] | 0.07 [0.00, 0.17] | 0.12 [0.03, 0.25] |
| soybean_oil | 4 | m2_corn | 40 | 0.0300 [0.0197, 0.0427] | 0.80 [0.65, 0.93] | 0.85 [0.70, 0.97] | 0.07 [0.00, 0.17] | 0.12 [0.03, 0.25] |
| soybean_oil | 4 | m2_inr_usd | 40 | 0.0302 [0.0199, 0.0428] | 0.80 [0.65, 0.93] | 0.88 [0.75, 0.97] | 0.07 [0.00, 0.17] | 0.12 [0.03, 0.25] |
| soybean_oil | 4 | m2_nino34 | 40 | 0.0301 [0.0196, 0.0434] | 0.80 [0.65, 0.93] | 0.82 [0.68, 0.95] | 0.07 [0.00, 0.17] | 0.12 [0.03, 0.25] |
| soybean_oil | 4 | m2_soybeans | 40 | 0.0298 [0.0198, 0.0419] | 0.78 [0.62, 0.90] | 0.85 [0.70, 0.97] | 0.07 [0.00, 0.17] | 0.15 [0.05, 0.28] |
| soybean_oil | 4 | m2_usd_index | 40 | 0.0295 [0.0195, 0.0422] | 0.78 [0.60, 0.90] | 0.90 [0.75, 1.00] | 0.10 [0.03, 0.23] | 0.12 [0.03, 0.25] |
| soybean_oil | 4 | m2_usdmyr_bnm | 40 | 0.0294 [0.0190, 0.0426] | 0.78 [0.60, 0.90] | 0.88 [0.75, 0.97] | 0.10 [0.03, 0.23] | 0.12 [0.03, 0.25] |
| soybean_oil | 8 | m0_random_walk | 40 | 0.0505 [0.0329, 0.0658] | 0.75 [0.57, 0.95] | 0.90 [0.80, 1.00] | 0.07 [0.00, 0.23] | 0.17 [0.00, 0.35] |
| soybean_oil | 8 | m1_chronos2 | 40 | 0.0481 [0.0301, 0.0649] | 0.68 [0.50, 0.88] | 0.80 [0.65, 0.95] | 0.07 [0.00, 0.23] | 0.25 [0.07, 0.40] |
| soybean_oil | 8 | m2_brent | 40 | 0.0484 [0.0305, 0.0649] | 0.70 [0.50, 0.90] | 0.85 [0.72, 0.97] | 0.07 [0.00, 0.23] | 0.23 [0.05, 0.38] |
| soybean_oil | 8 | m2_corn | 40 | 0.0477 [0.0302, 0.0644] | 0.70 [0.53, 0.88] | 0.85 [0.70, 1.00] | 0.10 [0.00, 0.25] | 0.20 [0.05, 0.35] |
| soybean_oil | 8 | m2_inr_usd | 40 | 0.0482 [0.0301, 0.0646] | 0.70 [0.50, 0.90] | 0.85 [0.72, 0.97] | 0.07 [0.00, 0.23] | 0.23 [0.05, 0.38] |
| soybean_oil | 8 | m2_nino34 | 40 | 0.0474 [0.0298, 0.0643] | 0.70 [0.50, 0.90] | 0.88 [0.75, 1.00] | 0.07 [0.00, 0.23] | 0.23 [0.05, 0.38] |
| soybean_oil | 8 | m2_soybeans | 40 | 0.0476 [0.0303, 0.0638] | 0.70 [0.53, 0.88] | 0.82 [0.68, 0.95] | 0.10 [0.00, 0.25] | 0.20 [0.05, 0.35] |
| soybean_oil | 8 | m2_usd_index | 40 | 0.0471 [0.0294, 0.0634] | 0.70 [0.50, 0.90] | 0.85 [0.72, 0.97] | 0.07 [0.00, 0.23] | 0.23 [0.05, 0.38] |
| soybean_oil | 8 | m2_usdmyr_bnm | 40 | 0.0477 [0.0294, 0.0641] | 0.68 [0.50, 0.88] | 0.82 [0.68, 0.97] | 0.10 [0.00, 0.25] | 0.23 [0.05, 0.38] |
| soybean_oil | 13 | m0_random_walk | 40 | 0.0804 [0.0479, 0.1049] | 0.75 [0.57, 0.93] | 0.82 [0.68, 0.97] | 0.07 [0.00, 0.23] | 0.17 [0.03, 0.33] |
| soybean_oil | 13 | m1_chronos2 | 40 | 0.0812 [0.0472, 0.1073] | 0.57 [0.42, 0.75] | 0.72 [0.55, 0.90] | 0.15 [0.05, 0.30] | 0.28 [0.07, 0.45] |
| soybean_oil | 13 | m2_brent | 40 | 0.0810 [0.0467, 0.1073] | 0.60 [0.45, 0.78] | 0.75 [0.60, 0.90] | 0.15 [0.05, 0.30] | 0.25 [0.07, 0.42] |
| soybean_oil | 13 | m2_corn | 40 | 0.0797 [0.0466, 0.1051] | 0.60 [0.45, 0.78] | 0.72 [0.55, 0.90] | 0.15 [0.05, 0.30] | 0.25 [0.07, 0.42] |
| soybean_oil | 13 | m2_inr_usd | 40 | 0.0816 [0.0469, 0.1083] | 0.62 [0.47, 0.80] | 0.78 [0.62, 0.93] | 0.12 [0.02, 0.28] | 0.25 [0.07, 0.42] |
| soybean_oil | 13 | m2_nino34 | 40 | 0.0797 [0.0462, 0.1050] | 0.60 [0.45, 0.78] | 0.78 [0.62, 0.93] | 0.15 [0.05, 0.30] | 0.25 [0.07, 0.42] |
| soybean_oil | 13 | m2_soybeans | 40 | 0.0801 [0.0469, 0.1053] | 0.60 [0.45, 0.78] | 0.75 [0.60, 0.90] | 0.15 [0.05, 0.30] | 0.25 [0.07, 0.42] |
| soybean_oil | 13 | m2_usd_index | 40 | 0.0793 [0.0456, 0.1055] | 0.62 [0.47, 0.80] | 0.78 [0.62, 0.93] | 0.12 [0.02, 0.28] | 0.25 [0.07, 0.42] |
| soybean_oil | 13 | m2_usdmyr_bnm | 40 | 0.0807 [0.0459, 0.1076] | 0.60 [0.45, 0.78] | 0.78 [0.62, 0.93] | 0.15 [0.05, 0.30] | 0.25 [0.07, 0.42] |
| all | 1 | m0_random_walk | 40 | 0.0207 [0.0147, 0.0280] | 0.75 [0.56, 0.90] | 0.82 [0.70, 0.93] | 0.10 [0.03, 0.24] | 0.15 [0.06, 0.23] |
| all | 1 | m1_chronos2 | 40 | 0.0200 [0.0141, 0.0279] | 0.71 [0.54, 0.85] | 0.80 [0.68, 0.90] | 0.10 [0.03, 0.21] | 0.19 [0.09, 0.30] |
| all | 1 | m2_brent | 40 | 0.0203 [0.0147, 0.0282] | 0.76 [0.60, 0.88] | 0.86 [0.74, 0.96] | 0.10 [0.03, 0.21] | 0.14 [0.06, 0.21] |
| all | 1 | m2_corn | 40 | 0.0204 [0.0145, 0.0286] | 0.72 [0.55, 0.86] | 0.81 [0.69, 0.91] | 0.10 [0.03, 0.21] | 0.17 [0.07, 0.29] |
| all | 1 | m2_inr_usd | 40 | 0.0205 [0.0146, 0.0285] | 0.74 [0.55, 0.88] | 0.84 [0.70, 0.94] | 0.09 [0.01, 0.20] | 0.17 [0.07, 0.29] |
| all | 1 | m2_nino34 | 40 | 0.0203 [0.0146, 0.0287] | 0.72 [0.54, 0.86] | 0.85 [0.75, 0.93] | 0.11 [0.04, 0.23] | 0.16 [0.07, 0.28] |
| all | 1 | m2_soybeans | 40 | 0.0203 [0.0144, 0.0284] | 0.72 [0.56, 0.86] | 0.81 [0.67, 0.93] | 0.10 [0.03, 0.21] | 0.17 [0.09, 0.29] |
| all | 1 | m2_usd_index | 40 | 0.0203 [0.0146, 0.0281] | 0.74 [0.57, 0.86] | 0.85 [0.74, 0.94] | 0.10 [0.03, 0.21] | 0.16 [0.07, 0.26] |
| all | 1 | m2_usdmyr_bnm | 40 | 0.0206 [0.0146, 0.0287] | 0.74 [0.55, 0.88] | 0.84 [0.74, 0.93] | 0.09 [0.01, 0.20] | 0.17 [0.07, 0.29] |
| all | 2 | m0_random_walk | 40 | 0.0284 [0.0215, 0.0348] | 0.80 [0.68, 0.93] | 0.88 [0.78, 0.97] | 0.06 [0.01, 0.14] | 0.14 [0.04, 0.21] |
| all | 2 | m1_chronos2 | 40 | 0.0265 [0.0196, 0.0336] | 0.75 [0.66, 0.85] | 0.86 [0.76, 0.95] | 0.09 [0.04, 0.15] | 0.16 [0.06, 0.23] |
| all | 2 | m2_brent | 40 | 0.0262 [0.0196, 0.0330] | 0.80 [0.72, 0.89] | 0.90 [0.84, 0.96] | 0.06 [0.03, 0.11] | 0.14 [0.05, 0.20] |
| all | 2 | m2_corn | 40 | 0.0265 [0.0195, 0.0340] | 0.76 [0.66, 0.86] | 0.84 [0.75, 0.94] | 0.09 [0.04, 0.15] | 0.15 [0.06, 0.24] |
| all | 2 | m2_inr_usd | 40 | 0.0263 [0.0193, 0.0336] | 0.80 [0.69, 0.93] | 0.88 [0.80, 0.96] | 0.06 [0.01, 0.12] | 0.14 [0.04, 0.21] |
| all | 2 | m2_nino34 | 40 | 0.0263 [0.0193, 0.0343] | 0.74 [0.61, 0.85] | 0.88 [0.81, 0.95] | 0.09 [0.04, 0.16] | 0.17 [0.06, 0.28] |
| all | 2 | m2_soybeans | 40 | 0.0264 [0.0194, 0.0338] | 0.75 [0.64, 0.85] | 0.86 [0.78, 0.94] | 0.10 [0.04, 0.19] | 0.15 [0.06, 0.23] |
| all | 2 | m2_usd_index | 40 | 0.0260 [0.0193, 0.0330] | 0.76 [0.68, 0.88] | 0.88 [0.80, 0.95] | 0.10 [0.05, 0.17] | 0.14 [0.05, 0.20] |
| all | 2 | m2_usdmyr_bnm | 40 | 0.0264 [0.0193, 0.0341] | 0.72 [0.62, 0.84] | 0.88 [0.80, 0.96] | 0.10 [0.05, 0.17] | 0.17 [0.07, 0.25] |
| all | 4 | m0_random_walk | 40 | 0.0398 [0.0291, 0.0532] | 0.79 [0.62, 0.93] | 0.91 [0.81, 0.99] | 0.07 [0.00, 0.19] | 0.14 [0.03, 0.25] |
| all | 4 | m1_chronos2 | 40 | 0.0372 [0.0257, 0.0524] | 0.75 [0.60, 0.86] | 0.81 [0.65, 0.94] | 0.07 [0.01, 0.17] | 0.17 [0.07, 0.31] |
| all | 4 | m2_brent | 40 | 0.0371 [0.0259, 0.0521] | 0.79 [0.64, 0.91] | 0.88 [0.74, 0.97] | 0.07 [0.01, 0.17] | 0.14 [0.03, 0.28] |
| all | 4 | m2_corn | 40 | 0.0374 [0.0258, 0.0532] | 0.79 [0.64, 0.91] | 0.84 [0.68, 0.96] | 0.07 [0.01, 0.17] | 0.14 [0.03, 0.28] |
| all | 4 | m2_inr_usd | 40 | 0.0373 [0.0257, 0.0524] | 0.79 [0.64, 0.91] | 0.88 [0.74, 0.97] | 0.07 [0.01, 0.17] | 0.14 [0.03, 0.28] |
| all | 4 | m2_nino34 | 40 | 0.0371 [0.0257, 0.0526] | 0.80 [0.64, 0.93] | 0.85 [0.70, 0.96] | 0.06 [0.00, 0.16] | 0.14 [0.03, 0.28] |
| all | 4 | m2_soybeans | 40 | 0.0372 [0.0256, 0.0527] | 0.78 [0.62, 0.89] | 0.82 [0.66, 0.95] | 0.07 [0.01, 0.17] | 0.15 [0.05, 0.29] |
| all | 4 | m2_usd_index | 40 | 0.0372 [0.0262, 0.0522] | 0.76 [0.59, 0.89] | 0.89 [0.75, 0.99] | 0.09 [0.03, 0.19] | 0.15 [0.05, 0.29] |
| all | 4 | m2_usdmyr_bnm | 40 | 0.0372 [0.0259, 0.0524] | 0.75 [0.57, 0.88] | 0.85 [0.71, 0.95] | 0.09 [0.03, 0.19] | 0.16 [0.06, 0.30] |
| all | 8 | m0_random_walk | 40 | 0.0623 [0.0443, 0.0820] | 0.74 [0.57, 0.89] | 0.86 [0.75, 0.96] | 0.07 [0.00, 0.20] | 0.19 [0.05, 0.34] |
| all | 8 | m1_chronos2 | 40 | 0.0604 [0.0418, 0.0821] | 0.62 [0.45, 0.78] | 0.78 [0.64, 0.90] | 0.12 [0.04, 0.26] | 0.25 [0.11, 0.41] |
| all | 8 | m2_brent | 40 | 0.0604 [0.0423, 0.0819] | 0.69 [0.51, 0.84] | 0.84 [0.72, 0.94] | 0.11 [0.03, 0.26] | 0.20 [0.06, 0.34] |
| all | 8 | m2_corn | 40 | 0.0605 [0.0424, 0.0820] | 0.68 [0.49, 0.81] | 0.81 [0.66, 0.94] | 0.12 [0.04, 0.26] | 0.20 [0.06, 0.35] |
| all | 8 | m2_inr_usd | 40 | 0.0610 [0.0422, 0.0822] | 0.69 [0.50, 0.85] | 0.84 [0.71, 0.95] | 0.10 [0.01, 0.24] | 0.21 [0.06, 0.36] |
| all | 8 | m2_nino34 | 40 | 0.0597 [0.0418, 0.0806] | 0.69 [0.51, 0.84] | 0.85 [0.72, 0.95] | 0.11 [0.03, 0.26] | 0.20 [0.06, 0.34] |
| all | 8 | m2_soybeans | 40 | 0.0599 [0.0418, 0.0810] | 0.66 [0.49, 0.80] | 0.80 [0.65, 0.93] | 0.14 [0.05, 0.28] | 0.20 [0.06, 0.35] |
| all | 8 | m2_usd_index | 40 | 0.0605 [0.0424, 0.0813] | 0.69 [0.51, 0.84] | 0.84 [0.72, 0.94] | 0.11 [0.03, 0.26] | 0.20 [0.06, 0.34] |
| all | 8 | m2_usdmyr_bnm | 40 | 0.0609 [0.0424, 0.0816] | 0.68 [0.50, 0.82] | 0.81 [0.69, 0.93] | 0.12 [0.04, 0.26] | 0.20 [0.06, 0.34] |
| all | 13 | m0_random_walk | 40 | 0.0912 [0.0634, 0.1159] | 0.72 [0.56, 0.89] | 0.85 [0.74, 0.95] | 0.09 [0.00, 0.23] | 0.19 [0.05, 0.34] |
| all | 13 | m1_chronos2 | 40 | 0.0913 [0.0609, 0.1188] | 0.60 [0.45, 0.75] | 0.76 [0.62, 0.90] | 0.14 [0.05, 0.28] | 0.26 [0.09, 0.44] |
| all | 13 | m2_brent | 40 | 0.0908 [0.0619, 0.1172] | 0.64 [0.50, 0.75] | 0.79 [0.66, 0.90] | 0.16 [0.06, 0.31] | 0.20 [0.06, 0.35] |
| all | 13 | m2_corn | 40 | 0.0909 [0.0617, 0.1181] | 0.64 [0.50, 0.76] | 0.78 [0.65, 0.90] | 0.15 [0.05, 0.30] | 0.21 [0.06, 0.36] |
| all | 13 | m2_inr_usd | 40 | 0.0927 [0.0623, 0.1203] | 0.65 [0.49, 0.81] | 0.80 [0.68, 0.93] | 0.11 [0.03, 0.26] | 0.24 [0.07, 0.40] |
| all | 13 | m2_nino34 | 40 | 0.0899 [0.0611, 0.1161] | 0.65 [0.51, 0.78] | 0.80 [0.68, 0.93] | 0.14 [0.04, 0.28] | 0.21 [0.06, 0.36] |
| all | 13 | m2_soybeans | 40 | 0.0904 [0.0612, 0.1172] | 0.65 [0.51, 0.78] | 0.78 [0.64, 0.90] | 0.14 [0.05, 0.28] | 0.21 [0.06, 0.36] |
| all | 13 | m2_usd_index | 40 | 0.0910 [0.0616, 0.1178] | 0.65 [0.51, 0.78] | 0.80 [0.68, 0.93] | 0.14 [0.04, 0.29] | 0.21 [0.06, 0.36] |
| all | 13 | m2_usdmyr_bnm | 40 | 0.0917 [0.0618, 0.1185] | 0.64 [0.50, 0.76] | 0.80 [0.68, 0.93] | 0.15 [0.05, 0.30] | 0.21 [0.06, 0.36] |

## Interval width by horizon

Mean width of the central 80% and 90% forecast intervals, in h-week log-return units (0.10 is roughly a 10% price range), over scored origins, with 95% block-bootstrap CIs. Narrower is better only when coverage (above) stays near the nominal level.

| series_id | model | interval | h = 1 | h = 2 | h = 4 | h = 8 | h = 13 |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | m0_random_walk | 80% | 0.0815 [0.0804, 0.0823] | 0.1265 [0.1254, 0.1274] | 0.2050 [0.2025, 0.2069] | 0.2920 [0.2874, 0.2960] | 0.3417 [0.3332, 0.3490] |
| palm_oil_usd | m0_random_walk | 90% | 0.1109 [0.1087, 0.1130] | 0.1755 [0.1732, 0.1774] | 0.2690 [0.2671, 0.2707] | 0.3905 [0.3850, 0.3951] | 0.5176 [0.5013, 0.5300] |
| palm_oil_usd | m1_chronos2 | 80% | 0.0824 [0.0748, 0.0912] | 0.1086 [0.0971, 0.1223] | 0.1553 [0.1361, 0.1774] | 0.2292 [0.1991, 0.2642] | 0.3004 [0.2611, 0.3473] |
| palm_oil_usd | m1_chronos2 | 90% | 0.1103 [0.0991, 0.1235] | 0.1426 [0.1262, 0.1620] | 0.2055 [0.1795, 0.2359] | 0.3031 [0.2619, 0.3517] | 0.4002 [0.3475, 0.4647] |
| palm_oil_usd | m2_brent | 80% | 0.0939 [0.0836, 0.1080] | 0.1242 [0.1082, 0.1466] | 0.1789 [0.1515, 0.2168] | 0.2610 [0.2152, 0.3246] | 0.3396 [0.2765, 0.4264] |
| palm_oil_usd | m2_brent | 90% | 0.1288 [0.1132, 0.1519] | 0.1652 [0.1418, 0.1983] | 0.2392 [0.2006, 0.2945] | 0.3491 [0.2843, 0.4397] | 0.4585 [0.3692, 0.5847] |
| palm_oil_usd | m2_corn | 80% | 0.0904 [0.0832, 0.0996] | 0.1194 [0.1097, 0.1314] | 0.1705 [0.1549, 0.1902] | 0.2479 [0.2218, 0.2799] | 0.3234 [0.2866, 0.3684] |
| palm_oil_usd | m2_corn | 90% | 0.1215 [0.1115, 0.1346] | 0.1568 [0.1432, 0.1736] | 0.2255 [0.2038, 0.2529] | 0.3282 [0.2916, 0.3730] | 0.4319 [0.3812, 0.4956] |
| palm_oil_usd | m2_inr_usd | 80% | 0.0934 [0.0858, 0.1039] | 0.1217 [0.1114, 0.1349] | 0.1773 [0.1613, 0.1983] | 0.2613 [0.2362, 0.2945] | 0.3411 [0.3083, 0.3855] |
| palm_oil_usd | m2_inr_usd | 90% | 0.1265 [0.1162, 0.1406] | 0.1598 [0.1459, 0.1769] | 0.2349 [0.2132, 0.2631] | 0.3453 [0.3117, 0.3899] | 0.4546 [0.4106, 0.5152] |
| palm_oil_usd | m2_nino34 | 80% | 0.0936 [0.0858, 0.1041] | 0.1245 [0.1141, 0.1376] | 0.1821 [0.1643, 0.2042] | 0.2649 [0.2352, 0.3015] | 0.3436 [0.3034, 0.3929] |
| palm_oil_usd | m2_nino34 | 90% | 0.1282 [0.1173, 0.1429] | 0.1650 [0.1504, 0.1829] | 0.2425 [0.2180, 0.2730] | 0.3516 [0.3113, 0.4015] | 0.4586 [0.4051, 0.5264] |
| palm_oil_usd | m2_soybeans | 80% | 0.0894 [0.0817, 0.0989] | 0.1168 [0.1061, 0.1295] | 0.1664 [0.1482, 0.1874] | 0.2419 [0.2123, 0.2757] | 0.3154 [0.2745, 0.3620] |
| palm_oil_usd | m2_soybeans | 90% | 0.1198 [0.1087, 0.1335] | 0.1532 [0.1379, 0.1713] | 0.2200 [0.1947, 0.2491] | 0.3198 [0.2791, 0.3669] | 0.4204 [0.3651, 0.4856] |
| palm_oil_usd | m2_usd_index | 80% | 0.0949 [0.0862, 0.1060] | 0.1228 [0.1111, 0.1377] | 0.1792 [0.1598, 0.2036] | 0.2617 [0.2316, 0.2990] | 0.3424 [0.3033, 0.3905] |
| palm_oil_usd | m2_usd_index | 90% | 0.1288 [0.1169, 0.1445] | 0.1617 [0.1453, 0.1823] | 0.2376 [0.2112, 0.2711] | 0.3460 [0.3058, 0.3964] | 0.4560 [0.4041, 0.5209] |
| palm_oil_usd | m2_usdmyr_bnm | 80% | 0.0893 [0.0815, 0.0998] | 0.1172 [0.1057, 0.1324] | 0.1701 [0.1502, 0.1946] | 0.2492 [0.2180, 0.2861] | 0.3246 [0.2856, 0.3696] |
| palm_oil_usd | m2_usdmyr_bnm | 90% | 0.1222 [0.1108, 0.1378] | 0.1556 [0.1392, 0.1767] | 0.2269 [0.1997, 0.2606] | 0.3307 [0.2885, 0.3805] | 0.4338 [0.3820, 0.4950] |
| soybean_oil | m0_random_walk | 80% | 0.0827 [0.0819, 0.0834] | 0.1188 [0.1175, 0.1200] | 0.1619 [0.1589, 0.1646] | 0.2241 [0.2192, 0.2277] | 0.2942 [0.2894, 0.2979] |
| soybean_oil | m0_random_walk | 90% | 0.1078 [0.1073, 0.1083] | 0.1522 [0.1512, 0.1532] | 0.2179 [0.2161, 0.2196] | 0.3136 [0.3083, 0.3180] | 0.3935 [0.3875, 0.3979] |
| soybean_oil | m1_chronos2 | 80% | 0.0652 [0.0589, 0.0717] | 0.0850 [0.0747, 0.0952] | 0.1141 [0.0989, 0.1284] | 0.1620 [0.1385, 0.1842] | 0.2100 [0.1796, 0.2388] |
| soybean_oil | m1_chronos2 | 90% | 0.0874 [0.0773, 0.0979] | 0.1118 [0.0967, 0.1266] | 0.1518 [0.1308, 0.1722] | 0.2157 [0.1830, 0.2472] | 0.2824 [0.2404, 0.3241] |
| soybean_oil | m2_brent | 80% | 0.0707 [0.0628, 0.0803] | 0.0906 [0.0786, 0.1046] | 0.1208 [0.1038, 0.1399] | 0.1694 [0.1428, 0.1988] | 0.2170 [0.1824, 0.2555] |
| soybean_oil | m2_brent | 90% | 0.0950 [0.0825, 0.1105] | 0.1191 [0.1016, 0.1401] | 0.1605 [0.1365, 0.1888] | 0.2258 [0.1879, 0.2698] | 0.2924 [0.2429, 0.3504] |
| soybean_oil | m2_corn | 80% | 0.0647 [0.0590, 0.0706] | 0.0841 [0.0751, 0.0930] | 0.1143 [0.1008, 0.1270] | 0.1625 [0.1412, 0.1826] | 0.2107 [0.1817, 0.2372] |
| soybean_oil | m2_corn | 90% | 0.0868 [0.0775, 0.0963] | 0.1105 [0.0973, 0.1236] | 0.1516 [0.1331, 0.1697] | 0.2159 [0.1862, 0.2442] | 0.2828 [0.2431, 0.3202] |
| soybean_oil | m2_inr_usd | 80% | 0.0716 [0.0659, 0.0781] | 0.0913 [0.0829, 0.1004] | 0.1234 [0.1110, 0.1360] | 0.1732 [0.1546, 0.1914] | 0.2215 [0.1983, 0.2442] |
| soybean_oil | m2_inr_usd | 90% | 0.0948 [0.0864, 0.1037] | 0.1180 [0.1061, 0.1301] | 0.1619 [0.1454, 0.1788] | 0.2273 [0.2025, 0.2517] | 0.2939 [0.2630, 0.3247] |
| soybean_oil | m2_nino34 | 80% | 0.0654 [0.0595, 0.0724] | 0.0841 [0.0740, 0.0944] | 0.1168 [0.1009, 0.1315] | 0.1671 [0.1421, 0.1897] | 0.2178 [0.1849, 0.2481] |
| soybean_oil | m2_nino34 | 90% | 0.0878 [0.0787, 0.0980] | 0.1098 [0.0955, 0.1242] | 0.1543 [0.1328, 0.1745] | 0.2208 [0.1869, 0.2517] | 0.2906 [0.2461, 0.3325] |
| soybean_oil | m2_soybeans | 80% | 0.0658 [0.0594, 0.0724] | 0.0854 [0.0756, 0.0947] | 0.1152 [0.1007, 0.1281] | 0.1632 [0.1407, 0.1828] | 0.2106 [0.1811, 0.2358] |
| soybean_oil | m2_soybeans | 90% | 0.0881 [0.0781, 0.0982] | 0.1122 [0.0982, 0.1256] | 0.1528 [0.1330, 0.1711] | 0.2167 [0.1859, 0.2441] | 0.2824 [0.2424, 0.3180] |
| soybean_oil | m2_usd_index | 80% | 0.0696 [0.0620, 0.0776] | 0.0895 [0.0781, 0.1008] | 0.1225 [0.1057, 0.1377] | 0.1721 [0.1479, 0.1936] | 0.2209 [0.1912, 0.2472] |
| soybean_oil | m2_usd_index | 90% | 0.0923 [0.0812, 0.1035] | 0.1161 [0.0999, 0.1311] | 0.1609 [0.1385, 0.1814] | 0.2262 [0.1940, 0.2547] | 0.2931 [0.2537, 0.3285] |
| soybean_oil | m2_usdmyr_bnm | 80% | 0.0649 [0.0579, 0.0727] | 0.0834 [0.0729, 0.0945] | 0.1139 [0.0984, 0.1287] | 0.1601 [0.1379, 0.1804] | 0.2074 [0.1801, 0.2315] |
| soybean_oil | m2_usdmyr_bnm | 90% | 0.0860 [0.0755, 0.0968] | 0.1081 [0.0933, 0.1230] | 0.1498 [0.1293, 0.1698] | 0.2105 [0.1809, 0.2374] | 0.2756 [0.2393, 0.3079] |

## CRPS comparisons

`diff` = baseline CRPS - candidate CRPS per origin (positive = candidate better); `relative` = diff / baseline mean CRPS. `n_eff` is the AR(1) effective sample size of the differences.

### All pairs and horizons (secondary)

#### m2_brent vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 40.0000 | -0.0003 [-0.0014, 0.0005] | -1.3% [-6.3%, +2.3%] | no detectable difference at this power |
| palm_oil_usd | 2 | 40 | 40.0000 | 0.0010 [-0.0006, 0.0024] | +3.2% [-1.8%, +7.7%] | no detectable difference at this power |
| palm_oil_usd | 4 | 40 | 40.0000 | 0.0007 [-0.0012, 0.0026] | +1.6% [-2.7%, +5.7%] | no detectable difference at this power |
| palm_oil_usd | 8 | 40 | 19.3000 | 0.0003 [-0.0039, 0.0045] | +0.4% [-5.4%, +6.1%] | no detectable difference at this power |
| palm_oil_usd | 13 | 40 | 11.7000 | 0.0007 [-0.0052, 0.0069] | +0.7% [-5.1%, +6.8%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 40.0000 | -0.0004 [-0.0010, 0.0002] | -2.3% [-5.7%, +1.4%] | no detectable difference at this power |
| soybean_oil | 2 | 40 | 40.0000 | -0.0003 [-0.0010, 0.0004] | -1.4% [-4.6%, +1.8%] | no detectable difference at this power |
| soybean_oil | 4 | 40 | 40.0000 | -0.0004 [-0.0012, 0.0005] | -1.4% [-4.0%, +1.5%] | no detectable difference at this power |
| soybean_oil | 8 | 40 | 18.5000 | -0.0003 [-0.0014, 0.0010] | -0.6% [-2.9%, +2.1%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 22.6000 | 0.0002 [-0.0015, 0.0020] | +0.2% [-1.8%, +2.5%] | no detectable difference at this power |
| all | 1 | 40 | 40.0000 | -0.0003 [-0.0010, 0.0002] | -1.7% [-5.2%, +1.2%] | no detectable difference at this power |
| all | 2 | 40 | 40.0000 | 0.0003 [-0.0006, 0.0012] | +1.3% [-2.4%, +4.6%] | no detectable difference at this power |
| all | 4 | 40 | 40.0000 | 0.0001 [-0.0010, 0.0013] | +0.4% [-2.7%, +3.5%] | no detectable difference at this power |
| all | 8 | 40 | 16.9000 | -0.0000 [-0.0024, 0.0026] | 0.0% [-4.0%, +4.2%] | no detectable difference at this power |
| all | 13 | 40 | 13.4000 | 0.0005 [-0.0029, 0.0043] | +0.5% [-3.2%, +4.7%] | no detectable difference at this power |

#### m2_corn vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 40.0000 | -0.0009 [-0.0024, 0.0001] | -3.8% [-10.5%, +0.6%] | no detectable difference at this power |
| palm_oil_usd | 2 | 40 | 37.5000 | -0.0001 [-0.0022, 0.0015] | -0.3% [-7.1%, +4.7%] | no detectable difference at this power |
| palm_oil_usd | 4 | 40 | 40.0000 | -0.0004 [-0.0021, 0.0008] | -0.9% [-4.8%, +1.9%] | no detectable difference at this power |
| palm_oil_usd | 8 | 40 | 38.2000 | -0.0006 [-0.0025, 0.0011] | -0.8% [-3.5%, +1.5%] | no detectable difference at this power |
| palm_oil_usd | 13 | 40 | 23.8000 | -0.0007 [-0.0042, 0.0025] | -0.6% [-4.2%, +2.4%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 40.0000 | 0.0001 [-0.0003, 0.0006] | +0.8% [-1.6%, +3.6%] | no detectable difference at this power |
| soybean_oil | 2 | 40 | 40.0000 | 0.0003 [-0.0004, 0.0007] | +1.2% [-1.7%, +3.3%] | no detectable difference at this power |
| soybean_oil | 4 | 40 | 28.4000 | -0.0000 [-0.0008, 0.0005] | 0.0% [-2.7%, +1.6%] | no detectable difference at this power |
| soybean_oil | 8 | 40 | 18.1000 | 0.0004 [-0.0009, 0.0013] | +0.9% [-1.9%, +2.7%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 12.4000 | 0.0014 [-0.0008, 0.0029] | +1.8% [-1.0%, +3.5%] | no detectable difference at this power |
| all | 1 | 40 | 40.0000 | -0.0004 [-0.0012, 0.0003] | -1.8% [-5.8%, +1.3%] | no detectable difference at this power |
| all | 2 | 40 | 40.0000 | 0.0001 [-0.0010, 0.0009] | +0.3% [-3.8%, +3.5%] | no detectable difference at this power |
| all | 4 | 40 | 40.0000 | -0.0002 [-0.0012, 0.0005] | -0.5% [-3.2%, +1.2%] | no detectable difference at this power |
| all | 8 | 40 | 22.8000 | -0.0001 [-0.0016, 0.0011] | -0.1% [-2.6%, +1.8%] | no detectable difference at this power |
| all | 13 | 40 | 14.6000 | 0.0004 [-0.0022, 0.0024] | +0.4% [-2.4%, +2.7%] | no detectable difference at this power |

#### m2_inr_usd vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 40.0000 | -0.0007 [-0.0017, 0.0001] | -2.9% [-7.4%, +0.6%] | no detectable difference at this power |
| palm_oil_usd | 2 | 40 | 40.0000 | 0.0001 [-0.0013, 0.0014] | +0.4% [-4.0%, +4.5%] | no detectable difference at this power |
| palm_oil_usd | 4 | 40 | 40.0000 | 0.0001 [-0.0015, 0.0019] | +0.2% [-3.4%, +4.2%] | no detectable difference at this power |
| palm_oil_usd | 8 | 40 | 37.3000 | -0.0011 [-0.0032, 0.0015] | -1.5% [-4.4%, +2.1%] | no detectable difference at this power |
| palm_oil_usd | 13 | 40 | 27.9000 | -0.0024 [-0.0057, 0.0014] | -2.4% [-5.6%, +1.4%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 40.0000 | -0.0003 [-0.0010, 0.0003] | -1.9% [-5.8%, +1.5%] | no detectable difference at this power |
| soybean_oil | 2 | 40 | 40.0000 | 0.0003 [-0.0005, 0.0011] | +1.4% [-2.4%, +5.1%] | no detectable difference at this power |
| soybean_oil | 4 | 40 | 40.0000 | -0.0002 [-0.0010, 0.0005] | -0.6% [-3.2%, +1.7%] | no detectable difference at this power |
| soybean_oil | 8 | 40 | 19.7000 | -0.0001 [-0.0012, 0.0016] | -0.1% [-2.5%, +3.4%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 19.4000 | -0.0004 [-0.0020, 0.0016] | -0.5% [-2.4%, +2.0%] | no detectable difference at this power |
| all | 1 | 40 | 40.0000 | -0.0005 [-0.0012, 0.0000] | -2.5% [-5.9%, +0.1%] | no detectable difference at this power |
| all | 2 | 40 | 40.0000 | 0.0002 [-0.0005, 0.0009] | +0.8% [-2.0%, +3.4%] | no detectable difference at this power |
| all | 4 | 40 | 40.0000 | -0.0000 [-0.0010, 0.0009] | -0.1% [-2.6%, +2.4%] | no detectable difference at this power |
| all | 8 | 40 | 27.7000 | -0.0006 [-0.0019, 0.0013] | -0.9% [-3.2%, +2.1%] | no detectable difference at this power |
| all | 13 | 40 | 25.7000 | -0.0014 [-0.0035, 0.0013] | -1.6% [-3.8%, +1.4%] | no detectable difference at this power |

#### m2_nino34 vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 40.0000 | -0.0004 [-0.0023, 0.0010] | -1.6% [-10.3%, +4.3%] | no detectable difference at this power |
| palm_oil_usd | 2 | 40 | 40.0000 | 0.0003 [-0.0020, 0.0021] | +1.0% [-6.4%, +6.7%] | no detectable difference at this power |
| palm_oil_usd | 4 | 40 | 40.0000 | 0.0004 [-0.0013, 0.0020] | +0.9% [-2.8%, +4.5%] | no detectable difference at this power |
| palm_oil_usd | 8 | 40 | 30.8000 | 0.0007 [-0.0019, 0.0033] | +1.0% [-2.6%, +4.6%] | no detectable difference at this power |
| palm_oil_usd | 13 | 40 | 20.4000 | 0.0013 [-0.0033, 0.0061] | +1.3% [-3.2%, +6.0%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 40.0000 | -0.0004 [-0.0017, 0.0005] | -2.0% [-9.6%, +3.2%] | no detectable difference at this power |
| soybean_oil | 2 | 40 | 40.0000 | 0.0001 [-0.0013, 0.0011] | +0.6% [-5.7%, +4.8%] | no detectable difference at this power |
| soybean_oil | 4 | 40 | 40.0000 | -0.0000 [-0.0014, 0.0006] | -0.1% [-4.6%, +2.1%] | no detectable difference at this power |
| soybean_oil | 8 | 40 | 20.0000 | 0.0007 [-0.0009, 0.0019] | +1.6% [-1.8%, +4.0%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 24.4000 | 0.0015 [-0.0007, 0.0031] | +1.8% [-0.9%, +3.8%] | no detectable difference at this power |
| all | 1 | 40 | 40.0000 | -0.0004 [-0.0019, 0.0007] | -1.8% [-9.5%, +3.4%] | no detectable difference at this power |
| all | 2 | 40 | 40.0000 | 0.0002 [-0.0014, 0.0014] | +0.8% [-5.4%, +5.1%] | no detectable difference at this power |
| all | 4 | 40 | 40.0000 | 0.0002 [-0.0011, 0.0010] | +0.5% [-2.8%, +2.7%] | no detectable difference at this power |
| all | 8 | 40 | 25.1000 | 0.0007 [-0.0011, 0.0023] | +1.2% [-1.8%, +3.8%] | no detectable difference at this power |
| all | 13 | 40 | 19.0000 | 0.0014 [-0.0017, 0.0044] | +1.5% [-1.9%, +4.8%] | no detectable difference at this power |

#### m2_soybeans vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 32.1000 | -0.0006 [-0.0017, 0.0001] | -2.6% [-7.4%, +0.4%] | no detectable difference at this power |
| palm_oil_usd | 2 | 40 | 28.7000 | 0.0002 [-0.0013, 0.0011] | +0.6% [-4.2%, +3.5%] | no detectable difference at this power |
| palm_oil_usd | 4 | 40 | 40.0000 | -0.0001 [-0.0014, 0.0008] | -0.2% [-3.1%, +1.9%] | no detectable difference at this power |
| palm_oil_usd | 8 | 40 | 40.0000 | 0.0005 [-0.0011, 0.0023] | +0.7% [-1.6%, +3.2%] | no detectable difference at this power |
| palm_oil_usd | 13 | 40 | 35.2000 | 0.0006 [-0.0020, 0.0033] | +0.6% [-1.9%, +3.3%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 35.1000 | -0.0001 [-0.0005, 0.0005] | -0.4% [-3.0%, +2.7%] | no detectable difference at this power |
| soybean_oil | 2 | 40 | 27.9000 | 0.0002 [-0.0005, 0.0008] | +0.7% [-2.3%, +3.5%] | no detectable difference at this power |
| soybean_oil | 4 | 40 | 15.5000 | 0.0002 [-0.0006, 0.0009] | +0.7% [-2.0%, +3.1%] | no detectable difference at this power |
| soybean_oil | 8 | 40 | 13.9000 | 0.0005 [-0.0005, 0.0014] | +1.1% [-1.1%, +3.0%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 16.3000 | 0.0011 [-0.0003, 0.0022] | +1.4% [-0.4%, +2.8%] | no detectable difference at this power |
| all | 1 | 40 | 35.9000 | -0.0003 [-0.0008, 0.0000] | -1.6% [-3.9%, +0.2%] | no detectable difference at this power |
| all | 2 | 40 | 40.0000 | 0.0002 [-0.0005, 0.0006] | +0.6% [-2.0%, +2.2%] | no detectable difference at this power |
| all | 4 | 40 | 40.0000 | 0.0001 [-0.0006, 0.0005] | +0.2% [-1.5%, +1.5%] | no detectable difference at this power |
| all | 8 | 40 | 25.6000 | 0.0005 [-0.0007, 0.0018] | +0.8% [-1.2%, +2.9%] | no detectable difference at this power |
| all | 13 | 40 | 24.9000 | 0.0008 [-0.0008, 0.0025] | +0.9% [-0.9%, +2.7%] | no detectable difference at this power |

#### m2_usd_index vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 40.0000 | -0.0007 [-0.0020, 0.0004] | -2.9% [-9.0%, +1.9%] | no detectable difference at this power |
| palm_oil_usd | 2 | 40 | 40.0000 | 0.0001 [-0.0015, 0.0015] | +0.2% [-4.8%, +4.9%] | no detectable difference at this power |
| palm_oil_usd | 4 | 40 | 40.0000 | -0.0005 [-0.0020, 0.0010] | -1.2% [-4.5%, +2.2%] | no detectable difference at this power |
| palm_oil_usd | 8 | 40 | 26.0000 | -0.0012 [-0.0040, 0.0018] | -1.7% [-5.5%, +2.5%] | no detectable difference at this power |
| palm_oil_usd | 13 | 40 | 17.9000 | -0.0012 [-0.0053, 0.0035] | -1.2% [-5.3%, +3.5%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 40.0000 | 0.0001 [-0.0006, 0.0008] | +0.6% [-3.5%, +4.5%] | no detectable difference at this power |
| soybean_oil | 2 | 40 | 40.0000 | 0.0011 [0.0001, 0.0017] | +4.8% [+0.7%, +7.9%] | m2_usd_index better |
| soybean_oil | 4 | 40 | 40.0000 | 0.0006 [-0.0005, 0.0012] | +1.9% [-1.8%, +3.9%] | no detectable difference at this power |
| soybean_oil | 8 | 40 | 24.1000 | 0.0010 [-0.0004, 0.0028] | +2.1% [-0.8%, +5.8%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 29.4000 | 0.0018 [-0.0001, 0.0041] | +2.3% [-0.1%, +5.0%] | no detectable difference at this power |
| all | 1 | 40 | 40.0000 | -0.0003 [-0.0012, 0.0005] | -1.4% [-6.2%, +2.6%] | no detectable difference at this power |
| all | 2 | 40 | 40.0000 | 0.0006 [-0.0004, 0.0014] | +2.1% [-1.6%, +5.2%] | no detectable difference at this power |
| all | 4 | 40 | 40.0000 | 0.0000 [-0.0010, 0.0008] | +0.1% [-2.7%, +2.2%] | no detectable difference at this power |
| all | 8 | 40 | 18.4000 | -0.0001 [-0.0020, 0.0022] | -0.2% [-3.3%, +3.6%] | no detectable difference at this power |
| all | 13 | 40 | 18.3000 | 0.0003 [-0.0024, 0.0035] | +0.3% [-2.7%, +3.9%] | no detectable difference at this power |

#### m2_usdmyr_bnm vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 40 | 40.0000 | -0.0008 [-0.0023, 0.0004] | -3.7% [-9.9%, +1.6%] | no detectable difference at this power |
| palm_oil_usd | 2 | 40 | 40.0000 | -0.0002 [-0.0017, 0.0011] | -0.8% [-5.5%, +3.5%] | no detectable difference at this power |
| palm_oil_usd | 4 | 40 | 40.0000 | -0.0005 [-0.0021, 0.0010] | -1.1% [-4.7%, +2.3%] | no detectable difference at this power |
| palm_oil_usd | 8 | 40 | 26.1000 | -0.0013 [-0.0045, 0.0023] | -1.8% [-6.2%, +3.2%] | no detectable difference at this power |
| palm_oil_usd | 13 | 40 | 20.5000 | -0.0013 [-0.0056, 0.0035] | -1.3% [-5.5%, +3.4%] | no detectable difference at this power |
| soybean_oil | 1 | 40 | 40.0000 | -0.0004 [-0.0014, 0.0006] | -2.1% [-7.9%, +3.4%] | no detectable difference at this power |
| soybean_oil | 2 | 40 | 40.0000 | 0.0005 [-0.0008, 0.0014] | +2.3% [-3.4%, +6.6%] | no detectable difference at this power |
| soybean_oil | 4 | 40 | 40.0000 | 0.0006 [-0.0005, 0.0012] | +2.0% [-1.8%, +3.9%] | no detectable difference at this power |
| soybean_oil | 8 | 40 | 18.8000 | 0.0004 [-0.0008, 0.0021] | +0.7% [-1.6%, +4.3%] | no detectable difference at this power |
| soybean_oil | 13 | 40 | 13.1000 | 0.0004 [-0.0016, 0.0029] | +0.5% [-2.0%, +3.6%] | no detectable difference at this power |
| all | 1 | 40 | 40.0000 | -0.0006 [-0.0016, 0.0003] | -3.0% [-7.8%, +1.5%] | no detectable difference at this power |
| all | 2 | 40 | 40.0000 | 0.0001 [-0.0010, 0.0010] | +0.5% [-3.9%, +3.9%] | no detectable difference at this power |
| all | 4 | 40 | 40.0000 | 0.0001 [-0.0010, 0.0008] | +0.2% [-2.7%, +2.1%] | no detectable difference at this power |
| all | 8 | 40 | 21.4000 | -0.0005 [-0.0023, 0.0020] | -0.8% [-3.8%, +3.2%] | no detectable difference at this power |
| all | 13 | 40 | 18.1000 | -0.0005 [-0.0030, 0.0028] | -0.5% [-3.3%, +3.1%] | no detectable difference at this power |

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

## Calibration comparisons

Coverage of the central 80% and 90% intervals, paired on the same origins: `candidate - baseline` > 0 means the candidate's interval holds the outcome more often. Which is better depends on where each sits against the nominal level, so read it with the per-model coverage CIs above.

### m2_brent vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.75 | 0.78 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.80 | 0.90 | 0.100 [-0.025, 0.250] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.70 | 0.80 | 0.100 [0.025, 0.200] | m2_brent covers more |
| palm_oil_usd | 2 | 90% | 40 | 0.82 | 0.90 | 0.075 [0.025, 0.150] | m2_brent covers more |
| palm_oil_usd | 4 | 80% | 40 | 0.72 | 0.78 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.80 | 0.88 | 0.075 [0.000, 0.200] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.57 | 0.68 | 0.100 [0.025, 0.200] | m2_brent covers more |
| palm_oil_usd | 8 | 90% | 40 | 0.75 | 0.82 | 0.075 [-0.025, 0.200] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 40 | 0.62 | 0.68 | 0.050 [-0.125, 0.175] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 40 | 0.68 | 0.75 | 0.075 [0.025, 0.150] | m2_brent covers more |
| soybean_oil | 1 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 40 | 0.80 | 0.80 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 40 | 0.90 | 0.90 | 0.000 [-0.075, 0.075] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.78 | 0.80 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.82 | 0.88 | 0.050 [0.000, 0.150] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 40 | 0.68 | 0.70 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.80 | 0.85 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 40 | 0.57 | 0.60 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 40 | 0.72 | 0.75 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| all | 1 | 80% | 40 | 0.71 | 0.76 | 0.050 [0.013, 0.113] | m2_brent covers more |
| all | 1 | 90% | 40 | 0.80 | 0.86 | 0.062 [-0.013, 0.163] | no detectable difference at this power |
| all | 2 | 80% | 40 | 0.75 | 0.80 | 0.050 [0.013, 0.100] | m2_brent covers more |
| all | 2 | 90% | 40 | 0.86 | 0.90 | 0.037 [-0.013, 0.100] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.75 | 0.79 | 0.037 [0.000, 0.100] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.81 | 0.88 | 0.062 [0.013, 0.125] | m2_brent covers more |
| all | 8 | 80% | 40 | 0.62 | 0.69 | 0.062 [0.025, 0.113] | m2_brent covers more |
| all | 8 | 90% | 40 | 0.78 | 0.84 | 0.062 [0.000, 0.150] | no detectable difference at this power |
| all | 13 | 80% | 40 | 0.60 | 0.64 | 0.037 [-0.050, 0.113] | no detectable difference at this power |
| all | 13 | 90% | 40 | 0.76 | 0.79 | 0.025 [0.000, 0.062] | no detectable difference at this power |

### m2_corn vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.75 | 0.78 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.80 | 0.80 | 0.000 [-0.075, 0.075] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.70 | 0.75 | 0.050 [0.000, 0.100] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 40 | 0.82 | 0.80 | -0.025 [-0.075, 0.075] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 40 | 0.72 | 0.78 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.57 | 0.65 | 0.075 [0.000, 0.175] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 40 | 0.75 | 0.78 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 40 | 0.62 | 0.68 | 0.050 [-0.050, 0.125] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 40 | 0.68 | 0.68 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 40 | 0.80 | 0.78 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 40 | 0.90 | 0.88 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.78 | 0.80 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.82 | 0.85 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 40 | 0.68 | 0.70 | 0.025 [-0.075, 0.100] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.80 | 0.85 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 40 | 0.57 | 0.60 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 40 | 0.72 | 0.72 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| all | 1 | 80% | 40 | 0.71 | 0.72 | 0.013 [0.000, 0.037] | no detectable difference at this power |
| all | 1 | 90% | 40 | 0.80 | 0.81 | 0.013 [-0.013, 0.050] | no detectable difference at this power |
| all | 2 | 80% | 40 | 0.75 | 0.76 | 0.013 [-0.037, 0.050] | no detectable difference at this power |
| all | 2 | 90% | 40 | 0.86 | 0.84 | -0.025 [-0.062, 0.025] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.75 | 0.79 | 0.037 [0.000, 0.100] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.81 | 0.84 | 0.025 [0.000, 0.062] | no detectable difference at this power |
| all | 8 | 80% | 40 | 0.62 | 0.68 | 0.050 [0.000, 0.100] | no detectable difference at this power |
| all | 8 | 90% | 40 | 0.78 | 0.81 | 0.037 [0.000, 0.075] | no detectable difference at this power |
| all | 13 | 80% | 40 | 0.60 | 0.64 | 0.037 [-0.025, 0.100] | no detectable difference at this power |
| all | 13 | 90% | 40 | 0.76 | 0.78 | 0.013 [0.000, 0.037] | no detectable difference at this power |

### m2_inr_usd vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.75 | 0.78 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.80 | 0.82 | 0.025 [-0.050, 0.100] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.70 | 0.75 | 0.050 [0.000, 0.150] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 40 | 0.82 | 0.85 | 0.025 [-0.025, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 40 | 0.72 | 0.78 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.80 | 0.88 | 0.075 [0.000, 0.200] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.57 | 0.68 | 0.100 [0.025, 0.200] | m2_inr_usd covers more |
| palm_oil_usd | 8 | 90% | 40 | 0.75 | 0.82 | 0.075 [0.000, 0.175] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 40 | 0.62 | 0.68 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 40 | 0.68 | 0.70 | 0.025 [-0.050, 0.125] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 40 | 0.80 | 0.85 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 40 | 0.80 | 0.85 | 0.050 [-0.050, 0.150] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 40 | 0.90 | 0.90 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.78 | 0.80 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.82 | 0.88 | 0.050 [0.000, 0.150] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 40 | 0.68 | 0.70 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.80 | 0.85 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 40 | 0.57 | 0.62 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 40 | 0.72 | 0.78 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| all | 1 | 80% | 40 | 0.71 | 0.74 | 0.025 [-0.025, 0.075] | no detectable difference at this power |
| all | 1 | 90% | 40 | 0.80 | 0.84 | 0.037 [-0.013, 0.100] | no detectable difference at this power |
| all | 2 | 80% | 40 | 0.75 | 0.80 | 0.050 [-0.013, 0.113] | no detectable difference at this power |
| all | 2 | 90% | 40 | 0.86 | 0.88 | 0.013 [-0.013, 0.062] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.75 | 0.79 | 0.037 [0.000, 0.100] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.81 | 0.88 | 0.062 [0.013, 0.125] | m2_inr_usd covers more |
| all | 8 | 80% | 40 | 0.62 | 0.69 | 0.062 [0.013, 0.125] | m2_inr_usd covers more |
| all | 8 | 90% | 40 | 0.78 | 0.84 | 0.062 [0.025, 0.113] | m2_inr_usd covers more |
| all | 13 | 80% | 40 | 0.60 | 0.65 | 0.050 [0.013, 0.113] | m2_inr_usd covers more |
| all | 13 | 90% | 40 | 0.76 | 0.80 | 0.037 [0.000, 0.087] | no detectable difference at this power |

### m2_nino34 vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.75 | 0.78 | 0.025 [-0.050, 0.125] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.80 | 0.88 | 0.075 [0.000, 0.175] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.70 | 0.78 | 0.075 [0.000, 0.150] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 40 | 0.82 | 0.88 | 0.050 [0.000, 0.175] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 40 | 0.72 | 0.80 | 0.075 [0.000, 0.175] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.80 | 0.88 | 0.075 [0.000, 0.200] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.57 | 0.68 | 0.100 [0.025, 0.200] | m2_nino34 covers more |
| palm_oil_usd | 8 | 90% | 40 | 0.75 | 0.82 | 0.075 [0.025, 0.150] | m2_nino34 covers more |
| palm_oil_usd | 13 | 80% | 40 | 0.62 | 0.70 | 0.075 [-0.075, 0.175] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 40 | 0.68 | 0.68 | 0.000 [-0.075, 0.075] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 40 | 0.80 | 0.82 | 0.025 [-0.025, 0.100] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 40 | 0.80 | 0.70 | -0.100 [-0.200, -0.025] | m2_nino34 covers less |
| soybean_oil | 2 | 90% | 40 | 0.90 | 0.88 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.78 | 0.80 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.82 | 0.82 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 40 | 0.68 | 0.70 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.80 | 0.88 | 0.075 [0.000, 0.150] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 40 | 0.57 | 0.60 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 40 | 0.72 | 0.78 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| all | 1 | 80% | 40 | 0.71 | 0.72 | 0.013 [-0.050, 0.087] | no detectable difference at this power |
| all | 1 | 90% | 40 | 0.80 | 0.85 | 0.050 [0.000, 0.113] | no detectable difference at this power |
| all | 2 | 80% | 40 | 0.75 | 0.74 | -0.013 [-0.087, 0.050] | no detectable difference at this power |
| all | 2 | 90% | 40 | 0.86 | 0.88 | 0.013 [-0.037, 0.075] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.75 | 0.80 | 0.050 [0.000, 0.113] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.81 | 0.85 | 0.037 [0.000, 0.100] | no detectable difference at this power |
| all | 8 | 80% | 40 | 0.62 | 0.69 | 0.062 [0.025, 0.113] | m2_nino34 covers more |
| all | 8 | 90% | 40 | 0.78 | 0.85 | 0.075 [0.025, 0.125] | m2_nino34 covers more |
| all | 13 | 80% | 40 | 0.60 | 0.65 | 0.050 [-0.037, 0.113] | no detectable difference at this power |
| all | 13 | 90% | 40 | 0.76 | 0.80 | 0.037 [0.000, 0.087] | no detectable difference at this power |

### m2_soybeans vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.75 | 0.75 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.80 | 0.82 | 0.025 [-0.050, 0.100] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.70 | 0.70 | 0.000 [-0.075, 0.050] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 40 | 0.82 | 0.85 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 40 | 0.72 | 0.78 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.80 | 0.80 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.57 | 0.62 | 0.050 [0.000, 0.150] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 40 | 0.75 | 0.78 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 40 | 0.62 | 0.70 | 0.075 [0.000, 0.150] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.80 | 0.80 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 40 | 0.68 | 0.70 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 40 | 0.80 | 0.80 | 0.000 [-0.075, 0.075] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 40 | 0.80 | 0.80 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 40 | 0.90 | 0.88 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.78 | 0.78 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.82 | 0.85 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 40 | 0.68 | 0.70 | 0.025 [-0.075, 0.100] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 40 | 0.57 | 0.60 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 40 | 0.72 | 0.75 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| all | 1 | 80% | 40 | 0.71 | 0.72 | 0.013 [0.000, 0.037] | no detectable difference at this power |
| all | 1 | 90% | 40 | 0.80 | 0.81 | 0.013 [-0.050, 0.075] | no detectable difference at this power |
| all | 2 | 80% | 40 | 0.75 | 0.75 | 0.000 [-0.037, 0.025] | no detectable difference at this power |
| all | 2 | 90% | 40 | 0.86 | 0.86 | 0.000 [-0.037, 0.037] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.75 | 0.78 | 0.025 [0.000, 0.062] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.81 | 0.82 | 0.013 [0.000, 0.037] | no detectable difference at this power |
| all | 8 | 80% | 40 | 0.62 | 0.66 | 0.037 [-0.025, 0.087] | no detectable difference at this power |
| all | 8 | 90% | 40 | 0.78 | 0.80 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| all | 13 | 80% | 40 | 0.60 | 0.65 | 0.050 [0.000, 0.100] | no detectable difference at this power |
| all | 13 | 90% | 40 | 0.76 | 0.78 | 0.013 [0.000, 0.037] | no detectable difference at this power |

### m2_usd_index vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.75 | 0.78 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.80 | 0.85 | 0.050 [-0.050, 0.175] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.70 | 0.70 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 40 | 0.82 | 0.88 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 40 | 0.72 | 0.75 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.80 | 0.88 | 0.075 [0.000, 0.200] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.57 | 0.68 | 0.100 [0.025, 0.200] | m2_usd_index covers more |
| palm_oil_usd | 8 | 90% | 40 | 0.75 | 0.82 | 0.075 [0.025, 0.150] | m2_usd_index covers more |
| palm_oil_usd | 13 | 80% | 40 | 0.62 | 0.68 | 0.050 [-0.050, 0.125] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 40 | 0.68 | 0.70 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 40 | 0.80 | 0.85 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 40 | 0.80 | 0.82 | 0.025 [-0.050, 0.100] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 40 | 0.90 | 0.88 | -0.025 [-0.075, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.78 | 0.78 | 0.000 [-0.050, 0.050] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.82 | 0.90 | 0.075 [0.000, 0.175] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 40 | 0.68 | 0.70 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.80 | 0.85 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 40 | 0.57 | 0.62 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 40 | 0.72 | 0.78 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| all | 1 | 80% | 40 | 0.71 | 0.74 | 0.025 [0.000, 0.062] | no detectable difference at this power |
| all | 1 | 90% | 40 | 0.80 | 0.85 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| all | 2 | 80% | 40 | 0.75 | 0.76 | 0.013 [-0.025, 0.050] | no detectable difference at this power |
| all | 2 | 90% | 40 | 0.86 | 0.88 | 0.013 [-0.025, 0.062] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.75 | 0.76 | 0.013 [-0.025, 0.075] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.81 | 0.89 | 0.075 [0.025, 0.138] | m2_usd_index covers more |
| all | 8 | 80% | 40 | 0.62 | 0.69 | 0.062 [0.025, 0.113] | m2_usd_index covers more |
| all | 8 | 90% | 40 | 0.78 | 0.84 | 0.062 [0.025, 0.113] | m2_usd_index covers more |
| all | 13 | 80% | 40 | 0.60 | 0.65 | 0.050 [-0.013, 0.113] | no detectable difference at this power |
| all | 13 | 90% | 40 | 0.76 | 0.80 | 0.037 [0.000, 0.087] | no detectable difference at this power |

### m2_usdmyr_bnm vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 40 | 0.75 | 0.78 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 40 | 0.80 | 0.85 | 0.050 [-0.025, 0.150] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 40 | 0.70 | 0.70 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 40 | 0.82 | 0.85 | 0.025 [-0.025, 0.125] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 40 | 0.72 | 0.72 | 0.000 [-0.075, 0.075] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 40 | 0.57 | 0.68 | 0.100 [0.025, 0.200] | m2_usdmyr_bnm covers more |
| palm_oil_usd | 8 | 90% | 40 | 0.75 | 0.80 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 40 | 0.62 | 0.68 | 0.050 [-0.050, 0.125] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 40 | 0.68 | 0.70 | 0.025 [-0.050, 0.125] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 40 | 0.80 | 0.75 | -0.050 [-0.125, 0.000] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 40 | 0.90 | 0.90 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 40 | 0.78 | 0.78 | 0.000 [-0.050, 0.050] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 40 | 0.82 | 0.88 | 0.050 [0.000, 0.150] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 40 | 0.68 | 0.68 | 0.000 [-0.075, 0.075] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 40 | 0.80 | 0.82 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 40 | 0.57 | 0.60 | 0.025 [0.000, 0.075] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 40 | 0.72 | 0.78 | 0.050 [0.000, 0.125] | no detectable difference at this power |
| all | 1 | 80% | 40 | 0.71 | 0.74 | 0.025 [-0.025, 0.075] | no detectable difference at this power |
| all | 1 | 90% | 40 | 0.80 | 0.84 | 0.037 [0.000, 0.087] | no detectable difference at this power |
| all | 2 | 80% | 40 | 0.75 | 0.72 | -0.025 [-0.062, 0.000] | no detectable difference at this power |
| all | 2 | 90% | 40 | 0.86 | 0.88 | 0.013 [-0.013, 0.062] | no detectable difference at this power |
| all | 4 | 80% | 40 | 0.75 | 0.75 | 0.000 [-0.050, 0.062] | no detectable difference at this power |
| all | 4 | 90% | 40 | 0.81 | 0.85 | 0.037 [0.000, 0.087] | no detectable difference at this power |
| all | 8 | 80% | 40 | 0.62 | 0.68 | 0.050 [0.000, 0.100] | no detectable difference at this power |
| all | 8 | 90% | 40 | 0.78 | 0.81 | 0.037 [0.013, 0.075] | m2_usdmyr_bnm covers more |
| all | 13 | 80% | 40 | 0.60 | 0.64 | 0.037 [-0.025, 0.100] | no detectable difference at this power |
| all | 13 | 90% | 40 | 0.76 | 0.80 | 0.037 [0.000, 0.087] | no detectable difference at this power |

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

## By regime

Mean CRPS by window, with origins assigned by their date (at long horizons an origin near a boundary resolves in the next window). `origins` gives the first and last origin each row covers; windows are cut at the bounds of the validation period, so a window's name can span more years than its rows. The post-release windows are the only ones where Chronos-2's pretraining cannot have seen the outcomes; they are small, so read them as a check, not a verdict.

| series_id | horizon | model | window | origins | n | CRPS [95% CI] |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0183 [0.0115, 0.0237] |
| palm_oil_usd | 1 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0170 [0.0110, 0.0217] |
| palm_oil_usd | 1 | m2_brent | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0172 [0.0114, 0.0222] |
| palm_oil_usd | 1 | m2_corn | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0174 [0.0119, 0.0221] |
| palm_oil_usd | 1 | m2_inr_usd | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0175 [0.0115, 0.0224] |
| palm_oil_usd | 1 | m2_nino34 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0169 [0.0115, 0.0213] |
| palm_oil_usd | 1 | m2_soybeans | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0171 [0.0110, 0.0219] |
| palm_oil_usd | 1 | m2_usd_index | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0176 [0.0116, 0.0227] |
| palm_oil_usd | 1 | m2_usdmyr_bnm | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0177 [0.0118, 0.0229] |
| palm_oil_usd | 2 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0291 [0.0186, 0.0375] |
| palm_oil_usd | 2 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0260 [0.0164, 0.0334] |
| palm_oil_usd | 2 | m2_brent | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0251 [0.0167, 0.0316] |
| palm_oil_usd | 2 | m2_corn | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0253 [0.0170, 0.0317] |
| palm_oil_usd | 2 | m2_inr_usd | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0252 [0.0164, 0.0320] |
| palm_oil_usd | 2 | m2_nino34 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0250 [0.0171, 0.0308] |
| palm_oil_usd | 2 | m2_soybeans | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0255 [0.0160, 0.0326] |
| palm_oil_usd | 2 | m2_usd_index | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0256 [0.0172, 0.0321] |
| palm_oil_usd | 2 | m2_usdmyr_bnm | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0258 [0.0168, 0.0328] |
| palm_oil_usd | 4 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0379 [0.0270, 0.0497] |
| palm_oil_usd | 4 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0335 [0.0240, 0.0442] |
| palm_oil_usd | 4 | m2_brent | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0330 [0.0245, 0.0423] |
| palm_oil_usd | 4 | m2_corn | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0334 [0.0247, 0.0431] |
| palm_oil_usd | 4 | m2_inr_usd | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0329 [0.0238, 0.0430] |
| palm_oil_usd | 4 | m2_nino34 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0333 [0.0252, 0.0424] |
| palm_oil_usd | 4 | m2_soybeans | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0335 [0.0236, 0.0444] |
| palm_oil_usd | 4 | m2_usd_index | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0340 [0.0255, 0.0435] |
| palm_oil_usd | 4 | m2_usdmyr_bnm | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0346 [0.0245, 0.0456] |
| palm_oil_usd | 8 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0606 [0.0398, 0.0856] |
| palm_oil_usd | 8 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0593 [0.0368, 0.0855] |
| palm_oil_usd | 8 | m2_brent | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0603 [0.0389, 0.0847] |
| palm_oil_usd | 8 | m2_corn | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0609 [0.0392, 0.0861] |
| palm_oil_usd | 8 | m2_inr_usd | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0601 [0.0387, 0.0853] |
| palm_oil_usd | 8 | m2_nino34 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0608 [0.0391, 0.0856] |
| palm_oil_usd | 8 | m2_soybeans | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0601 [0.0375, 0.0858] |
| palm_oil_usd | 8 | m2_usd_index | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0617 [0.0399, 0.0867] |
| palm_oil_usd | 8 | m2_usdmyr_bnm | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0628 [0.0393, 0.0899] |
| palm_oil_usd | 13 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0838 [0.0547, 0.1202] |
| palm_oil_usd | 13 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0817 [0.0489, 0.1235] |
| palm_oil_usd | 13 | m2_brent | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0835 [0.0528, 0.1217] |
| palm_oil_usd | 13 | m2_corn | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0833 [0.0520, 0.1227] |
| palm_oil_usd | 13 | m2_inr_usd | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0824 [0.0530, 0.1207] |
| palm_oil_usd | 13 | m2_nino34 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0828 [0.0521, 0.1209] |
| palm_oil_usd | 13 | m2_soybeans | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0824 [0.0504, 0.1225] |
| palm_oil_usd | 13 | m2_usd_index | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0835 [0.0532, 0.1218] |
| palm_oil_usd | 13 | m2_usdmyr_bnm | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0838 [0.0532, 0.1234] |
| soybean_oil | 1 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0151 [0.0123, 0.0183] |
| soybean_oil | 1 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0154 [0.0119, 0.0186] |
| soybean_oil | 1 | m2_brent | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0160 [0.0125, 0.0195] |
| soybean_oil | 1 | m2_corn | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0151 [0.0121, 0.0182] |
| soybean_oil | 1 | m2_inr_usd | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0153 [0.0120, 0.0187] |
| soybean_oil | 1 | m2_nino34 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0150 [0.0118, 0.0181] |
| soybean_oil | 1 | m2_soybeans | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0156 [0.0122, 0.0189] |
| soybean_oil | 1 | m2_usd_index | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0149 [0.0118, 0.0178] |
| soybean_oil | 1 | m2_usdmyr_bnm | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0149 [0.0115, 0.0180] |
| soybean_oil | 2 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0167 [0.0156, 0.0182] |
| soybean_oil | 2 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0160 [0.0141, 0.0187] |
| soybean_oil | 2 | m2_brent | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0166 [0.0147, 0.0197] |
| soybean_oil | 2 | m2_corn | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0160 [0.0143, 0.0184] |
| soybean_oil | 2 | m2_inr_usd | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0160 [0.0144, 0.0185] |
| soybean_oil | 2 | m2_nino34 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0158 [0.0142, 0.0181] |
| soybean_oil | 2 | m2_soybeans | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0165 [0.0146, 0.0189] |
| soybean_oil | 2 | m2_usd_index | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0155 [0.0139, 0.0176] |
| soybean_oil | 2 | m2_usdmyr_bnm | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0156 [0.0138, 0.0177] |
| soybean_oil | 4 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0230 [0.0186, 0.0279] |
| soybean_oil | 4 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0204 [0.0147, 0.0266] |
| soybean_oil | 4 | m2_brent | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0211 [0.0160, 0.0268] |
| soybean_oil | 4 | m2_corn | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0209 [0.0153, 0.0271] |
| soybean_oil | 4 | m2_inr_usd | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0209 [0.0155, 0.0269] |
| soybean_oil | 4 | m2_nino34 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0206 [0.0151, 0.0265] |
| soybean_oil | 4 | m2_soybeans | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0210 [0.0154, 0.0272] |
| soybean_oil | 4 | m2_usd_index | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0206 [0.0150, 0.0269] |
| soybean_oil | 4 | m2_usdmyr_bnm | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0202 [0.0144, 0.0265] |
| soybean_oil | 8 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0316 [0.0271, 0.0345] |
| soybean_oil | 8 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0288 [0.0232, 0.0329] |
| soybean_oil | 8 | m2_brent | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0291 [0.0241, 0.0323] |
| soybean_oil | 8 | m2_corn | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0289 [0.0235, 0.0325] |
| soybean_oil | 8 | m2_inr_usd | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0287 [0.0239, 0.0318] |
| soybean_oil | 8 | m2_nino34 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0285 [0.0234, 0.0316] |
| soybean_oil | 8 | m2_soybeans | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0292 [0.0237, 0.0332] |
| soybean_oil | 8 | m2_usd_index | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0282 [0.0232, 0.0313] |
| soybean_oil | 8 | m2_usdmyr_bnm | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0281 [0.0228, 0.0315] |
| soybean_oil | 13 | m0_random_walk | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0484 [0.0370, 0.0568] |
| soybean_oil | 13 | m1_chronos2 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0475 [0.0332, 0.0593] |
| soybean_oil | 13 | m2_brent | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0473 [0.0331, 0.0582] |
| soybean_oil | 13 | m2_corn | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0472 [0.0331, 0.0582] |
| soybean_oil | 13 | m2_inr_usd | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0473 [0.0335, 0.0582] |
| soybean_oil | 13 | m2_nino34 | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0468 [0.0326, 0.0577] |
| soybean_oil | 13 | m2_soybeans | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0477 [0.0334, 0.0593] |
| soybean_oil | 13 | m2_usd_index | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0463 [0.0325, 0.0573] |
| soybean_oil | 13 | m2_usdmyr_bnm | calm 2018-19 | 2018-01-26 to 2019-12-27 | 26 | 0.0464 [0.0323, 0.0575] |
| palm_oil_usd | 1 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0354 [0.0166, 0.0535] |
| palm_oil_usd | 1 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0339 [0.0146, 0.0525] |
| palm_oil_usd | 1 | m2_brent | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0349 [0.0161, 0.0529] |
| palm_oil_usd | 1 | m2_corn | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0363 [0.0155, 0.0570] |
| palm_oil_usd | 1 | m2_inr_usd | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0354 [0.0172, 0.0531] |
| palm_oil_usd | 1 | m2_nino34 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0362 [0.0168, 0.0551] |
| palm_oil_usd | 1 | m2_soybeans | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0357 [0.0156, 0.0559] |
| palm_oil_usd | 1 | m2_usd_index | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0353 [0.0174, 0.0528] |
| palm_oil_usd | 1 | m2_usdmyr_bnm | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0357 [0.0175, 0.0538] |
| palm_oil_usd | 2 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0451 [0.0293, 0.0606] |
| palm_oil_usd | 2 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0417 [0.0249, 0.0583] |
| palm_oil_usd | 2 | m2_brent | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0413 [0.0257, 0.0557] |
| palm_oil_usd | 2 | m2_corn | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0440 [0.0255, 0.0632] |
| palm_oil_usd | 2 | m2_inr_usd | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0435 [0.0272, 0.0588] |
| palm_oil_usd | 2 | m2_nino34 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0439 [0.0257, 0.0629] |
| palm_oil_usd | 2 | m2_soybeans | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0428 [0.0248, 0.0616] |
| palm_oil_usd | 2 | m2_usd_index | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0431 [0.0275, 0.0580] |
| palm_oil_usd | 2 | m2_usdmyr_bnm | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0439 [0.0271, 0.0600] |
| palm_oil_usd | 4 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0691 [0.0464, 0.0917] |
| palm_oil_usd | 4 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0678 [0.0419, 0.0911] |
| palm_oil_usd | 4 | m2_brent | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0673 [0.0424, 0.0895] |
| palm_oil_usd | 4 | m2_corn | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0696 [0.0416, 0.0948] |
| palm_oil_usd | 4 | m2_inr_usd | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0689 [0.0452, 0.0896] |
| palm_oil_usd | 4 | m2_nino34 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0677 [0.0420, 0.0917] |
| palm_oil_usd | 4 | m2_soybeans | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0685 [0.0409, 0.0935] |
| palm_oil_usd | 4 | m2_usd_index | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0686 [0.0443, 0.0900] |
| palm_oil_usd | 4 | m2_usdmyr_bnm | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0676 [0.0441, 0.0888] |
| palm_oil_usd | 8 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1033 [0.0786, 0.1219] |
| palm_oil_usd | 8 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1027 [0.0717, 0.1268] |
| palm_oil_usd | 8 | m2_brent | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1003 [0.0695, 0.1245] |
| palm_oil_usd | 8 | m2_corn | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1016 [0.0699, 0.1254] |
| palm_oil_usd | 8 | m2_inr_usd | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1042 [0.0753, 0.1276] |
| palm_oil_usd | 8 | m2_nino34 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0979 [0.0679, 0.1208] |
| palm_oil_usd | 8 | m2_soybeans | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0997 [0.0684, 0.1228] |
| palm_oil_usd | 8 | m2_usd_index | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1015 [0.0733, 0.1230] |
| palm_oil_usd | 8 | m2_usdmyr_bnm | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0999 [0.0742, 0.1196] |
| palm_oil_usd | 13 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1438 [0.1212, 0.1652] |
| palm_oil_usd | 13 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1465 [0.1173, 0.1739] |
| palm_oil_usd | 13 | m2_brent | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1407 [0.1120, 0.1644] |
| palm_oil_usd | 13 | m2_corn | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1452 [0.1128, 0.1741] |
| palm_oil_usd | 13 | m2_inr_usd | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1524 [0.1227, 0.1816] |
| palm_oil_usd | 13 | m2_nino34 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1402 [0.1093, 0.1669] |
| palm_oil_usd | 13 | m2_soybeans | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1433 [0.1102, 0.1724] |
| palm_oil_usd | 13 | m2_usd_index | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1463 [0.1174, 0.1724] |
| palm_oil_usd | 13 | m2_usdmyr_bnm | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1464 [0.1216, 0.1694] |
| soybean_oil | 1 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0222 [0.0105, 0.0293] |
| soybean_oil | 1 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0220 [0.0101, 0.0296] |
| soybean_oil | 1 | m2_brent | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0221 [0.0104, 0.0294] |
| soybean_oil | 1 | m2_corn | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0222 [0.0104, 0.0292] |
| soybean_oil | 1 | m2_inr_usd | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0231 [0.0116, 0.0307] |
| soybean_oil | 1 | m2_nino34 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0239 [0.0114, 0.0331] |
| soybean_oil | 1 | m2_soybeans | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0219 [0.0105, 0.0285] |
| soybean_oil | 1 | m2_usd_index | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0226 [0.0121, 0.0292] |
| soybean_oil | 1 | m2_usdmyr_bnm | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0241 [0.0117, 0.0326] |
| soybean_oil | 2 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0347 [0.0219, 0.0407] |
| soybean_oil | 2 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0346 [0.0214, 0.0420] |
| soybean_oil | 2 | m2_brent | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0343 [0.0215, 0.0409] |
| soybean_oil | 2 | m2_corn | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0339 [0.0206, 0.0413] |
| soybean_oil | 2 | m2_inr_usd | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0336 [0.0192, 0.0420] |
| soybean_oil | 2 | m2_nino34 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0346 [0.0199, 0.0445] |
| soybean_oil | 2 | m2_soybeans | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0332 [0.0201, 0.0406] |
| soybean_oil | 2 | m2_usd_index | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0322 [0.0191, 0.0402] |
| soybean_oil | 2 | m2_usdmyr_bnm | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0339 [0.0190, 0.0438] |
| soybean_oil | 4 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0495 [0.0326, 0.0616] |
| soybean_oil | 4 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0503 [0.0314, 0.0651] |
| soybean_oil | 4 | m2_brent | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0501 [0.0319, 0.0642] |
| soybean_oil | 4 | m2_corn | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0494 [0.0303, 0.0645] |
| soybean_oil | 4 | m2_inr_usd | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0498 [0.0307, 0.0646] |
| soybean_oil | 4 | m2_nino34 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0501 [0.0301, 0.0673] |
| soybean_oil | 4 | m2_soybeans | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0485 [0.0300, 0.0630] |
| soybean_oil | 4 | m2_usd_index | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0481 [0.0302, 0.0633] |
| soybean_oil | 4 | m2_usdmyr_bnm | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0491 [0.0301, 0.0658] |
| soybean_oil | 8 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0897 [0.0617, 0.0969] |
| soybean_oil | 8 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0882 [0.0595, 0.0941] |
| soybean_oil | 8 | m2_brent | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0883 [0.0600, 0.0940] |
| soybean_oil | 8 | m2_corn | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0867 [0.0582, 0.0934] |
| soybean_oil | 8 | m2_inr_usd | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0884 [0.0592, 0.0947] |
| soybean_oil | 8 | m2_nino34 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0863 [0.0577, 0.0926] |
| soybean_oil | 8 | m2_soybeans | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0857 [0.0572, 0.0915] |
| soybean_oil | 8 | m2_usd_index | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0861 [0.0573, 0.0920] |
| soybean_oil | 8 | m2_usdmyr_bnm | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.0885 [0.0588, 0.0948] |
| soybean_oil | 13 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1476 [0.0903, 0.1877] |
| soybean_oil | 13 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1522 [0.0930, 0.1878] |
| soybean_oil | 13 | m2_brent | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1521 [0.0923, 0.1902] |
| soybean_oil | 13 | m2_corn | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1485 [0.0914, 0.1820] |
| soybean_oil | 13 | m2_inr_usd | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1537 [0.0921, 0.1937] |
| soybean_oil | 13 | m2_nino34 | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1488 [0.0900, 0.1814] |
| soybean_oil | 13 | m2_soybeans | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1484 [0.0904, 0.1840] |
| soybean_oil | 13 | m2_usd_index | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1489 [0.0882, 0.1890] |
| soybean_oil | 13 | m2_usdmyr_bnm | volatile 2020-22 | 2020-01-24 to 2020-12-25 | 13 | 0.1533 [0.0911, 0.1961] |

