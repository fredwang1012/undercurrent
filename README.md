# Undercurrent

CSC2701 project with Unilever Horizon3 AI Labs (H3L). Team: The Unsupervised.

**Question.** Should commodity price drivers (FX, energy, freight) go straight into a foundation model, or into a separate model that is then combined with it?

- **Path A:** Chronos-2 with the drivers as covariates (M2).
- **Path B:** a Bayesian driver model (M3) combined with Chronos-2 by Bayesian Predictive Synthesis (M4).

Primary comparison: **M4 vs M2 at 4 weeks**, scored by CRPS and calibration on the same out-of-sample origins.

## Status (Nov 13)

| Milestone | Status |
|---|---|
| Data pipeline with release dates, baselines M0–M2 (Oct 15) | done |
| Driver screening on palm oil, 9 drivers (Oct 17) | done, no driver helps |
| **Task 1:** M0–M5 on palm and soybean oil, USD, 4 horizons, bootstrap CIs (Oct 30) | **done** |
| **Driver study (Nov 6):** one card per driver for 15 candidates, a shortlist with reasons, free-source check | **done**, shortlist for H3L to confirm: [`reports/driver_study.md`](reports/driver_study.md) |
| **Nov 13:** driver selection by cross-correlations and Granger tests (univariate, multivariate, driver-to-driver); backtest of the 7-driver shortlist (M0–M5, and Chronos-2 with each driver alone) at 1, 2, 4, 8 and 13 weeks, pruned on validation origins (to 2020) and scored on test origins (from 2021) | **done**: [`reports/2026-11-13_meeting_summary.md`](reports/2026-11-13_meeting_summary.md) |
| Task 2: 5–6 commodities, driver screening, calm vs shock periods (Nov 27) | started: the shortlist backtest on palm and soybean oil (Nov 13 row) |
| Final notebook and report (Dec 7) | not started |

## Shortlist backtest (Nov 13)

Test period: origins from 2021-01-01 (scored 2021-01-22 to 2026-09-25, 72 to 75 origins by horizon), every 4 weeks, at 1, 2, 4, 8 and 13 weeks, with the 7 shortlisted drivers. Chronos-2 alone (M1) is not detectably better or worse than the random walk at any horizon on either oil; its rank among the 6 models runs from 1st to 5th. The drivers do not detectably lower Chronos-2's CRPS at any horizon, as covariates (M2) or through BPS (M4). The point estimates go both ways (M4 is the best model on soybean at 1 week, +1.8% [−3.7%, +7.7%] against M1), and the only detectable difference is M4 worse than M1 on palm at 2 weeks, −4.7% [−9.2%, −0.1%]. The primary comparison, M4 vs M2 at 4 weeks, shows no detectable difference: palm −2.6% [−8.4%, +1.6%], soybean +3.3% [−2.2%, +7.9%] (positive = M4 better). BPS widens Chronos-2's too-narrow soybean intervals toward 0.90: 90% coverage at 4 weeks 0.79 [0.69, 0.88] for M1 and 0.85 [0.76, 0.93] for M4; on palm M4's intervals are too wide (0.97 [0.93, 1.00]). A pruning rule (recorded in our notes on 2026-11-10 before the full per-driver run; first committed with its outcome, see [`docs/decisions.md`](docs/decisions.md)), applied on the validation origins (to 2020), drops corn by a very small margin and leaves 6 drivers; M2, M3 and M4 above still use all 7, and a run with the 6 is the next step. Summary for H3L: [`reports/2026-11-13_meeting_summary.md`](reports/2026-11-13_meeting_summary.md). Full tables: [`reports/shortlist_bps_evaluation_test.md`](reports/shortlist_bps_evaluation_test.md), [`reports/shortlist_chronos_each_evaluation_test.md`](reports/shortlist_chronos_each_evaluation_test.md). The headline table below is still Task 1's.

## Task 1 findings

Run of 2026-10-28: 115 scored origins (Dec 2017 to Sep 2026), every 4 weeks, horizons 1, 4, 8, 13 weeks, Brent as the driver. Full tables: [`reports/poc_bps_evaluation.md`](reports/poc_bps_evaluation.md).

4-week horizon (CRPS, lower is better; coverage of the 90% interval, nominal 0.90). Every value in this README comes with its 95% CI in brackets, from a moving-block bootstrap over forecast origins (block 4, 5000 resamples, seed 20261016). Relative differences are the CRPS change as a share of the reference model's CRPS.

<!-- evaluate:headline:start -->
_4-week horizon, value [95% CI] (moving-block bootstrap over origins). Generated from `results/poc_bps` by `python -m undercurrent.backtest.evaluate --run poc_bps --readme README.md`._

