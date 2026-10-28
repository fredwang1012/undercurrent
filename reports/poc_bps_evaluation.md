# Evaluation: poc_bps

Models: m0_random_walk, m1_chronos2, m2_chronos2_brent, m3_driver, m4_bps, m5_linear_pool. Horizons (weeks): 1, 4, 8, 13. Scored origins 2017-12-29 to 2026-09-25.

Target: h-week log return. CRPS is twice the mean pinball loss over 99 quantiles (lower is better). Coverage is the share of outcomes inside the central interval (nominal 0.80 / 0.90). PIT tails are the shares of outcomes in the bottom and top decile of the forecast (nominal 0.10 each).

## Scores

| series_id | horizon | model | n | crps | cover80 | cover90 | pit_bottom10 | pit_top10 |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | 115 | 0.0237 | 0.7478 | 0.8522 | 0.0957 | 0.1565 |
| palm_oil_usd | 1 | m1_chronos2 | 115 | 0.0233 | 0.7652 | 0.8609 | 0.1043 | 0.1304 |
| palm_oil_usd | 1 | m2_chronos2_brent | 115 | 0.0231 | 0.7826 | 0.8957 | 0.0957 | 0.1217 |
| palm_oil_usd | 1 | m3_driver | 115 | 0.0238 | 0.8000 | 0.8522 | 0.0783 | 0.1217 |
| palm_oil_usd | 1 | m4_bps | 115 | 0.0238 | 0.8435 | 0.9130 | 0.0696 | 0.0870 |
| palm_oil_usd | 1 | m5_linear_pool | 115 | 0.0235 | 0.7739 | 0.8870 | 0.0870 | 0.1391 |
| palm_oil_usd | 4 | m0_random_walk | 115 | 0.0464 | 0.7913 | 0.8957 | 0.0870 | 0.1217 |
| palm_oil_usd | 4 | m1_chronos2 | 115 | 0.0449 | 0.7739 | 0.8435 | 0.0870 | 0.1391 |
| palm_oil_usd | 4 | m2_chronos2_brent | 115 | 0.0445 | 0.7826 | 0.8783 | 0.0783 | 0.1391 |
| palm_oil_usd | 4 | m3_driver | 115 | 0.0469 | 0.8174 | 0.9130 | 0.0783 | 0.1043 |
| palm_oil_usd | 4 | m4_bps | 115 | 0.0468 | 0.8348 | 0.9130 | 0.0783 | 0.0870 |
| palm_oil_usd | 4 | m5_linear_pool | 115 | 0.0452 | 0.7826 | 0.8696 | 0.0783 | 0.1391 |
| palm_oil_usd | 8 | m0_random_walk | 114 | 0.0702 | 0.8070 | 0.8860 | 0.0789 | 0.1140 |
| palm_oil_usd | 8 | m1_chronos2 | 114 | 0.0702 | 0.7281 | 0.8246 | 0.1140 | 0.1579 |
| palm_oil_usd | 8 | m2_chronos2_brent | 114 | 0.0697 | 0.7632 | 0.8596 | 0.1053 | 0.1316 |
| palm_oil_usd | 8 | m3_driver | 114 | 0.0718 | 0.8158 | 0.9035 | 0.0789 | 0.1053 |
| palm_oil_usd | 8 | m4_bps | 114 | 0.0719 | 0.8421 | 0.9211 | 0.0789 | 0.0789 |
| palm_oil_usd | 8 | m5_linear_pool | 114 | 0.0703 | 0.7807 | 0.8772 | 0.0789 | 0.1404 |
| palm_oil_usd | 13 | m0_random_walk | 112 | 0.0919 | 0.7946 | 0.9196 | 0.0804 | 0.1250 |
| palm_oil_usd | 13 | m1_chronos2 | 112 | 0.0916 | 0.7500 | 0.8661 | 0.0714 | 0.1786 |
| palm_oil_usd | 13 | m2_chronos2_brent | 112 | 0.0915 | 0.7589 | 0.8839 | 0.0893 | 0.1518 |
| palm_oil_usd | 13 | m3_driver | 112 | 0.0930 | 0.8482 | 0.9107 | 0.0536 | 0.0982 |
| palm_oil_usd | 13 | m4_bps | 112 | 0.0944 | 0.8393 | 0.9196 | 0.0893 | 0.0714 |
| palm_oil_usd | 13 | m5_linear_pool | 112 | 0.0910 | 0.8036 | 0.9018 | 0.0625 | 0.1339 |
| soybean_oil | 1 | m0_random_walk | 115 | 0.0203 | 0.7826 | 0.8783 | 0.1043 | 0.1130 |
| soybean_oil | 1 | m1_chronos2 | 115 | 0.0205 | 0.7913 | 0.8783 | 0.0957 | 0.1130 |
| soybean_oil | 1 | m2_chronos2_brent | 115 | 0.0212 | 0.8087 | 0.8957 | 0.0870 | 0.1043 |
| soybean_oil | 1 | m3_driver | 115 | 0.0204 | 0.8000 | 0.8783 | 0.0870 | 0.1130 |
| soybean_oil | 1 | m4_bps | 115 | 0.0203 | 0.7826 | 0.9130 | 0.0870 | 0.1304 |
| soybean_oil | 1 | m5_linear_pool | 115 | 0.0203 | 0.8261 | 0.9130 | 0.0783 | 0.0957 |
| soybean_oil | 4 | m0_random_walk | 115 | 0.0448 | 0.7217 | 0.8522 | 0.1217 | 0.1565 |
| soybean_oil | 4 | m1_chronos2 | 115 | 0.0443 | 0.7043 | 0.8000 | 0.0957 | 0.2000 |
| soybean_oil | 4 | m2_chronos2_brent | 115 | 0.0452 | 0.7304 | 0.8348 | 0.0957 | 0.1739 |
| soybean_oil | 4 | m3_driver | 115 | 0.0445 | 0.7652 | 0.8609 | 0.0870 | 0.1478 |
| soybean_oil | 4 | m4_bps | 115 | 0.0445 | 0.7652 | 0.8696 | 0.0957 | 0.1391 |
| soybean_oil | 4 | m5_linear_pool | 115 | 0.0441 | 0.7304 | 0.8174 | 0.0957 | 0.1739 |
| soybean_oil | 8 | m0_random_walk | 114 | 0.0707 | 0.6754 | 0.8246 | 0.1053 | 0.2193 |
| soybean_oil | 8 | m1_chronos2 | 114 | 0.0689 | 0.6579 | 0.7544 | 0.1053 | 0.2368 |
| soybean_oil | 8 | m2_chronos2_brent | 114 | 0.0696 | 0.6754 | 0.8246 | 0.0965 | 0.2281 |
| soybean_oil | 8 | m3_driver | 114 | 0.0707 | 0.7632 | 0.8509 | 0.0614 | 0.1754 |
| soybean_oil | 8 | m4_bps | 114 | 0.0698 | 0.7544 | 0.8860 | 0.0702 | 0.1754 |
| soybean_oil | 8 | m5_linear_pool | 114 | 0.0689 | 0.6667 | 0.7719 | 0.0965 | 0.2368 |
| soybean_oil | 13 | m0_random_walk | 112 | 0.0956 | 0.6786 | 0.7857 | 0.1518 | 0.1696 |
| soybean_oil | 13 | m1_chronos2 | 112 | 0.0934 | 0.6875 | 0.7946 | 0.1071 | 0.2054 |
| soybean_oil | 13 | m2_chronos2_brent | 112 | 0.0945 | 0.6964 | 0.8304 | 0.1071 | 0.1964 |
| soybean_oil | 13 | m3_driver | 112 | 0.0962 | 0.7321 | 0.8393 | 0.1071 | 0.1607 |
| soybean_oil | 13 | m4_bps | 112 | 0.0968 | 0.8036 | 0.8661 | 0.0536 | 0.1429 |
| soybean_oil | 13 | m5_linear_pool | 112 | 0.0936 | 0.7143 | 0.8304 | 0.0982 | 0.1875 |

