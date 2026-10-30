# Brent crude oil

## Source

FRED series [`DCOILBRENTEU`](https://fred.stlouisfed.org/series/DCOILBRENTEU): Brent Europe spot price, USD/barrel, daily. FRED gets it from the EIA. It is a spot price, so there are no futures roll jumps.

## How it was pulled

```bash
python -m undercurrent.data.brent.fetch_brent --refresh
```

The script needs `FRED_API_KEY` in `.env`. It makes two API calls:

1. The current values (`value_latest`).
2. ALFRED with `output_type=4`, which returns each value as first published and the date it was published (`value_first_release`, `release_date`).

## Columns

| Column | Meaning |
|---|---|
| `observation_date` | Trading day the price is for |
| `release_date` | Day the price became public. **Use this to decide if a model can see the value.** |
| `value_first_release` | Price as first published. **Use this in backtests.** |
| `value_latest` | Price today, after revisions (reference only) |
| `lag_days` | `release_date - observation_date` |
| `release_date_source` | `alfred` (real date) or `fallback` (estimated) |

## What the data looks like

- **Span:** 1987-05-20 to 2026-10-14, 9,108 trading days.
- **Release lag is not 1 day.** Median 6 days (every year 2011–2026), max 15: prices reach FRED in weekly batches. On a Friday origin the latest visible price is usually from Monday or Tuesday of the same week.
- **Real release dates start 2011-04.** The 3,923 rows from then on have exact dates from ALFRED.
- **Before 2011-04 (5,185 rows), dates are estimated** as observation date + 8 days (90th percentile of the measured lag). Keep forecast origins after 2011-04 so this estimate never matters.
- **8 rows** had a release date on or before their own trading day. They were moved to the next day (this can only hide data, never leak it).
- **Revisions are rare:** 23 rows differ between first release and latest.
- **Gaps:** 9 weeks in 1994–2002 have no price at all. They fall before the backtest window, so they don't matter.
