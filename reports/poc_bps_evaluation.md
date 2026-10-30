# Evaluation: poc_bps

Models: m0_random_walk, m1_chronos2, m2_chronos2_brent, m3_driver, m4_bps, m5_linear_pool. Horizons (weeks): 1, 4, 8, 13. Scored origins 2017-12-29 to 2026-09-25.

Target: h-week log return. CRPS is twice the mean pinball loss over 99 quantiles (lower is better). Coverage is the share of outcomes inside the central interval (nominal 0.80 / 0.90). PIT tails are the shares of outcomes in the bottom and top decile of the forecast (nominal 0.10 each).

Every number is shown as `value [95% CI]`: a moving-block bootstrap over origins (block 4 origins, 5000 resamples, seed 20261016), which keeps the serial dependence between neighbouring origins. `all` averages the series at each origin and resamples them together. Fewer than 8 origins give no interval.

## Headline: h = 4 weeks

Per-model CIs say how precisely each score is known. To compare two models use the paired differences below: they share origins, so they are much tighter than the overlap of two separate intervals suggests.

| model | palm_oil_usd CRPS | palm_oil_usd cover 90% | soybean_oil CRPS | soybean_oil cover 90% | all CRPS | all cover 90% |
|---|---|---|---|---|---|---|
| m0_random_walk | 0.0464 [0.0379, 0.0577] | 0.90 [0.83, 0.96] | 0.0448 [0.0376, 0.0534] | 0.85 [0.77, 0.91] | 0.0456 [0.0390, 0.0539] | 0.87 [0.81, 0.92] |
| m1_chronos2 | 0.0449 [0.0363, 0.0565] | 0.84 [0.76, 0.91] | 0.0443 [0.0369, 0.0530] | 0.80 [0.71, 0.87] | 0.0446 [0.0376, 0.0533] | 0.82 [0.75, 0.88] |
| m2_chronos2_brent | 0.0445 [0.0358, 0.0564] | 0.88 [0.80, 0.94] | 0.0452 [0.0375, 0.0540] | 0.83 [0.76, 0.90] | 0.0448 [0.0378, 0.0537] | 0.86 [0.79, 0.91] |
| m3_driver | 0.0469 [0.0384, 0.0582] | 0.91 [0.85, 0.97] | 0.0445 [0.0375, 0.0529] | 0.86 [0.79, 0.91] | 0.0457 [0.0392, 0.0540] | 0.89 [0.84, 0.93] |
| m4_bps | 0.0468 [0.0385, 0.0583] | 0.91 [0.83, 0.97] | 0.0445 [0.0374, 0.0525] | 0.87 [0.79, 0.93] | 0.0456 [0.0390, 0.0540] | 0.89 [0.83, 0.94] |
| m5_linear_pool | 0.0452 [0.0367, 0.0567] | 0.87 [0.79, 0.93] | 0.0441 [0.0367, 0.0525] | 0.82 [0.73, 0.89] | 0.0447 [0.0377, 0.0532] | 0.84 [0.77, 0.90] |

## Scores

