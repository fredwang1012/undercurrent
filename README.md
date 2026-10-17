# Undercurrent: Market Drivers and Foundation Model Forecasting

Head-to-head test of two ways to feed market drivers (exchange rates, energy prices, freight costs) into a commodity price forecast:

1. Straight into a time series foundation model (Chronos-2 with covariates).
2. Through a separate driver model whose forecast is combined with Chronos-2 using Bayesian Predictive Synthesis (BPS).

Deliverables are one notebook and a short report. A finding that feeding drivers in directly is sufficient counts as a full result.

## Status (2026-10-16)

**Short version:** the new palm oil drivers are built, tested and scored. None of them gives a detectable improvement over Chronos-2 alone or Chronos-2 + Brent. The soybean oil half is blocked on one missing data series.

| Piece | State |
|---|---|
| M0, M1, M2 on palm and soybean oil (teammate, 2026-10-15) | done, see `reports/2026.10.15_results.md` |
| New palm drivers: USD/MYR (BNM), POGO (palm vs NY Harbor diesel) | **done and scored**, `reports/drivers_results.md` |
| Soybean oil drivers: oil vs diesel, meal / oil share | **blocked**: no weekly soybean oil target before 2022 |
| Driver data fetchers, Friday alignment, leakage tests | done (30 tests; Chronos leakage test with `UNDERCURRENT_SLOW=1`) |
| M3 hierarchical driver model, M4 BPS, M5 linear pool | not started (teammates); handoff note in `docs/handoff_m3.md` |

### Palm oil results (114 scored origins, CRPS on the 4-week log return)

| Run | CRPS | Difference vs Chronos-2 alone |
|---|---|---|
| M0 random walk | 0.0445 | no detectable difference |
| M1 Chronos-2 alone | 0.0448 | n/a |
| M2 + Brent | 0.0446 | no detectable difference |
| P3 USD/MYR + POGO (primary new run) | 0.0449 | -0.0001 [-0.0014, +0.0014], no detectable difference |
| P1 USD/MYR, P2 POGO, P4 Brent + USD/MYR | 0.0449, 0.0448, 0.0444 | no detectable difference |

- All 95% moving-block bootstrap intervals include zero: **no detectable difference at this power.**
- Negative controls (drivers shuffled or shifted) show no gain; shuffled drivers are significantly worse.
- Our rebuilt baselines are within 0.0003 CRPS of the teammate's, and all five of their findings reproduce.
- Chronos-2 is overconfident (90% intervals cover 85-87%). The June 2022 export-ban origin carries about 8% of total CRPS; dropping it changes nothing.

Full tables, 2022 and post-release splits, regimes and PIT: `reports/drivers_results.md`.

### What is blocked, and what we need

1. **Weekly Iowa soybean oil target (2007 onward).** USDA's MARS API does not serve the old Iowa report (`NW_GR116`) and its replacement `AMS_3511` starts 2022-02-11. We need the teammate's CARD extract and the AMS report ID it came from. Until then soybean runs S1-S4 are not run.
2. **Terms confirmation from the partner (Khashayar).** Working assumption is that all source terms are fine. Nothing derived from MPOB (copyright notice) should be published until he confirms.
3. **Two numbers to confirm:** diesel gallons per tonne (312.6, assumed from density 0.845 kg/L) and the soybean crush yields (11 lb oil / 44 lb meal per bushel). Both are unverified; the palm results only depend on the first through a constant shift.

### Things we found that change the plan

- FRED diesel and Brent first releases arrive about 6 days late (median), in weekly batches, not 2 days.
- The manually downloaded BNM CSV (local only, now `data/raw/bnm/`) is the 09:00 fixing; the pipeline uses the 17:00 rate from data.gov.my (CC BY 4.0), which matched the live BNM API on 5 of 5 spot checks.
- Origin count: 141 origins, 26 warm-up, 114 scored (the last origin has no outcome yet). After the Chronos-2 release there are 12 scored origins from 2025-10-20 (official) or 11 from 2025-10-30 (teammate's date); the team should agree one definition.
- The Iowa to national soybean report break (2022-02-07) looks small at the one seam we can measure (oil -0.5%, meal +4%).

Details: `docs/driver_verification.md`.

## Comparison arms

| # | Arm | What it is |
|---|-----|-----------|
| 1 | Chronos-2 alone | Foundation model, target series only |
| 2 | Chronos-2 + covariates | Drivers fed in directly |
| 3 | Driver model alone | Separate model on lagged drivers |
| 4 | Simple learned weighting | Baseline combination of arms 1 and 3 |
| 5 | Random walk | Naive baseline |

The BPS combination of Chronos-2 and the driver model is compared against all five. Scoring covers accuracy and calibration (is the stated uncertainty honest, not only whether the central forecast is close).

## The one rule

At each forecast date, only data available on that date may be used: lagged drivers, and combination weights learned only from forecasts whose outcomes are already known. Breaking this makes results look better than they are and invalidates the comparison. Every PR touching data or evaluation code is checked against this (see the PR template).

## Repo layout

```
configs/        drivers.yaml (sources, constants, release rules), frozen_design.yaml (frozen grid),
                teammate_results_2026-10-15.yaml (their numbers, for comparison)
data/           raw / clean (contents are gitignored; see data/README.md)
docs/           driver_verification.md, chronos2_notes.md, handoff_m3.md, pipeline.md
notebooks/      analysis notebooks (outputs stripped on commit)
reports/        drivers_results.md (generated), 2026.10.15_results.md (teammate), figures/
src/undercurrent/
  data/         one folder per series (fetch_*.py, prepare_*.py), schema.py, weekly.py, alfred.py, fetch_all.py
  drivers/      derive.py (spreads, units), controls.py (negative controls), panel.py (point-in-time model frames)
  models/       base.py, random_walk.py, chronos2.py, chronos2_frame.py (frozen palm grid)
  backtest/     runner.py, metrics.py, inference.py (bootstrap), palm_grid.py (frozen grid)
  reporting/    drivers_report.py
tests/          pytest tests, run in CI
.github/        PR template, issue template, CODEOWNERS, CI workflow
```

## Setup and running

```bash
conda create -n undercurrent python=3.11 && conda activate undercurrent
pip install -r requirements.txt -r requirements-dev.txt && pip install -e .
pre-commit install               # strips notebook outputs and runs ruff on commit
cp .env.example .env             # then add FRED_API_KEY, MARS_API_KEY, EIA_API_KEY

python -m undercurrent.data.fetch_all      # idempotent; writes data/raw and data/clean
python -m undercurrent.backtest.palm_grid  # frozen palm grid, about 7 minutes on CPU; writes results/palm_grid/
python -m undercurrent.reporting.drivers_report  # writes reports/drivers_results.md
pytest                                      # UNDERCURRENT_SLOW=1 adds the Chronos leakage test
```

Data comes from public sources (MPOB, BNM/data.gov.my, FRED/ALFRED, EIA, USDA AMS/ESMIS). No company data is used and no NDA applies. Keys live in `.env` only.

## Confidentiality

This is a course project with an industry partner. Students may mention the project (for example on a resume) but may not publish source code or working software. Keep this repository private, do not add an open-source license, and do not commit `.env` files or API keys. MPOB raw values must never be committed.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the team workflow.
