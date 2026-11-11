# Evaluation: shortlist_bps

This report covers all origins after the warm-up.

Models: m0_random_walk, m1_chronos2, m2_chronos2_shortlist, m3_driver, m4_bps, m5_linear_pool. Horizons (weeks): 1, 2, 4, 8, 13. Scored origins 2017-12-29 to 2026-09-25.

Target: h-week log return. CRPS is twice the mean pinball loss over 99 quantiles (lower is better). Coverage is the share of outcomes inside the central interval (nominal 0.80 / 0.90). PIT tails are the shares of outcomes in the bottom and top decile of the forecast (nominal 0.10 each).

Every number is shown as `value [95% CI]`: a moving-block bootstrap over origins (block 4 origins, 5000 resamples, seed 20261016), which keeps the serial dependence between neighbouring origins. `all` averages the series at each origin and resamples them together. Fewer than 8 origins give no interval.

## Headline: h = 4 weeks

Per-model CIs say how precisely each score is known. To compare two models use the paired differences below: they share origins, so they are much tighter than the overlap of two separate intervals suggests.

| model | palm_oil_usd CRPS | palm_oil_usd cover 90% | soybean_oil CRPS | soybean_oil cover 90% | all CRPS | all cover 90% |
|---|---|---|---|---|---|---|
| m0_random_walk | 0.0464 [0.0379, 0.0577] | 0.90 [0.83, 0.96] | 0.0448 [0.0376, 0.0534] | 0.85 [0.77, 0.91] | 0.0456 [0.0390, 0.0539] | 0.87 [0.81, 0.92] |
| m1_chronos2 | 0.0449 [0.0363, 0.0565] | 0.84 [0.76, 0.91] | 0.0443 [0.0369, 0.0530] | 0.80 [0.71, 0.87] | 0.0446 [0.0376, 0.0533] | 0.82 [0.75, 0.88] |
| m2_chronos2_shortlist | 0.0451 [0.0366, 0.0566] | 0.87 [0.79, 0.93] | 0.0451 [0.0372, 0.0542] | 0.83 [0.75, 0.90] | 0.0451 [0.0380, 0.0539] | 0.85 [0.79, 0.90] |
| m3_driver | 0.0474 [0.0388, 0.0585] | 0.87 [0.79, 0.93] | 0.0452 [0.0379, 0.0535] | 0.86 [0.79, 0.92] | 0.0463 [0.0395, 0.0544] | 0.87 [0.80, 0.92] |
| m4_bps | 0.0468 [0.0385, 0.0584] | 0.91 [0.83, 0.97] | 0.0445 [0.0375, 0.0526] | 0.86 [0.78, 0.92] | 0.0457 [0.0389, 0.0540] | 0.89 [0.82, 0.94] |
| m5_linear_pool | 0.0453 [0.0367, 0.0567] | 0.86 [0.78, 0.92] | 0.0442 [0.0368, 0.0526] | 0.82 [0.73, 0.89] | 0.0447 [0.0378, 0.0533] | 0.84 [0.76, 0.90] |

## Chronos-2's rank

Rank of m1_chronos2 (Chronos-2 on the target alone, zero-shot) by mean CRPS, out of the number of models scored at that series and horizon (1 = lowest CRPS). A rank orders the means only; whether a gap is larger than chance is in the paired column of the model ranking below.

| series_id | h = 1 | h = 2 | h = 4 | h = 8 | h = 13 |
|---|---|---|---|---|---|
| palm_oil_usd | 2 of 6 | 1 of 6 | 1 of 6 | 4 of 6 | 3 of 6 |
| soybean_oil | 4 of 6 | 5 of 6 | 2 of 6 | 1 of 6 | 2 of 6 |
| all | 1 of 6 | 2 of 6 | 1 of 6 | 2 of 6 | 2 of 6 |

## Forecast figures

Each figure shows forecasts of the h-week log return, log P(t+h) - log P(t), by forecast origin t: the median line, the 80% and 90% bands, and the realised return as dots. The bands join forecasts made 4 weeks apart. A return of 0.10 is about a 10% price change. The figures show returns only, not prices.

![Chronos-2 zero-shot (no drivers), palm oil, 1-week forecasts](figures/shortlist_bps/m1_chronos2_palm_oil_usd_h1.png)

![Chronos-2 zero-shot (no drivers), palm oil, 4-week forecasts](figures/shortlist_bps/m1_chronos2_palm_oil_usd_h4.png)

![Chronos-2 zero-shot (no drivers), palm oil, 13-week forecasts](figures/shortlist_bps/m1_chronos2_palm_oil_usd_h13.png)

![m1_chronos2, m2_chronos2_shortlist, m4_bps, palm oil, 4-week forecasts](figures/shortlist_bps/compare_palm_oil_usd_h4.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 1-week forecasts](figures/shortlist_bps/m1_chronos2_soybean_oil_h1.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 4-week forecasts](figures/shortlist_bps/m1_chronos2_soybean_oil_h4.png)

![Chronos-2 zero-shot (no drivers), soybean oil, 13-week forecasts](figures/shortlist_bps/m1_chronos2_soybean_oil_h13.png)

![m1_chronos2, m2_chronos2_shortlist, m4_bps, soybean oil, 4-week forecasts](figures/shortlist_bps/compare_soybean_oil_h4.png)

## Model ranking

Per series and horizon, models sorted by mean CRPS (rank 1 = lowest). `CRPS gain vs m1_chronos2` is the paired difference against m1_chronos2 on the origins scored for both, (m1_chronos2 CRPS - model CRPS) / m1_chronos2 mean CRPS: positive = lower CRPS than m1_chronos2. `better` / `worse` mean the 95% CI excludes 0; otherwise there is no detectable difference at this power. Each verdict is a separate comparison, not adjusted for the 75 comparisons in this table, so about 5% of them (about 4) may read better or worse by chance alone.