| Model | Palm (USD) CRPS | Palm (USD) cover 90% | Soybean CRPS | Soybean cover 90% |
|---|---|---|---|---|
| M0 random walk | 0.0464 [0.0379, 0.0577] | 0.90 [0.83, 0.96] | 0.0448 [0.0376, 0.0534] | 0.85 [0.77, 0.91] |
| M1 Chronos-2 | 0.0449 [0.0363, 0.0565] | 0.84 [0.76, 0.91] | 0.0443 [0.0369, 0.0530] | 0.80 [0.71, 0.87] |
| M2 Chronos-2 + Brent (Path A) | 0.0445 [0.0358, 0.0564] | 0.88 [0.80, 0.94] | 0.0452 [0.0375, 0.0540] | 0.83 [0.76, 0.90] |
| M3 driver model | 0.0469 [0.0384, 0.0582] | 0.91 [0.85, 0.97] | 0.0445 [0.0375, 0.0529] | 0.86 [0.79, 0.91] |
| M4 BPS of M1 + M3 (Path B) | 0.0468 [0.0385, 0.0583] | 0.91 [0.83, 0.97] | 0.0445 [0.0374, 0.0525] | 0.87 [0.79, 0.93] |
| M5 linear pool of M1 + M3 | 0.0452 [0.0367, 0.0567] | 0.87 [0.79, 0.93] | 0.0441 [0.0367, 0.0525] | 0.82 [0.73, 0.89] |
<!-- evaluate:headline:end -->

1. **No informative driver yet, so Path A vs Path B is not decided.** Brent adds nothing detectable by either route: as a covariate (M2 vs M1) or in the driver model (M3 never beats the random walk). With a driver that carries no signal, neither path can add value, so the comparison says little about which path is better. That test needs a driver that helps (Task 2).
2. **Head to head with Brent (primary, M4 vs M2 at 4 weeks):** palm, M2 is 5.1% better than M4 [1.0%, 8.5%]; soybean, M4 is 1.5% better [−2.3%, +6.0%] and pooled M2 is 1.8% better [−1.8%, +4.8%], both no detectable difference.
3. **BPS fixes Chronos-2's overconfidence.** Chronos-2's 90% intervals cover 84% [76%, 91%] of outcomes on palm and 80% [71%, 87%] on soybean, below nominal; M4's cover 91% [83%, 97%] and 87% [79%, 93%], consistent with 90%. Paired on the same dates, M4 covers 7 points more often than M1 on both oils (palm +7.0 [+2.6, +12.2], soybean +7.0 [+2.6, +12.2]). This comes from recalibrating Chronos-2, not from Brent. The wider intervals cost CRPS on palm, where M4 also loses to M1 (4.2% worse [1.1%, 7.0%]) and M5 (3.4% worse [0.9%, 5.9%]).
4. **Chronos-2 beats the random walk only on palm at 4 weeks** (3.3% better [0.2%, 6.1%]). Nothing differs at 1, 8 or 13 weeks except M3 losing to M0 on palm at 8 weeks (2.4% worse [0.1%, 4.6%]). Of the 72 CRPS comparisons in the report (6 pairs × 4 horizons × palm, soybean, pooled), 6 exclude 0; about 4 would by chance, so only the pre-specified primary comparison carries weight on its own.
5. Earlier work agrees: the Oct 15 baselines ([`reports/2026-10-15_baselines.md`](reports/2026-10-15_baselines.md)) and the driver screening below found no driver that helps.

## Drivers tested so far

Targets: palm oil (main focus) and soybean oil. Every driver enters at its release date. "Change" is the CRPS change against Chronos-2 alone (M1) at 4 weeks with its 95% block-bootstrap CI; positive = the driver helps. Task 1 values are exact; the screening and Oct 15 values are derived from those reports' 4-decimal CIs, so their bounds are good to about 0.1 point.