## Comparisons

`diff` = baseline CRPS - candidate CRPS (positive = candidate better); `relative` = diff / baseline. 95% CI from a moving-block bootstrap (block 4 origins, 5000 resamples, seed 20261016); `n_eff` is the AR(1) effective sample size of the differences. `all` averages the series at each origin. Fewer than 8 origins: 'too few origins to tell'.

### Primary: m4_bps vs m2_chronos2_brent, h = 4 weeks

| series_id | horizon | n | n_eff | diff | relative | ci_low | ci_high | verdict |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 4 | 115 | 97.0000 | -0.0023 | -0.0508 | -0.0038 | -0.0004 | m2_chronos2_brent better |
| soybean_oil | 4 | 115 | 80.8000 | 0.0007 | 0.0149 | -0.0010 | 0.0027 | no detectable difference at this power |
| all | 4 | 115 | 74.1000 | -0.0008 | -0.0177 | -0.0021 | 0.0008 | no detectable difference at this power |

### All pairs and horizons (secondary)

#### m4_bps vs m2_chronos2_brent

| series_id | horizon | n | n_eff | diff | relative | ci_low | ci_high | verdict |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | -0.0007 | -0.0293 | -0.0016 | 0.0004 | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 97.0000 | -0.0023 | -0.0508 | -0.0038 | -0.0004 | m2_chronos2_brent better |
| palm_oil_usd | 8 | 114 | 60.6000 | -0.0022 | -0.0318 | -0.0054 | 0.0016 | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 28.9000 | -0.0030 | -0.0323 | -0.0107 | 0.0049 | no detectable difference at this power |
| soybean_oil | 1 | 115 | 84.0000 | 0.0009 | 0.0432 | -0.0004 | 0.0026 | no detectable difference at this power |
| soybean_oil | 4 | 115 | 80.8000 | 0.0007 | 0.0149 | -0.0010 | 0.0027 | no detectable difference at this power |
| soybean_oil | 8 | 114 | 97.9000 | -0.0001 | -0.0019 | -0.0027 | 0.0029 | no detectable difference at this power |
| soybean_oil | 13 | 112 | 37.8000 | -0.0023 | -0.0247 | -0.0072 | 0.0034 | no detectable difference at this power |
| all | 1 | 115 | 108.0000 | 0.0001 | 0.0054 | -0.0007 | 0.0011 | no detectable difference at this power |
| all | 4 | 115 | 74.1000 | -0.0008 | -0.0177 | -0.0021 | 0.0008 | no detectable difference at this power |
| all | 8 | 114 | 69.3000 | -0.0012 | -0.0168 | -0.0035 | 0.0017 | no detectable difference at this power |
| all | 13 | 112 | 31.0000 | -0.0026 | -0.0284 | -0.0079 | 0.0031 | no detectable difference at this power |

#### m4_bps vs m1_chronos2

