# Undercurrent

CSC2701 project with Unilever Horizon3 AI Labs (H3L). Team: The Unsupervised.

**Question.** Should commodity price drivers (FX, energy, freight) go straight into a foundation model, or into a separate model that is then combined with it?

- **Path A:** Chronos-2 with the drivers as covariates (M2).
- **Path B:** a Bayesian driver model (M3) combined with Chronos-2 by Bayesian Predictive Synthesis (M4).

Primary comparison: **M4 vs M2 at 4 weeks**, scored by CRPS and calibration on the same out-of-sample origins.

## Status (Oct 30)

| Milestone | Status |
|---|---|
| Data pipeline with release dates, baselines M0–M2 (Oct 15) | done |
| Driver screening on palm oil, 9 drivers (Oct 17) | done, no driver helps |
| **Task 1:** M0–M5 on palm and soybean oil, USD, 4 horizons, bootstrap CIs (Oct 30) | **done** |
| Task 2: 5–6 commodities, driver screening, calm vs shock periods (Nov 27) | not started |
| Final notebook and report (Dec 7) | not started |

## Task 1 findings

Run of 2026-10-28: 115 scored origins (Dec 2017 to Sep 2026), every 4 weeks, horizons 1, 4, 8, 13 weeks, Brent as the driver. Full tables: [`reports/poc_bps_evaluation.md`](reports/poc_bps_evaluation.md).

4-week horizon (CRPS, lower is better; coverage of the 90% interval, nominal 0.90):

| Model | Palm (USD) CRPS | Cover 90% | Soybean CRPS | Cover 90% |
|---|---|---|---|---|
| M0 random walk | 0.0464 | 0.90 | 0.0448 | 0.85 |
| M1 Chronos-2 | 0.0449 | 0.84 | 0.0443 | 0.80 |
| M2 Chronos-2 + Brent (Path A) | **0.0445** | 0.88 | 0.0452 | 0.83 |
| M3 driver model | 0.0469 | 0.91 | 0.0445 | 0.86 |
| M4 BPS of M1 + M3 (Path B) | 0.0468 | 0.91 | 0.0445 | **0.87** |
| M5 linear pool of M1 + M3 | 0.0452 | 0.87 | **0.0441** | 0.82 |

1. **No informative driver yet, so Path A vs Path B is not decided.** Brent adds nothing detectable by either route: as a covariate (M2 vs M1) or in the driver model (M3 never beats the random walk). With a driver that carries no signal, neither path can add value, so the comparison says little about which path is better. That test needs a driver that helps (Task 2).
2. **Head to head with Brent:** palm, M2 is 5.1% better than M4 (95% block-bootstrap CI excludes 0); soybean and both oils pooled, no detectable difference.
3. **BPS fixes Chronos-2's overconfidence.** Chronos-2's 90% intervals cover 80–84% of outcomes; M4's cover 87–91%. This comes from recalibrating Chronos-2, not from Brent. The wider intervals cost CRPS on palm, where M4 also loses to M1 and M5.
4. **Chronos-2 beats the random walk only on palm at 4 weeks** (3.3%). Nothing differs at 1, 8 or 13 weeks except M3 losing to M0 on palm at 8 weeks.
5. Earlier work agrees: the Oct 15 baselines ([`reports/2026-10-15_baselines.md`](reports/2026-10-15_baselines.md)) and the driver screening below found no driver that helps.

## Drivers tested so far

Targets: palm oil (main focus) and soybean oil. Every driver enters at its release date. "Change" is the CRPS change against Chronos-2 alone (M1) at 4 weeks, 95% block-bootstrap CI; positive = the driver helps.

| Driver | Group | What it is | Tested on | Change vs M1 |
|---|---|---|---|---|
| Brent crude | energy | FRED `DCOILBRENTEU`, first-release values | palm and soybean (Oct 15, Task 1) | palm +0.6 to +1.2%, soybean −1.9%; CI includes 0 |
| POGO | energy | palm price / NY Harbor diesel price, both in USD/t | palm | +0.1%; CI includes 0 |
| Brent + POGO | energy | both together | palm | +1.3%; CI includes 0 |
| Niño 3.4 | weather | NOAA sea-surface temperature anomaly | palm | +0.6%; CI includes 0 |
| Niño 3.4 lagged 26 / 52 weeks | weather | El Niño hits palm yields months later | palm | +0.9%; CI includes 0 |
| Palm-belt rainfall | weather | NASA POWER, mean of 5 Malaysian / Indonesian points | palm | +2.0%; CI just includes 0 |
| Freight PPI | freight | US deep-sea freight producer price index, monthly | palm | 0.0%; CI includes 0 |
| Soybean oil price (IMF, monthly) | substitute | FRED `PSOILUSDM` | palm | +0.2%; CI includes 0 |
| Soybean oil price (Iowa, weekly) | substitute | USDA, from 2018-11 only | palm | +0.3%; CI includes 0 |
| All of the above | | together | palm | +1.5%; CI includes 0 |
| Palm oil exports | demand | MPOB monthly export tonnes | palm and soybean | smoke test only (7 origins), not scored |

