# Data

Everything here is pulled from public sources (World Bank, FRED, futures settlements), so the contents of `raw/`, `interim/` and `processed/` are gitignored. Only this file and the `.gitkeep` placeholders are tracked.

- `raw/`: series exactly as downloaded. Record the source, series ID and pull date for each file.
- `interim/`: cleaned and aligned series.
- `processed/`: model-ready tables with drivers already lagged to what was knowable on each forecast date.

If a result depends on a data pull, the pull must be reproducible from code in `src/` or a notebook, not from a file someone has on their laptop.
