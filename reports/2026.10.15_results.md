# Undercurrent: Results So Far

*2026-10-15 · M0, M1, M2 on soybean oil and palm oil*

## Data

| Series | Role | Source | Frequency | Release date |
|---|---|---|---|---|
| Soybean oil | target | USDA AMS Iowa crude soybean oil, midpoint (via CARD) | weekly, from 2007 | = observation date (USDA publishes the same Friday; checked against USDA reports) |
| Palm oil | target | MPOB daily CPO price, MYR/t | daily, from 2008 | next MPOB working day |
| Brent | driver | FRED `DCOILBRENTEU`, first-release values (ALFRED) | daily, from 1987 | ALFRED first-publication date (exact from 2011-04; conservative +8 days before) |

**Processing**
- Each series is stored as `series_id, observation_date, value, release_date`, at its native frequency, with raw levels only.
- Every series is aligned to Fridays with one rule: the value for week t is the latest value with `release_date <= t`.
  - Palm oil: Friday uses Thursday's price (89% of weeks since 2016), since MPOB publishes the next working day.
  - Brent: Friday usually uses that week's Monday/Tuesday price (78% of weeks since 2016 are 4 days old).
  - Soybean oil: Friday uses Friday's price.

## Setup

| | |
|---|---|
| Target | 4-week log return, `log P[t+4] - log P[t]` |
| Origins | every 4 weeks from 2016-01-01 to 2026-09-25 (141), shared across commodities |
| Warm-up | first 26 origins not scored (design doc §4) → **114 scored origins, 2018–2026** |
| Output | 99 quantiles (0.01–0.99) |
| Metrics | CRPS (primary), 80%/90% interval coverage, PIT |

**Models**

| Model | Description |
|---|---|
| M0 | Random walk: zero median, empirical spread of past 4-week returns |
| M1 | Chronos-2, univariate, zero-shot (HF commit `29ec376`) |
| M2 | Chronos-2 with Brent (log level) as a past-only covariate |

**Leakage checks**
- Replacing all target or driver data released after a cutoff leaves every earlier forecast bit-identical.
- Repeated runs give identical forecasts.

## Results

| Commodity | Model | CRPS | Cover 80% | Cover 90% |
|---|---|---|---|---|
| Palm oil | M0 | 0.0447 | 0.77 | 0.89 |
| | M1 | 0.0447 | 0.70 | 0.84 |
| | M2 | **0.0442** | 0.74 | 0.85 |
| Soybean oil | M0 | 0.0450 | 0.72 | 0.85 |
| | M1 | **0.0446** | 0.70 | 0.80 |
| | M2 | 0.0454 | 0.73 | 0.83 |

**CRPS difference.** Relative change; positive = second model better. 95% CI from a moving-block bootstrap (block = 4 origins), on the raw CRPS difference.

| | Palm oil | Soybean oil | Both |
|---|---|---|---|
| M1 vs M0 | −0.1% [−0.0018, +0.0015] | +1.0% [−0.0018, +0.0030] | +0.5% [−0.0014, +0.0015] |
| M2 vs M1 | +1.2% [−0.0009, +0.0020] | −1.9% [−0.0023, +0.0003] | −0.3% [−0.0010, +0.0008] |

All intervals include 0: **no detectable difference at this power.**

## Key findings

1. **Chronos-2 univariate ≈ random walk** on both commodities, consistent with the earlier H3L study.
2. **Chronos-2 is overconfident and underestimates rallies.** Its intervals are narrower than M0's, its 90% coverage is only 0.80–0.84, and the top PIT decile holds about 2× its expected share.
3. **Adding Brent changes little.** It moves the median forecast by under 1 percentage point on average. It helps palm oil slightly and hurts soybean oil slightly (mostly in 2020–21, when crude and soybean oil decoupled). Coverage improves a little on both.
4. **Chronos beats M0 in calm periods (2018–19) but not in volatile ones (2020–22).** A single 2022 palm oil origin (−49% after the Indonesian export ban was lifted) has a CRPS about 10× the average.
5. **Contamination-free sample is small.** Only 11 origins fall after the Chronos-2 release (2025-10-30), too few to judge.

## Next steps

- Add drivers with clearer economic links: MYR/USD for palm oil, soybean/meal prices for soybean oil.
- Build M3 (hierarchical driver model), M4 (BPS) and M5 (linear pool). The primary comparison is M4 vs M2.
- Freeze the origin start date and the driver specification before further runs, and report 2022 separately.

