# Undercurrent: handoff to Unilever Horizon 3 AI Labs

**UofT CSC2701 course project, Fall 2026 · Team "The Unsupervised" · December 3, 2026**

Team: Frederick Wang (coordinator), Haochen Ding, Siyi Zhu, Yifei Zhang.
Partner: Unilever Horizon 3 AI Labs (H3L). Handed over to Quanhong Liu.

This document says what we built, what state it is in, where everything is, how to run it, and what we would do next. Everything it mentions is in the repository: <https://github.com/fredwang1012/undercurrent>.

## 1. Summary

**The problem.** Unilever buys a lot of palm oil and soybean oil. A forecast of the price over the next 1 to 13 weeks, given as a range and not one number, helps decide when and how much to buy. H3L asked whether a pretrained forecasting model (Chronos-2) with market drivers can beat a simple baseline, and which of two ways of adding the drivers works better: feeding them into Chronos-2 (Path A), or building a separate driver model and combining the two with Bayesian Predictive Synthesis (Path B).

**What we built.**

- A data pipeline for about 30 public series (prices, exchange rates, energy, weather, trade). Every value is stored with the date it became public, so a forecast made on a given Friday uses only what was known that day.
- Six models (M0 to M5): the random walk baseline, Chronos-2, Chronos-2 with drivers (Path A), a driver regression, BPS (Path B) and a simple average.
- A backtest that refits every model at each forecast date from 2016 to 2026 and scores the forecast ranges (CRPS, with confidence intervals).
- A small model of our own for palm oil, built after the first results: a range that follows recent volatility (GARCH) and a small, constrained regression on soybean oil.

**What we found.**

- Neither Path A nor Path B beats the random walk reliably on 2021–2026. Path B with a simple average was 1 to 2 points ahead of Path A, but not significantly. BPS did worse than a simple average.
- Our own model does beat it on palm oil: about 2% better with the volatility range alone, and about 3% with soybean oil added, at 1, 2 and 4 weeks, on public data only.
- With palm oil futures added the gain is about 5%. That futures data came from Yahoo Finance, which the project cannot use, so this is a lead to follow up and not a result.
- At 8 and 13 weeks nothing beats the random walk. We recommend the random walk there.

**How it fits H3L's work.** The repository is a tested starting point for forecasting any commodity price with release-date-correct data. The main lesson for a buyer is where the value is: in a range that widens and narrows with the market, more than in predicting direction.

## 2. Results on palm oil

How much lower the forecast error (CRPS) is than the random walk's, in percent, at 1 / 2 / 4 weeks. **Bold** means the 95% interval is above zero.

| Model | 2021–2026 (test) | 2018–2026 |
|---|---|---|
| Chronos-2 | −1.8 / −0.1 / −0.1 | −0.6 / +1.6 / +1.5 |
| Chronos-2 + soybean oil (Path A) | −0.4 / +0.5 / +0.4 | +0.4 / **+2.3** / +2.3 |
| BPS of Chronos-2 and the regression (Path B) | +1.3 / +0.7 / −1.2 | **+1.7** / +1.5 / 0.0 |
| GARCH random walk | **+2.0 / +2.3 / +2.3** | **+2.0 / +1.9** / +1.4 |
| Constrained regression, soybean oil | **+2.5 / +3.3 / +2.9** | **+2.7 / +3.3 / +2.4** |
| Constrained regression + palm futures (exploration only) | **+4.7 / +5.4 / +4.7** | **+5.6 / +5.6 / +3.9** |

The full account, with figures: [`reports/2026-11-26_process_report.md`](../reports/2026-11-26_process_report.md).

## 3. Status

