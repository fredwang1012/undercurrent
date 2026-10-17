# Driver verification (2026-10-16)

Run 2026-10-16 from the `undercurrent` conda env (Python 3.11). Every row below comes from a real request made in that run. No raw data is committed; probes ran from a scratch directory outside the repo.

Status key: **verified** (seen on the live source), **partial** (some checks done, others blocked), **blocked** (needs a key, a login or a person), **failed**.

## Summary

| Source | URL probed | Auth | Earliest / latest | Rows | Missing pattern | Release dates | Terms | Status |
|---|---|---|---|---|---|---|---|---|
| data.gov.my BNM daily 17:00 | `https://storage.data.gov.my/finsector/exr/daily_1700.parquet` | none | 2003-05-02 / 2026-10-15 | 5,763 dates x 3 rate types (USD middle: 5,763) | no NaN in USD; 357 business days with no row (MY holidays); max gap 7 days; no weekend rows | none; republication time undocumented (use `observation_date + 1`) | CC BY 4.0 (stated on the catalogue page) | **verified** |
| data.gov.my BNM daily 09:00 | `.../daily_0900.parquet` | none | 2003-05-02 / 2026-10-16 | 5,753 (USD middle) | no NaN; 368 business days with no row | none | CC BY 4.0 | **verified** |
| data.gov.my BNM daily 12:00 | `.../daily_1200.parquet` | none | 1997-01-02 / 2026-10-15 | 7,339 (USD middle) | 4 weekend rows, `middle` has more rows than buying/selling | none | CC BY 4.0 | **verified** |
| data.gov.my catalogue API | `https://api.data.gov.my/data-catalogue?id=exchangerates_daily_1700&limit=3` | none | n/a | n/a | n/a | n/a | CC BY 4.0 | **verified** (lowercase column names `usd`, `date`, `rate_type`) |
| BNM OpenAPI | `https://api.bnm.gov.my/public/exchange-rate/USD/date/{date}?session=1700&quote=rm` + header `Accept: application/vnd.BNM.API.v1+json` | none | 2010-03-05 .. 2026-10-16 spot-checked | 4 dated 17:00 checks + 3 live sessions | latest-day 17:00 returns 404 "No records found" until it is published | none; `meta.last_updated` is a fetch time, not a first-seen time | not yet read (BNM terms page) | **verified** for access, terms **blocked** |
| FRED `DEXMAUS`, `DDFUELNYH`, `DCOILBRENTEU` (keyless CSV) | `https://fred.stlouisfed.org/graph/fredgraph.csv?id={id}&vintage_date={d}` | none | DEXMAUS 1971-01-04 / 2026-10-09; DDFUELNYH 2006-06-14 / 2026-10-14; BRENT 1987-05-20 / 2026-10-14 | 14,550 / 5,308 / 10,281 | holidays are empty cells (`.` in the API) | **keyless endpoint ignores `vintage_date`**: three vintages gave identical files; use the keyed API instead (next rows) | not yet read | current values **verified**; not usable for vintages |
| ALFRED `output_type=4`, `DEXMAUS` | `api.stlouisfed.org/fred/series/observations` + `series/vintagedates` | FRED API key (in gitignored `.env`) | vintages 2014-03-18 / 2026-10-13 (657 dates); first-release rows for obs 2014-03-17 / 2026-10-09 | 3,140 of 13,964 non-missing obs | 10,824 older obs have no vintage | exact first-publication dates; Mondays (some Tue/Wed), lag median 5, p90 7, max 10 days; no negative lags | notes cite the Fed H.10 | **verified** |
| ALFRED `output_type=4`, `DDFUELNYH` | same | same | vintages 2011-04-06 / 2026-10-15 (797); first-release rows for obs 2011-04-06 / 2026-10-14 | 3,898 of 5,102 | 1,204 obs (2006-06 to 2011-04) have no vintage; 24 obs share one release date 2018-02-22 (batch) | exact; Wednesdays (some Thursday), lag median 6, p90 8, max 15; 1 row lag -1 | notes link EIA table definitions; no copyright text in the API notes | **verified** |
| ALFRED `output_type=4`, `DCOILBRENTEU` | same | same | vintages 2011-04-06 / 2026-10-15 (804); first-release rows for obs 2011-04-06 / 2026-10-14 | 3,951 of 9,108 | 5,157 older obs have no vintage | exact; Wednesdays (some Thursday), lag median 6, p90 8, max 15; 1 row lag -1 | notes link EIA table definitions | **verified** |
| EIA API v2 (NY Harbor ULSD) | `https://api.eia.gov/v2/petroleum/pri/spt/data/?frequency=daily&data[0]=value&facets[series][]=EER_EPD2DXL0_PF4_Y35NY_DPG` | **API key** (403 `API_KEY_MISSING` without; free registration at `eia.gov/opendata/register.php`); key now in gitignored `.env` | 2006-06-14 / 2026-10-14 | 5,114 | none seen | **none**: the response has no release or update field, so it cannot replace ALFRED for release dates | not read | **verified** (route and series work) |
| USDA MARS API, master list and `AMS_3511` | `https://marsapi.ams.usda.gov/services/v1.1/reports/` and `v1.2/reports/3511?q=report_begin_date=01/01/2000:12/31/2100&allSections=true` | **HTTP Basic, API key as username, empty password** (403 without); key from a MyMarketNews account | `AMS_3511` weekly 2022-02-11 / 2026-10-09 | 234 weeks; 16,226 detail rows (all locations), 100,000 allowed rows per request | none in the Iowa rows used; 2 to 4 oil rows and 8 to 11 meal rows per week | `published_date` in the header: 220 of 234 weeks published on the report-week Friday, the rest 3 to 27 days later | [basic instructions](https://mymarketnews.ams.usda.gov/mars-api/getting-started/basic-instructions) | **verified** |
| USDA MARS report 3222 (`NW_GR116`) | `v1.2/reports/3222` | same | n/a | n/a | n/a | n/a | n/a | **failed**: `404 Slug Id is invalid`; the report is not in the 1,051-report master list. Only ESMIS serves it (2018-11 to 2022-02) |
| Weekly Iowa soybean oil target 2007- | none found | n/a | n/a | n/a | n/a | n/a | n/a | **blocked**: not on MARS; the CARD tool URLs I tried (`.../biorenewables/tools/`) return 404; needs the teammate's extract |
| ESMIS archive `NW_GR116` | `https://esmis.nal.usda.gov/publication/iowa-soybean-processor-report?page=0..16` | none | 2018-11-27 / 2022-02-01 | 167 unique TXT files (17 repeats of the latest link in the page chrome) | n/a | release date = listing date (`<time datetime>`), a Tuesday; bids "as of 2:30 p.m." | not read | **verified** |
| Chronos-2 package (installed 2.3.2) | read source in `site-packages/chronos` | n/a | n/a | n/a | n/a | n/a | n/a | **partial**: source read, no model run |
| Hugging Face revision | `https://huggingface.co/api/models/amazon/chronos-2/refs` | none | n/a | n/a | n/a | n/a | n/a | **verified** |
| Teammate answers (AMS report behind the soybean oil target; endpoint) | none | n/a | n/a | n/a | n/a | n/a | n/a | **blocked** (needs the teammate) |

## Findings

### 1. data.gov.my / BNM
- Licence: the catalogue page for `exchangerates_daily_1700` says "This data is made open under the Creative Commons Attribution 4.0 International License (CC BY 4.0)". That settles the licence on the dataset itself. BNM's own terms for the upstream data were not read.
- Orientation: `USD` is **MYR per 1 USD** (3.8 in 2003, 4.0815 on 2026-10-15). `JPY` is per 1 yen (0.0258), unlike BNM's per-100 convention, so the file is not unit-compatible with the BNM CSV for JPY.
- Shape: wide, one row per `(date, rate_type)`; `rate_type` is buying / middle / selling.
- Gaps in the 17:00 file: 357 business days without a row, max gap 7 days, 6 gaps over 5 days. This is consistent with Malaysian public holidays, but I did not match them to a holiday calendar.
- Restatement spot check, 17:00 middle, parquet vs live BNM OpenAPI: 2010-03-05 3.364 = 3.364; 2015-06-12 3.7595 = 3.7595; 2020-03-20 4.38 = 4.38; 2022-07-15 4.449 = 4.449. 4 of 4 identical. This is a small sample, so it is evidence of no restatement, not proof. The 09:00 value for 2026-10-16 (4.0825) also matches the live 09:00 call.
- **The local file `data/raw/bnm/exchange-rates_0900_middle_to_2026-10-16.csv` (local only, unused) is the 09:00 session middle rate, not 17:00.** It matches the `daily_0900` USD middle series on 5,753 of 5,753 dates (max difference 0.0000), and matches 17:00 on only 14.2% of dates (max difference 0.1225). Anyone using that CSV as "the BNM rate" is using the morning fixing.
- Timing: the 09:00 session sits in Malaysian morning, well before the US Friday close; 17:00 is also before the US open on the same calendar date. The plan's `release_date = observation_date + 1` stays conservative for both. For a Friday origin, the 09:00 file would allow same-day use, but only if the posting time is shown; it is not.
- The 17:00 file's latest row on 2026-10-16 (fetch day) is 2026-10-15, because the file updates after the 17:00 fixing. 09:00 already had 2026-10-16.
- Live BNM API: the plain `/exchange-rate/USD` call returns the **latest session** (here 11:30, with `middle_rate: null`), so it is not a reliable 17:00 source. Use `/date/{date}?session=1700`.

### 2. FRED / ALFRED
- The keyless `fredgraph.csv` accepts `vintage_date` but returns the same current file for every date. It cannot answer the vintage question.
- Vintages exist for all three, with `output_type=4` and the full real-time window:
  - `DEXMAUS`: from **2014-03-18** (matches the original driver plan). Observations before 2014-03-17 need the conservative rule (first Monday strictly after the observation week). First release is a Monday batch for the previous Monday to Friday: lag median 5 days, p90 7, max 10, no negative lags.
  - `DDFUELNYH` and `DCOILBRENTEU`: from **2011-04-06**. `DDFUELNYH` lacks vintages for 2006-06 to 2011-04 (1,204 observations), so those need the fallback `observation_date + 7 days`. `DCOILBRENTEU` lacks them before 2011-04 (matches the plan's "exact from 2011-04").
- **Correction to the original plan on diesel timing:** the plan says FRED posts `DDFUELNYH` "about 2 days late". That is the current-value update time. The first-release lag is **median 6 days, p90 8, max 15**, batched on Wednesdays (some Thursdays, a few Mondays in 2025), same as Brent. So a Friday origin sees diesel from the previous week, not from two days earlier. The fallback of 7 days is consistent with this but should be 8 to cover p90.
- One batch: 24 `DDFUELNYH` observations all show release date 2018-02-22. Using the recorded dates verbatim is safe (late is conservative). One row each for `DDFUELNYH` and `DCOILBRENTEU` has a lag of -1 (release one day before its observation date), which must be clamped or flagged; the data-contract check (`release_date >= observation_date`) would fail on it.
- Current-data facts: `DDFUELNYH` ends 2026-10-14 at 5.066 USD/gal (well above the 2.50 / 3.94 in the plan, so the 2026 diesel shock has continued); `DCOILBRENTEU` ends 2026-10-14 at 126.55; `DEXMAUS` ends 2026-10-09 (a week behind BNM, the H.10 batch effect).
- FRED notes carry no copyright text through the API; the "review series notes" warning on the website was not read. Terms for publishing derived EIA tables remain unchecked.

### 3. EIA
- Every v2 route needs a key. With a key (run 2026-10-16): `petroleum/pri/spt` offers monthly, weekly, annual and daily frequencies; series `EER_EPD2DXL0_PF4_Y35NY_DPG` is "New York Harbor Ultra-Low Sulfur No 2 Diesel Spot Price (Dollars per Gallon)", 2006-06-14 to 2026-10-14, 5,114 rows.
- It confirms `DDFUELNYH` is NY Harbor ULSD in USD/gal, and matches FRED on 5,087 common dates, but the **largest difference is 0.054 USD/gal**. FRED's stored values are first releases (ALFRED) and EIA's are current values, so this gap is EIA revising prices after first publication. That supports using ALFRED first releases. Dates differ at the edges (27 EIA-only, 24 FRED-only, mostly holidays and the newest days).
- The EIA response has no release-date field, so it cannot replace ALFRED for the information set. Keep FRED/ALFRED as the diesel source.

### 4. USDA
- MARS: 403 without credentials. With the key (HTTP Basic, key as username, empty password) the master list returns 1,051 reports and the per-request cap is 100,000 rows (`userAllowedRows`). Report 3222 (`NW_GR116`) is **not served** (404, invalid slug). `AMS_3511` is served from 2022-02-11 (234 weeks). Its Iowa oil (cents/lb) and 46.5-48% meal ($/short ton) rows give a like-for-like continuation of the Iowa series.
- **Series break, sized:** last `NW_GR116` week 2022-02-01 vs first `AMS_3511` week 2022-02-11 (Iowa): oil 72.58 -> 72.22 c/lb (log jump -0.005, 0.1 weekly sd), meal 438.50 -> 456.60 $/t (+0.040, about 1.0 weekly sd). No large level shift, but this rests on one seam. Details in `reports/drivers_results.md`.
- The weekly soybean oil **target** (Iowa, 2007-) is still not available: MARS does not serve the older Iowa report and `AMS_3511` starts in 2022.
- ESMIS: 17 listing pages, 167 unique weekly `NW_GR116.TXT` files, **2018-11-27 to 2022-02-01**. The text confirms the fields: crude soybean oil (cents/lb, offer range), 46.5% soybean meal R and T ($/ton), soybeans ($/bu, bid range), a monthly price block, and a notice that the report merges into national feedstuff reports on 2022-02-07.
- Only the oldest and newest listing pages were sampled. I did not parse all 167 files, so gaps or format changes inside the archive are unchecked. The two TXT fetches in this run both returned the 2022-02-01 file (a link-selection bug in the probe), so older-format files have **not** been inspected.
- Archive depth vs the scored window: the first scored origin is index 26 = **2017-12-29** (2016-01-01 + 26 x 28 days; an earlier draft of this note wrongly said 2018-12-14). ESMIS starts 2018-11-27, so the first ~11 months of scored origins (about 12 origins) would have no Iowa meal or oil-share data, and NW_GR116 ends in 2022-02. Chronos-2 treats missing covariate history as masked NaN, but a covariate that is empty at the origin itself is a different case and is untested.
- The series-break size (Iowa meal vs `AMS_3511` meal around 2022-02-07) is **not measured**: `AMS_3511` needs MARS.
- `NW_GR116` before 2018-11 is not on ESMIS. The earliest date through MARS is unknown.

### 5. Chronos-2 (source read, no model executed)
- Installed `chronos-forecasting` 2.3.2; `predict_df` signature is `(df, future_df=None, id_column='item_id', timestamp_column='timestamp', target='target', prediction_length=None, quantile_levels=[0.1..0.9], batch_size=256, context_length=None, cross_learning=False, validate_inputs=True, freq=None, **predict_kwargs)`. Note the default `quantile_levels` is nine deciles, so the 99-level list must always be passed explicitly, and `id_column` defaults to `item_id`, not `id`.
- `revision`: `Chronos2Pipeline.from_pretrained(path, *args, **kwargs)` forwards `**kwargs` to `AutoConfig.from_pretrained` and the model loader (`chronos/base.py:337`), so `revision=` is passed through to Hugging Face. **Not exercised**: no model was downloaded.
- Pinned commit: `refs/heads/main` of `amazon/chronos-2` is `29ec3766d36d6f73f0696f85560a422f50e8498c`, and the short hash `29ec376` resolves through the HF revision API. The teammate's pin matches the current head of `main`. The full hash must still be used in code.
- NaNs: the model builds `context_mask` from NaNs in the context when none is supplied (`chronos2/model.py:398`), so NaN in target or past covariates is masked, not imputed. Future covariates with NaN need a mask or are treated as unknown.
- Context: `context_length` larger than the model maximum is reset to the model maximum with a warning (`pipeline.py:571-576`). Default `default_context_length` is 2048.
- Determinism and covariate-count advice: not found in the source. Unverified; needs a repeated-run test.

### 6. Origin counts (computed, not requested)
- `pd.date_range("2016-01-01", "2026-09-25", freq="28D")` gives **141 origins**, first 2016-01-01 (a Friday), last 2026-09-25.
- 141 - 26 warm-up = 115, but the **last origin (2026-09-25) has no outcome yet** (it needs the 2026-10-23 price), so **114 scored origins** is right on 2026-10-16. That reconciles the plan.
- Post-release origins: after 2025-10-20 (official release) **13**, including 2025-10-24; after 2025-10-30 (teammate's date) **12**. With the unscorable last origin removed, that is **12 scored** (official cut-off) or **11 scored** (teammate's cut-off), which explains the teammate's 11. The 13 origins are 2025-10-24, 11-21, 12-19, 2026-01-16, 02-13, 03-13, 04-10, 05-08, 06-05, 07-03, 07-31, 08-28 and 09-25.

## Not verified (carry forward)
- FRED and EIA terms wording.
- Whether MARS has any report with the 2007-2018 weekly Iowa soybean oil series (not in the 1,051-report master list by title search).
- Older ESMIS file formats; completeness of the 167 files.
- BNM OpenAPI terms of use; data.gov.my terms-of-use page.
- Crush yields (11 lb oil / 44 lb meal / 60 lb per bushel) and the ULSD gallons-per-tonne constant: no source checked.
- Chronos-2 determinism; effect of `revision=` in a real load.
- Which AMS report and endpoint the soybean oil target uses (teammate).

## Deviations from the original driver plan
- The plan says the existing pipeline can be reused. The repo contained no such code at the time of this verification run (2026-10-16); only a scaffold and two untracked fetch scripts.
- Scored origins: 114 holds only because the last origin is not yet scorable. Post-release scored origins: 12 under the official 2025-10-20 cut-off (11 under the teammate's date).
- `DDFUELNYH` first-release lag is about 6 days, not 2.
- The local BNM CSV is the 09:00 fixing, not 17:00.

## Exploratory sources (2026-10-17)

| series | source URL | frequency | rows and span | release-date rule | caveat |
|---|---|---|---|---|---|
| nino34 | https://www.cpc.ncep.noaa.gov/data/indices/wksst9120.for | weekly | 2,354 rows, 1981-09-02 to 2026-10-07; values -2.60 to +3.30 | centre (Wednesday) + 7 days | no vintages; recent weeks can be revised. Latest ONI (JAS 2026) +2.16: strong El Nino. |
| rain_palm | https://power.larc.nasa.gov/api/temporal/daily/point | daily, aggregated to weekly (complete Saturday-Friday weeks) | 1,031 weeks, 2007-01-12 to 2026-10-09; 0.48 to 30.37 mm/day | week end + 7 days | no vintages; data run about 3 days behind and near-real-time (GEOS-IT) days can be revised. |
| freight_ppi | https://fred.stlouisfed.org/series/PCU483111483111 | monthly | 460 rows, 1988-06 to 2026-09; 138 rows with ALFRED first-release dates, 322 pre-archive rows on the fallback | ALFRED first release via data/fred.py; pre-archive fallback observation + measured p90 lag (45 days) | US producer price index, a weak proxy for the tanker freight that moves palm and soy oil; free weekly freight data (Baltic Dry, Freightos) is licensed. |
| soyoil_imf | https://fred.stlouisfed.org/series/PSOILUSDM | monthly | 415 rows, 1992-01 to 2026-07; 129 rows with first-release dates (vintages from 2015-11), 286 on the fallback | ALFRED first release via data/fred.py; pre-archive fallback observation + measured p90 lag (328 days) | IMF backfills (one month first released 717 days late) inflate the p90, so pre-2015-11 months enter the information set very late (conservative). |

**Soybean oil price access**

- The CARD biodiesel sheet (https://www.card.iastate.edu/research/biorenewables/tools/hist_bio_gm.aspx) loads its data via JavaScript postbacks and could not be scripted.
- The USDA National Weekly Ag Energy Round-Up is not in the MARS report list (only AMS_3511 and AMS_3668 match), and ESMIS slugs tried returned 404.
- So weekly Iowa crude soybean oil is scripted only from 2018-11 (NW_GR116, then AMS_3511), and the IMF monthly series is the full-history alternative.

## FRED fetcher switch (2026-10-17)

All FRED series on this branch (Brent, DEXMAUS, NY Harbor diesel, freight PPI, IMF soybean oil)
now use the team's shared `src/undercurrent/data/fred.py` (from the `yifei` branch), replacing
this branch's `alfred.py`. Its rules: first-release value and date from ALFRED; before the archive
starts, observation date + the measured 90th-percentile lag (rounded up, archive backfill batches
excluded); dates on or before the observation day moved to the next day. One change was added
here: observations inside the archive window with no first release (missing when first published,
filled in later) are dropped, because their real publication date is unknown. Before this fix they
got the pre-archive fallback, which made them look public too early (6 Brent rows, 3 DEXMAUS rows,
21 NY Harbor diesel rows, mostly June 2024). Every change moved release dates later or removed
rows; none moved a date earlier.
