# Partner scripts (kept as received)

Reference copies of scripts from the partner's `aieng.forecasting` repo. They are excluded from
ruff and are not imported by the pipeline.

- `fetch_mpob.py`: MPOB daily CPO price scraper. Superseded by `src/undercurrent/drivers/mpob.py`,
  which adds the `release_date` column, snapshots and retries.
- `explore_fred_oils.py`: FRED catalogue survey and publication-lag measurement. Superseded by
  `src/undercurrent/drivers/fred_alfred.py` for fetching; kept for the lag-survey idea.