| series_id | horizon | rank | model | n | CRPS [95% CI] | CRPS gain vs m1_chronos2 [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 1 | m2_chronos2_shortlist | 115 | 0.0232 [0.0183, 0.0292] | +0.5% [-4.2%, +4.3%] | no detectable difference |
| palm_oil_usd | 1 | 2 | m1_chronos2 | 115 | 0.0233 [0.0182, 0.0292] |  | reference |
| palm_oil_usd | 1 | 3 | m5_linear_pool | 115 | 0.0235 [0.0185, 0.0294] | -0.9% [-2.3%, +0.6%] | no detectable difference |
| palm_oil_usd | 1 | 4 | m0_random_walk | 115 | 0.0237 [0.0185, 0.0298] | -1.4% [-5.2%, +2.4%] | no detectable difference |
| palm_oil_usd | 1 | 5 | m4_bps | 115 | 0.0238 [0.0190, 0.0294] | -2.1% [-5.0%, +0.9%] | no detectable difference |
| palm_oil_usd | 1 | 6 | m3_driver | 115 | 0.0240 [0.0190, 0.0302] | -3.0% [-7.8%, +1.8%] | no detectable difference |
| palm_oil_usd | 2 | 1 | m1_chronos2 | 115 | 0.0333 [0.0269, 0.0416] |  | reference |
| palm_oil_usd | 2 | 2 | m5_linear_pool | 115 | 0.0334 [0.0271, 0.0418] | -0.3% [-0.8%, +0.1%] | no detectable difference |
| palm_oil_usd | 2 | 3 | m2_chronos2_shortlist | 115 | 0.0335 [0.0271, 0.0421] | -0.6% [-4.6%, +2.4%] | no detectable difference |
| palm_oil_usd | 2 | 4 | m0_random_walk | 115 | 0.0343 [0.0277, 0.0430] | -3.2% [-6.8%, +0.4%] | no detectable difference |
| palm_oil_usd | 2 | 5 | m3_driver | 115 | 0.0345 [0.0285, 0.0427] | -3.7% [-7.9%, +0.3%] | no detectable difference |
| palm_oil_usd | 2 | 6 | m4_bps | 115 | 0.0347 [0.0286, 0.0428] | -4.2% [-7.6%, -0.6%] | worse |
| palm_oil_usd | 4 | 1 | m1_chronos2 | 115 | 0.0449 [0.0363, 0.0565] |  | reference |
| palm_oil_usd | 4 | 2 | m2_chronos2_shortlist | 115 | 0.0451 [0.0366, 0.0566] | -0.5% [-4.4%, +2.6%] | no detectable difference |
| palm_oil_usd | 4 | 3 | m5_linear_pool | 115 | 0.0453 [0.0367, 0.0567] | -0.9% [-1.7%, +0.1%] | no detectable difference |
| palm_oil_usd | 4 | 4 | m0_random_walk | 115 | 0.0464 [0.0379, 0.0577] | -3.5% [-6.4%, -0.2%] | worse |
| palm_oil_usd | 4 | 5 | m4_bps | 115 | 0.0468 [0.0385, 0.0584] | -4.4% [-7.1%, -1.3%] | worse |
| palm_oil_usd | 4 | 6 | m3_driver | 115 | 0.0474 [0.0388, 0.0585] | -5.6% [-8.7%, -1.8%] | worse |
| palm_oil_usd | 8 | 1 | m2_chronos2_shortlist | 114 | 0.0701 [0.0564, 0.0889] | +0.2% [-3.0%, +3.6%] | no detectable difference |
| palm_oil_usd | 8 | 2 | m5_linear_pool | 114 | 0.0701 [0.0561, 0.0898] | +0.1% [-1.2%, +1.3%] | no detectable difference |
| palm_oil_usd | 8 | 3 | m0_random_walk | 114 | 0.0702 [0.0568, 0.0888] | +0.1% [-2.8%, +3.4%] | no detectable difference |
| palm_oil_usd | 8 | 4 | m1_chronos2 | 114 | 0.0702 [0.0563, 0.0896] |  | reference |
| palm_oil_usd | 8 | 5 | m3_driver | 114 | 0.0721 [0.0576, 0.0922] | -2.7% [-6.9%, +1.7%] | no detectable difference |
| palm_oil_usd | 8 | 6 | m4_bps | 114 | 0.0722 [0.0581, 0.0920] | -2.8% [-7.3%, +2.1%] | no detectable difference |
| palm_oil_usd | 13 | 1 | m5_linear_pool | 112 | 0.0886 [0.0709, 0.1137] | +3.3% [-1.3%, +9.2%] | no detectable difference |
| palm_oil_usd | 13 | 2 | m4_bps | 112 | 0.0912 [0.0717, 0.1198] | +0.5% [-7.6%, +9.2%] | no detectable difference |
| palm_oil_usd | 13 | 3 | m1_chronos2 | 112 | 0.0916 [0.0734, 0.1178] |  | reference |
| palm_oil_usd | 13 | 4 | m0_random_walk | 112 | 0.0919 [0.0730, 0.1193] | -0.3% [-5.0%, +4.8%] | no detectable difference |
| palm_oil_usd | 13 | 5 | m2_chronos2_shortlist | 112 | 0.0920 [0.0741, 0.1177] | -0.4% [-4.4%, +3.7%] | no detectable difference |
| palm_oil_usd | 13 | 6 | m3_driver | 112 | 0.0926 [0.0743, 0.1172] | -1.0% [-9.8%, +9.1%] | no detectable difference |
| soybean_oil | 1 | 1 | m0_random_walk | 115 | 0.0203 [0.0174, 0.0241] | +1.0% [-6.5%, +7.8%] | no detectable difference |
| soybean_oil | 1 | 2 | m4_bps | 115 | 0.0203 [0.0176, 0.0237] | +0.9% [-3.8%, +5.7%] | no detectable difference |
| soybean_oil | 1 | 3 | m5_linear_pool | 115 | 0.0203 [0.0176, 0.0239] | +0.7% [-1.3%, +3.0%] | no detectable difference |
| soybean_oil | 1 | 4 | m1_chronos2 | 115 | 0.0205 [0.0176, 0.0241] |  | reference |
| soybean_oil | 1 | 5 | m3_driver | 115 | 0.0206 [0.0178, 0.0242] | -0.7% [-8.1%, +6.8%] | no detectable difference |
| soybean_oil | 1 | 6 | m2_chronos2_shortlist | 115 | 0.0213 [0.0182, 0.0253] | -3.8% [-10.1%, +2.1%] | no detectable difference |
| soybean_oil | 2 | 1 | m0_random_walk | 115 | 0.0310 [0.0259, 0.0374] | +1.4% [-2.8%, +6.4%] | no detectable difference |
| soybean_oil | 2 | 2 | m5_linear_pool | 115 | 0.0312 [0.0260, 0.0380] | +0.7% [-1.8%, +3.4%] | no detectable difference |
| soybean_oil | 2 | 3 | m3_driver | 115 | 0.0312 [0.0262, 0.0377] | +0.6% [-4.7%, +6.6%] | no detectable difference |
| soybean_oil | 2 | 4 | m4_bps | 115 | 0.0314 [0.0262, 0.0380] | +0.2% [-4.7%, +5.8%] | no detectable difference |
| soybean_oil | 2 | 5 | m1_chronos2 | 115 | 0.0314 [0.0260, 0.0384] |  | reference |
| soybean_oil | 2 | 6 | m2_chronos2_shortlist | 115 | 0.0322 [0.0262, 0.0397] | -2.5% [-6.7%, +1.5%] | no detectable difference |
| soybean_oil | 4 | 1 | m5_linear_pool | 115 | 0.0442 [0.0368, 0.0526] | +0.3% [-0.4%, +1.3%] | no detectable difference |
| soybean_oil | 4 | 2 | m1_chronos2 | 115 | 0.0443 [0.0369, 0.0530] |  | reference |
| soybean_oil | 4 | 3 | m4_bps | 115 | 0.0445 [0.0375, 0.0526] | -0.4% [-3.4%, +3.2%] | no detectable difference |
| soybean_oil | 4 | 4 | m0_random_walk | 115 | 0.0448 [0.0376, 0.0534] | -1.1% [-6.3%, +4.2%] | no detectable difference |
| soybean_oil | 4 | 5 | m2_chronos2_shortlist | 115 | 0.0451 [0.0372, 0.0542] | -1.8% [-5.5%, +1.9%] | no detectable difference |
| soybean_oil | 4 | 6 | m3_driver | 115 | 0.0452 [0.0379, 0.0535] | -1.9% [-7.3%, +4.2%] | no detectable difference |
| soybean_oil | 8 | 1 | m1_chronos2 | 114 | 0.0689 [0.0561, 0.0843] |  | reference |
| soybean_oil | 8 | 2 | m5_linear_pool | 114 | 0.0689 [0.0562, 0.0844] | -0.1% [-0.4%, +0.2%] | no detectable difference |
| soybean_oil | 8 | 3 | m4_bps | 114 | 0.0698 [0.0575, 0.0847] | -1.4% [-5.3%, +3.6%] | no detectable difference |
| soybean_oil | 8 | 4 | m2_chronos2_shortlist | 114 | 0.0700 [0.0563, 0.0872] | -1.6% [-6.2%, +2.7%] | no detectable difference |
| soybean_oil | 8 | 5 | m0_random_walk | 114 | 0.0707 [0.0567, 0.0889] | -2.7% [-10.5%, +3.8%] | no detectable difference |
| soybean_oil | 8 | 6 | m3_driver | 114 | 0.0711 [0.0578, 0.0873] | -3.2% [-10.1%, +5.3%] | no detectable difference |
| soybean_oil | 13 | 1 | m5_linear_pool | 112 | 0.0932 [0.0736, 0.1201] | +0.2% [-3.8%, +4.0%] | no detectable difference |
| soybean_oil | 13 | 2 | m1_chronos2 | 112 | 0.0934 [0.0732, 0.1197] |  | reference |
| soybean_oil | 13 | 3 | m2_chronos2_shortlist | 112 | 0.0946 [0.0737, 0.1232] | -1.3% [-5.5%, +2.4%] | no detectable difference |
| soybean_oil | 13 | 4 | m0_random_walk | 112 | 0.0956 [0.0746, 0.1242] | -2.4% [-9.6%, +4.7%] | no detectable difference |
| soybean_oil | 13 | 5 | m4_bps | 112 | 0.0965 [0.0771, 0.1227] | -3.4% [-10.3%, +4.0%] | no detectable difference |
| soybean_oil | 13 | 6 | m3_driver | 112 | 0.0981 [0.0787, 0.1260] | -5.0% [-17.3%, +6.4%] | no detectable difference |
| all | 1 | 1 | m1_chronos2 | 115 | 0.0219 [0.0184, 0.0263] |  | reference |
| all | 1 | 2 | m5_linear_pool | 115 | 0.0219 [0.0185, 0.0262] | -0.2% [-1.4%, +1.3%] | no detectable difference |
| all | 1 | 3 | m0_random_walk | 115 | 0.0220 [0.0184, 0.0264] | -0.3% [-4.1%, +3.5%] | no detectable difference |
| all | 1 | 4 | m4_bps | 115 | 0.0221 [0.0187, 0.0261] | -0.7% [-3.3%, +2.2%] | no detectable difference |
| all | 1 | 5 | m2_chronos2_shortlist | 115 | 0.0222 [0.0186, 0.0268] | -1.5% [-5.7%, +2.2%] | no detectable difference |
| all | 1 | 6 | m3_driver | 115 | 0.0223 [0.0188, 0.0266] | -1.9% [-6.4%, +2.7%] | no detectable difference |
| all | 2 | 1 | m5_linear_pool | 115 | 0.0323 [0.0272, 0.0389] | +0.2% [-1.1%, +1.5%] | no detectable difference |
| all | 2 | 2 | m1_chronos2 | 115 | 0.0323 [0.0272, 0.0391] |  | reference |
| all | 2 | 3 | m0_random_walk | 115 | 0.0326 [0.0277, 0.0394] | -0.9% [-3.6%, +2.0%] | no detectable difference |
| all | 2 | 4 | m2_chronos2_shortlist | 115 | 0.0328 [0.0274, 0.0401] | -1.6% [-4.6%, +1.0%] | no detectable difference |
| all | 2 | 5 | m3_driver | 115 | 0.0329 [0.0280, 0.0393] | -1.6% [-5.1%, +2.3%] | no detectable difference |
| all | 2 | 6 | m4_bps | 115 | 0.0330 [0.0281, 0.0396] | -2.1% [-5.3%, +1.7%] | no detectable difference |
| all | 4 | 1 | m1_chronos2 | 115 | 0.0446 [0.0376, 0.0533] |  | reference |
| all | 4 | 2 | m5_linear_pool | 115 | 0.0447 [0.0378, 0.0533] | -0.3% [-0.9%, +0.5%] | no detectable difference |
| all | 4 | 3 | m2_chronos2_shortlist | 115 | 0.0451 [0.0380, 0.0539] | -1.2% [-4.1%, +1.3%] | no detectable difference |
| all | 4 | 4 | m0_random_walk | 115 | 0.0456 [0.0390, 0.0539] | -2.3% [-5.2%, +1.0%] | no detectable difference |
| all | 4 | 5 | m4_bps | 115 | 0.0457 [0.0389, 0.0540] | -2.4% [-4.8%, +0.5%] | no detectable difference |
| all | 4 | 6 | m3_driver | 115 | 0.0463 [0.0395, 0.0544] | -3.7% [-6.9%, +0.3%] | no detectable difference |
| all | 8 | 1 | m5_linear_pool | 114 | 0.0695 [0.0585, 0.0835] | 0.0% [-0.7%, +0.7%] | no detectable difference |
| all | 8 | 2 | m1_chronos2 | 114 | 0.0695 [0.0586, 0.0834] |  | reference |
| all | 8 | 3 | m2_chronos2_shortlist | 114 | 0.0700 [0.0589, 0.0840] | -0.7% [-4.0%, +2.3%] | no detectable difference |
| all | 8 | 4 | m0_random_walk | 114 | 0.0704 [0.0597, 0.0843] | -1.3% [-5.2%, +2.8%] | no detectable difference |
| all | 8 | 5 | m4_bps | 114 | 0.0710 [0.0604, 0.0845] | -2.1% [-5.3%, +1.8%] | no detectable difference |
| all | 8 | 6 | m3_driver | 114 | 0.0716 [0.0603, 0.0855] | -2.9% [-7.2%, +2.0%] | no detectable difference |
| all | 13 | 1 | m5_linear_pool | 112 | 0.0909 [0.0762, 0.1100] | +1.8% [-1.5%, +5.7%] | no detectable difference |
| all | 13 | 2 | m1_chronos2 | 112 | 0.0925 [0.0774, 0.1123] |  | reference |
| all | 13 | 3 | m2_chronos2_shortlist | 112 | 0.0933 [0.0780, 0.1130] | -0.8% [-4.0%, +2.2%] | no detectable difference |
| all | 13 | 4 | m0_random_walk | 112 | 0.0937 [0.0787, 0.1138] | -1.3% [-5.8%, +3.4%] | no detectable difference |
| all | 13 | 5 | m4_bps | 112 | 0.0939 [0.0790, 0.1138] | -1.5% [-7.6%, +5.4%] | no detectable difference |
| all | 13 | 6 | m3_driver | 112 | 0.0953 [0.0807, 0.1140] | -3.0% [-11.4%, +6.0%] | no detectable difference |

## Scores

| series_id | horizon | model | n | CRPS | cover 80% | cover 90% | PIT bottom 10% | PIT top 10% |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | 115 | 0.0237 [0.0185, 0.0298] | 0.75 [0.63, 0.85] | 0.85 [0.75, 0.93] | 0.10 [0.04, 0.17] | 0.16 [0.08, 0.23] |
| palm_oil_usd | 1 | m1_chronos2 | 115 | 0.0233 [0.0182, 0.0292] | 0.77 [0.66, 0.86] | 0.86 [0.78, 0.94] | 0.10 [0.05, 0.16] | 0.13 [0.07, 0.21] |
| palm_oil_usd | 1 | m2_chronos2_shortlist | 115 | 0.0232 [0.0183, 0.0292] | 0.77 [0.67, 0.87] | 0.87 [0.80, 0.94] | 0.08 [0.03, 0.12] | 0.15 [0.08, 0.23] |
| palm_oil_usd | 1 | m3_driver | 115 | 0.0240 [0.0190, 0.0302] | 0.78 [0.67, 0.88] | 0.86 [0.76, 0.94] | 0.08 [0.03, 0.14] | 0.14 [0.07, 0.21] |
| palm_oil_usd | 1 | m4_bps | 115 | 0.0238 [0.0190, 0.0294] | 0.84 [0.75, 0.93] | 0.91 [0.84, 0.97] | 0.07 [0.03, 0.11] | 0.09 [0.03, 0.16] |
| palm_oil_usd | 1 | m5_linear_pool | 115 | 0.0235 [0.0185, 0.0294] | 0.77 [0.68, 0.87] | 0.88 [0.79, 0.94] | 0.09 [0.03, 0.14] | 0.14 [0.07, 0.22] |
| palm_oil_usd | 2 | m0_random_walk | 115 | 0.0343 [0.0277, 0.0430] | 0.76 [0.66, 0.83] | 0.83 [0.75, 0.90] | 0.09 [0.03, 0.15] | 0.16 [0.10, 0.23] |
| palm_oil_usd | 2 | m1_chronos2 | 115 | 0.0333 [0.0269, 0.0416] | 0.74 [0.64, 0.83] | 0.84 [0.77, 0.90] | 0.10 [0.04, 0.14] | 0.17 [0.10, 0.25] |
| palm_oil_usd | 2 | m2_chronos2_shortlist | 115 | 0.0335 [0.0271, 0.0421] | 0.76 [0.65, 0.84] | 0.85 [0.77, 0.91] | 0.08 [0.03, 0.13] | 0.17 [0.09, 0.26] |
| palm_oil_usd | 2 | m3_driver | 115 | 0.0345 [0.0285, 0.0427] | 0.82 [0.73, 0.89] | 0.89 [0.83, 0.94] | 0.06 [0.03, 0.11] | 0.12 [0.06, 0.19] |
| palm_oil_usd | 2 | m4_bps | 115 | 0.0347 [0.0286, 0.0428] | 0.83 [0.73, 0.90] | 0.91 [0.85, 0.97] | 0.08 [0.03, 0.14] | 0.10 [0.04, 0.17] |
| palm_oil_usd | 2 | m5_linear_pool | 115 | 0.0334 [0.0271, 0.0418] | 0.73 [0.63, 0.83] | 0.86 [0.79, 0.92] | 0.10 [0.05, 0.16] | 0.17 [0.10, 0.25] |
| palm_oil_usd | 4 | m0_random_walk | 115 | 0.0464 [0.0379, 0.0577] | 0.79 [0.70, 0.87] | 0.90 [0.83, 0.96] | 0.09 [0.03, 0.15] | 0.12 [0.07, 0.19] |
| palm_oil_usd | 4 | m1_chronos2 | 115 | 0.0449 [0.0363, 0.0565] | 0.77 [0.69, 0.84] | 0.84 [0.76, 0.91] | 0.09 [0.04, 0.14] | 0.14 [0.08, 0.21] |
| palm_oil_usd | 4 | m2_chronos2_shortlist | 115 | 0.0451 [0.0366, 0.0566] | 0.77 [0.68, 0.83] | 0.87 [0.79, 0.93] | 0.08 [0.03, 0.13] | 0.16 [0.09, 0.24] |
| palm_oil_usd | 4 | m3_driver | 115 | 0.0474 [0.0388, 0.0585] | 0.83 [0.74, 0.90] | 0.87 [0.79, 0.93] | 0.07 [0.03, 0.12] | 0.10 [0.05, 0.17] |
| palm_oil_usd | 4 | m4_bps | 115 | 0.0468 [0.0385, 0.0584] | 0.83 [0.75, 0.90] | 0.91 [0.83, 0.97] | 0.08 [0.03, 0.13] | 0.09 [0.03, 0.16] |
| palm_oil_usd | 4 | m5_linear_pool | 115 | 0.0453 [0.0367, 0.0567] | 0.78 [0.70, 0.85] | 0.86 [0.78, 0.92] | 0.08 [0.03, 0.13] | 0.14 [0.08, 0.21] |
| palm_oil_usd | 8 | m0_random_walk | 114 | 0.0702 [0.0568, 0.0888] | 0.81 [0.71, 0.88] | 0.89 [0.81, 0.95] | 0.08 [0.03, 0.14] | 0.11 [0.05, 0.19] |
| palm_oil_usd | 8 | m1_chronos2 | 114 | 0.0702 [0.0563, 0.0896] | 0.73 [0.62, 0.81] | 0.82 [0.74, 0.89] | 0.11 [0.05, 0.18] | 0.16 [0.09, 0.25] |
| palm_oil_usd | 8 | m2_chronos2_shortlist | 114 | 0.0701 [0.0564, 0.0889] | 0.75 [0.66, 0.83] | 0.88 [0.80, 0.94] | 0.11 [0.04, 0.18] | 0.14 [0.08, 0.22] |
| palm_oil_usd | 8 | m3_driver | 114 | 0.0721 [0.0576, 0.0922] | 0.83 [0.74, 0.91] | 0.89 [0.81, 0.95] | 0.06 [0.02, 0.12] | 0.11 [0.04, 0.18] |
| palm_oil_usd | 8 | m4_bps | 114 | 0.0722 [0.0581, 0.0920] | 0.84 [0.75, 0.91] | 0.93 [0.86, 0.98] | 0.08 [0.03, 0.14] | 0.08 [0.03, 0.15] |
| palm_oil_usd | 8 | m5_linear_pool | 114 | 0.0701 [0.0561, 0.0898] | 0.78 [0.69, 0.86] | 0.88 [0.80, 0.95] | 0.08 [0.03, 0.14] | 0.14 [0.08, 0.22] |
| palm_oil_usd | 13 | m0_random_walk | 112 | 0.0919 [0.0730, 0.1193] | 0.79 [0.68, 0.88] | 0.92 [0.85, 0.97] | 0.08 [0.02, 0.16] | 0.12 [0.05, 0.22] |
| palm_oil_usd | 13 | m1_chronos2 | 112 | 0.0916 [0.0734, 0.1178] | 0.75 [0.64, 0.85] | 0.87 [0.79, 0.94] | 0.07 [0.02, 0.15] | 0.18 [0.10, 0.28] |
| palm_oil_usd | 13 | m2_chronos2_shortlist | 112 | 0.0920 [0.0741, 0.1177] | 0.77 [0.66, 0.86] | 0.87 [0.79, 0.94] | 0.07 [0.02, 0.15] | 0.16 [0.08, 0.26] |
| palm_oil_usd | 13 | m3_driver | 112 | 0.0926 [0.0743, 0.1172] | 0.81 [0.71, 0.90] | 0.91 [0.84, 0.96] | 0.04 [0.00, 0.11] | 0.14 [0.06, 0.24] |
| palm_oil_usd | 13 | m4_bps | 112 | 0.0912 [0.0717, 0.1198] | 0.86 [0.76, 0.94] | 0.91 [0.82, 0.98] | 0.07 [0.02, 0.15] | 0.07 [0.02, 0.15] |
| palm_oil_usd | 13 | m5_linear_pool | 112 | 0.0886 [0.0709, 0.1137] | 0.84 [0.74, 0.92] | 0.91 [0.84, 0.97] | 0.06 [0.01, 0.13] | 0.10 [0.04, 0.18] |
| soybean_oil | 1 | m0_random_walk | 115 | 0.0203 [0.0174, 0.0241] | 0.78 [0.69, 0.86] | 0.88 [0.82, 0.93] | 0.10 [0.05, 0.17] | 0.11 [0.06, 0.18] |
| soybean_oil | 1 | m1_chronos2 | 115 | 0.0205 [0.0176, 0.0241] | 0.79 [0.70, 0.86] | 0.88 [0.82, 0.93] | 0.10 [0.04, 0.16] | 0.11 [0.06, 0.17] |
| soybean_oil | 1 | m2_chronos2_shortlist | 115 | 0.0213 [0.0182, 0.0253] | 0.76 [0.66, 0.83] | 0.89 [0.83, 0.94] | 0.10 [0.04, 0.16] | 0.15 [0.09, 0.22] |
| soybean_oil | 1 | m3_driver | 115 | 0.0206 [0.0178, 0.0242] | 0.78 [0.68, 0.87] | 0.88 [0.82, 0.93] | 0.09 [0.04, 0.14] | 0.13 [0.07, 0.21] |
| soybean_oil | 1 | m4_bps | 115 | 0.0203 [0.0176, 0.0237] | 0.79 [0.70, 0.86] | 0.91 [0.87, 0.96] | 0.09 [0.04, 0.15] | 0.12 [0.07, 0.18] |
| soybean_oil | 1 | m5_linear_pool | 115 | 0.0203 [0.0176, 0.0239] | 0.82 [0.74, 0.89] | 0.91 [0.86, 0.95] | 0.08 [0.03, 0.12] | 0.10 [0.05, 0.17] |
| soybean_oil | 2 | m0_random_walk | 115 | 0.0310 [0.0259, 0.0374] | 0.77 [0.67, 0.84] | 0.88 [0.81, 0.94] | 0.09 [0.03, 0.14] | 0.15 [0.08, 0.23] |
| soybean_oil | 2 | m1_chronos2 | 115 | 0.0314 [0.0260, 0.0384] | 0.76 [0.68, 0.82] | 0.86 [0.79, 0.91] | 0.08 [0.03, 0.12] | 0.17 [0.10, 0.24] |
| soybean_oil | 2 | m2_chronos2_shortlist | 115 | 0.0322 [0.0262, 0.0397] | 0.74 [0.64, 0.82] | 0.86 [0.79, 0.92] | 0.10 [0.04, 0.17] | 0.17 [0.10, 0.25] |
| soybean_oil | 2 | m3_driver | 115 | 0.0312 [0.0262, 0.0377] | 0.81 [0.72, 0.89] | 0.88 [0.81, 0.93] | 0.07 [0.03, 0.12] | 0.12 [0.06, 0.20] |
| soybean_oil | 2 | m4_bps | 115 | 0.0314 [0.0262, 0.0380] | 0.83 [0.76, 0.90] | 0.90 [0.84, 0.96] | 0.06 [0.03, 0.10] | 0.10 [0.05, 0.17] |
| soybean_oil | 2 | m5_linear_pool | 115 | 0.0312 [0.0260, 0.0380] | 0.78 [0.70, 0.85] | 0.89 [0.83, 0.94] | 0.07 [0.03, 0.11] | 0.15 [0.09, 0.23] |
| soybean_oil | 4 | m0_random_walk | 115 | 0.0448 [0.0376, 0.0534] | 0.72 [0.63, 0.80] | 0.85 [0.77, 0.91] | 0.12 [0.07, 0.18] | 0.16 [0.09, 0.24] |
| soybean_oil | 4 | m1_chronos2 | 115 | 0.0443 [0.0369, 0.0530] | 0.70 [0.61, 0.78] | 0.80 [0.71, 0.87] | 0.10 [0.05, 0.15] | 0.20 [0.13, 0.30] |
| soybean_oil | 4 | m2_chronos2_shortlist | 115 | 0.0451 [0.0372, 0.0542] | 0.74 [0.65, 0.81] | 0.83 [0.75, 0.90] | 0.10 [0.05, 0.15] | 0.17 [0.10, 0.24] |
| soybean_oil | 4 | m3_driver | 115 | 0.0452 [0.0379, 0.0535] | 0.75 [0.65, 0.83] | 0.86 [0.79, 0.92] | 0.10 [0.05, 0.15] | 0.16 [0.10, 0.23] |
| soybean_oil | 4 | m4_bps | 115 | 0.0445 [0.0375, 0.0526] | 0.77 [0.68, 0.83] | 0.86 [0.78, 0.92] | 0.10 [0.05, 0.15] | 0.14 [0.08, 0.22] |
| soybean_oil | 4 | m5_linear_pool | 115 | 0.0442 [0.0368, 0.0526] | 0.71 [0.63, 0.79] | 0.82 [0.73, 0.89] | 0.10 [0.05, 0.15] | 0.19 [0.12, 0.28] |
| soybean_oil | 8 | m0_random_walk | 114 | 0.0707 [0.0567, 0.0889] | 0.68 [0.54, 0.79] | 0.82 [0.73, 0.90] | 0.11 [0.04, 0.18] | 0.22 [0.11, 0.35] |
| soybean_oil | 8 | m1_chronos2 | 114 | 0.0689 [0.0561, 0.0843] | 0.66 [0.54, 0.75] | 0.75 [0.65, 0.84] | 0.11 [0.04, 0.18] | 0.24 [0.15, 0.35] |
| soybean_oil | 8 | m2_chronos2_shortlist | 114 | 0.0700 [0.0563, 0.0872] | 0.71 [0.60, 0.81] | 0.87 [0.78, 0.94] | 0.07 [0.02, 0.13] | 0.22 [0.13, 0.32] |
| soybean_oil | 8 | m3_driver | 114 | 0.0711 [0.0578, 0.0873] | 0.75 [0.64, 0.84] | 0.84 [0.75, 0.91] | 0.09 [0.04, 0.16] | 0.16 [0.07, 0.27] |
| soybean_oil | 8 | m4_bps | 114 | 0.0698 [0.0575, 0.0847] | 0.75 [0.64, 0.85] | 0.89 [0.80, 0.96] | 0.07 [0.02, 0.13] | 0.18 [0.09, 0.28] |
| soybean_oil | 8 | m5_linear_pool | 114 | 0.0689 [0.0562, 0.0844] | 0.67 [0.55, 0.76] | 0.76 [0.66, 0.85] | 0.10 [0.04, 0.17] | 0.24 [0.15, 0.35] |
| soybean_oil | 13 | m0_random_walk | 112 | 0.0956 [0.0746, 0.1242] | 0.68 [0.54, 0.79] | 0.79 [0.67, 0.88] | 0.15 [0.06, 0.26] | 0.17 [0.08, 0.29] |
| soybean_oil | 13 | m1_chronos2 | 112 | 0.0934 [0.0732, 0.1197] | 0.69 [0.57, 0.79] | 0.79 [0.69, 0.88] | 0.11 [0.04, 0.18] | 0.21 [0.11, 0.33] |
| soybean_oil | 13 | m2_chronos2_shortlist | 112 | 0.0946 [0.0737, 0.1232] | 0.74 [0.62, 0.84] | 0.84 [0.73, 0.93] | 0.06 [0.02, 0.12] | 0.20 [0.10, 0.31] |
| soybean_oil | 13 | m3_driver | 112 | 0.0981 [0.0787, 0.1260] | 0.71 [0.58, 0.82] | 0.82 [0.71, 0.90] | 0.12 [0.04, 0.21] | 0.17 [0.08, 0.29] |
| soybean_oil | 13 | m4_bps | 112 | 0.0965 [0.0771, 0.1227] | 0.79 [0.67, 0.88] | 0.87 [0.77, 0.95] | 0.05 [0.01, 0.12] | 0.16 [0.07, 0.27] |
| soybean_oil | 13 | m5_linear_pool | 112 | 0.0932 [0.0736, 0.1201] | 0.71 [0.58, 0.80] | 0.82 [0.72, 0.90] | 0.11 [0.04, 0.20] | 0.19 [0.10, 0.30] |
| all | 1 | m0_random_walk | 115 | 0.0220 [0.0184, 0.0264] | 0.77 [0.67, 0.85] | 0.87 [0.80, 0.92] | 0.10 [0.05, 0.16] | 0.13 [0.08, 0.19] |
| all | 1 | m1_chronos2 | 115 | 0.0219 [0.0184, 0.0263] | 0.78 [0.70, 0.85] | 0.87 [0.81, 0.92] | 0.10 [0.06, 0.15] | 0.12 [0.07, 0.18] |
| all | 1 | m2_chronos2_shortlist | 115 | 0.0222 [0.0186, 0.0268] | 0.77 [0.68, 0.83] | 0.88 [0.82, 0.93] | 0.09 [0.04, 0.13] | 0.15 [0.10, 0.21] |
| all | 1 | m3_driver | 115 | 0.0223 [0.0188, 0.0266] | 0.78 [0.69, 0.86] | 0.87 [0.80, 0.92] | 0.08 [0.04, 0.13] | 0.13 [0.08, 0.20] |
| all | 1 | m4_bps | 115 | 0.0221 [0.0187, 0.0261] | 0.82 [0.73, 0.89] | 0.91 [0.87, 0.95] | 0.08 [0.04, 0.13] | 0.10 [0.06, 0.16] |
| all | 1 | m5_linear_pool | 115 | 0.0219 [0.0185, 0.0262] | 0.80 [0.72, 0.87] | 0.90 [0.85, 0.93] | 0.08 [0.04, 0.12] | 0.12 [0.07, 0.18] |
| all | 2 | m0_random_walk | 115 | 0.0326 [0.0277, 0.0394] | 0.76 [0.68, 0.82] | 0.86 [0.80, 0.90] | 0.09 [0.05, 0.14] | 0.15 [0.10, 0.22] |
| all | 2 | m1_chronos2 | 115 | 0.0323 [0.0272, 0.0391] | 0.75 [0.68, 0.80] | 0.85 [0.80, 0.90] | 0.09 [0.05, 0.12] | 0.17 [0.11, 0.23] |
| all | 2 | m2_chronos2_shortlist | 115 | 0.0328 [0.0274, 0.0401] | 0.75 [0.66, 0.82] | 0.86 [0.79, 0.90] | 0.09 [0.05, 0.13] | 0.17 [0.10, 0.24] |
| all | 2 | m3_driver | 115 | 0.0329 [0.0280, 0.0393] | 0.81 [0.74, 0.87] | 0.88 [0.83, 0.92] | 0.07 [0.03, 0.11] | 0.12 [0.07, 0.18] |
| all | 2 | m4_bps | 115 | 0.0330 [0.0281, 0.0396] | 0.83 [0.76, 0.88] | 0.91 [0.86, 0.95] | 0.07 [0.04, 0.11] | 0.10 [0.06, 0.15] |
| all | 2 | m5_linear_pool | 115 | 0.0323 [0.0272, 0.0389] | 0.76 [0.68, 0.82] | 0.87 [0.82, 0.91] | 0.09 [0.05, 0.13] | 0.16 [0.10, 0.23] |
| all | 4 | m0_random_walk | 115 | 0.0456 [0.0390, 0.0539] | 0.76 [0.68, 0.82] | 0.87 [0.81, 0.92] | 0.10 [0.07, 0.16] | 0.14 [0.09, 0.20] |
| all | 4 | m1_chronos2 | 115 | 0.0446 [0.0376, 0.0533] | 0.74 [0.67, 0.80] | 0.82 [0.75, 0.88] | 0.09 [0.06, 0.14] | 0.17 [0.11, 0.24] |
| all | 4 | m2_chronos2_shortlist | 115 | 0.0451 [0.0380, 0.0539] | 0.75 [0.68, 0.81] | 0.85 [0.79, 0.90] | 0.09 [0.05, 0.13] | 0.16 [0.10, 0.23] |
| all | 4 | m3_driver | 115 | 0.0463 [0.0395, 0.0544] | 0.79 [0.71, 0.85] | 0.87 [0.80, 0.92] | 0.08 [0.05, 0.13] | 0.13 [0.08, 0.19] |
| all | 4 | m4_bps | 115 | 0.0457 [0.0389, 0.0540] | 0.80 [0.73, 0.86] | 0.89 [0.82, 0.94] | 0.09 [0.05, 0.13] | 0.11 [0.07, 0.17] |
| all | 4 | m5_linear_pool | 115 | 0.0447 [0.0378, 0.0533] | 0.75 [0.67, 0.81] | 0.84 [0.76, 0.90] | 0.09 [0.05, 0.13] | 0.17 [0.11, 0.23] |
| all | 8 | m0_random_walk | 114 | 0.0704 [0.0597, 0.0843] | 0.74 [0.65, 0.82] | 0.86 [0.79, 0.91] | 0.09 [0.04, 0.15] | 0.17 [0.10, 0.25] |
| all | 8 | m1_chronos2 | 114 | 0.0695 [0.0586, 0.0834] | 0.69 [0.60, 0.77] | 0.79 [0.71, 0.86] | 0.11 [0.06, 0.17] | 0.20 [0.13, 0.29] |
| all | 8 | m2_chronos2_shortlist | 114 | 0.0700 [0.0589, 0.0840] | 0.73 [0.64, 0.81] | 0.87 [0.81, 0.93] | 0.09 [0.04, 0.15] | 0.18 [0.11, 0.26] |
| all | 8 | m3_driver | 114 | 0.0716 [0.0603, 0.0855] | 0.79 [0.71, 0.86] | 0.86 [0.80, 0.92] | 0.07 [0.03, 0.14] | 0.13 [0.07, 0.21] |
| all | 8 | m4_bps | 114 | 0.0710 [0.0604, 0.0845] | 0.80 [0.71, 0.87] | 0.91 [0.85, 0.96] | 0.07 [0.03, 0.13] | 0.13 [0.07, 0.20] |
| all | 8 | m5_linear_pool | 114 | 0.0695 [0.0585, 0.0835] | 0.72 [0.63, 0.80] | 0.82 [0.75, 0.89] | 0.09 [0.04, 0.14] | 0.19 [0.12, 0.27] |
| all | 13 | m0_random_walk | 112 | 0.0937 [0.0787, 0.1138] | 0.74 [0.64, 0.82] | 0.85 [0.78, 0.91] | 0.12 [0.05, 0.20] | 0.15 [0.08, 0.23] |
| all | 13 | m1_chronos2 | 112 | 0.0925 [0.0774, 0.1123] | 0.72 [0.62, 0.80] | 0.83 [0.75, 0.90] | 0.09 [0.04, 0.15] | 0.19 [0.11, 0.29] |
| all | 13 | m2_chronos2_shortlist | 112 | 0.0933 [0.0780, 0.1130] | 0.75 [0.66, 0.83] | 0.85 [0.78, 0.92] | 0.07 [0.02, 0.13] | 0.18 [0.11, 0.27] |
| all | 13 | m3_driver | 112 | 0.0953 [0.0807, 0.1140] | 0.76 [0.67, 0.85] | 0.87 [0.80, 0.92] | 0.08 [0.03, 0.15] | 0.16 [0.09, 0.24] |
| all | 13 | m4_bps | 112 | 0.0939 [0.0790, 0.1138] | 0.82 [0.74, 0.89] | 0.89 [0.81, 0.95] | 0.06 [0.02, 0.12] | 0.12 [0.05, 0.20] |
| all | 13 | m5_linear_pool | 112 | 0.0909 [0.0762, 0.1100] | 0.77 [0.68, 0.85] | 0.87 [0.80, 0.92] | 0.08 [0.03, 0.16] | 0.14 [0.08, 0.23] |

## Interval width by horizon

Mean width of the central 80% and 90% forecast intervals, in h-week log-return units (0.10 is roughly a 10% price range), over scored origins, with 95% block-bootstrap CIs. Narrower is better only when coverage (above) stays near the nominal level.

| series_id | model | interval | h = 1 | h = 2 | h = 4 | h = 8 | h = 13 |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | m0_random_walk | 80% | 0.0845 [0.0835, 0.0853] | 0.1316 [0.1301, 0.1333] | 0.2108 [0.2088, 0.2128] | 0.3049 [0.3007, 0.3091] | 0.3693 [0.3608, 0.3781] |
| palm_oil_usd | m0_random_walk | 90% | 0.1177 [0.1155, 0.1198] | 0.1837 [0.1812, 0.1862] | 0.2801 [0.2766, 0.2838] | 0.4020 [0.3981, 0.4060] | 0.5476 [0.5361, 0.5589] |
| palm_oil_usd | m1_chronos2 | 80% | 0.0882 [0.0814, 0.0977] | 0.1210 [0.1110, 0.1349] | 0.1764 [0.1605, 0.1985] | 0.2636 [0.2403, 0.2945] | 0.3559 [0.3238, 0.3961] |
| palm_oil_usd | m1_chronos2 | 90% | 0.1214 [0.1119, 0.1346] | 0.1640 [0.1499, 0.1832] | 0.2366 [0.2149, 0.2665] | 0.3535 [0.3214, 0.3959] | 0.4767 [0.4327, 0.5323] |
| palm_oil_usd | m2_chronos2_shortlist | 80% | 0.0907 [0.0838, 0.1001] | 0.1273 [0.1179, 0.1401] | 0.1895 [0.1746, 0.2095] | 0.2828 [0.2607, 0.3113] | 0.3791 [0.3496, 0.4147] |
| palm_oil_usd | m2_chronos2_shortlist | 90% | 0.1265 [0.1166, 0.1401] | 0.1734 [0.1598, 0.1917] | 0.2546 [0.2340, 0.2820] | 0.3798 [0.3496, 0.4193] | 0.5089 [0.4687, 0.5578] |
| palm_oil_usd | m3_driver | 80% | 0.0960 [0.0946, 0.0974] | 0.1481 [0.1460, 0.1502] | 0.2185 [0.2143, 0.2226] | 0.3293 [0.3235, 0.3350] | 0.4099 [0.4011, 0.4186] |
| palm_oil_usd | m3_driver | 90% | 0.1233 [0.1215, 0.1252] | 0.1904 [0.1877, 0.1931] | 0.2810 [0.2758, 0.2863] | 0.4236 [0.4164, 0.4309] | 0.5272 [0.5160, 0.5384] |
| palm_oil_usd | m4_bps | 80% | 0.1127 [0.1041, 0.1235] | 0.1649 [0.1488, 0.1850] | 0.2358 [0.2161, 0.2603] | 0.3505 [0.3208, 0.3861] | 0.4378 [0.3980, 0.4841] |
| palm_oil_usd | m4_bps | 90% | 0.1494 [0.1376, 0.1642] | 0.2167 [0.1953, 0.2436] | 0.3089 [0.2824, 0.3416] | 0.4569 [0.4181, 0.5034] | 0.5709 [0.5188, 0.6320] |
| palm_oil_usd | m5_linear_pool | 80% | 0.0937 [0.0893, 0.0997] | 0.1250 [0.1159, 0.1375] | 0.1905 [0.1788, 0.2062] | 0.2870 [0.2693, 0.3098] | 0.4021 [0.3829, 0.4233] |
| palm_oil_usd | m5_linear_pool | 90% | 0.1285 [0.1223, 0.1371] | 0.1719 [0.1592, 0.1891] | 0.2606 [0.2454, 0.2819] | 0.3915 [0.3680, 0.4221] | 0.5288 [0.5030, 0.5573] |
| soybean_oil | m0_random_walk | 80% | 0.0857 [0.0846, 0.0867] | 0.1204 [0.1195, 0.1211] | 0.1708 [0.1677, 0.1735] | 0.2453 [0.2386, 0.2515] | 0.3245 [0.3146, 0.3339] |
| soybean_oil | m0_random_walk | 90% | 0.1116 [0.1102, 0.1129] | 0.1563 [0.1548, 0.1577] | 0.2265 [0.2235, 0.2293] | 0.3373 [0.3300, 0.3441] | 0.4372 [0.4231, 0.4507] |
| soybean_oil | m1_chronos2 | 80% | 0.0904 [0.0812, 0.1005] | 0.1164 [0.1058, 0.1276] | 0.1588 [0.1445, 0.1734] | 0.2294 [0.2079, 0.2514] | 0.3042 [0.2734, 0.3362] |
| soybean_oil | m1_chronos2 | 90% | 0.1219 [0.1093, 0.1356] | 0.1562 [0.1410, 0.1721] | 0.2113 [0.1918, 0.2311] | 0.3057 [0.2763, 0.3359] | 0.4056 [0.3645, 0.4491] |
| soybean_oil | m2_chronos2_shortlist | 80% | 0.0879 [0.0814, 0.0954] | 0.1200 [0.1100, 0.1304] | 0.1724 [0.1570, 0.1879] | 0.2594 [0.2323, 0.2856] | 0.3516 [0.3091, 0.3940] |
| soybean_oil | m2_chronos2_shortlist | 90% | 0.1216 [0.1117, 0.1326] | 0.1637 [0.1485, 0.1793] | 0.2317 [0.2098, 0.2535] | 0.3476 [0.3102, 0.3840] | 0.4691 [0.4122, 0.5258] |
| soybean_oil | m3_driver | 80% | 0.0898 [0.0888, 0.0907] | 0.1292 [0.1271, 0.1311] | 0.1788 [0.1756, 0.1817] | 0.2687 [0.2626, 0.2743] | 0.3461 [0.3364, 0.3553] |
| soybean_oil | m3_driver | 90% | 0.1152 [0.1140, 0.1163] | 0.1660 [0.1634, 0.1683] | 0.2296 [0.2256, 0.2333] | 0.3456 [0.3378, 0.3529] | 0.4448 [0.4325, 0.4562] |
| soybean_oil | m4_bps | 80% | 0.0932 [0.0873, 0.0993] | 0.1358 [0.1230, 0.1485] | 0.1879 [0.1694, 0.2051] | 0.2868 [0.2546, 0.3176] | 0.4010 [0.3503, 0.4515] |
| soybean_oil | m4_bps | 90% | 0.1222 [0.1143, 0.1304] | 0.1776 [0.1607, 0.1944] | 0.2457 [0.2212, 0.2685] | 0.3745 [0.3325, 0.4146] | 0.5244 [0.4572, 0.5909] |
| soybean_oil | m5_linear_pool | 80% | 0.0934 [0.0861, 0.1018] | 0.1199 [0.1101, 0.1295] | 0.1617 [0.1469, 0.1762] | 0.2313 [0.2094, 0.2535] | 0.3274 [0.3010, 0.3533] |
| soybean_oil | m5_linear_pool | 90% | 0.1259 [0.1163, 0.1374] | 0.1596 [0.1466, 0.1726] | 0.2153 [0.1954, 0.2350] | 0.3087 [0.2787, 0.3391] | 0.4364 [0.4029, 0.4690] |

## CRPS comparisons

`diff` = baseline CRPS - candidate CRPS per origin (positive = candidate better); `relative` = diff / baseline mean CRPS. `n_eff` is the AR(1) effective sample size of the differences.

### Primary: m4_bps vs m2_chronos2_shortlist, h = 4 weeks

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 4 | 115 | 106.9000 | -0.0017 [-0.0034, 0.0005] | -3.8% [-7.5%, +1.1%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 104.8000 | 0.0006 [-0.0011, 0.0026] | +1.4% [-2.5%, +5.8%] | no detectable difference at this power |
| all | 4 | 115 | 115.0000 | -0.0005 [-0.0020, 0.0012] | -1.2% [-4.3%, +2.7%] | no detectable difference at this power |

### All pairs and horizons (secondary)

#### m4_bps vs m2_chronos2_shortlist

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 112.3000 | -0.0006 [-0.0017, 0.0007] | -2.6% [-7.4%, +3.1%] | no detectable difference at this power |
| palm_oil_usd | 2 | 115 | 99.8000 | -0.0012 [-0.0027, 0.0008] | -3.5% [-8.1%, +2.3%] | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 106.9000 | -0.0017 [-0.0034, 0.0005] | -3.8% [-7.5%, +1.1%] | no detectable difference at this power |
| palm_oil_usd | 8 | 114 | 62.2000 | -0.0021 [-0.0055, 0.0020] | -3.0% [-7.8%, +2.8%] | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 32.1000 | 0.0008 [-0.0071, 0.0095] | +0.8% [-7.7%, +10.4%] | no detectable difference at this power |
| soybean_oil | 1 | 115 | 75.2000 | 0.0010 [-0.0003, 0.0025] | +4.6% [-1.4%, +12.0%] | no detectable difference at this power |
| soybean_oil | 2 | 115 | 96.3000 | 0.0008 [-0.0010, 0.0029] | +2.6% [-3.2%, +9.0%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 104.8000 | 0.0006 [-0.0011, 0.0026] | +1.4% [-2.5%, +5.8%] | no detectable difference at this power |
| soybean_oil | 8 | 114 | 86.1000 | 0.0002 [-0.0033, 0.0041] | +0.2% [-4.7%, +5.8%] | no detectable difference at this power |
| soybean_oil | 13 | 112 | 51.8000 | -0.0019 [-0.0081, 0.0047] | -2.0% [-8.5%, +5.0%] | no detectable difference at this power |
| all | 1 | 115 | 100.7000 | 0.0002 [-0.0007, 0.0012] | +0.8% [-3.2%, +5.6%] | no detectable difference at this power |
| all | 2 | 115 | 113.9000 | -0.0002 [-0.0015, 0.0014] | -0.5% [-4.7%, +4.3%] | no detectable difference at this power |
| all | 4 | 115 | 115.0000 | -0.0005 [-0.0020, 0.0012] | -1.2% [-4.3%, +2.7%] | no detectable difference at this power |
| all | 8 | 114 | 64.3000 | -0.0010 [-0.0040, 0.0025] | -1.4% [-5.7%, +3.5%] | no detectable difference at this power |
| all | 13 | 112 | 32.3000 | -0.0006 [-0.0064, 0.0059] | -0.6% [-6.9%, +6.3%] | no detectable difference at this power |

#### m4_bps vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | -0.0005 [-0.0012, 0.0002] | -2.1% [-5.0%, +0.9%] | no detectable difference at this power |
| palm_oil_usd | 2 | 115 | 109.5000 | -0.0014 [-0.0025, -0.0002] | -4.2% [-7.6%, -0.6%] | m1_chronos2 better |
| palm_oil_usd | 4 | 115 | 100.9000 | -0.0020 [-0.0032, -0.0006] | -4.4% [-7.1%, -1.3%] | m1_chronos2 better |
| palm_oil_usd | 8 | 114 | 57.8000 | -0.0020 [-0.0051, 0.0014] | -2.8% [-7.3%, +2.1%] | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 33.4000 | 0.0004 [-0.0069, 0.0084] | +0.5% [-7.6%, +9.2%] | no detectable difference at this power |
| soybean_oil | 1 | 115 | 75.1000 | 0.0002 [-0.0008, 0.0012] | +0.9% [-3.8%, +5.7%] | no detectable difference at this power |
| soybean_oil | 2 | 115 | 99.2000 | 0.0001 [-0.0015, 0.0018] | +0.2% [-4.7%, +5.8%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 91.1000 | -0.0002 [-0.0015, 0.0014] | -0.4% [-3.4%, +3.2%] | no detectable difference at this power |
| soybean_oil | 8 | 114 | 69.6000 | -0.0009 [-0.0037, 0.0025] | -1.4% [-5.3%, +3.6%] | no detectable difference at this power |
| soybean_oil | 13 | 112 | 33.8000 | -0.0031 [-0.0096, 0.0038] | -3.4% [-10.3%, +4.0%] | no detectable difference at this power |
| all | 1 | 115 | 82.1000 | -0.0002 [-0.0007, 0.0005] | -0.7% [-3.3%, +2.2%] | no detectable difference at this power |
| all | 2 | 115 | 96.9000 | -0.0007 [-0.0017, 0.0006] | -2.1% [-5.3%, +1.7%] | no detectable difference at this power |
| all | 4 | 115 | 74.6000 | -0.0011 [-0.0021, 0.0002] | -2.4% [-4.8%, +0.5%] | no detectable difference at this power |
| all | 8 | 114 | 56.1000 | -0.0015 [-0.0037, 0.0013] | -2.1% [-5.3%, +1.8%] | no detectable difference at this power |
| all | 13 | 112 | 28.0000 | -0.0014 [-0.0070, 0.0050] | -1.5% [-7.6%, +5.4%] | no detectable difference at this power |

#### m4_bps vs m5_linear_pool

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 113.0000 | -0.0003 [-0.0009, 0.0003] | -1.1% [-3.7%, +1.3%] | no detectable difference at this power |
| palm_oil_usd | 2 | 115 | 112.0000 | -0.0013 [-0.0024, -0.0001] | -3.9% [-7.2%, -0.4%] | m5_linear_pool better |
| palm_oil_usd | 4 | 115 | 83.1000 | -0.0016 [-0.0027, -0.0004] | -3.4% [-6.0%, -0.9%] | m5_linear_pool better |
| palm_oil_usd | 8 | 114 | 54.5000 | -0.0020 [-0.0048, 0.0010] | -2.9% [-6.9%, +1.5%] | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 24.0000 | -0.0026 [-0.0085, 0.0028] | -3.0% [-9.6%, +3.1%] | no detectable difference at this power |
| soybean_oil | 1 | 115 | 86.4000 | 0.0000 [-0.0007, 0.0007] | +0.2% [-3.5%, +3.5%] | no detectable difference at this power |
| soybean_oil | 2 | 115 | 91.6000 | -0.0002 [-0.0012, 0.0010] | -0.5% [-3.8%, +3.2%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 92.9000 | -0.0003 [-0.0014, 0.0010] | -0.8% [-3.2%, +2.2%] | no detectable difference at this power |
| soybean_oil | 8 | 114 | 68.3000 | -0.0009 [-0.0036, 0.0025] | -1.3% [-5.2%, +3.6%] | no detectable difference at this power |
| soybean_oil | 13 | 112 | 37.2000 | -0.0034 [-0.0082, 0.0019] | -3.6% [-8.8%, +2.1%] | no detectable difference at this power |
| all | 1 | 115 | 87.0000 | -0.0001 [-0.0006, 0.0004] | -0.5% [-2.8%, +1.7%] | no detectable difference at this power |
| all | 2 | 115 | 105.2000 | -0.0007 [-0.0015, 0.0002] | -2.3% [-4.8%, +0.7%] | no detectable difference at this power |
| all | 4 | 115 | 64.8000 | -0.0009 [-0.0019, 0.0001] | -2.1% [-4.3%, +0.3%] | no detectable difference at this power |
| all | 8 | 114 | 52.2000 | -0.0015 [-0.0036, 0.0012] | -2.1% [-5.1%, +1.7%] | no detectable difference at this power |
| all | 13 | 112 | 33.5000 | -0.0030 [-0.0068, 0.0009] | -3.3% [-7.5%, +1.0%] | no detectable difference at this power |

#### m2_chronos2_shortlist vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | 0.0001 [-0.0010, 0.0010] | +0.5% [-4.2%, +4.3%] | no detectable difference at this power |
| palm_oil_usd | 2 | 115 | 115.0000 | -0.0002 [-0.0015, 0.0008] | -0.6% [-4.6%, +2.4%] | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 115.0000 | -0.0002 [-0.0020, 0.0012] | -0.5% [-4.4%, +2.6%] | no detectable difference at this power |
| palm_oil_usd | 8 | 114 | 69.5000 | 0.0002 [-0.0021, 0.0026] | +0.2% [-3.0%, +3.6%] | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 46.6000 | -0.0003 [-0.0040, 0.0034] | -0.4% [-4.4%, +3.7%] | no detectable difference at this power |
| soybean_oil | 1 | 115 | 84.4000 | -0.0008 [-0.0021, 0.0004] | -3.8% [-10.1%, +2.1%] | no detectable difference at this power |
| soybean_oil | 2 | 115 | 115.0000 | -0.0008 [-0.0021, 0.0005] | -2.5% [-6.7%, +1.5%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 109.1000 | -0.0008 [-0.0024, 0.0008] | -1.8% [-5.5%, +1.9%] | no detectable difference at this power |
| soybean_oil | 8 | 114 | 70.7000 | -0.0011 [-0.0042, 0.0018] | -1.6% [-6.2%, +2.7%] | no detectable difference at this power |
| soybean_oil | 13 | 112 | 66.2000 | -0.0012 [-0.0051, 0.0023] | -1.3% [-5.5%, +2.4%] | no detectable difference at this power |
| all | 1 | 115 | 110.1000 | -0.0003 [-0.0013, 0.0005] | -1.5% [-5.7%, +2.2%] | no detectable difference at this power |
| all | 2 | 115 | 115.0000 | -0.0005 [-0.0015, 0.0003] | -1.6% [-4.6%, +1.0%] | no detectable difference at this power |
| all | 4 | 115 | 115.0000 | -0.0005 [-0.0018, 0.0006] | -1.2% [-4.1%, +1.3%] | no detectable difference at this power |
| all | 8 | 114 | 67.5000 | -0.0005 [-0.0028, 0.0016] | -0.7% [-4.0%, +2.3%] | no detectable difference at this power |
| all | 13 | 112 | 52.6000 | -0.0008 [-0.0037, 0.0021] | -0.8% [-4.0%, +2.2%] | no detectable difference at this power |

#### m1_chronos2 vs m0_random_walk

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | 0.0003 [-0.0006, 0.0012] | +1.4% [-2.4%, +5.2%] | no detectable difference at this power |
| palm_oil_usd | 2 | 115 | 115.0000 | 0.0010 [-0.0001, 0.0022] | +3.1% [-0.4%, +6.6%] | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 115.0000 | 0.0016 [0.0001, 0.0029] | +3.3% [+0.2%, +6.1%] | m1_chronos2 better |
| palm_oil_usd | 8 | 114 | 113.3000 | -0.0000 [-0.0024, 0.0019] | -0.1% [-3.4%, +2.8%] | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 45.0000 | 0.0003 [-0.0044, 0.0046] | +0.3% [-4.8%, +5.0%] | no detectable difference at this power |
| soybean_oil | 1 | 115 | 83.3000 | -0.0002 [-0.0016, 0.0013] | -1.0% [-7.8%, +6.5%] | no detectable difference at this power |
| soybean_oil | 2 | 115 | 115.0000 | -0.0004 [-0.0020, 0.0009] | -1.4% [-6.5%, +2.8%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 96.6000 | 0.0005 [-0.0019, 0.0028] | +1.1% [-4.2%, +6.2%] | no detectable difference at this power |
| soybean_oil | 8 | 114 | 50.9000 | 0.0018 [-0.0026, 0.0072] | +2.6% [-3.7%, +10.2%] | no detectable difference at this power |
| soybean_oil | 13 | 112 | 41.4000 | 0.0022 [-0.0044, 0.0090] | +2.3% [-4.6%, +9.4%] | no detectable difference at this power |
| all | 1 | 115 | 74.1000 | 0.0001 [-0.0008, 0.0009] | +0.3% [-3.5%, +4.1%] | no detectable difference at this power |
| all | 2 | 115 | 115.0000 | 0.0003 [-0.0007, 0.0012] | +0.9% [-2.0%, +3.6%] | no detectable difference at this power |
| all | 4 | 115 | 105.6000 | 0.0010 [-0.0005, 0.0023] | +2.2% [-1.0%, +5.0%] | no detectable difference at this power |
| all | 8 | 114 | 59.6000 | 0.0009 [-0.0020, 0.0036] | +1.3% [-2.8%, +5.2%] | no detectable difference at this power |
| all | 13 | 112 | 41.1000 | 0.0012 [-0.0031, 0.0054] | +1.3% [-3.3%, +5.7%] | no detectable difference at this power |

#### m3_driver vs m0_random_walk

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 110.1000 | -0.0004 [-0.0011, 0.0003] | -1.5% [-4.8%, +1.2%] | no detectable difference at this power |
| palm_oil_usd | 2 | 115 | 114.0000 | -0.0002 [-0.0012, 0.0009] | -0.5% [-3.4%, +2.5%] | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 115.0000 | -0.0009 [-0.0018, 0.0001] | -2.0% [-3.9%, +0.3%] | no detectable difference at this power |
| palm_oil_usd | 8 | 114 | 63.6000 | -0.0019 [-0.0049, 0.0009] | -2.7% [-7.0%, +1.3%] | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 51.9000 | -0.0007 [-0.0083, 0.0078] | -0.7% [-9.0%, +8.4%] | no detectable difference at this power |
| soybean_oil | 1 | 115 | 115.0000 | -0.0003 [-0.0009, 0.0002] | -1.6% [-4.4%, +0.8%] | no detectable difference at this power |
| soybean_oil | 2 | 115 | 115.0000 | -0.0003 [-0.0011, 0.0006] | -0.8% [-3.6%, +2.0%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 115.0000 | -0.0004 [-0.0014, 0.0009] | -0.8% [-3.1%, +2.1%] | no detectable difference at this power |
| soybean_oil | 8 | 114 | 64.4000 | -0.0004 [-0.0038, 0.0040] | -0.5% [-5.4%, +5.7%] | no detectable difference at this power |
| soybean_oil | 13 | 112 | 33.8000 | -0.0025 [-0.0114, 0.0064] | -2.6% [-11.9%, +6.7%] | no detectable difference at this power |
| all | 1 | 115 | 110.3000 | -0.0003 [-0.0010, 0.0002] | -1.6% [-4.4%, +0.8%] | no detectable difference at this power |
| all | 2 | 115 | 115.0000 | -0.0002 [-0.0010, 0.0006] | -0.7% [-3.2%, +2.0%] | no detectable difference at this power |
| all | 4 | 115 | 115.0000 | -0.0006 [-0.0013, 0.0002] | -1.4% [-2.9%, +0.5%] | no detectable difference at this power |
| all | 8 | 114 | 64.4000 | -0.0011 [-0.0036, 0.0016] | -1.6% [-5.1%, +2.2%] | no detectable difference at this power |
| all | 13 | 112 | 48.9000 | -0.0016 [-0.0076, 0.0046] | -1.7% [-8.1%, +4.9%] | no detectable difference at this power |

## Calibration comparisons

Coverage of the central 80% and 90% intervals, paired on the same origins: `candidate - baseline` > 0 means the candidate's interval holds the outcome more often. Which is better depends on where each sits against the nominal level, so read it with the per-model coverage CIs above.

### m4_bps vs m2_chronos2_shortlist

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 115 | 0.77 | 0.84 | 0.070 [0.009, 0.148] | m4_bps covers more |
| palm_oil_usd | 1 | 90% | 115 | 0.87 | 0.91 | 0.043 [-0.009, 0.087] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 115 | 0.76 | 0.83 | 0.070 [-0.009, 0.148] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 115 | 0.85 | 0.91 | 0.061 [0.009, 0.122] | m4_bps covers more |
| palm_oil_usd | 4 | 80% | 115 | 0.77 | 0.83 | 0.070 [0.000, 0.139] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 115 | 0.87 | 0.91 | 0.043 [-0.017, 0.104] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 114 | 0.75 | 0.84 | 0.088 [0.035, 0.149] | m4_bps covers more |
| palm_oil_usd | 8 | 90% | 114 | 0.88 | 0.93 | 0.053 [0.009, 0.114] | m4_bps covers more |
| palm_oil_usd | 13 | 80% | 112 | 0.77 | 0.86 | 0.089 [0.036, 0.161] | m4_bps covers more |
| palm_oil_usd | 13 | 90% | 112 | 0.87 | 0.91 | 0.045 [-0.009, 0.107] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 115 | 0.76 | 0.79 | 0.035 [-0.017, 0.096] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 115 | 0.89 | 0.91 | 0.026 [-0.009, 0.061] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 115 | 0.74 | 0.83 | 0.096 [0.043, 0.157] | m4_bps covers more |
| soybean_oil | 2 | 90% | 115 | 0.86 | 0.90 | 0.043 [0.009, 0.087] | m4_bps covers more |
| soybean_oil | 4 | 80% | 115 | 0.74 | 0.77 | 0.026 [-0.009, 0.061] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 115 | 0.83 | 0.86 | 0.026 [-0.017, 0.070] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 114 | 0.71 | 0.75 | 0.044 [-0.009, 0.114] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 114 | 0.87 | 0.89 | 0.018 [-0.044, 0.079] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 112 | 0.74 | 0.79 | 0.045 [0.000, 0.107] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 112 | 0.84 | 0.87 | 0.027 [-0.009, 0.080] | no detectable difference at this power |
| all | 1 | 80% | 115 | 0.77 | 0.82 | 0.052 [0.009, 0.109] | m4_bps covers more |
| all | 1 | 90% | 115 | 0.88 | 0.91 | 0.035 [0.000, 0.065] | no detectable difference at this power |
| all | 2 | 80% | 115 | 0.75 | 0.83 | 0.083 [0.030, 0.143] | m4_bps covers more |
| all | 2 | 90% | 115 | 0.86 | 0.91 | 0.052 [0.017, 0.091] | m4_bps covers more |
| all | 4 | 80% | 115 | 0.75 | 0.80 | 0.048 [0.004, 0.096] | m4_bps covers more |
| all | 4 | 90% | 115 | 0.85 | 0.89 | 0.035 [-0.004, 0.074] | no detectable difference at this power |
| all | 8 | 80% | 114 | 0.73 | 0.80 | 0.066 [0.031, 0.105] | m4_bps covers more |
| all | 8 | 90% | 114 | 0.87 | 0.91 | 0.035 [-0.009, 0.088] | no detectable difference at this power |
| all | 13 | 80% | 112 | 0.75 | 0.82 | 0.067 [0.031, 0.116] | m4_bps covers more |
| all | 13 | 90% | 112 | 0.85 | 0.89 | 0.036 [-0.004, 0.089] | no detectable difference at this power |

### m4_bps vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 115 | 0.77 | 0.84 | 0.078 [0.026, 0.139] | m4_bps covers more |
| palm_oil_usd | 1 | 90% | 115 | 0.86 | 0.91 | 0.052 [0.000, 0.104] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 115 | 0.74 | 0.83 | 0.087 [0.017, 0.148] | m4_bps covers more |
| palm_oil_usd | 2 | 90% | 115 | 0.84 | 0.91 | 0.070 [0.035, 0.113] | m4_bps covers more |
| palm_oil_usd | 4 | 80% | 115 | 0.77 | 0.83 | 0.061 [0.017, 0.113] | m4_bps covers more |
| palm_oil_usd | 4 | 90% | 115 | 0.84 | 0.91 | 0.070 [0.026, 0.122] | m4_bps covers more |
| palm_oil_usd | 8 | 80% | 114 | 0.73 | 0.84 | 0.114 [0.070, 0.167] | m4_bps covers more |
| palm_oil_usd | 8 | 90% | 114 | 0.82 | 0.93 | 0.105 [0.053, 0.175] | m4_bps covers more |
| palm_oil_usd | 13 | 80% | 112 | 0.75 | 0.86 | 0.107 [0.054, 0.179] | m4_bps covers more |
| palm_oil_usd | 13 | 90% | 112 | 0.87 | 0.91 | 0.045 [0.000, 0.098] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 115 | 0.79 | 0.79 | 0.000 [-0.043, 0.043] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 115 | 0.88 | 0.91 | 0.035 [0.000, 0.078] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 115 | 0.76 | 0.83 | 0.078 [0.017, 0.148] | m4_bps covers more |
| soybean_oil | 2 | 90% | 115 | 0.86 | 0.90 | 0.043 [0.000, 0.104] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 115 | 0.70 | 0.77 | 0.061 [0.017, 0.139] | m4_bps covers more |
| soybean_oil | 4 | 90% | 115 | 0.80 | 0.86 | 0.061 [0.026, 0.104] | m4_bps covers more |
| soybean_oil | 8 | 80% | 114 | 0.66 | 0.75 | 0.096 [0.035, 0.175] | m4_bps covers more |
| soybean_oil | 8 | 90% | 114 | 0.75 | 0.89 | 0.132 [0.061, 0.219] | m4_bps covers more |
| soybean_oil | 13 | 80% | 112 | 0.69 | 0.79 | 0.098 [0.045, 0.170] | m4_bps covers more |
| soybean_oil | 13 | 90% | 112 | 0.79 | 0.87 | 0.071 [0.018, 0.143] | m4_bps covers more |
| all | 1 | 80% | 115 | 0.78 | 0.82 | 0.039 [0.004, 0.074] | m4_bps covers more |
| all | 1 | 90% | 115 | 0.87 | 0.91 | 0.043 [0.013, 0.074] | m4_bps covers more |
| all | 2 | 80% | 115 | 0.75 | 0.83 | 0.083 [0.030, 0.130] | m4_bps covers more |
| all | 2 | 90% | 115 | 0.85 | 0.91 | 0.057 [0.026, 0.091] | m4_bps covers more |
| all | 4 | 80% | 115 | 0.74 | 0.80 | 0.061 [0.022, 0.117] | m4_bps covers more |
| all | 4 | 90% | 115 | 0.82 | 0.89 | 0.065 [0.035, 0.100] | m4_bps covers more |
| all | 8 | 80% | 114 | 0.69 | 0.80 | 0.105 [0.070, 0.145] | m4_bps covers more |
| all | 8 | 90% | 114 | 0.79 | 0.91 | 0.118 [0.070, 0.184] | m4_bps covers more |
| all | 13 | 80% | 112 | 0.72 | 0.82 | 0.103 [0.067, 0.147] | m4_bps covers more |
| all | 13 | 90% | 112 | 0.83 | 0.89 | 0.058 [0.018, 0.112] | m4_bps covers more |

### m4_bps vs m5_linear_pool

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 115 | 0.77 | 0.84 | 0.070 [0.017, 0.122] | m4_bps covers more |
| palm_oil_usd | 1 | 90% | 115 | 0.88 | 0.91 | 0.035 [-0.009, 0.087] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 115 | 0.73 | 0.83 | 0.096 [0.035, 0.157] | m4_bps covers more |
| palm_oil_usd | 2 | 90% | 115 | 0.86 | 0.91 | 0.052 [0.017, 0.096] | m4_bps covers more |
| palm_oil_usd | 4 | 80% | 115 | 0.78 | 0.83 | 0.052 [0.009, 0.104] | m4_bps covers more |
| palm_oil_usd | 4 | 90% | 115 | 0.86 | 0.91 | 0.052 [0.009, 0.096] | m4_bps covers more |
| palm_oil_usd | 8 | 80% | 114 | 0.78 | 0.84 | 0.061 [0.026, 0.105] | m4_bps covers more |
| palm_oil_usd | 8 | 90% | 114 | 0.88 | 0.93 | 0.053 [0.018, 0.105] | m4_bps covers more |
| palm_oil_usd | 13 | 80% | 112 | 0.84 | 0.86 | 0.018 [-0.027, 0.080] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 112 | 0.91 | 0.91 | 0.000 [-0.054, 0.045] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 115 | 0.82 | 0.79 | -0.026 [-0.078, 0.017] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 115 | 0.91 | 0.91 | 0.000 [-0.035, 0.035] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 115 | 0.78 | 0.83 | 0.052 [0.000, 0.113] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 115 | 0.89 | 0.90 | 0.017 [-0.026, 0.061] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 115 | 0.71 | 0.77 | 0.052 [0.009, 0.113] | m4_bps covers more |
| soybean_oil | 4 | 90% | 115 | 0.82 | 0.86 | 0.043 [0.017, 0.078] | m4_bps covers more |
| soybean_oil | 8 | 80% | 114 | 0.67 | 0.75 | 0.088 [0.026, 0.158] | m4_bps covers more |
| soybean_oil | 8 | 90% | 114 | 0.76 | 0.89 | 0.123 [0.061, 0.211] | m4_bps covers more |
| soybean_oil | 13 | 80% | 112 | 0.71 | 0.79 | 0.080 [0.027, 0.152] | m4_bps covers more |
| soybean_oil | 13 | 90% | 112 | 0.82 | 0.87 | 0.045 [-0.018, 0.116] | no detectable difference at this power |
| all | 1 | 80% | 115 | 0.80 | 0.82 | 0.022 [-0.017, 0.057] | no detectable difference at this power |
| all | 1 | 90% | 115 | 0.90 | 0.91 | 0.017 [-0.009, 0.043] | no detectable difference at this power |
| all | 2 | 80% | 115 | 0.76 | 0.83 | 0.074 [0.030, 0.122] | m4_bps covers more |
| all | 2 | 90% | 115 | 0.87 | 0.91 | 0.035 [0.009, 0.065] | m4_bps covers more |
| all | 4 | 80% | 115 | 0.75 | 0.80 | 0.052 [0.013, 0.100] | m4_bps covers more |
| all | 4 | 90% | 115 | 0.84 | 0.89 | 0.048 [0.017, 0.083] | m4_bps covers more |
| all | 8 | 80% | 114 | 0.72 | 0.80 | 0.075 [0.044, 0.114] | m4_bps covers more |
| all | 8 | 90% | 114 | 0.82 | 0.91 | 0.088 [0.048, 0.140] | m4_bps covers more |
| all | 13 | 80% | 112 | 0.77 | 0.82 | 0.049 [0.009, 0.098] | m4_bps covers more |
| all | 13 | 90% | 112 | 0.87 | 0.89 | 0.022 [-0.018, 0.067] | no detectable difference at this power |

### m2_chronos2_shortlist vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 115 | 0.77 | 0.77 | 0.009 [-0.070, 0.078] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 115 | 0.86 | 0.87 | 0.009 [-0.035, 0.061] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 115 | 0.74 | 0.76 | 0.017 [-0.017, 0.052] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 115 | 0.84 | 0.85 | 0.009 [-0.052, 0.061] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 115 | 0.77 | 0.77 | -0.009 [-0.052, 0.035] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 115 | 0.84 | 0.87 | 0.026 [-0.009, 0.078] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 114 | 0.73 | 0.75 | 0.026 [-0.035, 0.088] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 114 | 0.82 | 0.88 | 0.053 [0.018, 0.105] | m2_chronos2_shortlist covers more |
| palm_oil_usd | 13 | 80% | 112 | 0.75 | 0.77 | 0.018 [-0.036, 0.062] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 112 | 0.87 | 0.87 | 0.000 [-0.027, 0.027] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 115 | 0.79 | 0.76 | -0.035 [-0.096, 0.026] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 115 | 0.88 | 0.89 | 0.009 [-0.035, 0.052] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 115 | 0.76 | 0.74 | -0.017 [-0.070, 0.035] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 115 | 0.86 | 0.86 | 0.000 [-0.052, 0.052] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 115 | 0.70 | 0.74 | 0.035 [0.000, 0.087] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 115 | 0.80 | 0.83 | 0.035 [-0.009, 0.078] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 114 | 0.66 | 0.71 | 0.053 [0.018, 0.096] | m2_chronos2_shortlist covers more |
| soybean_oil | 8 | 90% | 114 | 0.75 | 0.87 | 0.114 [0.053, 0.193] | m2_chronos2_shortlist covers more |
| soybean_oil | 13 | 80% | 112 | 0.69 | 0.74 | 0.054 [0.009, 0.098] | m2_chronos2_shortlist covers more |
| soybean_oil | 13 | 90% | 112 | 0.79 | 0.84 | 0.045 [0.009, 0.089] | m2_chronos2_shortlist covers more |
| all | 1 | 80% | 115 | 0.78 | 0.77 | -0.013 [-0.070, 0.035] | no detectable difference at this power |
| all | 1 | 90% | 115 | 0.87 | 0.88 | 0.009 [-0.026, 0.048] | no detectable difference at this power |
| all | 2 | 80% | 115 | 0.75 | 0.75 | 0.000 [-0.035, 0.030] | no detectable difference at this power |
| all | 2 | 90% | 115 | 0.85 | 0.86 | 0.004 [-0.030, 0.039] | no detectable difference at this power |
| all | 4 | 80% | 115 | 0.74 | 0.75 | 0.013 [-0.013, 0.043] | no detectable difference at this power |
| all | 4 | 90% | 115 | 0.82 | 0.85 | 0.030 [0.004, 0.061] | m2_chronos2_shortlist covers more |
| all | 8 | 80% | 114 | 0.69 | 0.73 | 0.039 [0.004, 0.079] | m2_chronos2_shortlist covers more |
| all | 8 | 90% | 114 | 0.79 | 0.87 | 0.083 [0.044, 0.136] | m2_chronos2_shortlist covers more |
| all | 13 | 80% | 112 | 0.72 | 0.75 | 0.036 [0.004, 0.067] | m2_chronos2_shortlist covers more |
| all | 13 | 90% | 112 | 0.83 | 0.85 | 0.022 [0.004, 0.045] | m2_chronos2_shortlist covers more |

### m1_chronos2 vs m0_random_walk

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 115 | 0.75 | 0.77 | 0.017 [-0.035, 0.070] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 115 | 0.85 | 0.86 | 0.009 [-0.043, 0.078] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 115 | 0.76 | 0.74 | -0.017 [-0.061, 0.052] | no detectable difference at this power |
| palm_oil_usd | 2 | 90% | 115 | 0.83 | 0.84 | 0.009 [-0.052, 0.070] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 115 | 0.79 | 0.77 | -0.017 [-0.070, 0.026] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 115 | 0.90 | 0.84 | -0.052 [-0.113, 0.000] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 114 | 0.81 | 0.73 | -0.079 [-0.140, -0.018] | m1_chronos2 covers less |
| palm_oil_usd | 8 | 90% | 114 | 0.89 | 0.82 | -0.061 [-0.123, -0.009] | m1_chronos2 covers less |
| palm_oil_usd | 13 | 80% | 112 | 0.79 | 0.75 | -0.045 [-0.107, 0.018] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 112 | 0.92 | 0.87 | -0.054 [-0.098, -0.018] | m1_chronos2 covers less |
| soybean_oil | 1 | 80% | 115 | 0.78 | 0.79 | 0.009 [-0.070, 0.087] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 115 | 0.88 | 0.88 | 0.000 [-0.061, 0.070] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 115 | 0.77 | 0.76 | -0.009 [-0.078, 0.061] | no detectable difference at this power |
| soybean_oil | 2 | 90% | 115 | 0.88 | 0.86 | -0.017 [-0.061, 0.026] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 115 | 0.72 | 0.70 | -0.017 [-0.078, 0.035] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 115 | 0.85 | 0.80 | -0.052 [-0.113, 0.000] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 114 | 0.68 | 0.66 | -0.018 [-0.079, 0.044] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 114 | 0.82 | 0.75 | -0.070 [-0.132, -0.018] | m1_chronos2 covers less |
| soybean_oil | 13 | 80% | 112 | 0.68 | 0.69 | 0.009 [-0.089, 0.107] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 112 | 0.79 | 0.79 | 0.009 [-0.071, 0.089] | no detectable difference at this power |
| all | 1 | 80% | 115 | 0.77 | 0.78 | 0.013 [-0.035, 0.061] | no detectable difference at this power |
| all | 1 | 90% | 115 | 0.87 | 0.87 | 0.004 [-0.030, 0.052] | no detectable difference at this power |
| all | 2 | 80% | 115 | 0.76 | 0.75 | -0.013 [-0.052, 0.035] | no detectable difference at this power |
| all | 2 | 90% | 115 | 0.86 | 0.85 | -0.004 [-0.043, 0.035] | no detectable difference at this power |
| all | 4 | 80% | 115 | 0.76 | 0.74 | -0.017 [-0.061, 0.022] | no detectable difference at this power |
| all | 4 | 90% | 115 | 0.87 | 0.82 | -0.052 [-0.096, -0.013] | m1_chronos2 covers less |
| all | 8 | 80% | 114 | 0.74 | 0.69 | -0.048 [-0.096, -0.004] | m1_chronos2 covers less |
| all | 8 | 90% | 114 | 0.86 | 0.79 | -0.066 [-0.105, -0.031] | m1_chronos2 covers less |
| all | 13 | 80% | 112 | 0.74 | 0.72 | -0.018 [-0.080, 0.045] | no detectable difference at this power |
| all | 13 | 90% | 112 | 0.85 | 0.83 | -0.022 [-0.076, 0.027] | no detectable difference at this power |

### m3_driver vs m0_random_walk

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 115 | 0.75 | 0.78 | 0.035 [0.009, 0.070] | m3_driver covers more |
| palm_oil_usd | 1 | 90% | 115 | 0.85 | 0.86 | 0.009 [0.000, 0.026] | no detectable difference at this power |
| palm_oil_usd | 2 | 80% | 115 | 0.76 | 0.82 | 0.061 [0.017, 0.113] | m3_driver covers more |
| palm_oil_usd | 2 | 90% | 115 | 0.83 | 0.89 | 0.052 [0.017, 0.096] | m3_driver covers more |
| palm_oil_usd | 4 | 80% | 115 | 0.79 | 0.83 | 0.035 [0.000, 0.070] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 115 | 0.90 | 0.87 | -0.026 [-0.061, 0.000] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 114 | 0.81 | 0.83 | 0.026 [-0.018, 0.070] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 114 | 0.89 | 0.89 | 0.000 [-0.053, 0.053] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 112 | 0.79 | 0.81 | 0.018 [-0.045, 0.080] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 112 | 0.92 | 0.91 | -0.009 [-0.054, 0.036] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 115 | 0.78 | 0.78 | 0.000 [-0.035, 0.035] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 115 | 0.88 | 0.88 | 0.000 [-0.026, 0.026] | no detectable difference at this power |
| soybean_oil | 2 | 80% | 115 | 0.77 | 0.81 | 0.043 [0.009, 0.087] | m3_driver covers more |
| soybean_oil | 2 | 90% | 115 | 0.88 | 0.88 | 0.000 [-0.026, 0.026] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 115 | 0.72 | 0.75 | 0.026 [-0.017, 0.070] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 115 | 0.85 | 0.86 | 0.009 [-0.035, 0.061] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 114 | 0.68 | 0.75 | 0.079 [0.018, 0.149] | m3_driver covers more |
| soybean_oil | 8 | 90% | 114 | 0.82 | 0.84 | 0.018 [-0.009, 0.053] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 112 | 0.68 | 0.71 | 0.036 [-0.018, 0.098] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 112 | 0.79 | 0.82 | 0.036 [-0.027, 0.098] | no detectable difference at this power |
| all | 1 | 80% | 115 | 0.77 | 0.78 | 0.017 [-0.004, 0.039] | no detectable difference at this power |
| all | 1 | 90% | 115 | 0.87 | 0.87 | 0.004 [-0.009, 0.017] | no detectable difference at this power |
| all | 2 | 80% | 115 | 0.76 | 0.81 | 0.052 [0.026, 0.083] | m3_driver covers more |
| all | 2 | 90% | 115 | 0.86 | 0.88 | 0.026 [0.000, 0.057] | no detectable difference at this power |
| all | 4 | 80% | 115 | 0.76 | 0.79 | 0.030 [0.004, 0.057] | m3_driver covers more |
| all | 4 | 90% | 115 | 0.87 | 0.87 | -0.009 [-0.039, 0.022] | no detectable difference at this power |
| all | 8 | 80% | 114 | 0.74 | 0.79 | 0.053 [0.013, 0.096] | m3_driver covers more |
| all | 8 | 90% | 114 | 0.86 | 0.86 | 0.009 [-0.026, 0.048] | no detectable difference at this power |
| all | 13 | 80% | 112 | 0.74 | 0.76 | 0.027 [-0.013, 0.067] | no detectable difference at this power |
| all | 13 | 90% | 112 | 0.85 | 0.87 | 0.013 [-0.022, 0.054] | no detectable difference at this power |

## By regime

Mean CRPS by window, with origins assigned by their date (at long horizons an origin near a boundary resolves in the next window). `origins` gives the first and last origin each row covers. The post-release windows are the only ones where Chronos-2's pretraining cannot have seen the outcomes; they are small, so read them as a check, not a verdict.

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
| palm_oil_usd | 1 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0383 [0.0274, 0.0482] |
| palm_oil_usd | 1 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0377 [0.0268, 0.0471] |
| palm_oil_usd | 1 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0382 [0.0284, 0.0470] |
| palm_oil_usd | 1 | m3_driver | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0378 [0.0264, 0.0482] |
| palm_oil_usd | 1 | m4_bps | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0370 [0.0265, 0.0463] |
| palm_oil_usd | 1 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0376 [0.0267, 0.0473] |
| palm_oil_usd | 2 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0513 [0.0389, 0.0695] |
| palm_oil_usd | 2 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0504 [0.0385, 0.0678] |
| palm_oil_usd | 2 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0512 [0.0395, 0.0689] |
| palm_oil_usd | 2 | m3_driver | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0504 [0.0390, 0.0680] |
| palm_oil_usd | 2 | m4_bps | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0497 [0.0372, 0.0678] |
| palm_oil_usd | 2 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0505 [0.0386, 0.0679] |
| palm_oil_usd | 4 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0689 [0.0512, 0.0907] |
| palm_oil_usd | 4 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0698 [0.0516, 0.0923] |
| palm_oil_usd | 4 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0704 [0.0534, 0.0921] |
| palm_oil_usd | 4 | m3_driver | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0705 [0.0526, 0.0918] |
| palm_oil_usd | 4 | m4_bps | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0696 [0.0500, 0.0931] |
| palm_oil_usd | 4 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0698 [0.0518, 0.0920] |
| palm_oil_usd | 8 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1021 [0.0744, 0.1397] |
| palm_oil_usd | 8 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1048 [0.0771, 0.1421] |
| palm_oil_usd | 8 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1042 [0.0785, 0.1397] |
| palm_oil_usd | 8 | m3_driver | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1057 [0.0759, 0.1451] |
| palm_oil_usd | 8 | m4_bps | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1020 [0.0708, 0.1432] |
| palm_oil_usd | 8 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1048 [0.0765, 0.1424] |
| palm_oil_usd | 13 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1377 [0.0980, 0.1962] |
| palm_oil_usd | 13 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1385 [0.1034, 0.1881] |
| palm_oil_usd | 13 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1406 [0.1076, 0.1880] |
| palm_oil_usd | 13 | m3_driver | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1336 [0.0945, 0.1880] |
| palm_oil_usd | 13 | m4_bps | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1319 [0.0873, 0.1963] |
| palm_oil_usd | 13 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1321 [0.0957, 0.1848] |
| soybean_oil | 1 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0279 [0.0212, 0.0339] |
| soybean_oil | 1 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0271 [0.0214, 0.0316] |
| soybean_oil | 1 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0297 [0.0231, 0.0363] |
| soybean_oil | 1 | m3_driver | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0281 [0.0216, 0.0337] |
| soybean_oil | 1 | m4_bps | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0272 [0.0213, 0.0318] |
| soybean_oil | 1 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0272 [0.0214, 0.0318] |
| soybean_oil | 2 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0452 [0.0340, 0.0559] |
| soybean_oil | 2 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0464 [0.0345, 0.0576] |
| soybean_oil | 2 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0481 [0.0349, 0.0616] |
| soybean_oil | 2 | m3_driver | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0450 [0.0335, 0.0553] |
| soybean_oil | 2 | m4_bps | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0460 [0.0343, 0.0568] |
| soybean_oil | 2 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0458 [0.0340, 0.0563] |
| soybean_oil | 4 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0583 [0.0454, 0.0735] |
| soybean_oil | 4 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0591 [0.0482, 0.0697] |
| soybean_oil | 4 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0603 [0.0472, 0.0737] |
| soybean_oil | 4 | m3_driver | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0583 [0.0457, 0.0724] |
| soybean_oil | 4 | m4_bps | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0579 [0.0469, 0.0686] |
| soybean_oil | 4 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0588 [0.0477, 0.0692] |
| soybean_oil | 8 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0988 [0.0710, 0.1350] |
| soybean_oil | 8 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0970 [0.0747, 0.1201] |
| soybean_oil | 8 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1000 [0.0753, 0.1290] |
| soybean_oil | 8 | m3_driver | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0955 [0.0691, 0.1282] |
| soybean_oil | 8 | m4_bps | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0977 [0.0757, 0.1216] |
| soybean_oil | 8 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.0970 [0.0747, 0.1202] |
| soybean_oil | 13 | m0_random_walk | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1374 [0.0923, 0.1976] |
| soybean_oil | 13 | m1_chronos2 | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1352 [0.0921, 0.1891] |
| soybean_oil | 13 | m2_chronos2_shortlist | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1389 [0.0940, 0.1989] |
| soybean_oil | 13 | m3_driver | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1317 [0.0874, 0.1923] |
| soybean_oil | 13 | m4_bps | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1400 [0.0993, 0.1937] |
| soybean_oil | 13 | m5_linear_pool | volatile 2020-22 | 2020-01-24 to 2022-12-23 | 39 | 0.1327 [0.0905, 0.1875] |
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

