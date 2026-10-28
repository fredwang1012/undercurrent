# Undercurrent: Market Drivers and Foundation Model Forecasting

CSC2701 (UofT MScAC) project with Unilever Horizon3 AI Labs (H3L). Team: The Unsupervised.

**Research question.** H3L's commodity price forecasts need external drivers (exchange rates, energy, freight). Is it better to feed those drivers straight into a time series foundation model, or to model them separately and combine the two forecasts?

- **Path A, native covariates:** Chronos-2 with the lagged drivers as covariates (M2).
- **Path B, driver model + BPS:** a Bayesian driver model (M3) combined with Chronos-2 (M1) by Bayesian Predictive Synthesis (M4).

Both paths see the same information and are scored out of sample on the same origins, with CRPS and calibration. The primary comparison is **M4 vs M2 at the 4-week horizon**. A tie is a full result: it tells H3L the simpler Path A is enough.

## Timeline

| Date | Milestone | Status |
|---|---|---|
| Oct 6–16 | Design document and data notes from H3L; kickoff; repo, CI and data contract | done |
| Oct 15 | Baselines M0–M2 on palm and soybean oil (`reports/2026.10.15_results.md`) | done |
| Oct 17–20 | Driver series and screening study (`docs/drivers.md`); mid-term progress check | done |
| **Oct 30** | **Task 1: proof of concept on 2 oils, USD, 4 horizons, bootstrap CIs, M0–M5** | done (results below) |
| Nov 27 | Task 2: full study on 5–6 commodities, driver screening, calm vs shock periods | not started |
| Dec 7 | Final notebook and short report | not started |

## Models

All six output the same 99 quantiles (0.01–0.99) of the h-week log return `log P[t+h] - log P[t]`, so their scores are directly comparable.

| Model | What it is | Code |
|---|---|---|
| M0 | Random walk: zero median, empirical spread of past h-week returns | `models/random_walk.py` |
| M1 | Chronos-2, target only, zero-shot (pinned Hugging Face commit `29ec376`) | `models/chronos2.py` |
| M2 | Chronos-2 + drivers as past-only covariates (Path A) | `models/chronos2.py` |
| M3 | Hierarchical Bayesian regression of the return on lagged driver moves, pooled across commodities | `models/driver_model.py` |
| M4 | Dynamic BPS of M1 and M3 (McAlinn and West, 2019) (Path B) | `models/bps.py` |
| M5 | Linear pool of M1 and M3, weights learned from past CRPS (simple combination baseline) | `models/combination.py` |

M4 and M5 learn only from earlier origins whose outcome is already public (origin + h weeks). Details, priors and sampler settings: `docs/models.md`.

## Data

Every series is stored as `series_id, observation_date, value, release_date` at its native frequency, then aligned to Fridays with one rule: **week t holds the latest value with `release_date <= t`**. Nothing is imputed with future information; each kind of gap has one documented rule (`docs/pipeline.md`, "Missing data").

| Series | Role | Source | Release date used |
|---|---|---|---|
| `soybean_oil` | target, USD (cents/lb) | USDA AMS Iowa crude soybean oil midpoint, via CARD (Iowa State), weekly from 2007 | report date (USDA publishes that day) |
| `palm_oil_usd` | target, USD/t | MPOB daily CPO price (MYR) / BNM USD-MYR rate of the same day | later of the two release dates |
| `palm_oil` | MYR version of the palm target | MPOB daily CPO price, from 2008 | next MPOB working day |
| `brent` | driver | FRED `DCOILBRENTEU`, first-release values from ALFRED | ALFRED first-publication date |
| `usdmyr_bnm` | FX for the USD conversion | Bank Negara Malaysia via data.gov.my (CC BY 4.0) | observation + 1 day |
| `pogo`, `nino34`, `rain_palm`, `freight_ppi`, `soyoil_imf`, `soyoil_iowa`, `palm_oil_exports` | candidate palm drivers | see `docs/drivers.md` | per source, all conservative |

FRED series use the first value ever published (ALFRED), not today's revised value. Sources without a vintage archive use a conservative lag. Raw data is never committed; every series is re-pulled by a `fetch_<id>.py` script.

## Evaluation

| | |
|---|---|
| Origins | every 4 weeks from 2016-01-01 (Fridays), shared by all commodities and models |
| Warm-up | first 26 origins not scored; they are the combinations' first training set |
| Horizons | 4 weeks (primary); 1, 8 and 13 weeks secondary |
| Scores | CRPS (primary), 80% and 90% interval coverage, PIT |
| Uncertainty | moving-block bootstrap 95% CI on every CRPS difference (block = 4 origins), plus effective sample size |
| Regimes | CRPS by period (calm, volatile) and after the Chronos-2 release date |

