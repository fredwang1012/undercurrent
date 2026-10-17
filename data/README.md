# Data

Inputs only. Everything here comes from public sources and can be re-pulled, so the contents of `raw/` and `clean/` are gitignored. Only this file and the `.gitkeep` placeholders are tracked. **MPOB raw values must never be committed or put in a report appendix** (MPOB copyright notice).

- `raw/<id>/`: series exactly as downloaded, one dated snapshot per fetch (`<date>[_<tag>].<ext>`) and a `manifest.json` (`source_url`, `series_ids`, `pull_date`, `files`). `<id>` is the series id, or `iowa_soy` for the shared USDA soy pulls. Written by `fetch_<id>.py`, or by hand. `raw/fetch_log.jsonl` records the URL and terms link of every fetch (plus row counts where the fetch parses data); prepare prints the rows it writes.
- `clean/<id>.parquet`: the data contract (`series_id, observation_date, value, release_date`) at native frequency, plus `release_rule` and `source_report` for the driver series. Written offline by `prepare_<id>.py` from the latest raw snapshot. Weekly alignment is not stored; `load_weekly` computes it in memory at run time.
- `raw/bnm/exchange-rates_0900_middle_to_2026-10-16.csv`: a manual BNM download. It is the **09:00** session middle rate, not 17:00. The pipeline does not read it.

Backtest outputs go to `results/` (also gitignored), not here.

If a result depends on a data pull, the pull must be reproducible from code in `src/`: `python -m undercurrent.data.fetch_all` (fetch to `raw/`, then prepare to `clean/`; needs `.env`, see `.env.example`), or `python -m undercurrent.data.fetch_all --offline` to prepare from the raw files already here.