| series_id | horizon | n | n_eff | diff | relative | ci_low | ci_high | verdict |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | -0.0004 | -0.0183 | -0.0011 | 0.0003 | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 99.7000 | -0.0019 | -0.0422 | -0.0032 | -0.0005 | m1_chronos2 better |
| palm_oil_usd | 8 | 114 | 59.8000 | -0.0017 | -0.0239 | -0.0047 | 0.0016 | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 29.5000 | -0.0028 | -0.0307 | -0.0103 | 0.0048 | no detectable difference at this power |
| soybean_oil | 1 | 115 | 75.9000 | 0.0002 | 0.0099 | -0.0008 | 0.0012 | no detectable difference at this power |
| soybean_oil | 4 | 115 | 90.5000 | -0.0002 | -0.0039 | -0.0015 | 0.0014 | no detectable difference at this power |
| soybean_oil | 8 | 114 | 68.6000 | -0.0009 | -0.0132 | -0.0036 | 0.0026 | no detectable difference at this power |
| soybean_oil | 13 | 112 | 31.2000 | -0.0034 | -0.0368 | -0.0091 | 0.0033 | no detectable difference at this power |
| all | 1 | 115 | 81.8000 | -0.0001 | -0.0051 | -0.0007 | 0.0005 | no detectable difference at this power |
| all | 4 | 115 | 73.7000 | -0.0010 | -0.0232 | -0.0021 | 0.0003 | no detectable difference at this power |
| all | 8 | 114 | 58.2000 | -0.0013 | -0.0186 | -0.0035 | 0.0014 | no detectable difference at this power |
| all | 13 | 112 | 28.5000 | -0.0031 | -0.0338 | -0.0084 | 0.0027 | no detectable difference at this power |

#### m4_bps vs m5_linear_pool

| series_id | horizon | n | n_eff | diff | relative | ci_low | ci_high | verdict |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | -0.0003 | -0.0127 | -0.0009 | 0.0003 | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 95.8000 | -0.0015 | -0.0341 | -0.0027 | -0.0004 | m5_linear_pool better |
| palm_oil_usd | 8 | 114 | 52.4000 | -0.0016 | -0.0226 | -0.0043 | 0.0012 | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 19.9000 | -0.0034 | -0.0372 | -0.0101 | 0.0030 | no detectable difference at this power |
| soybean_oil | 1 | 115 | 88.3000 | 0.0000 | 0.0019 | -0.0006 | 0.0006 | no detectable difference at this power |
| soybean_oil | 4 | 115 | 104.4000 | -0.0004 | -0.0089 | -0.0013 | 0.0007 | no detectable difference at this power |
| soybean_oil | 8 | 114 | 66.5000 | -0.0008 | -0.0122 | -0.0034 | 0.0026 | no detectable difference at this power |
| soybean_oil | 13 | 112 | 31.9000 | -0.0032 | -0.0340 | -0.0080 | 0.0022 | no detectable difference at this power |
| all | 1 | 115 | 89.1000 | -0.0001 | -0.0059 | -0.0005 | 0.0003 | no detectable difference at this power |
| all | 4 | 115 | 77.3000 | -0.0010 | -0.0217 | -0.0018 | -0.0000 | m5_linear_pool better |
| all | 8 | 114 | 53.9000 | -0.0012 | -0.0174 | -0.0033 | 0.0012 | no detectable difference at this power |
| all | 13 | 112 | 26.0000 | -0.0033 | -0.0356 | -0.0076 | 0.0013 | no detectable difference at this power |

#### m2_chronos2_brent vs m1_chronos2

| series_id | horizon | n | n_eff | diff | relative | ci_low | ci_high | verdict |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | 0.0002 | 0.0107 | -0.0005 | 0.0009 | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 115.0000 | 0.0004 | 0.0082 | -0.0006 | 0.0012 | no detectable difference at this power |
| palm_oil_usd | 8 | 114 | 61.7000 | 0.0005 | 0.0076 | -0.0012 | 0.0022 | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 48.7000 | 0.0001 | 0.0015 | -0.0025 | 0.0028 | no detectable difference at this power |
| soybean_oil | 1 | 115 | 88.1000 | -0.0007 | -0.0347 | -0.0019 | 0.0002 | no detectable difference at this power |
| soybean_oil | 4 | 115 | 86.9000 | -0.0008 | -0.0191 | -0.0022 | 0.0003 | no detectable difference at this power |
| soybean_oil | 8 | 114 | 69.7000 | -0.0008 | -0.0113 | -0.0026 | 0.0010 | no detectable difference at this power |
| soybean_oil | 13 | 112 | 53.0000 | -0.0011 | -0.0118 | -0.0037 | 0.0013 | no detectable difference at this power |
| all | 1 | 115 | 115.0000 | -0.0002 | -0.0106 | -0.0009 | 0.0004 | no detectable difference at this power |
| all | 4 | 115 | 115.0000 | -0.0002 | -0.0054 | -0.0011 | 0.0005 | no detectable difference at this power |
| all | 8 | 114 | 72.0000 | -0.0001 | -0.0018 | -0.0014 | 0.0012 | no detectable difference at this power |
| all | 13 | 112 | 52.0000 | -0.0005 | -0.0052 | -0.0024 | 0.0014 | no detectable difference at this power |

#### m1_chronos2 vs m0_random_walk