| series_id | horizon | model | n | CRPS | cover 80% | cover 90% | PIT bottom 10% | PIT top 10% |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | 115 | 0.0237 [0.0185, 0.0298] | 0.75 [0.63, 0.85] | 0.85 [0.75, 0.93] | 0.10 [0.04, 0.17] | 0.16 [0.08, 0.23] |
| palm_oil_usd | 1 | m1_chronos2 | 115 | 0.0233 [0.0182, 0.0292] | 0.77 [0.66, 0.86] | 0.86 [0.78, 0.94] | 0.10 [0.05, 0.16] | 0.13 [0.07, 0.21] |
| palm_oil_usd | 1 | m2_chronos2_brent | 115 | 0.0231 [0.0182, 0.0290] | 0.78 [0.70, 0.87] | 0.90 [0.83, 0.96] | 0.10 [0.04, 0.15] | 0.12 [0.06, 0.19] |
| palm_oil_usd | 1 | m3_driver | 115 | 0.0238 [0.0188, 0.0298] | 0.80 [0.70, 0.90] | 0.85 [0.75, 0.93] | 0.08 [0.03, 0.14] | 0.12 [0.06, 0.19] |
| palm_oil_usd | 1 | m4_bps | 115 | 0.0238 [0.0190, 0.0293] | 0.84 [0.75, 0.93] | 0.91 [0.84, 0.97] | 0.07 [0.03, 0.11] | 0.09 [0.03, 0.16] |
| palm_oil_usd | 1 | m5_linear_pool | 115 | 0.0235 [0.0185, 0.0293] | 0.77 [0.68, 0.87] | 0.89 [0.81, 0.95] | 0.09 [0.03, 0.14] | 0.14 [0.07, 0.22] |
| palm_oil_usd | 4 | m0_random_walk | 115 | 0.0464 [0.0379, 0.0577] | 0.79 [0.70, 0.87] | 0.90 [0.83, 0.96] | 0.09 [0.03, 0.15] | 0.12 [0.07, 0.19] |
| palm_oil_usd | 4 | m1_chronos2 | 115 | 0.0449 [0.0363, 0.0565] | 0.77 [0.69, 0.84] | 0.84 [0.76, 0.91] | 0.09 [0.04, 0.14] | 0.14 [0.08, 0.21] |
| palm_oil_usd | 4 | m2_chronos2_brent | 115 | 0.0445 [0.0358, 0.0564] | 0.78 [0.70, 0.85] | 0.88 [0.80, 0.94] | 0.08 [0.03, 0.13] | 0.14 [0.08, 0.22] |
| palm_oil_usd | 4 | m3_driver | 115 | 0.0469 [0.0384, 0.0582] | 0.82 [0.73, 0.89] | 0.91 [0.85, 0.97] | 0.08 [0.03, 0.13] | 0.10 [0.05, 0.17] |
| palm_oil_usd | 4 | m4_bps | 115 | 0.0468 [0.0385, 0.0583] | 0.83 [0.75, 0.90] | 0.91 [0.83, 0.97] | 0.08 [0.03, 0.13] | 0.09 [0.03, 0.16] |
| palm_oil_usd | 4 | m5_linear_pool | 115 | 0.0452 [0.0367, 0.0567] | 0.78 [0.70, 0.85] | 0.87 [0.79, 0.93] | 0.08 [0.03, 0.13] | 0.14 [0.08, 0.21] |
| palm_oil_usd | 8 | m0_random_walk | 114 | 0.0702 [0.0568, 0.0888] | 0.81 [0.71, 0.88] | 0.89 [0.81, 0.95] | 0.08 [0.03, 0.14] | 0.11 [0.05, 0.19] |
| palm_oil_usd | 8 | m1_chronos2 | 114 | 0.0702 [0.0563, 0.0896] | 0.73 [0.62, 0.81] | 0.82 [0.74, 0.89] | 0.11 [0.05, 0.18] | 0.16 [0.09, 0.25] |
| palm_oil_usd | 8 | m2_chronos2_brent | 114 | 0.0697 [0.0559, 0.0891] | 0.76 [0.66, 0.84] | 0.86 [0.78, 0.92] | 0.11 [0.04, 0.18] | 0.13 [0.07, 0.21] |
| palm_oil_usd | 8 | m3_driver | 114 | 0.0718 [0.0583, 0.0907] | 0.82 [0.72, 0.89] | 0.90 [0.83, 0.96] | 0.08 [0.03, 0.14] | 0.11 [0.04, 0.18] |
| palm_oil_usd | 8 | m4_bps | 114 | 0.0719 [0.0580, 0.0919] | 0.84 [0.75, 0.91] | 0.92 [0.84, 0.97] | 0.08 [0.03, 0.14] | 0.08 [0.03, 0.15] |
| palm_oil_usd | 8 | m5_linear_pool | 114 | 0.0703 [0.0565, 0.0896] | 0.78 [0.68, 0.86] | 0.88 [0.80, 0.94] | 0.08 [0.03, 0.14] | 0.14 [0.08, 0.22] |
| palm_oil_usd | 13 | m0_random_walk | 112 | 0.0919 [0.0730, 0.1193] | 0.79 [0.68, 0.88] | 0.92 [0.85, 0.97] | 0.08 [0.02, 0.16] | 0.12 [0.05, 0.22] |
| palm_oil_usd | 13 | m1_chronos2 | 112 | 0.0916 [0.0734, 0.1178] | 0.75 [0.64, 0.85] | 0.87 [0.79, 0.94] | 0.07 [0.02, 0.15] | 0.18 [0.10, 0.28] |
| palm_oil_usd | 13 | m2_chronos2_brent | 112 | 0.0915 [0.0735, 0.1176] | 0.76 [0.65, 0.85] | 0.88 [0.80, 0.95] | 0.09 [0.03, 0.17] | 0.15 [0.08, 0.24] |
| palm_oil_usd | 13 | m3_driver | 112 | 0.0930 [0.0743, 0.1188] | 0.85 [0.75, 0.93] | 0.91 [0.83, 0.97] | 0.05 [0.01, 0.12] | 0.10 [0.04, 0.19] |
| palm_oil_usd | 13 | m4_bps | 112 | 0.0944 [0.0747, 0.1240] | 0.84 [0.73, 0.93] | 0.92 [0.84, 0.98] | 0.09 [0.03, 0.18] | 0.07 [0.02, 0.15] |
| palm_oil_usd | 13 | m5_linear_pool | 112 | 0.0910 [0.0729, 0.1168] | 0.80 [0.69, 0.90] | 0.90 [0.83, 0.96] | 0.06 [0.01, 0.13] | 0.13 [0.05, 0.24] |
| soybean_oil | 1 | m0_random_walk | 115 | 0.0203 [0.0174, 0.0241] | 0.78 [0.69, 0.86] | 0.88 [0.82, 0.93] | 0.10 [0.05, 0.17] | 0.11 [0.06, 0.18] |
| soybean_oil | 1 | m1_chronos2 | 115 | 0.0205 [0.0176, 0.0241] | 0.79 [0.70, 0.86] | 0.88 [0.82, 0.93] | 0.10 [0.04, 0.16] | 0.11 [0.06, 0.17] |
| soybean_oil | 1 | m2_chronos2_brent | 115 | 0.0212 [0.0180, 0.0254] | 0.81 [0.73, 0.88] | 0.90 [0.84, 0.95] | 0.09 [0.03, 0.15] | 0.10 [0.06, 0.16] |
| soybean_oil | 1 | m3_driver | 115 | 0.0204 [0.0176, 0.0241] | 0.80 [0.71, 0.88] | 0.88 [0.82, 0.93] | 0.09 [0.04, 0.14] | 0.11 [0.06, 0.18] |
| soybean_oil | 1 | m4_bps | 115 | 0.0203 [0.0176, 0.0237] | 0.78 [0.69, 0.86] | 0.91 [0.87, 0.96] | 0.09 [0.04, 0.15] | 0.13 [0.08, 0.20] |
| soybean_oil | 1 | m5_linear_pool | 115 | 0.0203 [0.0175, 0.0239] | 0.83 [0.75, 0.89] | 0.91 [0.86, 0.95] | 0.08 [0.03, 0.12] | 0.10 [0.04, 0.16] |
| soybean_oil | 4 | m0_random_walk | 115 | 0.0448 [0.0376, 0.0534] | 0.72 [0.63, 0.80] | 0.85 [0.77, 0.91] | 0.12 [0.07, 0.18] | 0.16 [0.09, 0.24] |
| soybean_oil | 4 | m1_chronos2 | 115 | 0.0443 [0.0369, 0.0530] | 0.70 [0.61, 0.78] | 0.80 [0.71, 0.87] | 0.10 [0.05, 0.15] | 0.20 [0.13, 0.30] |
| soybean_oil | 4 | m2_chronos2_brent | 115 | 0.0452 [0.0375, 0.0540] | 0.73 [0.63, 0.81] | 0.83 [0.76, 0.90] | 0.10 [0.05, 0.15] | 0.17 [0.10, 0.26] |
| soybean_oil | 4 | m3_driver | 115 | 0.0445 [0.0375, 0.0529] | 0.77 [0.67, 0.84] | 0.86 [0.79, 0.91] | 0.09 [0.04, 0.14] | 0.15 [0.09, 0.23] |
| soybean_oil | 4 | m4_bps | 115 | 0.0445 [0.0374, 0.0525] | 0.77 [0.68, 0.83] | 0.87 [0.79, 0.93] | 0.10 [0.05, 0.15] | 0.14 [0.08, 0.22] |
| soybean_oil | 4 | m5_linear_pool | 115 | 0.0441 [0.0367, 0.0525] | 0.73 [0.64, 0.81] | 0.82 [0.73, 0.89] | 0.10 [0.05, 0.15] | 0.17 [0.11, 0.25] |
| soybean_oil | 8 | m0_random_walk | 114 | 0.0707 [0.0567, 0.0889] | 0.68 [0.54, 0.79] | 0.82 [0.73, 0.90] | 0.11 [0.04, 0.18] | 0.22 [0.11, 0.35] |
| soybean_oil | 8 | m1_chronos2 | 114 | 0.0689 [0.0561, 0.0843] | 0.66 [0.54, 0.75] | 0.75 [0.65, 0.84] | 0.11 [0.04, 0.18] | 0.24 [0.15, 0.35] |
| soybean_oil | 8 | m2_chronos2_brent | 114 | 0.0696 [0.0567, 0.0853] | 0.68 [0.56, 0.77] | 0.82 [0.74, 0.89] | 0.10 [0.04, 0.17] | 0.23 [0.13, 0.34] |
| soybean_oil | 8 | m3_driver | 114 | 0.0707 [0.0580, 0.0869] | 0.76 [0.65, 0.86] | 0.85 [0.76, 0.92] | 0.06 [0.02, 0.11] | 0.18 [0.09, 0.28] |
| soybean_oil | 8 | m4_bps | 114 | 0.0698 [0.0574, 0.0846] | 0.75 [0.64, 0.85] | 0.89 [0.80, 0.96] | 0.07 [0.02, 0.13] | 0.18 [0.09, 0.28] |
| soybean_oil | 8 | m5_linear_pool | 114 | 0.0689 [0.0561, 0.0844] | 0.67 [0.55, 0.76] | 0.77 [0.67, 0.86] | 0.10 [0.04, 0.17] | 0.24 [0.15, 0.35] |
| soybean_oil | 13 | m0_random_walk | 112 | 0.0956 [0.0746, 0.1242] | 0.68 [0.54, 0.79] | 0.79 [0.67, 0.88] | 0.15 [0.06, 0.26] | 0.17 [0.08, 0.29] |
| soybean_oil | 13 | m1_chronos2 | 112 | 0.0934 [0.0732, 0.1197] | 0.69 [0.57, 0.79] | 0.79 [0.69, 0.88] | 0.11 [0.04, 0.18] | 0.21 [0.11, 0.33] |
| soybean_oil | 13 | m2_chronos2_brent | 112 | 0.0945 [0.0741, 0.1208] | 0.70 [0.58, 0.79] | 0.83 [0.73, 0.91] | 0.11 [0.04, 0.18] | 0.20 [0.10, 0.32] |
| soybean_oil | 13 | m3_driver | 112 | 0.0962 [0.0757, 0.1242] | 0.73 [0.61, 0.84] | 0.84 [0.72, 0.93] | 0.11 [0.04, 0.19] | 0.16 [0.07, 0.28] |
| soybean_oil | 13 | m4_bps | 112 | 0.0968 [0.0771, 0.1223] | 0.80 [0.70, 0.89] | 0.87 [0.76, 0.95] | 0.05 [0.01, 0.12] | 0.14 [0.06, 0.25] |
| soybean_oil | 13 | m5_linear_pool | 112 | 0.0936 [0.0734, 0.1205] | 0.71 [0.60, 0.81] | 0.83 [0.73, 0.91] | 0.10 [0.04, 0.18] | 0.19 [0.10, 0.30] |
| all | 1 | m0_random_walk | 115 | 0.0220 [0.0184, 0.0264] | 0.77 [0.67, 0.85] | 0.87 [0.80, 0.92] | 0.10 [0.05, 0.16] | 0.13 [0.08, 0.19] |
| all | 1 | m1_chronos2 | 115 | 0.0219 [0.0184, 0.0263] | 0.78 [0.70, 0.85] | 0.87 [0.81, 0.92] | 0.10 [0.06, 0.15] | 0.12 [0.07, 0.18] |
| all | 1 | m2_chronos2_brent | 115 | 0.0221 [0.0186, 0.0266] | 0.80 [0.72, 0.86] | 0.90 [0.84, 0.94] | 0.09 [0.05, 0.14] | 0.11 [0.07, 0.16] |
| all | 1 | m3_driver | 115 | 0.0221 [0.0186, 0.0264] | 0.80 [0.71, 0.87] | 0.87 [0.80, 0.92] | 0.08 [0.04, 0.13] | 0.12 [0.07, 0.17] |
| all | 1 | m4_bps | 115 | 0.0220 [0.0187, 0.0260] | 0.81 [0.73, 0.88] | 0.91 [0.87, 0.95] | 0.08 [0.04, 0.13] | 0.11 [0.06, 0.17] |
| all | 1 | m5_linear_pool | 115 | 0.0219 [0.0184, 0.0262] | 0.80 [0.73, 0.87] | 0.90 [0.85, 0.94] | 0.08 [0.04, 0.12] | 0.12 [0.07, 0.17] |
| all | 4 | m0_random_walk | 115 | 0.0456 [0.0390, 0.0539] | 0.76 [0.68, 0.82] | 0.87 [0.81, 0.92] | 0.10 [0.07, 0.16] | 0.14 [0.09, 0.20] |
| all | 4 | m1_chronos2 | 115 | 0.0446 [0.0376, 0.0533] | 0.74 [0.67, 0.80] | 0.82 [0.75, 0.88] | 0.09 [0.06, 0.14] | 0.17 [0.11, 0.24] |
| all | 4 | m2_chronos2_brent | 115 | 0.0448 [0.0378, 0.0537] | 0.76 [0.68, 0.82] | 0.86 [0.79, 0.91] | 0.09 [0.05, 0.13] | 0.16 [0.10, 0.23] |
| all | 4 | m3_driver | 115 | 0.0457 [0.0392, 0.0540] | 0.79 [0.72, 0.85] | 0.89 [0.84, 0.93] | 0.08 [0.05, 0.12] | 0.13 [0.08, 0.19] |
| all | 4 | m4_bps | 115 | 0.0456 [0.0390, 0.0540] | 0.80 [0.73, 0.86] | 0.89 [0.83, 0.94] | 0.09 [0.05, 0.13] | 0.11 [0.07, 0.17] |
| all | 4 | m5_linear_pool | 115 | 0.0447 [0.0377, 0.0532] | 0.76 [0.68, 0.81] | 0.84 [0.77, 0.90] | 0.09 [0.05, 0.13] | 0.16 [0.10, 0.22] |
| all | 8 | m0_random_walk | 114 | 0.0704 [0.0597, 0.0843] | 0.74 [0.65, 0.82] | 0.86 [0.79, 0.91] | 0.09 [0.04, 0.15] | 0.17 [0.10, 0.25] |
| all | 8 | m1_chronos2 | 114 | 0.0695 [0.0586, 0.0834] | 0.69 [0.60, 0.77] | 0.79 [0.71, 0.86] | 0.11 [0.06, 0.17] | 0.20 [0.13, 0.29] |
| all | 8 | m2_chronos2_brent | 114 | 0.0697 [0.0586, 0.0835] | 0.72 [0.63, 0.79] | 0.84 [0.77, 0.90] | 0.10 [0.05, 0.17] | 0.18 [0.11, 0.26] |
| all | 8 | m3_driver | 114 | 0.0712 [0.0608, 0.0846] | 0.79 [0.71, 0.86] | 0.88 [0.82, 0.93] | 0.07 [0.03, 0.12] | 0.14 [0.08, 0.21] |
| all | 8 | m4_bps | 114 | 0.0708 [0.0603, 0.0845] | 0.80 [0.71, 0.87] | 0.90 [0.84, 0.95] | 0.07 [0.03, 0.13] | 0.13 [0.07, 0.20] |
| all | 8 | m5_linear_pool | 114 | 0.0696 [0.0588, 0.0833] | 0.72 [0.63, 0.80] | 0.82 [0.75, 0.89] | 0.09 [0.04, 0.14] | 0.19 [0.12, 0.28] |
| all | 13 | m0_random_walk | 112 | 0.0937 [0.0787, 0.1138] | 0.74 [0.64, 0.82] | 0.85 [0.78, 0.91] | 0.12 [0.05, 0.20] | 0.15 [0.08, 0.23] |
| all | 13 | m1_chronos2 | 112 | 0.0925 [0.0774, 0.1123] | 0.72 [0.62, 0.80] | 0.83 [0.75, 0.90] | 0.09 [0.04, 0.15] | 0.19 [0.11, 0.29] |
| all | 13 | m2_chronos2_brent | 112 | 0.0930 [0.0778, 0.1124] | 0.73 [0.64, 0.80] | 0.86 [0.79, 0.92] | 0.10 [0.04, 0.17] | 0.17 [0.10, 0.27] |
| all | 13 | m3_driver | 112 | 0.0946 [0.0792, 0.1147] | 0.79 [0.71, 0.87] | 0.88 [0.81, 0.93] | 0.08 [0.03, 0.14] | 0.13 [0.06, 0.21] |
| all | 13 | m4_bps | 112 | 0.0956 [0.0804, 0.1159] | 0.82 [0.74, 0.89] | 0.89 [0.82, 0.95] | 0.07 [0.03, 0.13] | 0.11 [0.04, 0.18] |
| all | 13 | m5_linear_pool | 112 | 0.0923 [0.0770, 0.1120] | 0.76 [0.67, 0.84] | 0.87 [0.80, 0.92] | 0.08 [0.03, 0.15] | 0.16 [0.08, 0.25] |

