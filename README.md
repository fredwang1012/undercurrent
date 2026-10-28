# Undercurrent: Market Drivers and Foundation Model Forecasting

Head-to-head test of two ways to feed market drivers (exchange rates, energy prices, freight costs) into a commodity price forecast:

1. Straight into a time series foundation model (Chronos-2 with covariates).
2. Through a separate driver model whose forecast is combined with Chronos-2 using Bayesian Predictive Synthesis (BPS).

Deliverables are one notebook and a short report. A finding that feeding drivers in directly is sufficient counts as a full result.

## Comparison arms

| # | Arm | Model | What it is |
|---|-----|-------|-----------|
| 1 | Chronos-2 alone | M1 | Foundation model, target series only |
| 2 | Chronos-2 + covariates | M2 | Drivers fed in directly |
| 3 | Driver model alone | M3 | Separate model on lagged drivers |
| 4 | Simple learned weighting | M5 | Baseline combination of arms 1 and 3 |
| 5 | Random walk | M0 | Naive baseline |

The BPS combination of Chronos-2 and the driver model (M4) is compared against all five; M4 vs M2 is the primary comparison. All six models run from one config: `configs/poc_bps.yaml`, and `python -m undercurrent.backtest.evaluate --run poc_bps` writes the comparison report (see `docs/models.md`; the pipeline diagram and missing-data rules are in `docs/pipeline.md`). Scoring covers accuracy and calibration (is the stated uncertainty honest, not only whether the central forecast is close).

## The one rule

At each forecast date, only data available on that date may be used: lagged drivers, and combination weights learned only from forecasts whose outcomes are already known. Breaking this makes results look better than they are and invalidates the comparison. Every PR touching data or evaluation code is checked against this (see the PR template).

## Repo layout

```
data/           raw / interim / processed (contents are gitignored; see data/README.md)
notebooks/      analysis notebooks (outputs stripped on commit)
reports/        report drafts and figures
src/undercurrent/   reusable code imported by the notebooks
tests/          pytest tests, run in CI
.github/        PR template, issue template, CODEOWNERS, CI workflow
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
pre-commit install               # strips notebook outputs and runs ruff on commit
cp .env.example .env             # then add your FRED API key
```

Data comes from public sources (World Bank, FRED, futures settlements). No company data is used and no NDA applies.

## Confidentiality

This is a course project with an industry partner. Students may mention the project (for example on a resume) but may not publish source code or working software. Keep this repository private, do not add an open-source license, and do not commit `.env` files or API keys.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the team workflow.