With about ten drivers tested, one landing near the edge of its interval is what chance alone would produce, so rainfall is a hypothesis to retest in Task 2 (on new data, chosen before looking at results), not evidence. The palm screening used 114 scored origins (2018–2026) with MYR prices; shuffled and shifted versions of POGO (negative controls) scored the same as the real one, as expected. Full tables are on the `data/drivers` branch (`reports/drivers_results.md`).

**Not tested yet:** exchange rates as a driver. USD/MYR was in the original plan but was dropped after the first scored run (Oct 17) and is only used to convert palm prices to USD. FX is one of the three driver groups H3L named, so it is the first gap to close.

## Questions for H3L

1. **Drivers:** which drivers does H3L see moving palm and soybean prices? None we tried has a detectable effect (table above), so the Path A vs Path B test needs a driver that carries signal. Their list sets the Task 2 screening.
2. **Horizons:** is 4 weeks the right primary horizon, and are 1, 8 and 13 weeks the right extras? They were our proposal.
3. **Freight:** weekly freight indices (Baltic, Freightos) need a licence. Does H3L have one, or is the monthly US freight PPI acceptable?
4. **Terms of use:** are MPOB (palm) and CARD (soybean oil) acceptable for academic use and publishing results? Until confirmed, data stays in this private repo. Fallback for palm: CME palm oil futures.
5. **Weather:** at the Oct 16 meeting weather data was mentioned. Is H3L sending a dataset, or is NASA rainfall plus Niño 3.4 enough?
6. **Task 2 commodities:** which 5–6 commodities after the two oils?

## Limitations

- **Sample size.** 115 forecast dates; at 13 weeks the effective sample is about 30, so long-horizon differences cannot be detected.
- **Settings fixed in advance.** Horizons and BPS settings (literature defaults) were set before the Task 1 run. Any change after seeing the results is reported as a follow-up check, not a new result.
- **No vintages** for Niño 3.4, rainfall, MPOB prices and exports: we use today's values with a conservative release lag, so revisions to old values are not modelled.

## How it works

- **Data contract.** Every series is stored as `series_id, observation_date, value, release_date`. At a Friday origin a model sees only values with `release_date <= origin`. FRED series use first-release values (ALFRED). Sources without vintages use a conservative lag. Gaps: [`docs/pipeline.md`](docs/pipeline.md).
- **Targets.** Palm oil: MPOB daily CPO price / BNM same-day USD rate. Soybean oil: USDA Iowa crude soybean oil (via CARD), USD.
- **Models.** Each outputs 99 quantiles of the h-week log return. M4 and M5 learn only from origins whose outcome was already public. Details: [`docs/models.md`](docs/models.md).
- **Evaluation.** CRPS, 80/90% coverage, PIT, moving-block bootstrap CIs on every CRPS difference, and CRPS by regime.
- **Leakage tests.** Replacing all data released after a cutoff leaves every earlier forecast bit-identical.

## Run

```bash
pip install -r requirements.txt -r requirements-dev.txt && pip install -e .
cp .env.example .env    # add FRED_API_KEY

for s in palm_oil brent usdmyr_bnm soybean_oil; do
  python -m undercurrent.data.$s.fetch_$s && python -m undercurrent.data.$s.prepare_$s
done
python -m undercurrent.data.palm_oil_usd.prepare_palm_oil_usd

OMP_NUM_THREADS=2 python -m undercurrent.backtest.run --config configs/poc_bps.yaml
python -m undercurrent.backtest.evaluate --run poc_bps           # writes reports/poc_bps_evaluation.md
```

## Layout

```
configs/            run configs (targets, drivers, horizons, models) and series.yaml
data/               raw/ and clean/, gitignored (data/README.md)
docs/               pipeline.md, models.md, drivers.md, brent.md
notebooks/          deliverable notebook
reports/            results
src/undercurrent/   data/ (one folder per series), models/, backtest/
tests/              pytest, run in CI
```

Private repo: no raw data, keys or `.env` in git, no open-source licence. Team workflow: [CONTRIBUTING.md](CONTRIBUTING.md).
