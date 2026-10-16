# Data

Everything here is pulled from public sources (MPOB, BNM via data.gov.my, FRED/ALFRED, EIA, USDA AMS), so the contents of `raw/`, `interim/` and `processed/` are gitignored. Only this file and the `.gitkeep` placeholders are tracked. **MPOB raw values must never be committed or put in a report appendix** (MPOB copyright notice).

- `raw/<source>/<download date>.*`: responses exactly as downloaded, one snapshot per fetch. Written by `scripts/fetch_drivers.py`.
- `interim/<series_id>.parquet`: normalised long tables `series_id, observation_date, value, release_date` (+ `release_rule`, `source_report`), plus `fetch_log.jsonl` (URL, terms link, row counts per fetch). This is the "clean" layer the brief calls `data/clean/`.
- `processed/`: model outputs and model-ready tables, e.g. `palm_forecasts.parquet` (99 quantiles per run x origin) from `scripts/run_m2_grid.py`.
- `raw/bnm/exchange-rates_0900_middle_to_2026-10-16.csv`: a manual BNM download. It is the **09:00** session middle rate, not 17:00. The pipeline does not read it.

If a result depends on a data pull, the pull must be reproducible from code: `python scripts/fetch_drivers.py --all` (needs `.env`, see `.env.example`).