| Driver | Group | What it is | Tested on | Change vs M1 [95% CI] |
|---|---|---|---|---|
| Brent crude | energy | FRED `DCOILBRENTEU`, first-release values | palm and soybean (Oct 15, Task 1) | Task 1 (USD): palm +0.8% [−1.4%, +2.7%], soybean −1.9% [−5.1%, +0.7%]; earlier runs, palm: +0.6% [−2.5%, +3.8%] (screening), +1.2% [−2.0%, +4.5%] (Oct 15) |
| POGO | energy | palm price / NY Harbor diesel price, both in USD/t | palm | +0.1% [−2.2%, +2.5%] |
| Brent + POGO | energy | both together | palm | +1.3% [−2.2%, +5.1%] |
| Niño 3.4 | weather | NOAA sea-surface temperature anomaly | palm | +0.6% [−1.8%, +3.3%] |
| Niño 3.4 lagged 26 / 52 weeks | weather | El Niño hits palm yields months later | palm | +0.9% [−2.2%, +4.2%] |
| Palm-belt rainfall | weather | NASA POWER, mean of 5 Malaysian / Indonesian points | palm | +2.0% [−0.2%, +4.2%] |
| Freight PPI | freight | US deep-sea freight producer price index, monthly | palm | 0.0% [−3.3%, +3.6%] |
| Soybean oil price (IMF, monthly) | substitute | FRED `PSOILUSDM` | palm | +0.2% [−2.5%, +2.7%] |
| Soybean oil price (Iowa, weekly) | substitute | USDA, from 2018-11 only | palm | +0.3% [−0.9%, +1.6%] |
| All of the above | | together | palm | +1.5% [−2.7%, +6.0%] |
| Palm oil exports | demand | MPOB monthly export tonnes | palm and soybean | smoke test only (7 origins), not scored |

With about ten drivers tested, one landing near the edge of its interval is what chance alone would produce, so rainfall is a hypothesis to retest in Task 2 (on new data, chosen before looking at results), not evidence. The palm screening used 114 scored origins (2018–2026) with MYR prices; shuffled and shifted versions of POGO (negative controls) scored the same as the real one, as expected. Full tables are on the `data/drivers` branch (`reports/drivers_results.md`).

**Driver study (Nov 6, updated Nov 10).** Brent, two diesel prices, Henry Hub gas, exchange rates (BRL, CAD, CNY, INR, USD/MYR), a dollar index, Niño 3.4, rainfall, corn, soybeans and wheat (the last three added Nov 5) were screened on the selection window only (from each target's first week, soybean oil 2007-04 and palm oil 2008-01, to 2015-12-31), before any backtest data: lag 1 to 13 correlations and predictive regressions at 1, 2, 4, 8 and 13 weeks (slope and R²), each with a 95% CI, and Granger tests with Holm-adjusted p-values, univariate and, since Nov 10, multivariate (each driver given the other drivers' past) and driver-to-driver. The report opens with a cross-correlation heatmap and the Granger results for every driver, then the final selection; one card per driver follows. The shortlist keeps Brent, USD/MYR (palm), INR, the dollar index, Niño 3.4, corn and soybeans, and records why each other candidate was dropped; after the Nov 6 meeting (H3L has no data licences, public data only) freight, soybean meal, rapeseed and sugar are dropped, so none is pending. Corn stays over wheat by a rule set before the multivariate test was run (set in our notes, committed with its results; not blind to the univariate results): neither has a multivariate Holm p below 0.05 on either oil (wheat 0.244 on palm, corn 1.000). None of the kept drivers is a finding that it helps; the shortlist backtest of Nov 13 (above) finds none that detectably improves Chronos-2. No driver passes the multivariate Granger test, and at 4 weeks no regression survives the Holm adjustment; at 13 weeks Niño 3.4 does for both oils (R² about 19%, robust in both halves of the window and without 2008-09, and higher than at 8 weeks by about 16 points, paired 95% CI +6.6 to +31.5 for palm and +6.1 to +26.9 for soybean oil), and wheat on palm at 1 week (R² 3.7%). The 13 vs 8 comparison is not an independent test: Niño 3.4 is in it because its 13-week fit stood out, and the horizons other than 4 weeks were added after the 4-week results; the backtest is that test, and there it shows no gain at 13 weeks. Both are hypotheses for Task 2: the window holds only a few ENSO episodes. Report: [`reports/driver_study.md`](reports/driver_study.md). Rule and dated decisions: [`docs/decisions.md`](docs/decisions.md). USD/MYR, dropped as a covariate after the first scored run (Oct 17), is back on the shortlist for palm; it also converts palm prices to USD, so part of its link to palm in USD is mechanical.

## Questions for H3L

Which drivers: answered by H3L's Oct 23 list. The shortlist from it is in the driver study; its final selection follows the rule in `docs/decisions.md`.

