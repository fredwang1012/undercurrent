# Data contract and backtest pipeline

One rule: **at forecast origin t, a model sees only values with `release_date <= t`.** The pipeline enforces it in one place, so every series and model follows it automatically.

```
raw file ──prepare_<id>.py──▶ data/clean/<id>.parquet ──load_weekly──▶ weekly series ──runner──▶ forecasts
 (yours)      (yours)          (contract, validated)      (shared)      (Friday, as-of)  (shared)
```

## Add a series (target or driver)

1. Create a folder `src/undercurrent/data/<id>/` (with an `__init__.py`). If the download is scripted, put it in `fetch_<id>.py`; it writes to `data/raw/<id>/` with a `manifest.json` (source, series ID, pull date).
2. Write `src/undercurrent/data/<id>/prepare_<id>.py` that builds this table and calls `write_clean(frame, path)`:

   | Column | Meaning |
   |---|---|
   | `series_id` | Same id as in `configs/series.yaml` |
   | `observation_date` | Period the value describes, at the series' native frequency |
   | `value` | Raw level, first-release value. No logs, returns or scaling. |
   | `release_date` | Day the value first became public. If unknown, use a conservative lag and say so in the docstring. |

   `write_clean` rejects nulls, duplicates, non-positive prices and values released before their period.
3. Register it in `configs/series.yaml` (`path`, `weekly_agg`: `last` for spot prices, `median` for futures).

```
src/undercurrent/data/
├── schema.py, weekly.py        shared: contract checks, weekly as-of alignment
├── brent/        fetch_brent.py     prepare_brent.py
├── palm_oil/     fetch_palm_oil.py  prepare_palm_oil.py
├── soybean_oil/                     prepare_soybean_oil.py   (raw CSV downloaded by hand)
├── usdmyr_bnm/   fetch_usdmyr_bnm.py  prepare_usdmyr_bnm.py
├── usdmyr_dexmaus/ fetch_usdmyr_dexmaus.py  prepare_usdmyr_dexmaus.py   (via alfred.py)
├── ulsd_nyh_fred/  fetch_ulsd_nyh_fred.py   prepare_ulsd_nyh_fred.py    (via alfred.py)
├── nino34/       fetch_nino34.py    prepare_nino34.py
├── rain_palm/    fetch_rain_palm.py prepare_rain_palm.py
├── iowa_soy/     fetch_iowa_soy.py  prepare_iowa_soy.py   (exception: one USDA pull yields several series; helpers in fetch_nwgr116.py, fetch_ams3511.py)
├── freight_ppi/  fetch_freight_ppi.py       prepare_freight_ppi.py      (via alfred.py)
└── soyoil_imf/   fetch_soyoil_imf.py        prepare_soyoil_imf.py       (via alfred.py)
```

The driver series follow the same split as the team modules: `fetch_<id>.py` downloads to `data/raw/<id>/<date>[_<tag>].<ext>` with a `manifest.json` (and logs to `data/raw/fetch_log.jsonl`), and `prepare_<id>.py` reads the latest raw snapshot offline and writes `data/clean/`. `python -m undercurrent.data.fetch_all` runs fetch then prepare for every folder (needs `FRED_API_KEY`, `MARS_API_KEY`); `python -m undercurrent.data.fetch_all --offline` runs prepare only, from the raw files already on disk.
The exploratory runs are `python -m undercurrent.backtest.palm_grid --exploratory` (configs/exploratory_drivers.yaml).
Derived driver series (spreads such as POGO), negative controls and point-in-time model frames live in `src/undercurrent/drivers/`; the frozen palm grid is `python -m undercurrent.backtest.palm_grid`.

Run them as modules, e.g. `python -m undercurrent.data.palm_oil.fetch_palm_oil` then `python -m undercurrent.data.palm_oil.prepare_palm_oil`.

That's all. Weekly alignment, transforms and standardization are done by the shared code, never in the prepare script.

**Weekly values are as-of values:** week t holds the latest value released by Friday t. For example, since 2016 the Friday value is Thursday's price for palm oil (MPOB publishes the next working day) and usually Monday's or Tuesday's price for Brent (FRED/EIA lag of a few days).

## Add a model

Subclass `Forecaster` (`src/undercurrent/models/base.py`) and implement:

```python
def predict(self, inputs: list[ForecastInput], horizon: int, quantile_levels) -> np.ndarray:
    # each input: series_id, origin, target (weekly prices up to origin), covariates (or None)
    # return shape (len(inputs), len(quantile_levels)): quantiles of log P[t+h] - log P[t]
```

Register it in `build_model` (`src/undercurrent/models/__init__.py`) and list it in a config. All models share the same origins, outputs and scores (CRPS, PIT, 80/90% coverage).

## Run

After the README setup:

```bash
pip install -e .                                          # once: makes `undercurrent` importable
python -m undercurrent.data.palm_oil.prepare_palm_oil     # once per series: writes data/clean/
python -m undercurrent.backtest.run --config configs/chronos2_univariate.yaml
```

Chronos-2 uses the GPU if torch has CUDA (`pip install torch --index-url https://download.pytorch.org/whl/cu128`), otherwise the CPU (slower; scores equal up to floating-point noise).

Drivers: list series ids under `drivers:` in the config (see `configs/chronos2_brent.yaml`). Each driver is aligned to every target's Fridays with the same as-of rule and reaches the model as `ForecastInput.covariates` (history up to the origin only).

Each run writes to `results/<run_name>/` (gitignored, regenerate by re-running):

- `forecasts.parquet`: one row per series × model × origin, with 99 quantile columns, outcome and scores
- `summary.csv`: mean scores per series × model
- `run_meta.json`: config, git commit, run time

`tests/test_leakage.py` is the future-data invariance test: on synthetic data it replaces all target or driver data released after a cutoff and checks that earlier forecasts stay bit-identical (M0 and a driver-using test model; no GPU needed).