| series_id | horizon | n | n_eff | diff | relative | ci_low | ci_high | verdict |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 115.0000 | 0.0003 | 0.0141 | -0.0006 | 0.0012 | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 115.0000 | 0.0016 | 0.0334 | 0.0001 | 0.0029 | m1_chronos2 better |
| palm_oil_usd | 8 | 114 | 113.3000 | -0.0000 | -0.0007 | -0.0024 | 0.0019 | no detectable difference at this power |
| palm_oil_usd | 13 | 112 | 45.0000 | 0.0003 | 0.0031 | -0.0044 | 0.0046 | no detectable difference at this power |
| soybean_oil | 1 | 115 | 83.3000 | -0.0002 | -0.0096 | -0.0016 | 0.0013 | no detectable difference at this power |
| soybean_oil | 4 | 115 | 96.6000 | 0.0005 | 0.0109 | -0.0019 | 0.0028 | no detectable difference at this power |
| soybean_oil | 8 | 114 | 50.9000 | 0.0018 | 0.0260 | -0.0026 | 0.0072 | no detectable difference at this power |
| soybean_oil | 13 | 112 | 41.4000 | 0.0022 | 0.0230 | -0.0044 | 0.0090 | no detectable difference at this power |
| all | 1 | 115 | 74.1000 | 0.0001 | 0.0031 | -0.0008 | 0.0009 | no detectable difference at this power |
| all | 4 | 115 | 105.6000 | 0.0010 | 0.0224 | -0.0005 | 0.0023 | no detectable difference at this power |
| all | 8 | 114 | 59.6000 | 0.0009 | 0.0127 | -0.0020 | 0.0036 | no detectable difference at this power |
| all | 13 | 112 | 41.1000 | 0.0012 | 0.0132 | -0.0031 | 0.0054 | no detectable difference at this power |

#### m3_driver vs m0_random_walk

| series_id | horizon | n | n_eff | diff | relative | ci_low | ci_high | verdict |
|---|---|---|---|---|---|---|---|---|
| palm_oil_usd | 1 | 115 | 108.3000 | -0.0002 | -0.0065 | -0.0005 | 0.0002 | no detectable difference at this power |
| palm_oil_usd | 4 | 115 | 98.2000 | -0.0005 | -0.0097 | -0.0011 | 0.0004 | no detectable difference at this power |
| palm_oil_usd | 8 | 114 | 56.6000 | -0.0016 | -0.0235 | -0.0032 | -0.0001 | m0_random_walk better |
| palm_oil_usd | 13 | 112 | 41.2000 | -0.0011 | -0.0124 | -0.0074 | 0.0051 | no detectable difference at this power |
| soybean_oil | 1 | 115 | 115.0000 | -0.0001 | -0.0066 | -0.0003 | 0.0000 | no detectable difference at this power |
| soybean_oil | 4 | 115 | 115.0000 | 0.0003 | 0.0057 | -0.0006 | 0.0012 | no detectable difference at this power |
| soybean_oil | 8 | 114 | 34.6000 | 0.0001 | 0.0007 | -0.0022 | 0.0028 | no detectable difference at this power |
| soybean_oil | 13 | 112 | 39.7000 | -0.0006 | -0.0062 | -0.0024 | 0.0015 | no detectable difference at this power |
| all | 1 | 115 | 106.9000 | -0.0001 | -0.0066 | -0.0004 | 0.0001 | no detectable difference at this power |
| all | 4 | 115 | 109.9000 | -0.0001 | -0.0022 | -0.0008 | 0.0007 | no detectable difference at this power |
| all | 8 | 114 | 38.9000 | -0.0008 | -0.0113 | -0.0020 | 0.0007 | no detectable difference at this power |
| all | 13 | 112 | 37.9000 | -0.0009 | -0.0092 | -0.0047 | 0.0030 | no detectable difference at this power |

## By regime

Mean CRPS by window, with origins assigned by their date (at long horizons an origin near a boundary resolves in the next window). The post-release windows are the only ones where Chronos-2's pretraining cannot have seen the outcomes; they are small, so read them as a check, not a verdict.

