# Claude Code Brief: Add and Test New Drivers (Palm Oil and Soybean Oil)

You are working inside the **Undercurrent** repo (CSC2701, MScAC, University of Toronto, Fall 2026; industry partner Khashayar Bayati, Horizon3 AI Labs / Unilever). A teammate already built M0, M1 and M2 for palm oil and soybean oil. Your job is to add **three driver groups**, wire them into M2 (Chronos-2 with native covariates), and test them under the project's strict information-set rules.

Read this whole file before writing code. **Task 0 is a verification gate: do not build on any fact in this brief until you have checked it yourself.** Facts are labelled `[doc]` (from project documents or the teammate's results), `[earlier research]` (found in earlier research for this project, not re-checked) or `[recalled]` (from memory, unverified).

---

## 0. Verification log (web checks, 2026-10-15)

Claims below were checked against live pages. Anything marked **CONFIRMED** or **RESOLVED** was seen on the source. Anything marked **NOT VERIFIED** still needs Task 0.

| Item | Result | Evidence / detail |
|---|---|---|
| BNM OpenAPI mechanics | **CONFIRMED** | Base `https://api.bnm.gov.my/public/`; header `Accept: application/vnd.BNM.API.v1+json`; `GET /kl-usd-reference-rate/date/{date}`, `GET /exchange-rate`, `exchange-rate/USD`. BNM's own notice lists Exchange Rate, USD/MYR Interbank Intraday Rate and KL USD/MYR Reference Rate as API data, also downloadable as CSV |
| **BNM history depth** | **RESOLVED (changes the plan)** | data.gov.my republishes BNM daily MYR rates at **09:00, 12:00 and 17:00 since 2003**, 27 currencies, `rate_type` = buying / selling / middle. Files: `https://storage.data.gov.my/finsector/exr/daily_1700.parquet` (also `daily_0900`, `daily_1200`); API `https://api.data.gov.my/data-catalogue?id=exchangerates_daily_1700`. This covers the 2008 start. **NOT VERIFIED:** the licence on these specific datasets (other BNM datasets on the portal are CC BY 4.0) and the column orientation (MYR per 1 USD vs per 100 for JPY) |
| KL USD/MYR reference rate | **CONFIRMED, not recommended as primary** | BNM's page says the rate is "provided with delays", is jointly owned by BNM and the Financial Markets Association of Malaysia (FMA), and a start date was not found. Prefer the plain BNM daily exchange-rate dataset |
| `DDFUELNYH` | **CONFIRMED** | FRED title "Ultra-Low-Sulfur No. 2 Diesel Fuel Prices: New York Harbor"; source EIA; daily, USD/gallon, **from 2006-06-14**; holidays appear as `.`. FRED posts about 2 days late (obs 2026-04-06 updated 2026-04-08; obs 2026-02-23 updated 2026-02-25). Weekly (`WDFUELNYH`, week ending Friday) and monthly (`MDFUELNYH`) versions exist. **NOT VERIFIED:** ALFRED vintages for this series; FRED shows a generic "copyrighted, review series notes" warning, so read the notes |
| 2026 energy shock | **CONFIRMED (data)** | NY Harbor ULSD monthly average went from 2.50 (Feb 2026) to 3.94 (Mar 2026); daily 4.39 on 2026-04-06. The last few scored origins sit in a very different diesel regime. Treat as a stress period in the reporting |
| Chronos-2 API | **CONFIRMED** | `pip install "chronos-forecasting>=2.0"`; `Chronos2Pipeline.from_pretrained("amazon/chronos-2", device_map="cuda")`; `pipeline.predict_df(context_df, future_df=..., prediction_length=..., quantile_levels=[...], id_column="id", timestamp_column="timestamp", target="target")`. Past-only covariates are supported natively. Model card: max context 8192, max prediction length 1024 |
| Chronos-2 release date | **CONFIRMED, discrepancy** | GitHub news: "20 Oct 2025: Chronos-2 released". Your teammate's report uses 2025-10-30 and counts 11 post-release origins. Origins run every 4 weeks from 2016-01-01, so **2025-10-24 is an origin, 4 days after release**. Recount the post-release origins (12 or 13 depending on cut-off) and agree one definition with the team |
| Soybean meal in AMS reports | **CONFIRMED** | `AMS_3511` (National Grain and Oilseed Processor Feedstuff, weekly) carries "Soybean Meal 46.5-48%" since 2022-02-07. Meal bids are partly CBOT-futures based |
| **Iowa report with oil + meal + beans** | **CONFIRMED (new, important)** | `NW_GR116` "Iowa Soybean Processor Report" (MARS id **3222**, weekly): Iowa processor bids and offers as of 2:30 p.m. with **crude soybean oil (cents/lb)**, **46.5% soybean meal (rail and truck, $/ton)** and **soybeans ($/bu)**, plus monthly prices. It was merged into `AMS_3511` on 2022-02-07. ESMIS archives it as weekly TXT releases (about 167 releases, roughly Dec 2018 to Feb 2022; inferred from the page count) |
| Other meal reports | **CONFIRMED** | `MS_GR852` (national weekly feedstuff wholesale prices, includes Central Illinois high-protein meal) and `SJ_GR225` (Corn Belt weekly, 48% meal) both ended with the Feb 2022 merger. `GX_GR117` (Central Illinois monthly average meal) was discontinued 2023-09-06 and moved to monthly `AMS_3668` |
| CARD soybean oil source | **CONFIRMED (partly)** | CARD uses weekly AMS Iowa soybean oil and biodiesel prices from 2007-04-13. farmdoc daily shows the AMS Iowa series from 2007-01-26 to 2023-11-03 and has cited `nw_gr212` as the AMS source. No CARD download route or meal series was found. **Ask the teammate which AMS report their oil series really comes from** |
| MARS URLs | **CONFIRMED** | Master list `https://marsapi.ams.usda.gov/services/v1.1/reports/`; one report `https://marsapi.ams.usda.gov/services/v1.2/reports/3510?q&allSections=true` (pattern for `3511`, `3222`) |
| USDA FAS soybean oil page (`fas.usda.gov/data/commodities/soybean-oil`) | **CHECKED, not a price source** | The page shows **annual** US soybean oil export value and volume (2024: $523.99M, 460,635 t), top destinations, FAS attaché (GAIN) reports and export-sale announcements. No weekly prices. Useful only as context and as a pointer to the Weekly Export Sales Report (see Section 4, Group C, optional) |
| FAS Weekly Export Sales Report | **CONFIRMED (optional driver)** | Covers soybean oil and meal. Published **Thursdays 8:30 a.m. ET** for the reporting week Friday to Thursday. Publication stopped after 2025-09-25 during the government funding lapse and past reports were released later on a catch-up schedule, so reconstruct release dates from actual publication, not the Thursday rule. Weekly US soybean oil net sales are small and noisy (about -23,000 to +49,000 t over the past year, often negative). Not verified: bulk download or API route and history length |
| Still NOT VERIFIED | | ALFRED vintages for `DDFUELNYH`; EIA API v2 route; MARS auth style and row limits; true ESMIS depth for `NW_GR116`; BNM and data.gov.my terms for automated use and publishing; crush yields (11 lb oil / 44 lb meal per bushel); gallons-per-tonne constant; whether `AMS_3511` meal (national average, 46.5 to 48%) is comparable with Iowa 46.5% meal before 2022 |

**Consequence for the plan:** (1) USD/MYR primary is now BNM through data.gov.my, with DEXMAUS as the cross-check; (2) meal and soybeans should come from the **same AMS report family as the soybean oil target** (`NW_GR116` before 2022-02-07, `AMS_3511` after), with an explicit series-break flag at 2022-02-07; (3) a regime break in diesel in 2026 must be reported.

---

## 1. Project in one paragraph

Does a time-series foundation model do better when external market drivers are fed in natively (Chronos-2 covariates, M2), or when a separate driver model is combined with the foundation model through Bayesian Predictive Synthesis (BPS, M4)? Models: M0 random walk; M1 Chronos-2 univariate zero-shot; M2 Chronos-2 + covariates; M3 hierarchical Bayesian driver model; M4 BPS (primary comparison: M4 vs M2); M5 learned linear pool. Target is the **4-week log return** `log P[t+4] - log P[t]`. Metric is **CRPS** from 99 quantiles (0.01 to 0.99), plus 80%/90% coverage and PIT. Your scope is **only the driver data and M2 experiments for palm oil and soybean oil**. M3 to M5 belong to teammates, but your driver tables must be reusable by them.

## 2. Non-negotiable rules

1. **Information set.** At origin `t`, use only values with `release_date <= t`. Drivers are lagged only. Never use future driver values.
2. **Two dates on every row.** Every observation carries `observation_date` and `release_date`. Dating by the period it describes leaks future information.
3. **Partner data conditions.** Data must be free and public. The terms must allow academic use and publishing results. Prefer government or institutional sources over aggregators. **Do not use** Yahoo Finance, Investing.com, Barchart, Stooq, Kaggle bundles, or paid data. Record the source URL, terms link and download timestamp for every series. **Working assumption (set 2026-10-16): all licence and terms questions in Section 11 are treated as cleared for now.** Keep recording each source's terms link anyway, and revisit before anything derived from MPOB or any scraped source is published.
4. **No raw data in git.** Put `data/` and `.env` in `.gitignore`. Commit fetch scripts, configs and derived summary tables only. MPOB's copyright notice forbids republishing its data without the Director-General's consent, so MPOB raw values must never be committed or put in a report appendix. API keys live in `.env` only.
5. **Freeze before you look.** Freeze the experiment grid (Section 8) in a committed `configs/frozen_design.yaml` **before** running any scored experiment. Do not tune on scored results.
6. **Phrase nulls correctly.** "No detectable difference at this power", never "no difference".

## 3. Existing pipeline (inspect the repo first and follow its conventions)

All of this is `[doc]` from the teammate's results of 2026-10-15; confirm it against the code.

* **Storage schema:** long format `series_id, observation_date, value, release_date`, native frequency, raw levels only.
* **Alignment rule:** every series is aligned to Fridays. The value for week `t` is the latest value with `release_date <= t`. Example: palm oil on a Friday is Thursday's MPOB price; Brent on a Friday is usually the previous week's price.
* **Targets:**
  * Soybean oil: USDA AMS Iowa crude soybean oil, midpoint, weekly from 2007, obtained via the Iowa State CARD tool. Release date equals observation date.
  * Palm oil: MPOB daily CPO price, MYR/tonne, from 2008. Release date is the next MPOB working day. Fetched with the partner's `fetch_mpob.py`.
* **Existing driver:** Brent from FRED `DCOILBRENTEU`, first-release values via ALFRED (`output_type=4`), as a log-level past-only covariate. Median lag is 6 days; release dates are exact from 2011-04.
* **Origins:** every 4 weeks from 2016-01-01 to 2026-09-25 (141 origins), shared across commodities. The first 26 are warm-up and unscored, leaving **114 scored origins** (2018 to 2026).
* **Chronos-2:** Hugging Face `amazon/chronos-2`, pinned to commit `29ec376`. Output is 99 quantiles.
* **Existing results (baseline to beat):** CRPS palm M0/M1/M2 = 0.0447/0.0447/0.0442; soybean oil = 0.0450/0.0446/0.0454. All bootstrap CIs include zero. Chronos-2 is overconfident (90% coverage 0.80 to 0.84).
* **Existing leakage tests:** replacing all data released after a cutoff leaves earlier forecasts bit-identical; repeated runs are identical. **Your new drivers must pass the same tests.**
* **Known sensitivities:** one 2022 palm origin (-49% after Indonesia lifted its export ban) has a CRPS about 10x the average. Only 11 origins fall after the Chronos-2 release (2025-10-30 in the teammate's report).

First action: read the repo, list the modules that load series, align to Fridays, build covariates, run M2 and score. Reuse them. Do not create a parallel pipeline.

## 4. The three driver groups

### Group A: USD/MYR (palm oil driver)

**Rationale.** MPOB prices in MYR. A weaker ringgit lowers the USD price of Malaysian palm oil, which competes with USD-priced soybean oil. The driver is palm-only.

**Sources and how to choose:**

| Role | Source | Status |
|---|---|---|
| **Primary** | **BNM daily MYR exchange rates via data.gov.my**, USD column, 17:00 fixing, `rate_type = middle`, from 2003 (`https://storage.data.gov.my/finsector/exr/daily_1700.parquet`, or the `api.data.gov.my/data-catalogue` API). Live use: BNM OpenAPI `https://api.bnm.gov.my/public/exchange-rate/USD` with header `Accept: application/vnd.BNM.API.v1+json` | **CONFIRMED** to exist and reach 2003. **NOT VERIFIED:** licence on this dataset, column orientation, whether history rows are ever restated |
| Cross-check and fallback | FRED `DEXMAUS` (Fed H.10, MYR per USD, daily, from 1971) via ALFRED vintages | `[earlier research]` ALFRED vintages from 2014-03-18; H.10 released Mondays (about 16:15 ET) for the previous Mon to Fri |
| Not recommended as primary | BNM KL USD/MYR Reference Rate (`/kl-usd-reference-rate/date/{date}`) | Jointly owned by BNM and FMA, "provided with delays", start date not found |

**Why BNM is primary.** The Malaysian rate is public the same day, covers 2008 to 2026, and is the institutional source the partner prefers. DEXMAUS arrives in a weekly batch and is a New York noon rate, so BNM is also the cleaner fit to the MPOB timing. Keep DEXMAUS as the reconciliation series, and fall back to it if the data.gov.my licence or restatement check fails in Task 0.

**Release-date rules:**
* DEXMAUS with ALFRED vintage: use the ALFRED first-publication date.
* DEXMAUS before 2014-03-18 (no vintage): conservative rule, `release_date` = first Monday strictly after the end of the observation week (observation date plus 1 to 7 days). Log which rows used the fallback.
* BNM via data.gov.my: use the **17:00 middle rate**. The rate is set at 17:00 Malaysian time, which is before the US Friday open, but data.gov.my is a republication whose posting time is not documented. Use `release_date = observation_date + 1 calendar day` (conservative), and snapshot every download with its date. If the live BNM OpenAPI is used, log the timestamp when each value was first seen.
* Drop FRED missing values (`.` in the API, shown as `ND`); never forward-fill inside the raw table.

**Transform:** `log(MYR per USD)` level, matching how Brent is used. No extra differencing unless the existing M2 code does it.

**Reconciliation test:** on overlapping dates BNM and DEXMAUS should agree within a small tolerance (about 0.5%). Print the correlation and the largest disagreements, and add a line to the data notes.

**Currency convention (decide and document once).**
* Targets stay in their native currency: palm in MYR/t, soybean oil in USD cents/lb, returns are log returns so unit scale drops out.
* USD/MYR enters as a driver only for palm.
* Build a USD-denominated palm price (`palm_usd = palm_myr / usdmyr`) **only as an input to POGO** and as a diagnostic.
* Tell the M3 teammate this convention explicitly.

### Group B: Spreads (palm: POGO; soybean oil: oil vs diesel)

**Rationale.** Biodiesel pulls vegetable oil prices toward diesel. POGO is palm oil minus gasoil (USD/t); the soybean analogue is soybean oil minus heating oil or diesel (BOHO-style). A margin may carry information that plain Brent does not, because Brent decoupled from soybean oil in 2020 to 2021.

**Free diesel proxy (futures gasoil is paid, so it is out):**

| Input | Source | Status |
|---|---|---|
| NY Harbor ULSD spot | FRED mirror of EIA daily, ID **`DDFUELNYH`**; EIA API v2 `petroleum/pri/spt`, series `EER_EPD2DXL0_PF4_Y35NY_DPG` | **CONFIRMED** `DDFUELNYH` is NY Harbor **ultra-low-sulfur** No. 2 diesel, daily USD/gal, from 2006-06-14 (covers the 2008 start), holidays as `.`, FRED posts about 2 days after the observation. **NOT VERIFIED:** ALFRED vintages (check with `output_type=4`); the EIA API route (still `[recalled]`) |
| Fallback | EIA weekly US retail on-highway diesel, `EMD_EPD2D_PTE_NUS_DPG` (weekly, from 1994) | `[earlier research]` retail and smoothed; use only if daily spot is unusable |

Prefer the FRED mirror through ALFRED `output_type=4`, because that gives first-release dates exactly as for Brent. If ALFRED has no vintages for the series, use a conservative `release_date = observation_date + 7 days` and say so. Do not assume EIA's direct API gives release dates.

**Unit conversions (write unit tests with hand-computed values):**
* Soybean oil: `USD/t = (cents/lb) * 22.0462` (2204.62 lb per tonne, divided by 100).
* Palm oil: `USD/t = MYR/t / (MYR per USD)`.
* Diesel: `USD/t = (USD/gal) * gal_per_tonne`. With density about 0.845 kg/L, `gal_per_tonne` is about 313 (about 7.45 barrels/t x 42 gal). `[recalled]` Verify the density and put the constant in config with its source. The constant scales the level but not the log-ratio's variation, so it matters little for the log-ratio form, but it must be explicit.

**Two forms (build both, use the first in the main grid):**
1. `log_ratio = log(oil_usd_t / diesel_usd_t)`. Scale-free; main form.
2. `level_spread = oil_usd_t - diesel_usd_t`. Diagnostic only. It can change sign and is harder for the model.

**Release date of a derived series = max(release dates of its inputs).** For POGO that includes the FX rate used to convert palm. Align every input to the Friday grid first (latest value with `release_date <= t`), then compute the spread from the aligned values. Never compute a spread on raw dates and align afterwards.

### Group C: Soybean meal and oil share (soybean oil driver)

**Rationale.** Soybean oil and meal are joint products of crushing. The oil share of crush value, and the crush margin, reflect how processors weigh the two.

**Candidate sources (weekly, free, official):**

| Source | Detail | Status |
|---|---|---|
| **`NW_GR116` Iowa Soybean Processor Report** (MARS id `3222`; ESMIS `esmis.nal.usda.gov/publication/iowa-soybean-processor-report`) | Weekly Iowa processor bids and offers as of 2:30 p.m.: **crude soybean oil (cents/lb), 46.5% soybean meal (rail R / truck T, $/ton), soybeans ($/bu)**, plus monthly prices. Ranges (use the midpoint, as for the oil target) | **CONFIRMED.** Merged into `AMS_3511` on 2022-02-07. ESMIS holds about 167 weekly TXT releases (roughly Dec 2018 to Feb 2022, inferred). **Primary for meal and soybeans before 2022** because it is the same Iowa processor basis as the oil target. Older history: ask whether the MARS API serves 2007 onward (NOT VERIFIED) |
| **`AMS_3511` National Grain and Oilseed Processor Feedstuff Report** (MARS `3511`) | Weekly, from 2022-02-07: "Soybean Meal 46.5-48%" (and the oil prices the teammate already uses). Simple average across processors; meal basis partly CBOT-futures based | **CONFIRMED.** **Primary after 2022-02-07.** It is a national average, not Iowa-only, so flag a **series break at 2022-02-07** and test its size |
| USDA AMS MARS API | Free key through eAuthentication. Master list `https://marsapi.ams.usda.gov/services/v1.1/reports/`; one report `https://marsapi.ams.usda.gov/services/v1.2/reports/{id}?q&allSections=true`. Unregistered pulls limited to 5,000 rows, registered 100,000 | URLs **CONFIRMED**; limits `[earlier research]`; auth style NOT VERIFIED |
| Other weekly meal reports (pre-2022) | `MS_GR852` (national weekly feedstuff wholesale prices, Central Illinois high-protein meal) and `SJ_GR225` (Corn Belt weekly, 48% meal), both ended with the Feb 2022 merger | **CONFIRMED to exist.** Backup if `NW_GR116` history is thin. Different basis from Iowa |
| `GX_GR117` / `AMS_3668` | Central Illinois monthly average 48% meal; discontinued 2023-09-06, continued in monthly `AMS_3668` | **CONFIRMED.** Monthly fallback only |
| Iowa State CARD | Uses AMS Iowa weekly soybean oil and biodiesel prices from 2007-04-13. farmdoc daily shows the AMS Iowa oil series 2007-01-26 to 2023-11-03 and has cited `nw_gr212` as the AMS source | No CARD download route and no meal series found. **Ask the teammate** which AMS report and API/CSV their oil series comes from, then take meal from the same report family |
| USDA ERS Oil Crops Yearbook | Monthly Decatur soybean oil, meal and soybean prices; CC0 on data.gov | `[earlier research]` Monthly fallback only |

**Rule for Group C:** take oil, meal and soybeans from the **same report and the same release** wherever possible. This guarantees identical timing and basis and avoids spurious spreads from mixing reports. Before 2022-02-07 use `NW_GR116`; after it use `AMS_3511`. Add a `source_report` column and a `break_flag` at 2022-02-07, and report results with and without the post-break sample.

**Derived variables (standard yields `[recalled]`, verify and cite):** 11 lb oil per bushel, 44 lb (0.022 short ton) meal per bushel, 60 lb per bushel.
* `oil_value = 11 * (oil_cents_per_lb / 100)` ($/bu)
* `meal_value = 0.022 * meal_usd_per_short_ton` ($/bu)
* `oil_share = oil_value / (oil_value + meal_value)`
* `board_crush = oil_value + meal_value - soybean_price_usd_per_bu` (only if a clean soybean price is available)

Main covariate candidates: `log(meal_price)` and `oil_share`. Soybean oil is both the target and an input to `oil_share`: this is fine **only because the oil price entering the covariate is lagged by the same release rule**, but check for mechanical leakage of the target's own recent value (the model sees the target as context anyway, so `oil_share` partly repeats it). Report this in the analysis.

**Plan B if weekly meal history is too short** (for example only from 2022): (a) extend with `GX_GR211` if it carries meal; (b) use ERS monthly meal, forward-filled with a conservative release date (ERS publishes monthly, about mid-month `[recalled]`); (c) if neither works, drop Group C for soybean oil and say so.

**Optional, outside the frozen grid: USDA FAS weekly export sales (soybean oil).** The FAS soybean oil page itself holds only annual export totals, attaché reports and sale announcements, so it is not a driver source. The weekly Export Sales Report behind it is a possible demand signal for US soybean oil (Thursday release, weekly net sales in tonnes). Treat it as a Tier 2 exploratory run only, after the primary runs are frozen and scored: weekly net sales are small, noisy and often negative; US-only (no palm relevance); and the 2025 shutdown left a publication gap, so release dates must come from actual publication dates, not an assumed Thursday. Do not build it unless the primary grid is finished and Khashayar wants a demand-side driver. If built, add `fas_export_sales_soyoil` to `drivers.yaml` with `release_date` = actual publication date, and apply the same leakage tests.

---

## 5. Chronos-2 integration (verify against the installed package)

**CONFIRMED** against the Hugging Face model card and GitHub README (install line, `Chronos2Pipeline.from_pretrained`, `predict_df` arguments, native past-only covariates, max context 8192, max prediction length 1024). Details not in the README (exact handling of NaNs, how many covariates are sensible, determinism, the `revision` argument) are still **NOT VERIFIED**: read the installed package source and docstrings.

```python
# pip install "chronos-forecasting>=2.0"   # verify the version and torch requirements
from chronos import Chronos2Pipeline
pipeline = Chronos2Pipeline.from_pretrained(
    "amazon/chronos-2", revision="29ec376...",  # full commit hash from the repo config
    device_map="cuda")                           # or "cpu"
pred = pipeline.predict_df(
    context_df,                 # columns: id, timestamp, target, plus covariate columns
    future_df=None,             # only for known-future covariates; leave None (drivers are past-only)
    prediction_length=4,
    quantile_levels=[i / 100 for i in range(1, 100)],
    id_column="id", timestamp_column="timestamp", target="target")
```

Things to confirm and then record in a short `docs/chronos2_notes.md`:
1. How past-only covariates are passed (extra columns in `context_df` that are absent from `future_df`).
2. How the existing pipeline frames the target (weekly log price forecast 4 steps ahead, converted to a return, or a return series). **Keep the existing convention.**
3. Maximum context length, how NaNs are handled, whether covariates must span the full context window, and what the docs recommend about the number of covariates and scaling.
4. That the revision is pinned by full commit hash, not just the name.
5. Determinism: identical forecasts on repeated runs (set seeds, `torch.use_deterministic_algorithms` if required).

Treat covariates exactly as the existing Brent run does (log level, same scaling, same context window). The only thing that changes between runs is which covariate columns are present.

## 6. Repository layout (adapt to what exists)

```
configs/
  drivers.yaml            # source URLs, terms links, constants (gal/tonne, lb/tonne), release rules
  frozen_design.yaml      # frozen grid (Section 8); commit BEFORE scored runs
src/undercurrent/drivers/
  fred_alfred.py          # generic FRED/ALFRED first-release fetcher (reuse Brent code)
  bnm.py                  # BNM OpenAPI client
  eia.py                  # only if a direct EIA pull is needed
  ams_mars.py             # USDA MARS client (key from .env)
  derive.py               # unit conversions, spreads, oil share (pure functions)
  align.py                # Friday alignment (reuse existing)
tests/
  test_units.py  test_release_dates.py  test_alignment.py  test_derived.py  test_invariance_drivers.py
scripts/
  fetch_drivers.py        # fetch + cache + log
  run_m2_grid.py          # reads frozen_design.yaml
  report_drivers.py       # tables, bootstrap, PIT, controls
data/                     # git-ignored
```

## 7. Task list with acceptance criteria

**Task 0: Verification gate (do first, write results to `docs/driver_verification.md`).**
For each source, run a real request and record: URL, auth needed, earliest and latest date, row count, missing-value pattern, release-date availability, terms-of-use link and whether automated download and publishing are allowed.
Check specifically:
Section 0 lists what is already confirmed. Task 0 only needs to settle the open items:
* data.gov.my `exchangerates_daily_1700`: licence, column orientation (MYR per USD), first and last date, any gaps, and a spot check against the live BNM OpenAPI (`/exchange-rate/USD`) to detect restated history.
* ALFRED `output_type=4` for `DEXMAUS`, `DDFUELNYH` and `DCOILBRENTEU`: do vintages exist, and from what date? Fall back to a conservative lag where they do not.
* EIA API v2 route and series for NY Harbor ULSD spot (only needed if FRED is not enough).
* USDA MARS: auth style, row limits, and the **earliest date available for report `3222` (`NW_GR116`)**; confirm the ESMIS archive depth; compare `NW_GR116` Iowa meal with `AMS_3511` meal around 2022-02-07 to size the series break.
* Ask the teammate which AMS report and endpoint their soybean oil series comes from, and use the same report family for meal and soybeans.
* Chronos-2: confirm the `revision` argument and NaN handling from the installed package; agree the post-release cut-off date (2025-10-20 official vs 2025-10-30 in the teammate's report).

*Acceptance:* a table with one row per source and a `verified / failed / blocked` column. Stop and report if a core source fails. Do not substitute silently.

**Task 1: Fetchers with caching and logging.**
Each fetcher writes raw responses to `data/raw/<source>/<date>.*` (snapshot, so sources without vintages gain a download date) and writes normalised rows `series_id, observation_date, value, release_date` to `data/clean/`. It logs source URL, terms link, download timestamp and row counts. It retries on failure with backoff and never prints API keys.
*Acceptance:* `python scripts/fetch_drivers.py --all` is re-runnable and idempotent; a second run changes no clean rows.

**Task 2: Series for Group A (USD/MYR).**
Series `usdmyr_dexmaus` (and `usdmyr_bnm` if usable). Implement the release-date rules above and flag fallback rows.
*Acceptance:* no `release_date < observation_date`; ALFRED rows match first-publication dates; reconciliation report written.

**Task 3: Derived series for Group B (spreads).**
Implement `derive.py` as pure functions with hand-computed unit tests (for example 100 cents/lb = 2204.62 USD/t; 4.6 MYR/USD turns 4,600 MYR/t into 1,000 USD/t).
*Acceptance:* spread `release_date == max(input release dates)` in tests; log-ratio finite for all aligned dates; constants read from config.

**Task 4: Series for Group C (meal, oil share).**
Pull weekly meal (and soybeans if clean), build `oil_share` and, if possible, `board_crush`.
*Acceptance:* units checked against a USDA published example; history length reported; Plan B triggered and documented if the weekly history is shorter than the 2018 scored window.

**Task 5: Integrate into the aligned panel and M2.**
Add each driver as an optional covariate column. Preserve the existing Friday alignment rule.
*Acceptance:* with all new drivers switched off, M2 reproduces the existing Brent results exactly (same CRPS to 4 decimals); with a driver on, a unit test asserts no value used at origin `t` has `release_date > t`.

**Task 6: Leakage tests for every new driver.**
Extend the future-data invariance test: for a sample of origins, replace all driver and target data released after the origin with arbitrary values and require bit-identical forecasts. Also test repeated-run determinism.
*Acceptance:* tests pass in CI; a deliberately broken release date (shifted earlier by 14 days) makes the test fail, proving it can detect leakage.

**Task 7: Experiment grid (Section 8), frozen then run.**

**Task 8: Reporting (Section 9).**

**Task 9: Handoff note for the M3 teammate.**
One page: file locations, schema, which driver tables are ready, the currency convention, release-date rules, and known quirks.

## 8. Experiment grid (freeze in `configs/frozen_design.yaml` before scoring)

Same origins for every run: 141 origins, 26 warm-up, 114 scored. Reference models: M0, M1, M2-Brent (existing).

**Palm oil (covariates added to M2):**

| Run | Covariates | Status |
|---|---|---|
| P1 | USD/MYR | secondary |
| P2 | POGO log-ratio | secondary |
| **P3** | **USD/MYR + POGO log-ratio** | **primary** |
| P4 | Brent + USD/MYR | incremental-value check |

**Soybean oil:**

| Run | Covariates | Status |
|---|---|---|
| S1 | oil-vs-diesel log-ratio | secondary |
| S2 | log(meal) or oil share (choose one before freezing) | secondary |
| **S3** | **oil-vs-diesel log-ratio + oil share** | **primary** |
| S4 | Brent + oil-vs-diesel log-ratio | incremental-value check |

One primary run per commodity. Everything else is labelled exploratory in the report. If Group C data are too short, replace S2 and S3 with the Plan B version and freeze that instead.

Also reserve (not scored until the freeze): any Tier 2 ideas (cross-oil lag, Nino 3.4, MPOB stocks, CFTC positioning) go in a separate clearly labelled exploratory run later.

## 9. Evaluation and reporting

For each run and commodity:
* CRPS from the 99 quantiles; 80% and 90% empirical coverage; PIT histogram (10 bins), and the share in the top decile.
* **Relative CRPS change** vs M1 and vs M2-Brent, with a **moving-block bootstrap** (block = 4 origins, many resamples, fixed seed) 95% CI on the raw CRPS difference. Report per commodity and pooled. Positive = the second model is better.
* Report the **effective number of independent comparisons** and state: "no detectable difference at this power" for nulls.
* **2022:** report results with and without the single Indonesian-export-ban origin; also show the share of total CRPS it contributes.
* **Post-release subperiod:** report the origins after the Chronos-2 release (11 origins) separately. Do not draw conclusions from it; it is a contamination sensitivity check.
* Show regime splits: 2018 to 2019 (calm), 2020 to 2022 (volatile), 2023 onward.

**Negative controls (required):** rerun the primary runs P3 and S3 with each new driver replaced by (a) a block-permuted version (block of 13 or more weeks, preserving autocorrelation) and (b) a circularly shifted version (shift of at least 26 weeks), plus (c) one deliberately irrelevant series. Apply the permutation **before** release-date alignment so the information-set logic is unchanged. Apparent gains must vanish. If they do not, the gain is an artefact and must be reported as such.

## 10. Gotchas

* **H.10 batch leakage:** FRED/H.10 daily FX is published in a weekly batch. Using the observation date as the release date leaks up to 7 days.
* **FRED missing values:** `ND` or `.` must not be forward-filled in raw tables; Friday alignment handles carry-forward.
* **MPOB holidays:** `PH` cells are not zero or missing prices; skip them. Malaysian and US holidays do not coincide, which shifts alignment.
* **Friday holidays:** when Friday is a US holiday, releases shift; the alignment rule must still use `release_date <= t` with `t` as the intended Friday.
* **Units:** cents/lb vs USD/t, short ton vs metric tonne (meal is per **short** ton, 907.185 kg), gallons vs litres. Put every constant in config with its source.
* **Spread timing:** build spreads after Friday alignment; release date is the max of inputs.
* **Time zones:** keep `observation_date` and `release_date` as dates in one stated time zone; document it.
* **Vintage-less sources** (MPOB, AMS, CARD): assume no revisions and say so; snapshot every download with its date.
* **2026 diesel regime shift:** NY Harbor ULSD jumped from about 2.50 USD/gal (Feb 2026) to about 3.94 (Mar 2026). The last scored origins therefore sit in an unusual energy regime. Report them separately, like 2022.
* **Soybean series break at 2022-02-07:** Iowa `NW_GR116` ends and national `AMS_3511` begins. Carry a `source_report` column and `break_flag`; test whether the oil/meal level shifts at the break.
* **Chronos-2 release date:** official release is 2025-10-20; the teammate's report uses 2025-10-30. The origin on 2025-10-24 is 4 days after release. Fix one definition with the team before counting post-release origins.
* **data.gov.my vs BNM:** the data.gov.my files are a republication of BNM rates. Snapshot every download, and compare a sample with the live BNM OpenAPI to detect restated history.
* **FRED notes on diesel data:** `DDFUELNYH` shows a copyright warning to review; check the series notes and EIA's terms before publishing derived tables.
* **Do not tune on scored data;** do not drop an unfavourable run.
* **Mechanical overlap:** `oil_share` and any spread built from the target's own price contain the target; keep the lagged-release rule and discuss in the write-up.

## 11. Questions to send the partner (licence and terms)

**Status (2026-10-16): working assumption is that all of these are acceptable, so none blocks development.** Still send Khashayar the links when convenient, and keep recording each source's terms link; nothing derived from MPOB or any scraped source should be published until it is confirmed. Links to send, and what to ask under his four conditions:
1. Bank Negara Malaysia OpenAPI and the **data.gov.my** republication of BNM daily exchange rates (terms of automated download and publishing results; licence on `exchangerates_daily_1700`).
2. EIA open data (spot and retail diesel), and the FRED mirror.
3. USDA AMS MyMarketNews / MARS API and ESMIS.
4. Iowa State CARD data (the teammate's soybean oil path): is there a stated terms page, and is a CSV or API route sanctioned?
5. MPOB: consent to use prices in coursework and to publish figures or tables derived from them (copyright notice requires Director-General consent for republishing).

## 12. Risks and fallbacks

| Risk | Fallback |
|---|---|
| data.gov.my/BNM licence unclear, or history restated | DEXMAUS via ALFRED as primary, BNM as cross-check |
| `NW_GR116` archive shorter than 2018 onward, or the 2022 break is large | Use `AMS_3511` only (2022+) for meal and report the short sample; or ERS monthly meal |
| `DDFUELNYH` is not ULSD or has no vintages | EIA direct NY Harbor ULSD with conservative 7-day lag; or retail diesel `EMD_EPD2D_PTE_NUS_DPG` |
| Weekly soybean meal history too short | GX_GR211 extension, then ERS monthly, then drop Group C and say so |
| MARS API key delay | ESMIS archive PDFs/TXT for the 2018+ window |
| Too many runs inflating false positives | One primary run per commodity; all others labelled exploratory |
| Results again null | Report as "no detectable difference at this power" with effect sizes and the effective sample size; this is a valid finding for the partner |

## 13. Done means

1. Task 0 verification table committed.
2. Fetchers, derived series and tests green, including the leakage tests and the deliberate-failure check.
3. Frozen design committed before scored runs.
4. Grid run, tables and figures generated, negative controls run.
5. A short report section with effect sizes, bootstrap CIs, effective sample size, 2022 reported separately, and the post-release subperiod, plus the handoff note for M3.