## CRPS comparisons

`diff` = baseline CRPS - candidate CRPS per origin (positive = candidate better); `relative` = diff / baseline mean CRPS. `n_eff` is the AR(1) effective sample size of the differences.

### Primary: m4_bps vs m2_chronos2_brent, h = 4 weeks

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 4 | 115 | 97.0000 | -0.0023 [-0.0038, -0.0004] | -5.1% [-8.5%, -1.0%] | m2_chronos2_brent better |
| soybean_oil | 4 | 115 | 80.8000 | 0.0007 [-0.0010, 0.0027] | +1.5% [-2.3%, +6.0%] | no detectable difference at this power |
| all | 4 | 115 | 74.1000 | -0.0008 [-0.0021, 0.0008] | -1.8% [-4.8%, +1.8%] | no detectable difference at this power |

### All pairs and horizons (secondary)

#### m4_bps vs m2_chronos2_brent

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | -0.0007 [-0.0016, 0.0004] | -2.9% [-6.9%, +1.7%] | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 97.0000 | -0.0023 [-0.0038, -0.0004] | -5.1% [-8.5%, -1.0%] | m2_chronos2_brent better |
| palm_oil_usd | 8 | 114 | 60.6000 | -0.0022 [-0.0054, 0.0016] | -3.2% [-7.7%, +2.2%] | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 28.9000 | -0.0030 [-0.0107, 0.0049] | -3.2% [-11.7%, +5.3%] | no detectable difference at this power |
| soybean_oil | 1 | 115 | 84.0000 | 0.0009 [-0.0004, 0.0026] | +4.3% [-2.0%, +12.5%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 80.8000 | 0.0007 [-0.0010, 0.0027] | +1.5% [-2.3%, +6.0%] | no detectable difference at this power |
| soybean_oil | 8 | 114 | 97.9000 | -0.0001 [-0.0027, 0.0029] | -0.2% [-3.8%, +4.1%] | no detectable difference at this power |
| soybean_oil | 13 | 112 | 37.8000 | -0.0023 [-0.0072, 0.0034] | -2.5% [-7.6%, +3.6%] | no detectable difference at this power |
| all | 1 | 115 | 108.0000 | 0.0001 [-0.0007, 0.0011] | +0.5% [-3.0%, +4.8%] | no detectable difference at this power |
| all | 4 | 115 | 74.1000 | -0.0008 [-0.0021, 0.0008] | -1.8% [-4.8%, +1.8%] | no detectable difference at this power |
| all | 8 | 114 | 69.3000 | -0.0012 [-0.0035, 0.0017] | -1.7% [-5.1%, +2.4%] | no detectable difference at this power |
| all | 13 | 112 | 31.0000 | -0.0026 [-0.0079, 0.0031] | -2.8% [-8.5%, +3.3%] | no detectable difference at this power |

#### m4_bps vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | -0.0004 [-0.0011, 0.0003] | -1.8% [-4.8%, +1.3%] | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 99.7000 | -0.0019 [-0.0032, -0.0005] | -4.2% [-7.0%, -1.1%] | m1_chronos2 better |
| palm_oil_usd | 8 | 114 | 59.8000 | -0.0017 [-0.0047, 0.0016] | -2.4% [-6.7%, +2.3%] | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 29.5000 | -0.0028 [-0.0103, 0.0048] | -3.1% [-11.2%, +5.3%] | no detectable difference at this power |
| soybean_oil | 1 | 115 | 75.9000 | 0.0002 [-0.0008, 0.0012] | +1.0% [-3.8%, +5.8%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 90.5000 | -0.0002 [-0.0015, 0.0014] | -0.4% [-3.4%, +3.3%] | no detectable difference at this power |
| soybean_oil | 8 | 114 | 68.6000 | -0.0009 [-0.0036, 0.0026] | -1.3% [-5.3%, +3.8%] | no detectable difference at this power |
| soybean_oil | 13 | 112 | 31.2000 | -0.0034 [-0.0091, 0.0033] | -3.7% [-9.8%, +3.5%] | no detectable difference at this power |
| all | 1 | 115 | 81.8000 | -0.0001 [-0.0007, 0.0005] | -0.5% [-3.1%, +2.4%] | no detectable difference at this power |
| all | 4 | 115 | 73.7000 | -0.0010 [-0.0021, 0.0003] | -2.3% [-4.8%, +0.7%] | no detectable difference at this power |
| all | 8 | 114 | 58.2000 | -0.0013 [-0.0035, 0.0014] | -1.9% [-5.1%, +2.0%] | no detectable difference at this power |
| all | 13 | 112 | 28.5000 | -0.0031 [-0.0084, 0.0027] | -3.4% [-9.0%, +2.9%] | no detectable difference at this power |

#### m4_bps vs m5_linear_pool

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | -0.0003 [-0.0009, 0.0003] | -1.3% [-3.8%, +1.3%] | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 95.8000 | -0.0015 [-0.0027, -0.0004] | -3.4% [-5.9%, -0.9%] | m5_linear_pool better |
| palm_oil_usd | 8 | 114 | 52.4000 | -0.0016 [-0.0043, 0.0012] | -2.3% [-6.1%, +1.7%] | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 19.9000 | -0.0034 [-0.0101, 0.0030] | -3.7% [-11.1%, +3.3%] | no detectable difference at this power |
| soybean_oil | 1 | 115 | 88.3000 | 0.0000 [-0.0006, 0.0006] | +0.2% [-2.7%, +3.1%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 104.4000 | -0.0004 [-0.0013, 0.0007] | -0.9% [-2.9%, +1.6%] | no detectable difference at this power |
| soybean_oil | 8 | 114 | 66.5000 | -0.0008 [-0.0034, 0.0026] | -1.2% [-5.0%, +3.7%] | no detectable difference at this power |
| soybean_oil | 13 | 112 | 31.9000 | -0.0032 [-0.0080, 0.0022] | -3.4% [-8.5%, +2.3%] | no detectable difference at this power |
| all | 1 | 115 | 89.1000 | -0.0001 [-0.0005, 0.0003] | -0.6% [-2.5%, +1.4%] | no detectable difference at this power |
| all | 4 | 115 | 77.3000 | -0.0010 [-0.0018, -0.0000] | -2.2% [-4.1%, 0.0%] | m5_linear_pool better |
| all | 8 | 114 | 53.9000 | -0.0012 [-0.0033, 0.0012] | -1.7% [-4.7%, +1.8%] | no detectable difference at this power |
| all | 13 | 112 | 26.0000 | -0.0033 [-0.0076, 0.0013] | -3.6% [-8.3%, +1.4%] | no detectable difference at this power |

#### m2_chronos2_brent vs m1_chronos2

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | 0.0002 [-0.0005, 0.0009] | +1.1% [-2.1%, +3.8%] | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 115.0000 | 0.0004 [-0.0006, 0.0012] | +0.8% [-1.4%, +2.7%] | no detectable difference at this power |
| palm_oil_usd | 8 | 114 | 61.7000 | 0.0005 [-0.0012, 0.0022] | +0.8% [-1.8%, +3.2%] | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 48.7000 | 0.0001 [-0.0025, 0.0028] | +0.2% [-2.8%, +3.1%] | no detectable difference at this power |
| soybean_oil | 1 | 115 | 88.1000 | -0.0007 [-0.0019, 0.0002] | -3.5% [-9.4%, +0.9%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 86.9000 | -0.0008 [-0.0022, 0.0003] | -1.9% [-5.1%, +0.7%] | no detectable difference at this power |
| soybean_oil | 8 | 114 | 69.7000 | -0.0008 [-0.0026, 0.0010] | -1.1% [-3.8%, +1.5%] | no detectable difference at this power |
| soybean_oil | 13 | 112 | 53.0000 | -0.0011 [-0.0037, 0.0013] | -1.2% [-4.0%, +1.4%] | no detectable difference at this power |
| all | 1 | 115 | 115.0000 | -0.0002 [-0.0009, 0.0004] | -1.1% [-4.2%, +1.6%] | no detectable difference at this power |
| all | 4 | 115 | 115.0000 | -0.0002 [-0.0011, 0.0005] | -0.5% [-2.4%, +1.1%] | no detectable difference at this power |
| all | 8 | 114 | 72.0000 | -0.0001 [-0.0014, 0.0012] | -0.2% [-2.0%, +1.7%] | no detectable difference at this power |
| all | 13 | 112 | 52.0000 | -0.0005 [-0.0024, 0.0014] | -0.5% [-2.6%, +1.5%] | no detectable difference at this power |

#### m1_chronos2 vs m0_random_walk

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | 0.0003 [-0.0006, 0.0012] | +1.4% [-2.4%, +5.2%] | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 115.0000 | 0.0016 [0.0001, 0.0029] | +3.3% [+0.2%, +6.1%] | m1_chronos2 better |
| palm_oil_usd | 8 | 114 | 113.3000 | -0.0000 [-0.0024, 0.0019] | -0.1% [-3.4%, +2.8%] | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 45.0000 | 0.0003 [-0.0044, 0.0046] | +0.3% [-4.8%, +5.0%] | no detectable difference at this power |
| soybean_oil | 1 | 115 | 83.3000 | -0.0002 [-0.0016, 0.0013] | -1.0% [-7.8%, +6.5%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 96.6000 | 0.0005 [-0.0019, 0.0028] | +1.1% [-4.2%, +6.2%] | no detectable difference at this power |
| soybean_oil | 8 | 114 | 50.9000 | 0.0018 [-0.0026, 0.0072] | +2.6% [-3.7%, +10.2%] | no detectable difference at this power |
| soybean_oil | 13 | 112 | 41.4000 | 0.0022 [-0.0044, 0.0090] | +2.3% [-4.6%, +9.4%] | no detectable difference at this power |
| all | 1 | 115 | 74.1000 | 0.0001 [-0.0008, 0.0009] | +0.3% [-3.5%, +4.1%] | no detectable difference at this power |
| all | 4 | 115 | 105.6000 | 0.0010 [-0.0005, 0.0023] | +2.2% [-1.0%, +5.0%] | no detectable difference at this power |
| all | 8 | 114 | 59.6000 | 0.0009 [-0.0020, 0.0036] | +1.3% [-2.8%, +5.2%] | no detectable difference at this power |
| all | 13 | 112 | 41.1000 | 0.0012 [-0.0031, 0.0054] | +1.3% [-3.3%, +5.7%] | no detectable difference at this power |

#### m3_driver vs m0_random_walk

| series_id | horizon | n | n_eff | diff [95% CI] | relative [95% CI] | verdict |
|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 108.3000 | -0.0002 [-0.0005, 0.0002] | -0.7% [-2.2%, +0.9%] | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 98.2000 | -0.0005 [-0.0011, 0.0004] | -1.0% [-2.5%, +0.8%] | no detectable difference at this power |
| palm_oil_usd | 8 | 114 | 56.6000 | -0.0016 [-0.0032, -0.0001] | -2.4% [-4.6%, -0.1%] | m0_random_walk better |
| palm_oil_usd | 13 | 112 | 41.2000 | -0.0011 [-0.0074, 0.0051] | -1.2% [-8.1%, +5.5%] | no detectable difference at this power |
| soybean_oil | 1 | 115 | 115.0000 | -0.0001 [-0.0003, 0.0000] | -0.7% [-1.4%, +0.2%] | no detectable difference at this power |
| soybean_oil | 4 | 115 | 115.0000 | 0.0003 [-0.0006, 0.0012] | +0.6% [-1.3%, +2.8%] | no detectable difference at this power |
| soybean_oil | 8 | 114 | 34.6000 | 0.0001 [-0.0022, 0.0028] | +0.1% [-3.1%, +4.0%] | no detectable difference at this power |
| soybean_oil | 13 | 112 | 39.7000 | -0.0006 [-0.0024, 0.0015] | -0.6% [-2.5%, +1.6%] | no detectable difference at this power |
| all | 1 | 115 | 106.9000 | -0.0001 [-0.0004, 0.0001] | -0.7% [-1.7%, +0.4%] | no detectable difference at this power |
| all | 4 | 115 | 109.9000 | -0.0001 [-0.0008, 0.0007] | -0.2% [-1.7%, +1.5%] | no detectable difference at this power |
| all | 8 | 114 | 38.9000 | -0.0008 [-0.0020, 0.0007] | -1.1% [-2.8%, +1.0%] | no detectable difference at this power |
| all | 13 | 112 | 37.9000 | -0.0009 [-0.0047, 0.0030] | -0.9% [-5.0%, +3.2%] | no detectable difference at this power |

## Calibration comparisons

Coverage of the central 80% and 90% intervals, paired on the same origins: `candidate - baseline` > 0 means the candidate's interval holds the outcome more often. Which is better depends on where each sits against the nominal level, so read it with the per-model coverage CIs above.

### m4_bps vs m2_chronos2_brent

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 115 | 0.78 | 0.84 | 0.061 [0.009, 0.122] | m4_bps covers more |
| palm_oil_usd | 1 | 90% | 115 | 0.90 | 0.91 | 0.017 [-0.043, 0.061] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 115 | 0.78 | 0.83 | 0.052 [-0.009, 0.122] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 115 | 0.88 | 0.91 | 0.035 [-0.026, 0.096] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 114 | 0.76 | 0.84 | 0.079 [0.035, 0.132] | m4_bps covers more |
| palm_oil_usd | 8 | 90% | 114 | 0.86 | 0.92 | 0.061 [0.018, 0.114] | m4_bps covers more |
| palm_oil_usd | 13 | 80% | 112 | 0.76 | 0.84 | 0.080 [0.018, 0.161] | m4_bps covers more |
| palm_oil_usd | 13 | 90% | 112 | 0.88 | 0.92 | 0.036 [-0.009, 0.089] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 115 | 0.81 | 0.78 | -0.026 [-0.087, 0.035] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 115 | 0.90 | 0.91 | 0.017 [-0.026, 0.061] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 115 | 0.73 | 0.77 | 0.035 [-0.009, 0.096] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 115 | 0.83 | 0.87 | 0.035 [0.009, 0.078] | m4_bps covers more |
| soybean_oil | 8 | 80% | 114 | 0.68 | 0.75 | 0.079 [0.018, 0.149] | m4_bps covers more |
| soybean_oil | 8 | 90% | 114 | 0.82 | 0.89 | 0.061 [0.018, 0.123] | m4_bps covers more |
| soybean_oil | 13 | 80% | 112 | 0.70 | 0.80 | 0.107 [0.054, 0.179] | m4_bps covers more |
| soybean_oil | 13 | 90% | 112 | 0.83 | 0.87 | 0.036 [-0.018, 0.098] | no detectable difference at this power |
| all | 1 | 80% | 115 | 0.80 | 0.81 | 0.017 [-0.022, 0.061] | no detectable difference at this power |
| all | 1 | 90% | 115 | 0.90 | 0.91 | 0.017 [-0.017, 0.048] | no detectable difference at this power |
| all | 4 | 80% | 115 | 0.76 | 0.80 | 0.043 [0.000, 0.100] | no detectable difference at this power |
| all | 4 | 90% | 115 | 0.86 | 0.89 | 0.035 [0.000, 0.074] | no detectable difference at this power |
| all | 8 | 80% | 114 | 0.72 | 0.80 | 0.079 [0.039, 0.123] | m4_bps covers more |
| all | 8 | 90% | 114 | 0.84 | 0.90 | 0.061 [0.022, 0.110] | m4_bps covers more |
| all | 13 | 80% | 112 | 0.73 | 0.82 | 0.094 [0.049, 0.152] | m4_bps covers more |
| all | 13 | 90% | 112 | 0.86 | 0.89 | 0.036 [0.000, 0.080] | no detectable difference at this power |

### m4_bps vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 115 | 0.77 | 0.84 | 0.078 [0.026, 0.139] | m4_bps covers more |
| palm_oil_usd | 1 | 90% | 115 | 0.86 | 0.91 | 0.052 [0.000, 0.104] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 115 | 0.77 | 0.83 | 0.061 [0.017, 0.113] | m4_bps covers more |
| palm_oil_usd | 4 | 90% | 115 | 0.84 | 0.91 | 0.070 [0.026, 0.122] | m4_bps covers more |
| palm_oil_usd | 8 | 80% | 114 | 0.73 | 0.84 | 0.114 [0.070, 0.167] | m4_bps covers more |
| palm_oil_usd | 8 | 90% | 114 | 0.82 | 0.92 | 0.096 [0.044, 0.167] | m4_bps covers more |
| palm_oil_usd | 13 | 80% | 112 | 0.75 | 0.84 | 0.089 [0.027, 0.152] | m4_bps covers more |
| palm_oil_usd | 13 | 90% | 112 | 0.87 | 0.92 | 0.054 [0.009, 0.107] | m4_bps covers more |
| soybean_oil | 1 | 80% | 115 | 0.79 | 0.78 | -0.009 [-0.052, 0.035] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 115 | 0.88 | 0.91 | 0.035 [0.000, 0.078] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 115 | 0.70 | 0.77 | 0.061 [0.017, 0.139] | m4_bps covers more |
| soybean_oil | 4 | 90% | 115 | 0.80 | 0.87 | 0.070 [0.026, 0.122] | m4_bps covers more |
| soybean_oil | 8 | 80% | 114 | 0.66 | 0.75 | 0.096 [0.035, 0.175] | m4_bps covers more |
| soybean_oil | 8 | 90% | 114 | 0.75 | 0.89 | 0.132 [0.061, 0.219] | m4_bps covers more |
| soybean_oil | 13 | 80% | 112 | 0.69 | 0.80 | 0.116 [0.062, 0.188] | m4_bps covers more |
| soybean_oil | 13 | 90% | 112 | 0.79 | 0.87 | 0.071 [0.018, 0.143] | m4_bps covers more |
| all | 1 | 80% | 115 | 0.78 | 0.81 | 0.035 [0.000, 0.070] | no detectable difference at this power |
| all | 1 | 90% | 115 | 0.87 | 0.91 | 0.043 [0.013, 0.074] | m4_bps covers more |
| all | 4 | 80% | 115 | 0.74 | 0.80 | 0.061 [0.022, 0.117] | m4_bps covers more |
| all | 4 | 90% | 115 | 0.82 | 0.89 | 0.070 [0.039, 0.109] | m4_bps covers more |
| all | 8 | 80% | 114 | 0.69 | 0.80 | 0.105 [0.070, 0.154] | m4_bps covers more |
| all | 8 | 90% | 114 | 0.79 | 0.90 | 0.114 [0.066, 0.180] | m4_bps covers more |
| all | 13 | 80% | 112 | 0.72 | 0.82 | 0.103 [0.071, 0.143] | m4_bps covers more |
| all | 13 | 90% | 112 | 0.83 | 0.89 | 0.062 [0.022, 0.112] | m4_bps covers more |

### m4_bps vs m5_linear_pool

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 115 | 0.77 | 0.84 | 0.070 [0.017, 0.122] | m4_bps covers more |
| palm_oil_usd | 1 | 90% | 115 | 0.89 | 0.91 | 0.026 [-0.009, 0.070] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 115 | 0.78 | 0.83 | 0.052 [0.009, 0.104] | m4_bps covers more |
| palm_oil_usd | 4 | 90% | 115 | 0.87 | 0.91 | 0.043 [0.000, 0.087] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 114 | 0.78 | 0.84 | 0.061 [0.018, 0.114] | m4_bps covers more |
| palm_oil_usd | 8 | 90% | 114 | 0.88 | 0.92 | 0.044 [0.000, 0.105] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 112 | 0.80 | 0.84 | 0.036 [-0.018, 0.098] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 112 | 0.90 | 0.92 | 0.018 [-0.036, 0.071] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 115 | 0.83 | 0.78 | -0.043 [-0.096, 0.000] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 115 | 0.91 | 0.91 | 0.000 [-0.035, 0.035] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 115 | 0.73 | 0.77 | 0.035 [0.009, 0.078] | m4_bps covers more |
| soybean_oil | 4 | 90% | 115 | 0.82 | 0.87 | 0.052 [0.017, 0.096] | m4_bps covers more |
| soybean_oil | 8 | 80% | 114 | 0.67 | 0.75 | 0.088 [0.026, 0.158] | m4_bps covers more |
| soybean_oil | 8 | 90% | 114 | 0.77 | 0.89 | 0.114 [0.053, 0.193] | m4_bps covers more |
| soybean_oil | 13 | 80% | 112 | 0.71 | 0.80 | 0.089 [0.036, 0.152] | m4_bps covers more |
| soybean_oil | 13 | 90% | 112 | 0.83 | 0.87 | 0.036 [-0.009, 0.089] | no detectable difference at this power |
| all | 1 | 80% | 115 | 0.80 | 0.81 | 0.013 [-0.026, 0.048] | no detectable difference at this power |
| all | 1 | 90% | 115 | 0.90 | 0.91 | 0.013 [-0.013, 0.039] | no detectable difference at this power |
| all | 4 | 80% | 115 | 0.76 | 0.80 | 0.043 [0.009, 0.087] | m4_bps covers more |
| all | 4 | 90% | 115 | 0.84 | 0.89 | 0.048 [0.022, 0.078] | m4_bps covers more |
| all | 8 | 80% | 114 | 0.72 | 0.80 | 0.075 [0.035, 0.123] | m4_bps covers more |
| all | 8 | 90% | 114 | 0.82 | 0.90 | 0.079 [0.031, 0.140] | m4_bps covers more |
| all | 13 | 80% | 112 | 0.76 | 0.82 | 0.062 [0.022, 0.107] | m4_bps covers more |
| all | 13 | 90% | 112 | 0.87 | 0.89 | 0.027 [-0.013, 0.076] | no detectable difference at this power |

### m2_chronos2_brent vs m1_chronos2

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 115 | 0.77 | 0.78 | 0.017 [-0.026, 0.061] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 115 | 0.86 | 0.90 | 0.035 [-0.017, 0.096] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 115 | 0.77 | 0.78 | 0.009 [-0.026, 0.052] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 115 | 0.84 | 0.88 | 0.035 [-0.009, 0.087] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 114 | 0.73 | 0.76 | 0.035 [-0.009, 0.079] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 114 | 0.82 | 0.86 | 0.035 [-0.009, 0.088] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 112 | 0.75 | 0.76 | 0.009 [-0.054, 0.071] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 112 | 0.87 | 0.88 | 0.018 [0.000, 0.045] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 115 | 0.79 | 0.81 | 0.017 [-0.035, 0.070] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 115 | 0.88 | 0.90 | 0.017 [-0.017, 0.052] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 115 | 0.70 | 0.73 | 0.026 [0.000, 0.061] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 115 | 0.80 | 0.83 | 0.035 [0.009, 0.078] | m2_chronos2_brent covers more |
| soybean_oil | 8 | 80% | 114 | 0.66 | 0.68 | 0.018 [-0.018, 0.061] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 114 | 0.75 | 0.82 | 0.070 [0.018, 0.132] | m2_chronos2_brent covers more |
| soybean_oil | 13 | 80% | 112 | 0.69 | 0.70 | 0.009 [-0.018, 0.045] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 112 | 0.79 | 0.83 | 0.036 [0.009, 0.071] | m2_chronos2_brent covers more |
| all | 1 | 80% | 115 | 0.78 | 0.80 | 0.017 [-0.017, 0.052] | no detectable difference at this power |
| all | 1 | 90% | 115 | 0.87 | 0.90 | 0.026 [-0.009, 0.065] | no detectable difference at this power |
| all | 4 | 80% | 115 | 0.74 | 0.76 | 0.017 [-0.004, 0.043] | no detectable difference at this power |
| all | 4 | 90% | 115 | 0.82 | 0.86 | 0.035 [0.013, 0.061] | m2_chronos2_brent covers more |
| all | 8 | 80% | 114 | 0.69 | 0.72 | 0.026 [0.000, 0.057] | no detectable difference at this power |
| all | 8 | 90% | 114 | 0.79 | 0.84 | 0.053 [0.013, 0.096] | m2_chronos2_brent covers more |
| all | 13 | 80% | 112 | 0.72 | 0.73 | 0.009 [-0.031, 0.049] | no detectable difference at this power |
| all | 13 | 90% | 112 | 0.83 | 0.86 | 0.027 [0.009, 0.049] | m2_chronos2_brent covers more |

### m1_chronos2 vs m0_random_walk

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 115 | 0.75 | 0.77 | 0.017 [-0.035, 0.070] | no detectable difference at this power |
| palm_oil_usd | 1 | 90% | 115 | 0.85 | 0.86 | 0.009 [-0.043, 0.078] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 115 | 0.79 | 0.77 | -0.017 [-0.070, 0.026] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 115 | 0.90 | 0.84 | -0.052 [-0.113, 0.000] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 114 | 0.81 | 0.73 | -0.079 [-0.140, -0.018] | m1_chronos2 covers less |
| palm_oil_usd | 8 | 90% | 114 | 0.89 | 0.82 | -0.061 [-0.123, -0.009] | m1_chronos2 covers less |
| palm_oil_usd | 13 | 80% | 112 | 0.79 | 0.75 | -0.045 [-0.107, 0.018] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 112 | 0.92 | 0.87 | -0.054 [-0.098, -0.018] | m1_chronos2 covers less |
| soybean_oil | 1 | 80% | 115 | 0.78 | 0.79 | 0.009 [-0.070, 0.087] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 115 | 0.88 | 0.88 | 0.000 [-0.061, 0.070] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 115 | 0.72 | 0.70 | -0.017 [-0.078, 0.035] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 115 | 0.85 | 0.80 | -0.052 [-0.113, 0.000] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 114 | 0.68 | 0.66 | -0.018 [-0.079, 0.044] | no detectable difference at this power |
| soybean_oil | 8 | 90% | 114 | 0.82 | 0.75 | -0.070 [-0.132, -0.018] | m1_chronos2 covers less |
| soybean_oil | 13 | 80% | 112 | 0.68 | 0.69 | 0.009 [-0.089, 0.107] | no detectable difference at this power |
| soybean_oil | 13 | 90% | 112 | 0.79 | 0.79 | 0.009 [-0.071, 0.089] | no detectable difference at this power |
| all | 1 | 80% | 115 | 0.77 | 0.78 | 0.013 [-0.035, 0.061] | no detectable difference at this power |
| all | 1 | 90% | 115 | 0.87 | 0.87 | 0.004 [-0.030, 0.052] | no detectable difference at this power |
| all | 4 | 80% | 115 | 0.76 | 0.74 | -0.017 [-0.061, 0.022] | no detectable difference at this power |
| all | 4 | 90% | 115 | 0.87 | 0.82 | -0.052 [-0.096, -0.013] | m1_chronos2 covers less |
| all | 8 | 80% | 114 | 0.74 | 0.69 | -0.048 [-0.096, -0.004] | m1_chronos2 covers less |
| all | 8 | 90% | 114 | 0.86 | 0.79 | -0.066 [-0.105, -0.031] | m1_chronos2 covers less |
| all | 13 | 80% | 112 | 0.74 | 0.72 | -0.018 [-0.080, 0.045] | no detectable difference at this power |
| all | 13 | 90% | 112 | 0.85 | 0.83 | -0.022 [-0.076, 0.027] | no detectable difference at this power |

### m3_driver vs m0_random_walk

| series_id | horizon | level | n | baseline | candidate | candidate - baseline [95% CI] | verdict |
|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 80% | 115 | 0.75 | 0.80 | 0.052 [0.017, 0.096] | m3_driver covers more |
| palm_oil_usd | 1 | 90% | 115 | 0.85 | 0.85 | 0.000 [0.000, 0.000] | no detectable difference at this power |
| palm_oil_usd | 4 | 80% | 115 | 0.79 | 0.82 | 0.026 [0.000, 0.061] | no detectable difference at this power |
| palm_oil_usd | 4 | 90% | 115 | 0.90 | 0.91 | 0.017 [0.000, 0.043] | no detectable difference at this power |
| palm_oil_usd | 8 | 80% | 114 | 0.81 | 0.82 | 0.009 [0.000, 0.026] | no detectable difference at this power |
| palm_oil_usd | 8 | 90% | 114 | 0.89 | 0.90 | 0.018 [0.000, 0.044] | no detectable difference at this power |
| palm_oil_usd | 13 | 80% | 112 | 0.79 | 0.85 | 0.054 [-0.009, 0.116] | no detectable difference at this power |
| palm_oil_usd | 13 | 90% | 112 | 0.92 | 0.91 | -0.009 [-0.045, 0.018] | no detectable difference at this power |
| soybean_oil | 1 | 80% | 115 | 0.78 | 0.80 | 0.017 [0.000, 0.043] | no detectable difference at this power |
| soybean_oil | 1 | 90% | 115 | 0.88 | 0.88 | 0.000 [-0.026, 0.026] | no detectable difference at this power |
| soybean_oil | 4 | 80% | 115 | 0.72 | 0.77 | 0.043 [0.000, 0.096] | no detectable difference at this power |
| soybean_oil | 4 | 90% | 115 | 0.85 | 0.86 | 0.009 [-0.017, 0.043] | no detectable difference at this power |
| soybean_oil | 8 | 80% | 114 | 0.68 | 0.76 | 0.088 [0.035, 0.149] | m3_driver covers more |
| soybean_oil | 8 | 90% | 114 | 0.82 | 0.85 | 0.026 [-0.018, 0.070] | no detectable difference at this power |
| soybean_oil | 13 | 80% | 112 | 0.68 | 0.73 | 0.054 [0.018, 0.098] | m3_driver covers more |
| soybean_oil | 13 | 90% | 112 | 0.79 | 0.84 | 0.054 [0.009, 0.107] | m3_driver covers more |
| all | 1 | 80% | 115 | 0.77 | 0.80 | 0.035 [0.017, 0.057] | m3_driver covers more |
| all | 1 | 90% | 115 | 0.87 | 0.87 | 0.000 [-0.013, 0.013] | no detectable difference at this power |
| all | 4 | 80% | 115 | 0.76 | 0.79 | 0.035 [0.013, 0.061] | m3_driver covers more |
| all | 4 | 90% | 115 | 0.87 | 0.89 | 0.013 [-0.004, 0.035] | no detectable difference at this power |
| all | 8 | 80% | 114 | 0.74 | 0.79 | 0.048 [0.022, 0.083] | m3_driver covers more |
| all | 8 | 90% | 114 | 0.86 | 0.88 | 0.022 [0.000, 0.053] | no detectable difference at this power |
| all | 13 | 80% | 112 | 0.74 | 0.79 | 0.054 [0.013, 0.098] | m3_driver covers more |
| all | 13 | 90% | 112 | 0.85 | 0.88 | 0.022 [-0.004, 0.054] | no detectable difference at this power |

## By regime

Mean CRPS by window, with origins assigned by their date (at long horizons an origin near a boundary resolves in the next window). The post-release windows are the only ones where Chronos-2's pretraining cannot have seen the outcomes; they are small, so read them as a check, not a verdict.

| series_id | horizon | model | window | n | CRPS [95% CI] |
|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | calm 2018-19 | 26 | 0.0183 [0.0115, 0.0237] |
| palm_oil_usd | 1 | m1_chronos2 | calm 2018-19 | 26 | 0.0170 [0.0110, 0.0217] |
| palm_oil_usd | 1 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0172 [0.0114, 0.0222] |
| palm_oil_usd | 1 | m3_driver | calm 2018-19 | 26 | 0.0188 [0.0122, 0.0242] |
| palm_oil_usd | 1 | m4_bps | calm 2018-19 | 26 | 0.0181 [0.0120, 0.0232] |
| palm_oil_usd | 1 | m5_linear_pool | calm 2018-19 | 26 | 0.0177 [0.0117, 0.0226] |
| palm_oil_usd | 4 | m0_random_walk | calm 2018-19 | 26 | 0.0379 [0.0270, 0.0497] |
| palm_oil_usd | 4 | m1_chronos2 | calm 2018-19 | 26 | 0.0335 [0.0240, 0.0442] |
| palm_oil_usd | 4 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0330 [0.0245, 0.0423] |
| palm_oil_usd | 4 | m3_driver | calm 2018-19 | 26 | 0.0384 [0.0278, 0.0498] |
| palm_oil_usd | 4 | m4_bps | calm 2018-19 | 26 | 0.0369 [0.0268, 0.0485] |
| palm_oil_usd | 4 | m5_linear_pool | calm 2018-19 | 26 | 0.0346 [0.0251, 0.0453] |
| palm_oil_usd | 8 | m0_random_walk | calm 2018-19 | 26 | 0.0606 [0.0398, 0.0856] |
| palm_oil_usd | 8 | m1_chronos2 | calm 2018-19 | 26 | 0.0593 [0.0368, 0.0855] |
| palm_oil_usd | 8 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0603 [0.0389, 0.0847] |
| palm_oil_usd | 8 | m3_driver | calm 2018-19 | 26 | 0.0601 [0.0397, 0.0860] |
| palm_oil_usd | 8 | m4_bps | calm 2018-19 | 26 | 0.0626 [0.0397, 0.0895] |
| palm_oil_usd | 8 | m5_linear_pool | calm 2018-19 | 26 | 0.0589 [0.0372, 0.0849] |
| palm_oil_usd | 13 | m0_random_walk | calm 2018-19 | 26 | 0.0838 [0.0547, 0.1202] |
| palm_oil_usd | 13 | m1_chronos2 | calm 2018-19 | 26 | 0.0817 [0.0489, 0.1235] |
| palm_oil_usd | 13 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0835 [0.0528, 0.1217] |
| palm_oil_usd | 13 | m3_driver | calm 2018-19 | 26 | 0.0786 [0.0538, 0.1147] |
| palm_oil_usd | 13 | m4_bps | calm 2018-19 | 26 | 0.0871 [0.0542, 0.1303] |
| palm_oil_usd | 13 | m5_linear_pool | calm 2018-19 | 26 | 0.0789 [0.0501, 0.1187] |
| soybean_oil | 1 | m0_random_walk | calm 2018-19 | 26 | 0.0151 [0.0123, 0.0183] |
| soybean_oil | 1 | m1_chronos2 | calm 2018-19 | 26 | 0.0154 [0.0119, 0.0186] |
| soybean_oil | 1 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0160 [0.0125, 0.0195] |
| soybean_oil | 1 | m3_driver | calm 2018-19 | 26 | 0.0153 [0.0127, 0.0184] |
| soybean_oil | 1 | m4_bps | calm 2018-19 | 26 | 0.0152 [0.0119, 0.0190] |
| soybean_oil | 1 | m5_linear_pool | calm 2018-19 | 26 | 0.0153 [0.0121, 0.0185] |
| soybean_oil | 4 | m0_random_walk | calm 2018-19 | 26 | 0.0230 [0.0186, 0.0279] |
| soybean_oil | 4 | m1_chronos2 | calm 2018-19 | 26 | 0.0204 [0.0147, 0.0266] |
| soybean_oil | 4 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0211 [0.0160, 0.0268] |
| soybean_oil | 4 | m3_driver | calm 2018-19 | 26 | 0.0240 [0.0196, 0.0287] |
| soybean_oil | 4 | m4_bps | calm 2018-19 | 26 | 0.0214 [0.0153, 0.0281] |
| soybean_oil | 4 | m5_linear_pool | calm 2018-19 | 26 | 0.0204 [0.0147, 0.0266] |
| soybean_oil | 8 | m0_random_walk | calm 2018-19 | 26 | 0.0316 [0.0271, 0.0345] |
| soybean_oil | 8 | m1_chronos2 | calm 2018-19 | 26 | 0.0288 [0.0232, 0.0329] |
| soybean_oil | 8 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0291 [0.0241, 0.0323] |
| soybean_oil | 8 | m3_driver | calm 2018-19 | 26 | 0.0350 [0.0312, 0.0374] |
| soybean_oil | 8 | m4_bps | calm 2018-19 | 26 | 0.0303 [0.0242, 0.0339] |
| soybean_oil | 8 | m5_linear_pool | calm 2018-19 | 26 | 0.0288 [0.0232, 0.0329] |
| soybean_oil | 13 | m0_random_walk | calm 2018-19 | 26 | 0.0484 [0.0370, 0.0568] |
| soybean_oil | 13 | m1_chronos2 | calm 2018-19 | 26 | 0.0475 [0.0332, 0.0593] |
| soybean_oil | 13 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0473 [0.0331, 0.0582] |
| soybean_oil | 13 | m3_driver | calm 2018-19 | 26 | 0.0505 [0.0408, 0.0582] |
| soybean_oil | 13 | m4_bps | calm 2018-19 | 26 | 0.0485 [0.0334, 0.0596] |
| soybean_oil | 13 | m5_linear_pool | calm 2018-19 | 26 | 0.0475 [0.0337, 0.0587] |
| palm_oil_usd | 1 | m0_random_walk | volatile 2020-22 | 39 | 0.0383 [0.0274, 0.0482] |
| palm_oil_usd | 1 | m1_chronos2 | volatile 2020-22 | 39 | 0.0377 [0.0268, 0.0471] |
| palm_oil_usd | 1 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.0374 [0.0270, 0.0465] |
| palm_oil_usd | 1 | m3_driver | volatile 2020-22 | 39 | 0.0378 [0.0269, 0.0477] |
| palm_oil_usd | 1 | m4_bps | volatile 2020-22 | 39 | 0.0368 [0.0264, 0.0461] |
| palm_oil_usd | 1 | m5_linear_pool | volatile 2020-22 | 39 | 0.0376 [0.0268, 0.0472] |
| palm_oil_usd | 4 | m0_random_walk | volatile 2020-22 | 39 | 0.0689 [0.0512, 0.0907] |
| palm_oil_usd | 4 | m1_chronos2 | volatile 2020-22 | 39 | 0.0698 [0.0516, 0.0923] |
| palm_oil_usd | 4 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.0702 [0.0520, 0.0931] |
| palm_oil_usd | 4 | m3_driver | volatile 2020-22 | 39 | 0.0685 [0.0501, 0.0916] |
| palm_oil_usd | 4 | m4_bps | volatile 2020-22 | 39 | 0.0692 [0.0495, 0.0929] |
| palm_oil_usd | 4 | m5_linear_pool | volatile 2020-22 | 39 | 0.0695 [0.0513, 0.0921] |
| palm_oil_usd | 8 | m0_random_walk | volatile 2020-22 | 39 | 0.1021 [0.0744, 0.1397] |
| palm_oil_usd | 8 | m1_chronos2 | volatile 2020-22 | 39 | 0.1048 [0.0771, 0.1421] |
| palm_oil_usd | 8 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.1044 [0.0765, 0.1417] |
| palm_oil_usd | 8 | m3_driver | volatile 2020-22 | 39 | 0.1050 [0.0764, 0.1433] |
| palm_oil_usd | 8 | m4_bps | volatile 2020-22 | 39 | 0.1024 [0.0710, 0.1439] |
| palm_oil_usd | 8 | m5_linear_pool | volatile 2020-22 | 39 | 0.1045 [0.0768, 0.1417] |
| palm_oil_usd | 13 | m0_random_walk | volatile 2020-22 | 39 | 0.1377 [0.0980, 0.1962] |
| palm_oil_usd | 13 | m1_chronos2 | volatile 2020-22 | 39 | 0.1385 [0.1034, 0.1881] |
| palm_oil_usd | 13 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.1383 [0.1036, 0.1873] |
| palm_oil_usd | 13 | m3_driver | volatile 2020-22 | 39 | 0.1407 [0.1018, 0.1969] |
| palm_oil_usd | 13 | m4_bps | volatile 2020-22 | 39 | 0.1375 [0.0924, 0.2037] |
| palm_oil_usd | 13 | m5_linear_pool | volatile 2020-22 | 39 | 0.1382 [0.1019, 0.1910] |
| soybean_oil | 1 | m0_random_walk | volatile 2020-22 | 39 | 0.0279 [0.0212, 0.0339] |
| soybean_oil | 1 | m1_chronos2 | volatile 2020-22 | 39 | 0.0271 [0.0214, 0.0316] |
| soybean_oil | 1 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.0288 [0.0222, 0.0360] |
| soybean_oil | 1 | m3_driver | volatile 2020-22 | 39 | 0.0278 [0.0214, 0.0336] |
| soybean_oil | 1 | m4_bps | volatile 2020-22 | 39 | 0.0272 [0.0213, 0.0318] |
| soybean_oil | 1 | m5_linear_pool | volatile 2020-22 | 39 | 0.0272 [0.0215, 0.0319] |
| soybean_oil | 4 | m0_random_walk | volatile 2020-22 | 39 | 0.0583 [0.0454, 0.0735] |
| soybean_oil | 4 | m1_chronos2 | volatile 2020-22 | 39 | 0.0591 [0.0482, 0.0697] |
| soybean_oil | 4 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.0607 [0.0486, 0.0735] |
| soybean_oil | 4 | m3_driver | volatile 2020-22 | 39 | 0.0572 [0.0445, 0.0720] |
| soybean_oil | 4 | m4_bps | volatile 2020-22 | 39 | 0.0579 [0.0469, 0.0689] |
| soybean_oil | 4 | m5_linear_pool | volatile 2020-22 | 39 | 0.0586 [0.0475, 0.0692] |
| soybean_oil | 8 | m0_random_walk | volatile 2020-22 | 39 | 0.0988 [0.0710, 0.1350] |
| soybean_oil | 8 | m1_chronos2 | volatile 2020-22 | 39 | 0.0970 [0.0747, 0.1201] |
| soybean_oil | 8 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.0994 [0.0763, 0.1240] |
| soybean_oil | 8 | m3_driver | volatile 2020-22 | 39 | 0.0963 [0.0716, 0.1276] |
| soybean_oil | 8 | m4_bps | volatile 2020-22 | 39 | 0.0975 [0.0752, 0.1214] |
| soybean_oil | 8 | m5_linear_pool | volatile 2020-22 | 39 | 0.0970 [0.0747, 0.1202] |
| soybean_oil | 13 | m0_random_walk | volatile 2020-22 | 39 | 0.1374 [0.0923, 0.1976] |
| soybean_oil | 13 | m1_chronos2 | volatile 2020-22 | 39 | 0.1352 [0.0921, 0.1891] |
| soybean_oil | 13 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.1386 [0.0949, 0.1942] |
| soybean_oil | 13 | m3_driver | volatile 2020-22 | 39 | 0.1368 [0.0929, 0.1984] |
| soybean_oil | 13 | m4_bps | volatile 2020-22 | 39 | 0.1404 [0.1009, 0.1922] |
| soybean_oil | 13 | m5_linear_pool | volatile 2020-22 | 39 | 0.1348 [0.0912, 0.1909] |
| palm_oil_usd | 1 | m0_random_walk | recent 2023- | 49 | 0.0147 [0.0122, 0.0172] |
| palm_oil_usd | 1 | m1_chronos2 | recent 2023- | 49 | 0.0152 [0.0126, 0.0174] |
| palm_oil_usd | 1 | m2_chronos2_brent | recent 2023- | 49 | 0.0149 [0.0124, 0.0172] |
| palm_oil_usd | 1 | m3_driver | recent 2023- | 49 | 0.0152 [0.0129, 0.0175] |
| palm_oil_usd | 1 | m4_bps | recent 2023- | 49 | 0.0163 [0.0140, 0.0185] |
| palm_oil_usd | 1 | m5_linear_pool | recent 2023- | 49 | 0.0150 [0.0126, 0.0172] |
| palm_oil_usd | 4 | m0_random_walk | recent 2023- | 49 | 0.0333 [0.0276, 0.0417] |
| palm_oil_usd | 4 | m1_chronos2 | recent 2023- | 49 | 0.0315 [0.0259, 0.0394] |
| palm_oil_usd | 4 | m2_chronos2_brent | recent 2023- | 49 | 0.0308 [0.0253, 0.0386] |
| palm_oil_usd | 4 | m3_driver | recent 2023- | 49 | 0.0344 [0.0289, 0.0424] |
| palm_oil_usd | 4 | m4_bps | recent 2023- | 49 | 0.0345 [0.0292, 0.0420] |
| palm_oil_usd | 4 | m5_linear_pool | recent 2023- | 49 | 0.0318 [0.0262, 0.0398] |
| palm_oil_usd | 8 | m0_random_walk | recent 2023- | 48 | 0.0499 [0.0424, 0.0602] |
| palm_oil_usd | 8 | m1_chronos2 | recent 2023- | 48 | 0.0488 [0.0411, 0.0592] |
| palm_oil_usd | 8 | m2_chronos2_brent | recent 2023- | 48 | 0.0475 [0.0393, 0.0582] |
| palm_oil_usd | 8 | m3_driver | recent 2023- | 48 | 0.0517 [0.0448, 0.0612] |
| palm_oil_usd | 8 | m4_bps | recent 2023- | 48 | 0.0529 [0.0454, 0.0625] |
| palm_oil_usd | 8 | m5_linear_pool | recent 2023- | 48 | 0.0493 [0.0420, 0.0594] |
| palm_oil_usd | 13 | m0_random_walk | recent 2023- | 46 | 0.0589 [0.0504, 0.0692] |
| palm_oil_usd | 13 | m1_chronos2 | recent 2023- | 46 | 0.0589 [0.0501, 0.0698] |
| palm_oil_usd | 13 | m2_chronos2_brent | recent 2023- | 46 | 0.0577 [0.0491, 0.0683] |
| palm_oil_usd | 13 | m3_driver | recent 2023- | 46 | 0.0617 [0.0545, 0.0699] |
| palm_oil_usd | 13 | m4_bps | recent 2023- | 46 | 0.0634 [0.0559, 0.0717] |
| palm_oil_usd | 13 | m5_linear_pool | recent 2023- | 46 | 0.0591 [0.0512, 0.0684] |
| soybean_oil | 1 | m0_random_walk | recent 2023- | 49 | 0.0173 [0.0140, 0.0217] |
| soybean_oil | 1 | m1_chronos2 | recent 2023- | 49 | 0.0182 [0.0144, 0.0235] |
| soybean_oil | 1 | m2_chronos2_brent | recent 2023- | 49 | 0.0182 [0.0146, 0.0234] |
| soybean_oil | 1 | m3_driver | recent 2023- | 49 | 0.0175 [0.0143, 0.0217] |
| soybean_oil | 1 | m4_bps | recent 2023- | 49 | 0.0178 [0.0145, 0.0223] |
| soybean_oil | 1 | m5_linear_pool | recent 2023- | 49 | 0.0177 [0.0143, 0.0226] |
| soybean_oil | 4 | m0_random_walk | recent 2023- | 49 | 0.0461 [0.0377, 0.0565] |
| soybean_oil | 4 | m1_chronos2 | recent 2023- | 49 | 0.0458 [0.0367, 0.0574] |
| soybean_oil | 4 | m2_chronos2_brent | recent 2023- | 49 | 0.0461 [0.0372, 0.0574] |
| soybean_oil | 4 | m3_driver | recent 2023- | 49 | 0.0458 [0.0376, 0.0559] |
| soybean_oil | 4 | m4_bps | recent 2023- | 49 | 0.0465 [0.0387, 0.0562] |
| soybean_oil | 4 | m5_linear_pool | recent 2023- | 49 | 0.0456 [0.0369, 0.0568] |
| soybean_oil | 8 | m0_random_walk | recent 2023- | 48 | 0.0698 [0.0535, 0.0893] |
| soybean_oil | 8 | m1_chronos2 | recent 2023- | 48 | 0.0686 [0.0528, 0.0879] |
| soybean_oil | 8 | m2_chronos2_brent | recent 2023- | 48 | 0.0682 [0.0533, 0.0862] |
| soybean_oil | 8 | m3_driver | recent 2023- | 48 | 0.0698 [0.0544, 0.0872] |
| soybean_oil | 8 | m4_bps | recent 2023- | 48 | 0.0694 [0.0561, 0.0842] |
| soybean_oil | 8 | m5_linear_pool | recent 2023- | 48 | 0.0687 [0.0528, 0.0877] |
| soybean_oil | 13 | m0_random_walk | recent 2023- | 46 | 0.0881 [0.0629, 0.1166] |
| soybean_oil | 13 | m1_chronos2 | recent 2023- | 46 | 0.0852 [0.0609, 0.1147] |
| soybean_oil | 13 | m2_chronos2_brent | recent 2023- | 46 | 0.0852 [0.0611, 0.1135] |
| soybean_oil | 13 | m3_driver | recent 2023- | 46 | 0.0887 [0.0646, 0.1166] |
| soybean_oil | 13 | m4_bps | recent 2023- | 46 | 0.0884 [0.0674, 0.1113] |
| soybean_oil | 13 | m5_linear_pool | recent 2023- | 46 | 0.0862 [0.0617, 0.1152] |
| palm_oil_usd | 1 | m0_random_walk | post Chronos-2 release | 13 | 0.0138 [0.0112, 0.0153] |
| palm_oil_usd | 1 | m1_chronos2 | post Chronos-2 release | 13 | 0.0141 [0.0100, 0.0155] |
| palm_oil_usd | 1 | m2_chronos2_brent | post Chronos-2 release | 13 | 0.0133 [0.0102, 0.0146] |
| palm_oil_usd | 1 | m3_driver | post Chronos-2 release | 13 | 0.0145 [0.0123, 0.0159] |
| palm_oil_usd | 1 | m4_bps | post Chronos-2 release | 13 | 0.0145 [0.0115, 0.0156] |
| palm_oil_usd | 1 | m5_linear_pool | post Chronos-2 release | 13 | 0.0139 [0.0107, 0.0152] |
| palm_oil_usd | 4 | m0_random_walk | post Chronos-2 release | 13 | 0.0254 [0.0198, 0.0336] |
| palm_oil_usd | 4 | m1_chronos2 | post Chronos-2 release | 13 | 0.0250 [0.0167, 0.0355] |
| palm_oil_usd | 4 | m2_chronos2_brent | post Chronos-2 release | 13 | 0.0243 [0.0168, 0.0368] |
| palm_oil_usd | 4 | m3_driver | post Chronos-2 release | 13 | 0.0270 [0.0226, 0.0337] |
| palm_oil_usd | 4 | m4_bps | post Chronos-2 release | 13 | 0.0265 [0.0204, 0.0345] |
| palm_oil_usd | 4 | m5_linear_pool | post Chronos-2 release | 13 | 0.0249 [0.0173, 0.0349] |
| palm_oil_usd | 8 | m0_random_walk | post Chronos-2 release | 12 | 0.0412 [0.0299, 0.0597] |
| palm_oil_usd | 8 | m1_chronos2 | post Chronos-2 release | 12 | 0.0431 [0.0248, 0.0693] |
| palm_oil_usd | 8 | m2_chronos2_brent | post Chronos-2 release | 12 | 0.0418 [0.0256, 0.0690] |
| palm_oil_usd | 8 | m3_driver | post Chronos-2 release | 12 | 0.0440 [0.0343, 0.0602] |
| palm_oil_usd | 8 | m4_bps | post Chronos-2 release | 12 | 0.0421 [0.0317, 0.0573] |
| palm_oil_usd | 8 | m5_linear_pool | post Chronos-2 release | 12 | 0.0426 [0.0272, 0.0658] |
| palm_oil_usd | 13 | m0_random_walk | post Chronos-2 release | 10 | 0.0493 [0.0383, 0.0698] |
| palm_oil_usd | 13 | m1_chronos2 | post Chronos-2 release | 10 | 0.0520 [0.0304, 0.0884] |
| palm_oil_usd | 13 | m2_chronos2_brent | post Chronos-2 release | 10 | 0.0517 [0.0350, 0.0834] |
| palm_oil_usd | 13 | m3_driver | post Chronos-2 release | 10 | 0.0573 [0.0471, 0.0731] |
| palm_oil_usd | 13 | m4_bps | post Chronos-2 release | 10 | 0.0495 [0.0388, 0.0666] |
| palm_oil_usd | 13 | m5_linear_pool | post Chronos-2 release | 10 | 0.0526 [0.0356, 0.0800] |
| soybean_oil | 1 | m0_random_walk | post Chronos-2 release | 13 | 0.0149 [0.0127, 0.0195] |
| soybean_oil | 1 | m1_chronos2 | post Chronos-2 release | 13 | 0.0173 [0.0144, 0.0233] |
| soybean_oil | 1 | m2_chronos2_brent | post Chronos-2 release | 13 | 0.0185 [0.0145, 0.0261] |
| soybean_oil | 1 | m3_driver | post Chronos-2 release | 13 | 0.0151 [0.0130, 0.0194] |
| soybean_oil | 1 | m4_bps | post Chronos-2 release | 13 | 0.0157 [0.0131, 0.0208] |
| soybean_oil | 1 | m5_linear_pool | post Chronos-2 release | 13 | 0.0162 [0.0136, 0.0213] |
| soybean_oil | 4 | m0_random_walk | post Chronos-2 release | 13 | 0.0544 [0.0392, 0.0778] |
| soybean_oil | 4 | m1_chronos2 | post Chronos-2 release | 13 | 0.0562 [0.0406, 0.0824] |
| soybean_oil | 4 | m2_chronos2_brent | post Chronos-2 release | 13 | 0.0569 [0.0439, 0.0795] |
| soybean_oil | 4 | m3_driver | post Chronos-2 release | 13 | 0.0524 [0.0377, 0.0757] |
| soybean_oil | 4 | m4_bps | post Chronos-2 release | 13 | 0.0547 [0.0412, 0.0766] |
| soybean_oil | 4 | m5_linear_pool | post Chronos-2 release | 13 | 0.0547 [0.0393, 0.0800] |
| soybean_oil | 8 | m0_random_walk | post Chronos-2 release | 12 | 0.0882 [0.0600, 0.1375] |
| soybean_oil | 8 | m1_chronos2 | post Chronos-2 release | 12 | 0.0905 [0.0676, 0.1350] |
| soybean_oil | 8 | m2_chronos2_brent | post Chronos-2 release | 12 | 0.0861 [0.0658, 0.1238] |
| soybean_oil | 8 | m3_driver | post Chronos-2 release | 12 | 0.0831 [0.0586, 0.1239] |
| soybean_oil | 8 | m4_bps | post Chronos-2 release | 12 | 0.0855 [0.0694, 0.1182] |
| soybean_oil | 8 | m5_linear_pool | post Chronos-2 release | 12 | 0.0898 [0.0667, 0.1340] |
| soybean_oil | 13 | m0_random_walk | post Chronos-2 release | 10 | 0.1109 [0.0646, 0.1926] |
| soybean_oil | 13 | m1_chronos2 | post Chronos-2 release | 10 | 0.1173 [0.0620, 0.2094] |
| soybean_oil | 13 | m2_chronos2_brent | post Chronos-2 release | 10 | 0.1122 [0.0599, 0.1959] |
| soybean_oil | 13 | m3_driver | post Chronos-2 release | 10 | 0.1132 [0.0666, 0.1954] |
| soybean_oil | 13 | m4_bps | post Chronos-2 release | 10 | 0.1082 [0.0678, 0.1777] |
| soybean_oil | 13 | m5_linear_pool | post Chronos-2 release | 10 | 0.1158 [0.0630, 0.2053] |
| palm_oil_usd | 1 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 12 | 0.0137 [0.0112, 0.0152] |
| palm_oil_usd | 1 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 12 | 0.0133 [0.0096, 0.0140] |
| palm_oil_usd | 1 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 12 | 0.0131 [0.0098, 0.0140] |
| palm_oil_usd | 1 | m3_driver | post 2025-10-30 (alt. cutoff) | 12 | 0.0143 [0.0124, 0.0160] |
| palm_oil_usd | 1 | m4_bps | post 2025-10-30 (alt. cutoff) | 12 | 0.0141 [0.0112, 0.0150] |
| palm_oil_usd | 1 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 12 | 0.0134 [0.0103, 0.0143] |
| palm_oil_usd | 4 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 12 | 0.0251 [0.0197, 0.0346] |
| palm_oil_usd | 4 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 12 | 0.0239 [0.0167, 0.0368] |
| palm_oil_usd | 4 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 12 | 0.0240 [0.0167, 0.0381] |
| palm_oil_usd | 4 | m3_driver | post 2025-10-30 (alt. cutoff) | 12 | 0.0269 [0.0225, 0.0347] |
| palm_oil_usd | 4 | m4_bps | post 2025-10-30 (alt. cutoff) | 12 | 0.0258 [0.0204, 0.0355] |
| palm_oil_usd | 4 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 12 | 0.0240 [0.0173, 0.0362] |
| palm_oil_usd | 8 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 11 | 0.0412 [0.0296, 0.0615] |
| palm_oil_usd | 8 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 11 | 0.0419 [0.0243, 0.0728] |
| palm_oil_usd | 8 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 11 | 0.0417 [0.0252, 0.0726] |
| palm_oil_usd | 8 | m3_driver | post 2025-10-30 (alt. cutoff) | 11 | 0.0438 [0.0342, 0.0621] |
| palm_oil_usd | 8 | m4_bps | post 2025-10-30 (alt. cutoff) | 11 | 0.0415 [0.0313, 0.0591] |
| palm_oil_usd | 8 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 11 | 0.0418 [0.0270, 0.0689] |
| palm_oil_usd | 13 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 9 | 0.0508 [0.0380, 0.0681] |
| palm_oil_usd | 13 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 9 | 0.0546 [0.0297, 0.0881] |
| palm_oil_usd | 13 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 9 | 0.0546 [0.0338, 0.0836] |
| palm_oil_usd | 13 | m3_driver | post 2025-10-30 (alt. cutoff) | 9 | 0.0587 [0.0468, 0.0731] |
| palm_oil_usd | 13 | m4_bps | post 2025-10-30 (alt. cutoff) | 9 | 0.0503 [0.0379, 0.0654] |
| palm_oil_usd | 13 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 9 | 0.0546 [0.0355, 0.0799] |
| soybean_oil | 1 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 12 | 0.0149 [0.0136, 0.0198] |
| soybean_oil | 1 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 12 | 0.0175 [0.0164, 0.0236] |
| soybean_oil | 1 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 12 | 0.0189 [0.0166, 0.0263] |
| soybean_oil | 1 | m3_driver | post 2025-10-30 (alt. cutoff) | 12 | 0.0151 [0.0140, 0.0197] |
| soybean_oil | 1 | m4_bps | post 2025-10-30 (alt. cutoff) | 12 | 0.0157 [0.0144, 0.0212] |
| soybean_oil | 1 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 12 | 0.0163 [0.0150, 0.0217] |
| soybean_oil | 4 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 12 | 0.0575 [0.0369, 0.0790] |
| soybean_oil | 4 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 12 | 0.0598 [0.0381, 0.0832] |
| soybean_oil | 4 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 12 | 0.0606 [0.0410, 0.0797] |
| soybean_oil | 4 | m3_driver | post 2025-10-30 (alt. cutoff) | 12 | 0.0554 [0.0360, 0.0765] |
| soybean_oil | 4 | m4_bps | post 2025-10-30 (alt. cutoff) | 12 | 0.0578 [0.0393, 0.0780] |
| soybean_oil | 4 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 12 | 0.0581 [0.0371, 0.0811] |
| soybean_oil | 8 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 11 | 0.0894 [0.0574, 0.1403] |
| soybean_oil | 8 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 11 | 0.0912 [0.0658, 0.1377] |
| soybean_oil | 8 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 11 | 0.0867 [0.0649, 0.1261] |
| soybean_oil | 8 | m3_driver | post 2025-10-30 (alt. cutoff) | 11 | 0.0842 [0.0579, 0.1270] |
| soybean_oil | 8 | m4_bps | post 2025-10-30 (alt. cutoff) | 11 | 0.0856 [0.0675, 0.1201] |
| soybean_oil | 8 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 11 | 0.0905 [0.0650, 0.1369] |
| soybean_oil | 13 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 9 | 0.1194 [0.0616, 0.1970] |
| soybean_oil | 13 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 9 | 0.1271 [0.0607, 0.2143] |
| soybean_oil | 13 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 9 | 0.1213 [0.0590, 0.2005] |
| soybean_oil | 13 | m3_driver | post 2025-10-30 (alt. cutoff) | 9 | 0.1216 [0.0637, 0.1994] |
| soybean_oil | 13 | m4_bps | post 2025-10-30 (alt. cutoff) | 9 | 0.1163 [0.0674, 0.1826] |
| soybean_oil | 13 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 9 | 0.1252 [0.0610, 0.2105] |