| series_id | horizon | model | window | n | crps |
|---|---|---|---|---|---|
| palm_oil_usd | 1 | m0_random_walk | calm 2018-19 | 26 | 0.0183 |
| palm_oil_usd | 1 | m1_chronos2 | calm 2018-19 | 26 | 0.0170 |
| palm_oil_usd | 1 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0172 |
| palm_oil_usd | 1 | m3_driver | calm 2018-19 | 26 | 0.0188 |
| palm_oil_usd | 1 | m4_bps | calm 2018-19 | 26 | 0.0181 |
| palm_oil_usd | 1 | m5_linear_pool | calm 2018-19 | 26 | 0.0177 |
| palm_oil_usd | 4 | m0_random_walk | calm 2018-19 | 26 | 0.0379 |
| palm_oil_usd | 4 | m1_chronos2 | calm 2018-19 | 26 | 0.0335 |
| palm_oil_usd | 4 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0330 |
| palm_oil_usd | 4 | m3_driver | calm 2018-19 | 26 | 0.0384 |
| palm_oil_usd | 4 | m4_bps | calm 2018-19 | 26 | 0.0369 |
| palm_oil_usd | 4 | m5_linear_pool | calm 2018-19 | 26 | 0.0346 |
| palm_oil_usd | 8 | m0_random_walk | calm 2018-19 | 26 | 0.0606 |
| palm_oil_usd | 8 | m1_chronos2 | calm 2018-19 | 26 | 0.0593 |
| palm_oil_usd | 8 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0603 |
| palm_oil_usd | 8 | m3_driver | calm 2018-19 | 26 | 0.0601 |
| palm_oil_usd | 8 | m4_bps | calm 2018-19 | 26 | 0.0626 |
| palm_oil_usd | 8 | m5_linear_pool | calm 2018-19 | 26 | 0.0589 |
| palm_oil_usd | 13 | m0_random_walk | calm 2018-19 | 26 | 0.0838 |
| palm_oil_usd | 13 | m1_chronos2 | calm 2018-19 | 26 | 0.0817 |
| palm_oil_usd | 13 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0835 |
| palm_oil_usd | 13 | m3_driver | calm 2018-19 | 26 | 0.0786 |
| palm_oil_usd | 13 | m4_bps | calm 2018-19 | 26 | 0.0871 |
| palm_oil_usd | 13 | m5_linear_pool | calm 2018-19 | 26 | 0.0789 |
| soybean_oil | 1 | m0_random_walk | calm 2018-19 | 26 | 0.0151 |
| soybean_oil | 1 | m1_chronos2 | calm 2018-19 | 26 | 0.0154 |
| soybean_oil | 1 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0160 |
| soybean_oil | 1 | m3_driver | calm 2018-19 | 26 | 0.0153 |
| soybean_oil | 1 | m4_bps | calm 2018-19 | 26 | 0.0152 |
| soybean_oil | 1 | m5_linear_pool | calm 2018-19 | 26 | 0.0153 |
| soybean_oil | 4 | m0_random_walk | calm 2018-19 | 26 | 0.0230 |
| soybean_oil | 4 | m1_chronos2 | calm 2018-19 | 26 | 0.0204 |
| soybean_oil | 4 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0211 |
| soybean_oil | 4 | m3_driver | calm 2018-19 | 26 | 0.0240 |
| soybean_oil | 4 | m4_bps | calm 2018-19 | 26 | 0.0214 |
| soybean_oil | 4 | m5_linear_pool | calm 2018-19 | 26 | 0.0204 |
| soybean_oil | 8 | m0_random_walk | calm 2018-19 | 26 | 0.0316 |
| soybean_oil | 8 | m1_chronos2 | calm 2018-19 | 26 | 0.0288 |
| soybean_oil | 8 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0291 |
| soybean_oil | 8 | m3_driver | calm 2018-19 | 26 | 0.0350 |
| soybean_oil | 8 | m4_bps | calm 2018-19 | 26 | 0.0303 |
| soybean_oil | 8 | m5_linear_pool | calm 2018-19 | 26 | 0.0288 |
| soybean_oil | 13 | m0_random_walk | calm 2018-19 | 26 | 0.0484 |
| soybean_oil | 13 | m1_chronos2 | calm 2018-19 | 26 | 0.0475 |
| soybean_oil | 13 | m2_chronos2_brent | calm 2018-19 | 26 | 0.0473 |
| soybean_oil | 13 | m3_driver | calm 2018-19 | 26 | 0.0505 |
| soybean_oil | 13 | m4_bps | calm 2018-19 | 26 | 0.0485 |
| soybean_oil | 13 | m5_linear_pool | calm 2018-19 | 26 | 0.0475 |
| palm_oil_usd | 1 | m0_random_walk | volatile 2020-22 | 39 | 0.0383 |
| palm_oil_usd | 1 | m1_chronos2 | volatile 2020-22 | 39 | 0.0377 |
| palm_oil_usd | 1 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.0374 |
| palm_oil_usd | 1 | m3_driver | volatile 2020-22 | 39 | 0.0378 |
| palm_oil_usd | 1 | m4_bps | volatile 2020-22 | 39 | 0.0368 |
| palm_oil_usd | 1 | m5_linear_pool | volatile 2020-22 | 39 | 0.0376 |
| palm_oil_usd | 4 | m0_random_walk | volatile 2020-22 | 39 | 0.0689 |
| palm_oil_usd | 4 | m1_chronos2 | volatile 2020-22 | 39 | 0.0698 |
| palm_oil_usd | 4 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.0702 |
| palm_oil_usd | 4 | m3_driver | volatile 2020-22 | 39 | 0.0685 |
| palm_oil_usd | 4 | m4_bps | volatile 2020-22 | 39 | 0.0692 |
| palm_oil_usd | 4 | m5_linear_pool | volatile 2020-22 | 39 | 0.0695 |
| palm_oil_usd | 8 | m0_random_walk | volatile 2020-22 | 39 | 0.1021 |
| palm_oil_usd | 8 | m1_chronos2 | volatile 2020-22 | 39 | 0.1048 |
| palm_oil_usd | 8 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.1044 |
| palm_oil_usd | 8 | m3_driver | volatile 2020-22 | 39 | 0.1050 |
| palm_oil_usd | 8 | m4_bps | volatile 2020-22 | 39 | 0.1024 |
| palm_oil_usd | 8 | m5_linear_pool | volatile 2020-22 | 39 | 0.1045 |
| palm_oil_usd | 13 | m0_random_walk | volatile 2020-22 | 39 | 0.1377 |
| palm_oil_usd | 13 | m1_chronos2 | volatile 2020-22 | 39 | 0.1385 |
| palm_oil_usd | 13 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.1383 |
| palm_oil_usd | 13 | m3_driver | volatile 2020-22 | 39 | 0.1407 |
| palm_oil_usd | 13 | m4_bps | volatile 2020-22 | 39 | 0.1375 |
| palm_oil_usd | 13 | m5_linear_pool | volatile 2020-22 | 39 | 0.1382 |
| soybean_oil | 1 | m0_random_walk | volatile 2020-22 | 39 | 0.0279 |
| soybean_oil | 1 | m1_chronos2 | volatile 2020-22 | 39 | 0.0271 |
| soybean_oil | 1 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.0288 |
| soybean_oil | 1 | m3_driver | volatile 2020-22 | 39 | 0.0278 |
| soybean_oil | 1 | m4_bps | volatile 2020-22 | 39 | 0.0272 |
| soybean_oil | 1 | m5_linear_pool | volatile 2020-22 | 39 | 0.0272 |
| soybean_oil | 4 | m0_random_walk | volatile 2020-22 | 39 | 0.0583 |
| soybean_oil | 4 | m1_chronos2 | volatile 2020-22 | 39 | 0.0591 |
| soybean_oil | 4 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.0607 |
| soybean_oil | 4 | m3_driver | volatile 2020-22 | 39 | 0.0572 |
| soybean_oil | 4 | m4_bps | volatile 2020-22 | 39 | 0.0579 |
| soybean_oil | 4 | m5_linear_pool | volatile 2020-22 | 39 | 0.0586 |
| soybean_oil | 8 | m0_random_walk | volatile 2020-22 | 39 | 0.0988 |
| soybean_oil | 8 | m1_chronos2 | volatile 2020-22 | 39 | 0.0970 |
| soybean_oil | 8 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.0994 |
| soybean_oil | 8 | m3_driver | volatile 2020-22 | 39 | 0.0963 |
| soybean_oil | 8 | m4_bps | volatile 2020-22 | 39 | 0.0975 |
| soybean_oil | 8 | m5_linear_pool | volatile 2020-22 | 39 | 0.0970 |
| soybean_oil | 13 | m0_random_walk | volatile 2020-22 | 39 | 0.1374 |
| soybean_oil | 13 | m1_chronos2 | volatile 2020-22 | 39 | 0.1352 |
| soybean_oil | 13 | m2_chronos2_brent | volatile 2020-22 | 39 | 0.1386 |
| soybean_oil | 13 | m3_driver | volatile 2020-22 | 39 | 0.1368 |
| soybean_oil | 13 | m4_bps | volatile 2020-22 | 39 | 0.1404 |
| soybean_oil | 13 | m5_linear_pool | volatile 2020-22 | 39 | 0.1348 |
| palm_oil_usd | 1 | m0_random_walk | recent 2023- | 49 | 0.0147 |
| palm_oil_usd | 1 | m1_chronos2 | recent 2023- | 49 | 0.0152 |
| palm_oil_usd | 1 | m2_chronos2_brent | recent 2023- | 49 | 0.0149 |
| palm_oil_usd | 1 | m3_driver | recent 2023- | 49 | 0.0152 |
| palm_oil_usd | 1 | m4_bps | recent 2023- | 49 | 0.0163 |
| palm_oil_usd | 1 | m5_linear_pool | recent 2023- | 49 | 0.0150 |
| palm_oil_usd | 4 | m0_random_walk | recent 2023- | 49 | 0.0333 |
| palm_oil_usd | 4 | m1_chronos2 | recent 2023- | 49 | 0.0315 |
| palm_oil_usd | 4 | m2_chronos2_brent | recent 2023- | 49 | 0.0308 |
| palm_oil_usd | 4 | m3_driver | recent 2023- | 49 | 0.0344 |
| palm_oil_usd | 4 | m4_bps | recent 2023- | 49 | 0.0345 |
| palm_oil_usd | 4 | m5_linear_pool | recent 2023- | 49 | 0.0318 |
| palm_oil_usd | 8 | m0_random_walk | recent 2023- | 48 | 0.0499 |
| palm_oil_usd | 8 | m1_chronos2 | recent 2023- | 48 | 0.0488 |
| palm_oil_usd | 8 | m2_chronos2_brent | recent 2023- | 48 | 0.0475 |
| palm_oil_usd | 8 | m3_driver | recent 2023- | 48 | 0.0517 |
| palm_oil_usd | 8 | m4_bps | recent 2023- | 48 | 0.0529 |
| palm_oil_usd | 8 | m5_linear_pool | recent 2023- | 48 | 0.0493 |
| palm_oil_usd | 13 | m0_random_walk | recent 2023- | 46 | 0.0589 |
| palm_oil_usd | 13 | m1_chronos2 | recent 2023- | 46 | 0.0589 |
| palm_oil_usd | 13 | m2_chronos2_brent | recent 2023- | 46 | 0.0577 |
| palm_oil_usd | 13 | m3_driver | recent 2023- | 46 | 0.0617 |
| palm_oil_usd | 13 | m4_bps | recent 2023- | 46 | 0.0634 |
| palm_oil_usd | 13 | m5_linear_pool | recent 2023- | 46 | 0.0591 |
| soybean_oil | 1 | m0_random_walk | recent 2023- | 49 | 0.0173 |
| soybean_oil | 1 | m1_chronos2 | recent 2023- | 49 | 0.0182 |
| soybean_oil | 1 | m2_chronos2_brent | recent 2023- | 49 | 0.0182 |
| soybean_oil | 1 | m3_driver | recent 2023- | 49 | 0.0175 |
| soybean_oil | 1 | m4_bps | recent 2023- | 49 | 0.0178 |
| soybean_oil | 1 | m5_linear_pool | recent 2023- | 49 | 0.0177 |
| soybean_oil | 4 | m0_random_walk | recent 2023- | 49 | 0.0461 |
| soybean_oil | 4 | m1_chronos2 | recent 2023- | 49 | 0.0458 |
| soybean_oil | 4 | m2_chronos2_brent | recent 2023- | 49 | 0.0461 |
| soybean_oil | 4 | m3_driver | recent 2023- | 49 | 0.0458 |
| soybean_oil | 4 | m4_bps | recent 2023- | 49 | 0.0465 |
| soybean_oil | 4 | m5_linear_pool | recent 2023- | 49 | 0.0456 |
| soybean_oil | 8 | m0_random_walk | recent 2023- | 48 | 0.0698 |
| soybean_oil | 8 | m1_chronos2 | recent 2023- | 48 | 0.0686 |
| soybean_oil | 8 | m2_chronos2_brent | recent 2023- | 48 | 0.0682 |
| soybean_oil | 8 | m3_driver | recent 2023- | 48 | 0.0698 |
| soybean_oil | 8 | m4_bps | recent 2023- | 48 | 0.0694 |
| soybean_oil | 8 | m5_linear_pool | recent 2023- | 48 | 0.0687 |
| soybean_oil | 13 | m0_random_walk | recent 2023- | 46 | 0.0881 |
| soybean_oil | 13 | m1_chronos2 | recent 2023- | 46 | 0.0852 |
| soybean_oil | 13 | m2_chronos2_brent | recent 2023- | 46 | 0.0852 |
| soybean_oil | 13 | m3_driver | recent 2023- | 46 | 0.0887 |
| soybean_oil | 13 | m4_bps | recent 2023- | 46 | 0.0884 |
| soybean_oil | 13 | m5_linear_pool | recent 2023- | 46 | 0.0862 |
| palm_oil_usd | 1 | m0_random_walk | post Chronos-2 release | 13 | 0.0138 |
| palm_oil_usd | 1 | m1_chronos2 | post Chronos-2 release | 13 | 0.0141 |
| palm_oil_usd | 1 | m2_chronos2_brent | post Chronos-2 release | 13 | 0.0133 |
| palm_oil_usd | 1 | m3_driver | post Chronos-2 release | 13 | 0.0145 |
| palm_oil_usd | 1 | m4_bps | post Chronos-2 release | 13 | 0.0145 |
| palm_oil_usd | 1 | m5_linear_pool | post Chronos-2 release | 13 | 0.0139 |
| palm_oil_usd | 4 | m0_random_walk | post Chronos-2 release | 13 | 0.0254 |
| palm_oil_usd | 4 | m1_chronos2 | post Chronos-2 release | 13 | 0.0250 |
| palm_oil_usd | 4 | m2_chronos2_brent | post Chronos-2 release | 13 | 0.0243 |
| palm_oil_usd | 4 | m3_driver | post Chronos-2 release | 13 | 0.0270 |
| palm_oil_usd | 4 | m4_bps | post Chronos-2 release | 13 | 0.0265 |
| palm_oil_usd | 4 | m5_linear_pool | post Chronos-2 release | 13 | 0.0249 |
| palm_oil_usd | 8 | m0_random_walk | post Chronos-2 release | 12 | 0.0412 |
| palm_oil_usd | 8 | m1_chronos2 | post Chronos-2 release | 12 | 0.0431 |
| palm_oil_usd | 8 | m2_chronos2_brent | post Chronos-2 release | 12 | 0.0418 |
| palm_oil_usd | 8 | m3_driver | post Chronos-2 release | 12 | 0.0440 |
| palm_oil_usd | 8 | m4_bps | post Chronos-2 release | 12 | 0.0421 |
| palm_oil_usd | 8 | m5_linear_pool | post Chronos-2 release | 12 | 0.0426 |
| palm_oil_usd | 13 | m0_random_walk | post Chronos-2 release | 10 | 0.0493 |
| palm_oil_usd | 13 | m1_chronos2 | post Chronos-2 release | 10 | 0.0520 |
| palm_oil_usd | 13 | m2_chronos2_brent | post Chronos-2 release | 10 | 0.0517 |
| palm_oil_usd | 13 | m3_driver | post Chronos-2 release | 10 | 0.0573 |
| palm_oil_usd | 13 | m4_bps | post Chronos-2 release | 10 | 0.0495 |
| palm_oil_usd | 13 | m5_linear_pool | post Chronos-2 release | 10 | 0.0526 |
| soybean_oil | 1 | m0_random_walk | post Chronos-2 release | 13 | 0.0149 |
| soybean_oil | 1 | m1_chronos2 | post Chronos-2 release | 13 | 0.0173 |
| soybean_oil | 1 | m2_chronos2_brent | post Chronos-2 release | 13 | 0.0185 |
| soybean_oil | 1 | m3_driver | post Chronos-2 release | 13 | 0.0151 |
| soybean_oil | 1 | m4_bps | post Chronos-2 release | 13 | 0.0157 |
| soybean_oil | 1 | m5_linear_pool | post Chronos-2 release | 13 | 0.0162 |
| soybean_oil | 4 | m0_random_walk | post Chronos-2 release | 13 | 0.0544 |
| soybean_oil | 4 | m1_chronos2 | post Chronos-2 release | 13 | 0.0562 |
| soybean_oil | 4 | m2_chronos2_brent | post Chronos-2 release | 13 | 0.0569 |
| soybean_oil | 4 | m3_driver | post Chronos-2 release | 13 | 0.0524 |
| soybean_oil | 4 | m4_bps | post Chronos-2 release | 13 | 0.0547 |
| soybean_oil | 4 | m5_linear_pool | post Chronos-2 release | 13 | 0.0547 |
| soybean_oil | 8 | m0_random_walk | post Chronos-2 release | 12 | 0.0882 |
| soybean_oil | 8 | m1_chronos2 | post Chronos-2 release | 12 | 0.0905 |
| soybean_oil | 8 | m2_chronos2_brent | post Chronos-2 release | 12 | 0.0861 |
| soybean_oil | 8 | m3_driver | post Chronos-2 release | 12 | 0.0831 |
| soybean_oil | 8 | m4_bps | post Chronos-2 release | 12 | 0.0855 |
| soybean_oil | 8 | m5_linear_pool | post Chronos-2 release | 12 | 0.0898 |
| soybean_oil | 13 | m0_random_walk | post Chronos-2 release | 10 | 0.1109 |
| soybean_oil | 13 | m1_chronos2 | post Chronos-2 release | 10 | 0.1173 |
| soybean_oil | 13 | m2_chronos2_brent | post Chronos-2 release | 10 | 0.1122 |
| soybean_oil | 13 | m3_driver | post Chronos-2 release | 10 | 0.1132 |
| soybean_oil | 13 | m4_bps | post Chronos-2 release | 10 | 0.1082 |
| soybean_oil | 13 | m5_linear_pool | post Chronos-2 release | 10 | 0.1158 |
| palm_oil_usd | 1 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 12 | 0.0137 |
| palm_oil_usd | 1 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 12 | 0.0133 |
| palm_oil_usd | 1 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 12 | 0.0131 |
| palm_oil_usd | 1 | m3_driver | post 2025-10-30 (alt. cutoff) | 12 | 0.0143 |
| palm_oil_usd | 1 | m4_bps | post 2025-10-30 (alt. cutoff) | 12 | 0.0141 |
| palm_oil_usd | 1 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 12 | 0.0134 |
| palm_oil_usd | 4 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 12 | 0.0251 |
| palm_oil_usd | 4 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 12 | 0.0239 |
| palm_oil_usd | 4 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 12 | 0.0240 |
| palm_oil_usd | 4 | m3_driver | post 2025-10-30 (alt. cutoff) | 12 | 0.0269 |
| palm_oil_usd | 4 | m4_bps | post 2025-10-30 (alt. cutoff) | 12 | 0.0258 |
| palm_oil_usd | 4 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 12 | 0.0240 |
| palm_oil_usd | 8 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 11 | 0.0412 |
| palm_oil_usd | 8 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 11 | 0.0419 |
| palm_oil_usd | 8 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 11 | 0.0417 |
| palm_oil_usd | 8 | m3_driver | post 2025-10-30 (alt. cutoff) | 11 | 0.0438 |
| palm_oil_usd | 8 | m4_bps | post 2025-10-30 (alt. cutoff) | 11 | 0.0415 |
| palm_oil_usd | 8 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 11 | 0.0418 |
| palm_oil_usd | 13 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 9 | 0.0508 |
| palm_oil_usd | 13 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 9 | 0.0546 |
| palm_oil_usd | 13 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 9 | 0.0546 |
| palm_oil_usd | 13 | m3_driver | post 2025-10-30 (alt. cutoff) | 9 | 0.0587 |
| palm_oil_usd | 13 | m4_bps | post 2025-10-30 (alt. cutoff) | 9 | 0.0503 |
| palm_oil_usd | 13 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 9 | 0.0546 |
| soybean_oil | 1 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 12 | 0.0149 |
| soybean_oil | 1 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 12 | 0.0175 |
| soybean_oil | 1 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 12 | 0.0189 |
| soybean_oil | 1 | m3_driver | post 2025-10-30 (alt. cutoff) | 12 | 0.0151 |
| soybean_oil | 1 | m4_bps | post 2025-10-30 (alt. cutoff) | 12 | 0.0157 |
| soybean_oil | 1 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 12 | 0.0163 |
| soybean_oil | 4 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 12 | 0.0575 |
| soybean_oil | 4 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 12 | 0.0598 |
| soybean_oil | 4 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 12 | 0.0606 |
| soybean_oil | 4 | m3_driver | post 2025-10-30 (alt. cutoff) | 12 | 0.0554 |
| soybean_oil | 4 | m4_bps | post 2025-10-30 (alt. cutoff) | 12 | 0.0578 |
| soybean_oil | 4 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 12 | 0.0581 |
| soybean_oil | 8 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 11 | 0.0894 |
| soybean_oil | 8 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 11 | 0.0912 |
| soybean_oil | 8 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 11 | 0.0867 |
| soybean_oil | 8 | m3_driver | post 2025-10-30 (alt. cutoff) | 11 | 0.0842 |
| soybean_oil | 8 | m4_bps | post 2025-10-30 (alt. cutoff) | 11 | 0.0856 |
| soybean_oil | 8 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 11 | 0.0905 |
| soybean_oil | 13 | m0_random_walk | post 2025-10-30 (alt. cutoff) | 9 | 0.1194 |
| soybean_oil | 13 | m1_chronos2 | post 2025-10-30 (alt. cutoff) | 9 | 0.1271 |
| soybean_oil | 13 | m2_chronos2_brent | post 2025-10-30 (alt. cutoff) | 9 | 0.1213 |
| soybean_oil | 13 | m3_driver | post 2025-10-30 (alt. cutoff) | 9 | 0.1216 |
| soybean_oil | 13 | m4_bps | post 2025-10-30 (alt. cutoff) | 9 | 0.1163 |
| soybean_oil | 13 | m5_linear_pool | post 2025-10-30 (alt. cutoff) | 9 | 0.1252 |