1. **Futures source.** Answered on Nov 6: H3L has no data licences, and the project uses public data only. By Nov 6 we had found no free public weekly series for soybean meal, canola or sugar before 2018, so they are dropped. A later search found candidates, MAGyP for meal and the Zhengzhou exchange and CEPEA for rapeseed and sugar, whose terms are open (questions 12 and 13; `docs/decisions.md`, 2026-11-11).
2. **Targets.** Confirm the vegetable oil complex we can source weekly: palm, soybean oil, palm kernel oil (MPOB), and from the EU agri-food portal rapeseed and sunflower seed and crude rapeseed and sunflower oil. Every EU seed and oil series we found has no data before 2021-01-04: for the years we tried between 2008 and 2020, the portal returned "No results found". That is too short for the 2016+ backtest. Are Task 2 targets with this shorter history acceptable? Coconut oil is monthly only.
3. **Freight.** Answered on Nov 6: H3L has no Baltic Dry Index licence, so freight is dropped and reported as a limitation.
4. **Weather.** Is H3L sending a dataset, or are NASA POWER rain and Niño 3.4 enough?
5. **Terms.** Are MPOB and CARD/USDA acceptable for academic use and publishing? Still open. Until it is answered, forecast figures in the repo show returns only.
6. **Horizons.** Answered on Nov 6: H3L asked for 1, 2, 4, 8 and 13 weeks. It said the business usually wants 1- and 2-week forecasts, and that 13 weeks is on the long side but should still be kept. The driver study now runs all five.
7. **M2 covariates.** Switch from log levels to log returns, per H3L's rule 5 ("Use log returns, not levels.")?
8. **Dollar index or BRL.** We keep the dollar index and drop USD/BRL as a near-duplicate (+0.73 [+0.64, +0.79]). Would H3L rather have BRL, the soybean producer currency, in its place?
9. **Corn or wheat.** Decided by a rule set in our notes on Nov 10 before the multivariate Granger test was run (committed together with its results, and not blind to the univariate results): keep wheat only if it alone of the two has a multivariate Holm p below 0.05 on at least one oil, otherwise corn. Neither does (wheat 0.244 on palm and 1.000 on soybean oil; corn 1.000 on both), so corn is kept and wheat dropped.
10. **Niño 3.4 at 13 weeks.** Its link shows at 13 weeks, not at 4, in the driver study; in the Nov 13 backtest it gives no detectable gain at 13 weeks. Should Task 2 score weather drivers at 13 weeks too, and does H3L have a longer ENSO history to check it on more episodes?
11. **The "2014" data.** Was the other group's source Statista's monthly charts? If so, we would use the free original, the World Bank Pink Sheet, which is monthly.
12. **Non-commercial terms.** Do the Zhengzhou and Dalian commodity exchanges' and CEPEA's non-commercial terms cover a project with Unilever? They would fill the rapeseed and sugar gaps.
13. **MAGyP.** Is Argentina's official FOB price series (soybean oil, meal and soybeans, daily) acceptable as a public source? Its terms for that domain are not confirmed.
14. **Price-level figures and derived series.** May the repo show forecast figures in prices? For now it shows returns only. Returns avoid showing price levels, but the realised returns can be chained into the relative price path, so do the sources' terms also cover such derived series?

## Limitations

- **Sample size.** 115 forecast dates; at 13 weeks the effective sample is about 30, so long-horizon differences cannot be detected.
- **Settings fixed in advance.** Horizons and BPS settings (literature defaults) were set before the Task 1 run. Any change after seeing the results is reported as a follow-up check, not a new result.
- **No vintages** for Niño 3.4, rainfall, MPOB prices and exports: we use today's values with a conservative release lag, so revisions to old values are not modelled.

## How it works

- **Data contract.** Every series is stored as `series_id, observation_date, value, release_date`. At a Friday origin a model sees only values with `release_date <= origin`. FRED series use first-release values (ALFRED). Sources without vintages use a conservative lag. Gaps: [`docs/pipeline.md`](docs/pipeline.md).
- **Targets.** Palm oil: MPOB daily CPO price / BNM same-day USD rate. Soybean oil: USDA Iowa crude soybean oil (via CARD), USD.
- **Models.** Each outputs 99 quantiles of the h-week log return. M4 and M5 learn only from origins whose outcome was already public. Details: [`docs/models.md`](docs/models.md).
- **Evaluation.** CRPS, 80/90% coverage and PIT tail shares per model, paired CRPS and coverage differences between models, and CRPS by regime, every number with a moving-block bootstrap 95% CI.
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
explore/            exploration runs, not deliverables (explore/README.md)
notebooks/          deliverable notebook
reports/            results
src/undercurrent/   data/ (one folder per series), models/, backtest/
tests/              pytest, run in CI
```

Private repo: no raw data, keys or `.env` in git, no open-source licence. Team workflow: [CONTRIBUTING.md](CONTRIBUTING.md).