| | Item | Where |
|---|---|---|
| Done | Data pipeline with release dates, about 30 public series | [`docs/pipeline.md`](pipeline.md), [`docs/drivers.md`](drivers.md) |
| Done | Models M0 to M5, the backtest runner and the evaluation | [`docs/models.md`](models.md), `src/undercurrent/` |
| Done | Driver study: about 25 drivers screened, shortlist of 7 | [`reports/driver_study.md`](../reports/driver_study.md) |
| Done | Path A against Path B, on both oils | [`reports/2026-11-13_meeting_summary.md`](../reports/2026-11-13_meeting_summary.md) |
| Done | Our own palm oil model and the report on it | [`reports/2026-11-26_process_report.md`](../reports/2026-11-26_process_report.md) |
| Done | Tests, run on every change, including a test that no forecast uses future data | `tests/`, `.github/workflows/ci.yml` |
| Partly done | Our palm oil model's code runs as scripts in `explore/src/`. It is not yet part of the main package and its runner. | [`explore/README.md`](../explore/README.md) |
| Partly done | The futures step (the process report's "final model") includes Yahoo Finance futures, exploration only. It needs a licensed source before it can count. | process report, Section 7 |
| Partly done | Soybean oil: only the volatility range helps (1 to 2% at 4 weeks). The rest of our model was built for palm oil. | process report |
| Not done | Task 2 of the original plan: more commodities, and calm against shock periods. We went back to the palm oil data instead. | |
| Not done | Events (COVID, conflicts, export bans) as model inputs. We tried event and regime switching and found no reliable gain. | process report |
| Not done | Argentina's price series. | |

## 4. Where everything is

| What | Where | Access |
|---|---|---|
| Code, reports, documentation | <https://github.com/fredwang1012/undercurrent> (public) | Anyone can open and clone it, no invitation needed. The four team members and Khashayar Bayati have write access. Quanhong Liu can have write access on request. |
| Start here | [`README.md`](../README.md) | in the repository |
| The whole project in one report | [`reports/2026-11-26_process_report.md`](../reports/2026-11-26_process_report.md) | in the repository |
| Summary for the last meeting (Dec 2) | [`reports/2026-12-02_meeting_summary.md`](../reports/2026-12-02_meeting_summary.md) | in the repository |
| Every decision, with its date and reason | [`docs/decisions.md`](decisions.md) | in the repository |
| Final presentation | slide deck (PDF, 19 slides) | attached to the handoff email |
| Data | not in the repository | rebuilt from the public sources by the fetch scripts, see Section 5 |

**There are no shared accounts or passwords.** The pipeline needs two free API keys, which each user registers for: a FRED key (<https://fred.stlouisfed.org/docs/api/api_key.html>) and, only for the Iowa soybean oil driver, a USDA MyMarketNews key. They go in a local `.env` file that is never committed.

**No raw data is in the repository**, as agreed with H3L. Two data sets are kept out on purpose and are not shared: Yahoo Finance futures (terms do not allow automated download) and MPOB monthly stocks and production (terms for academic use not confirmed).

## 5. How to run it

Python 3.11 is what the results were produced with (3.10 or later should work). From the repository root:

```bash
pip install -r requirements.txt -r requirements-dev.txt && pip install -e .
cp .env.example .env    # add FRED_API_KEY
```

1. **Build the data.** Each series has `python -m undercurrent.data.<id>.fetch_<id>` and `prepare_<id>`. The list of series and sources is in [`docs/drivers.md`](drivers.md).
2. **Run a backtest** of the six models, then score it:

```bash
OMP_NUM_THREADS=4 python -m undercurrent.backtest.run --config configs/shortlist_bps.yaml
python -m undercurrent.backtest.evaluate --run shortlist_bps --period test
```

3. **Run our own palm oil model.** The scripts are in `explore/src/`, and the run order is in [`explore/README.md`](../explore/README.md), under "Palm oil study for the process report". The two that matter are `palm_stats.py` (GARCH random walk) and `palm_recipe_garch.py` (constrained regression). Both load the MPOB stocks file when they start, although the soybean oil model does not use it. `palm_futures.py` and `report_figs.py` read the Yahoo Finance futures. Neither data set is shared (Section 4).
4. **Run the tests:** `python -m pytest`.

A full backtest runs overnight on a laptop CPU. It saves its progress and can be resumed: [`docs/run_backtests.md`](run_backtests.md).

## 6. Known issues

- **The final setup was chosen after seeing the test results.** The 2021–2026 period was looked at many times during the project. The gains should be confirmed on data after October 2026 before anyone relies on them.
- **The 4-week ranges are slightly too narrow.** The 90% range held the real outcome 85% of the time.
- **The sample is small.** About 300 weekly forecasts in the test period, and they overlap, so differences of a point or two cannot be told apart from chance.
- **The gains are small.** A 3% lower forecast error is real but modest. We have not measured what it is worth in purchasing terms.
- **Chronos-2 gives slightly different numbers on a CPU and a GPU.** Start and finish a run on the same machine.
- **Some October exploration scripts no longer run** on the current code. They are kept as a record and are marked in `explore/README.md`.

## 7. Recommended next steps

1. **Get palm oil futures from a licensed source** (for example Bursa Malaysia FCPO) and rerun the futures step. This is the largest gain we saw.
2. **Confirm the model on new data**, after October 2026, without changing it.
3. **Widen the 4-week ranges** with a simple calibration step.
4. **Move our palm oil model from `explore/src/` into the main package**, so it runs through the main backtest runner and its tests. Leave out the futures step and the MPOB stocks file.
5. **Try the same recipe on other commodities.** The volatility range should carry over; the soybean oil timing signal is specific to palm oil.

## 8. Open questions for H3L

1. Can H3L get palm oil futures through a data provider?
2. Are MPOB, CARD (Iowa State) and USDA's Grain Transportation Report acceptable sources for H3L's own use? We used them as public data for a course project.
3. Does H3L want the repository transferred to a Unilever GitHub organisation, or is the current public repository enough?

## 9. Contacts

- **Frederick Wang** is the team coordinator and the main contact.
- **Haochen Ding, Siyi Zhu and Yifei Zhang** are the other team members.

Everyone's address is on the handoff email. Feel free to email any of us with questions until Friday, December 11, 2026.
