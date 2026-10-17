# Data

Inputs only. Everything here comes from public sources and can be re-pulled, so the contents of `raw/` and `clean/` are gitignored. Only this file and the `.gitkeep` placeholders are tracked. **MPOB raw values must never be committed or put in a report appendix** (MPOB copyright notice).

- `raw/<id>/`: series exactly as downloaded, one dated snapshot per fetch. Written by `fetch_<id>.py`, or by hand.
- `clean/<id>.parquet`: the data contract (`series_id, observation_date, value, release_date`) at native frequency, plus `release_rule` and `source_report` for the driver series. Written by `prepare_<id>.py`. `clean/fetch_log.jsonl` records the URL, terms link and row counts of every fetch. Weekly alignment is not stored; `load_weekly` computes it in memory at run time.
- `raw/bnm/exchange-rates_0900_middle_to_2026-10-16.csv`: a manual BNM download. It is the **09:00** session middle rate, not 17:00. The pipeline does not read it.

Backtest outputs go to `results/` (also gitignored), not here.

If a result depends on a data pull, the pull must be reproducible from code in `src/`: `python -m undercurrent.data.fetch_all` (needs `.env`, see `.env.example`).
