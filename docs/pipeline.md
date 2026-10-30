# Data contract and backtest pipeline

One rule: **at forecast origin t, a model sees only values with `release_date <= t`.** The pipeline enforces it in one place, so every series and model follows it automatically.

```
raw file ──prepare_<id>.py──▶ data/clean/<id>.parquet ──load_weekly──▶ weekly series ──runner──▶ forecasts
 (yours)      (yours)          (contract, validated)      (shared)      (Friday, as-of)  (shared)
```

## The whole pipeline

```mermaid
flowchart LR
    subgraph data["Data (one folder per series)"]
        raw["raw download<br/>data/raw/{id}/"] -->|"prepare_{id}.py"| clean["contract table<br/>value + observation_date<br/>+ release_date"]
    end
    clean -->|"load_weekly: as-of Fridays<br/>(release_date <= Friday)"| weekly["weekly targets<br/>and drivers"]
    weekly -->|"cut at origin t"| inputs["history known at t"]

    subgraph pathA["Path A: native covariates"]
        m1["M1 Chronos-2<br/>target only"]
        m2["M2 Chronos-2<br/>+ drivers"]
    end
    subgraph pathB["Path B: driver model + synthesis"]
        m3["M3 hierarchical<br/>driver model"]
        m4["M4 BPS"]
        m5["M5 linear pool"]
    end
    m0["M0 random walk"]

    inputs --> m0 & m1 & m2 & m3
    m1 & m3 --> hist["agent forecasts at t<br/>+ resolved history:<br/>forecasts at s with s + h <= t<br/>and their outcomes"]
    hist --> m4 & m5

    m0 & m1 & m2 & m3 & m4 & m5 --> q["99 quantiles of<br/>log P[t+h] - log P[t]"]
    q --> score["CRPS, PIT, 80/90% coverage"] --> eval["evaluate: bootstrap CIs,<br/>regimes, post-release"]
```

(A PNG of this diagram for slides: `docs/figures/pipeline.png`.)

Every model gets the same origins and returns the same 99 quantiles, so every score and comparison is like for like. The point-in-time rule is enforced twice in shared code: `load_weekly` (a value enters on its release date) and `run_combination` (a combiner learns only from resolved forecasts).

## Missing data

Nothing is imputed with future information. Each step does one of the following:

| Where | What is missing | What happens |
|---|---|---|
| Contract tables | null value, duplicate date, value released before its period | `write_clean` rejects the table |
| FRED drivers | observation with no first release inside the ALFRED archive, or a non-positive placeholder | row dropped (`data/fred.py`) |
| `palm_oil_usd` | no BNM rate on a palm day | latest earlier rate within 7 days (holidays); otherwise the day is dropped, as are days before the first rate |
| Weekly as-of alignment | no new release in a week (holiday, weekly batch, monthly series) | the latest released value is kept; `observation_date` records how stale it is |
| Weekly as-of alignment | weeks before a series' first release | NaN |
| Chronos-2 (M1, M2) | NaN in a driver's history | masked by Chronos-2's context mask, not filled |
| M3 driver model | NaN predictor in a training week | that week is dropped |
| M3 driver model | driver not yet released at the origin | enters at its training mean (standardized 0), i.e. no signal |
| M4, M5 | outcome not yet known | the forecast is not in the training history |
| M4, M5 | an agent has no forecast at an origin | that origin is left out of the combination |
| Backtest | target price missing at an origin | that origin is skipped for that series |
| Scoring | outcome not yet observed | origin forecast but `scored = False` |

Known gaps: Brent has 9 missing weeks in 1994–2002 (before every backtest window); the IMF soybean oil series enters late before 2015-11 (backfilled in bulk); Iowa soybean oil changes report at 2022-02 (a 0.5% seam).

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
├── fred.py, common.py, mpob.py shared: FRED first-release fetcher, dated raw snapshots, MPOB year loop/CLI
├── brent/        fetch_brent.py     prepare_brent.py
├── palm_oil/     fetch_palm_oil.py  prepare_palm_oil.py
├── palm_oil_exports/ fetch_mpob_exports.py  prepare_palm_oil_exports.py
├── soybean_oil/  fetch_soybean_oil.py  prepare_soybean_oil.py   (CARD sheet behind the biodiesel chart)
└── palm drivers (docs/drivers.md): pogo, usdmyr_bnm, ulsd_nyh_fred, nino34, rain_palm,
                                    freight_ppi, soyoil_imf, soyoil_iowa
```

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

**Combinations (M4 BPS, M5 linear pool)** subclass `Combiner` (`src/undercurrent/models/combination.py`) instead and implement `combine(inp, levels)`. They never see prices: `run_combination` hands them the agents' quantiles at the origin plus the agents' forecasts and outcomes at earlier origins whose outcome was already known (origin + h ≤ t). List them after their agents with `agents: [...]`; see `docs/models.md`.

All targets' inputs reach `predict` in one call, so a model may pool across commodities (M3 does).

## Run

After the README setup:

```bash
pip install -e .                                          # once: makes `undercurrent` importable
python -m undercurrent.data.palm_oil.prepare_palm_oil     # once per series: writes data/clean/
python -m undercurrent.backtest.run --config configs/chronos2_univariate.yaml
python -m undercurrent.backtest.evaluate --run chronos2_univariate   # reports/<run>_evaluation.md
```

Chronos-2 uses the GPU if torch has CUDA (`pip install torch --index-url https://download.pytorch.org/whl/cu128`), otherwise the CPU (slower; scores equal up to floating-point noise).

Drivers: list series ids under `drivers:` in the config (see `configs/chronos2_brent.yaml`). Each driver is aligned to every target's Fridays with the same as-of rule and reaches the model as `ForecastInput.covariates` (history up to the origin only).

Each run writes to `results/<run_name>/` (gitignored, regenerate by re-running):

- `forecasts.parquet`: one row per series × horizon × model × origin, with 99 quantile columns, outcome and scores
- `summary.csv`: mean scores per series × horizon × model
- `run_meta.json`: config, git commit, run time

`tests/test_leakage.py` is the future-data invariance test: on synthetic data it replaces all target or driver data released after a cutoff and checks that earlier forecasts stay bit-identical (M0 and a driver-using test model; no GPU needed).
