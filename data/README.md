# Data

Inputs only. Everything here comes from public sources and can be re-pulled, so the contents of `raw/` and `clean/` are gitignored. Only this file and the `.gitkeep` placeholders are tracked.

- `raw/<id>/`: series exactly as downloaded, plus a `manifest.json` (source, series ID, pull date). Written by `fetch_<id>.py`, or by hand.
- `clean/<id>.parquet`: the data contract (`series_id, observation_date, value, release_date`) at native frequency. Written by `prepare_<id>.py`. Weekly alignment is not stored; `load_weekly` computes it in memory at run time.

Backtest outputs go to `results/` (also gitignored), not here.

If a result depends on a data pull, the pull must be reproducible from code in `src/`, not from a file someone has on their laptop.