**Leakage checks.** At every origin a model sees only values released by then. Tests replace all data released after a cutoff and check that every earlier forecast (M0–M5) stays bit-identical (`tests/test_combination.py`; PR #9 adds an end-to-end version with negative controls that show it catches a leaky alignment).

## Results so far

**Baselines (Oct 15, 114 scored origins, 4-week horizon, MYR palm).** No model beats the random walk yet, and Chronos-2 is overconfident: its 90% intervals cover only 80–84% of outcomes.

| Commodity | Model | CRPS | Cover 80% | Cover 90% |
|---|---|---|---|---|
| Palm oil | M0 random walk | 0.0447 | 0.77 | 0.89 |
| | M1 Chronos-2 | 0.0447 | 0.70 | 0.84 |
| | M2 Chronos-2 + Brent | 0.0442 | 0.74 | 0.85 |
| Soybean oil | M0 random walk | 0.0450 | 0.72 | 0.85 |
| | M1 Chronos-2 | 0.0446 | 0.70 | 0.80 |
| | M2 Chronos-2 + Brent | 0.0454 | 0.73 | 0.83 |

All bootstrap intervals on the differences include 0.

**Driver screening (Oct 17).** On palm oil, none of POGO, Niño 3.4 (and its 26/52-week lags), palm-belt rainfall, freight PPI or the soybean oil prices, alone or together, gave a detectable improvement over Chronos-2 alone (114 origins, 95% block bootstrap).

**Task 1 (run 2026-10-28; full tables in `reports/poc_bps_evaluation.md`).** USD prices, 115 scored origins (2017-12 to 2026-09), horizons 1, 4, 8 and 13 weeks, Brent as the driver.

| 4-week horizon | Palm oil (USD) CRPS | Cover 90% | Soybean oil CRPS | Cover 90% |
|---|---|---|---|---|
| M0 random walk | 0.0464 | 0.90 | 0.0448 | 0.85 |
| M1 Chronos-2 | 0.0449 | 0.84 | 0.0443 | 0.80 |
| M2 Chronos-2 + Brent (Path A) | **0.0445** | 0.88 | 0.0452 | 0.83 |
| M3 driver model | 0.0469 | 0.91 | 0.0445 | 0.86 |
| M4 BPS of M1 + M3 (Path B) | 0.0468 | **0.91** | 0.0445 | **0.87** |
| M5 linear pool of M1 + M3 | 0.0452 | 0.87 | **0.0441** | 0.82 |

- **Primary verdict, M4 vs M2 at 4 weeks:** palm oil, M2 is 5.1% better (95% CI on the CRPS difference excludes 0); soybean oil, M4 is 1.5% better but the CI includes 0; both oils pooled, no detectable difference. **Path B does not beat Path A.**
- **Calibration:** BPS does what it is for. Chronos-2's 90% intervals cover 80–84% of outcomes; M4's cover 91% (palm) and 87% (soybean, the best of any model there). It buys that coverage with wider intervals, which costs CRPS on palm: M4 also loses to M1 and to the plain linear pool M5 there.
- **Drivers:** Brent as a covariate (M2 vs M1) shows no detectable effect at any horizon; the driver model alone (M3) never beats the random walk (it is worse on palm at 8 weeks). Chronos-2 beats the random walk only on palm at 4 weeks (3.3%, CI excludes 0).
- **Longer horizons:** apart from M3 vs M0 on palm at 8 weeks, no pair differs detectably at 1, 8 or 13 weeks; effective sample sizes fall to about 30 at 13 weeks.
- **Sanity check:** M0–M2 match the Oct 15 numbers (0.044–0.046) up to the switch to USD palm prices.

## Run

```bash
pip install -r requirements.txt -r requirements-dev.txt && pip install -e .
cp .env.example .env                       # add FRED_API_KEY

# data (each fetch downloads, each prepare writes data/clean/<id>.parquet)
for s in palm_oil brent usdmyr_bnm; do
  python -m undercurrent.data.$s.fetch_$s && python -m undercurrent.data.$s.prepare_$s
done
python -m undercurrent.data.soybean_oil.prepare_soybean_oil      # needs data/raw/soybean_oil/soybean_oil.csv
python -m undercurrent.data.palm_oil_usd.prepare_palm_oil_usd

# Task 1 backtest and evaluation (OMP_NUM_THREADS=2 on a laptop CPU)
python -m undercurrent.backtest.run --config configs/poc_bps.yaml
python -m undercurrent.backtest.evaluate --run poc_bps
```

Other configs: `chronos2_univariate.yaml` and `chronos2_brent.yaml` (Oct 15 baselines), `chronos2_drivers.yaml` (driver screening), `poc_bps_palm.yaml` (palm with Brent + POGO), `chronos2_palm_oil_exports.yaml`. Run outputs go to `results/<run_name>/` (gitignored). The notebook `notebooks/undercurrent_poc.ipynb` draws the figures from a finished run.

## Open items

- **Horizons.** 1, 8 and 13 weeks are our proposal next to the 4-week primary; to confirm with H3L.
- **Freight.** Good weekly freight indices are licensed; we use the US deep-sea freight PPI as a weak free proxy.
- **Terms of use.** MPOB and CARD terms for academic use are not yet confirmed; data stays in this private repo and is never redistributed. Fallback for palm: CME palm oil futures.
- **BPS settings.** Discount factors and priors are literature defaults (McAlinn and West use 0.95–0.99); a sensitivity check is fixed before test results are read.

## Repo layout

```
configs/            experiment configs (targets, drivers, horizons, models)
data/               raw/ and clean/ (contents gitignored; see data/README.md)
docs/               pipeline.md (data contract, alignment, missing data), models.md (M3-M5), drivers.md
notebooks/          deliverable notebook (outputs stripped on commit)
reports/            results write-ups
src/undercurrent/   data/ (one folder per series), models/, backtest/ (run, evaluate, metrics, plots)
tests/              pytest, run in CI on every PR
```

## Rules

- **Point-in-time.** At each forecast date only data public on that date is used. Every PR touching data or evaluation is checked against this (PR template).
- **Confidentiality.** Course project with an industry partner: keep the repo private, no open-source licence, no `.env` or keys committed, no raw data in git.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the team workflow.
