# Handoff: driver tables for M3 (hierarchical Bayesian driver model)

## Where things are
- Fetch everything: `python -m undercurrent.data.fetch_all` (idempotent; a second run reports `changed False`). Needs `FRED_API_KEY` and `MARS_API_KEY` in `.env`; `--offline` rebuilds clean tables from raw files without network.
- Clean tables (git-ignored): `data/clean/<series_id>.parquet`. Raw snapshots: `data/raw/<id>/<download date>[_<tag>].*` plus `manifest.json` (`iowa_soy` holds the shared soy pulls). Fetch log with the URL and terms link of every fetch (plus row counts where the fetch parses data; prepare prints the rows it writes): `data/raw/fetch_log.jsonl`.
- Config and constants: `configs/drivers.yaml`. Frozen M2 design: `configs/frozen_design.yaml`.
- Alignment: `undercurrent.data.weekly.align_tables` / `to_weekly_asof`. Derived series: `undercurrent.drivers.derive`. Point-in-time panel for one origin: `undercurrent.drivers.panel.weekly_inputs`.

## Schema
Long format: `series_id, observation_date, value, release_date` (+ `release_rule` / `source_report` flags on the non-FRED driver tables). Raw levels in native frequency. Dates are naive calendar dates. No forward fill in the raw tables.

## Tables ready
| series_id | what | span | release rule |
|---|---|---|---|
| `palm_oil` | MPOB CPO, MYR/t | 2008-01-02 .. 2026-10-15 | next MPOB price date |
| `usdmyr_bnm` | BNM 17:00 middle, MYR per USD | 2003-05-02 .. 2026-10-15 | obs + 1 day |
| `usdmyr_dexmaus` | FRED DEXMAUS, MYR per USD | 1971 .. 2026-10-09 | ALFRED first release from 2014-03-18; before: obs + 7 days (measured p90), via data/fred.py |
| `brent` | Brent, USD/bbl | 1987 .. 2026-10-14 | ALFRED first release from 2011-04-06; before: obs + 8 days (measured p90), via data/fred.py |
| `ulsd_nyh_fred` | NY Harbor ULSD, USD/gal | 2006-06-14 .. 2026-10-14 | same as Brent |
| `soyoil_iowa_nwgr116`, `soymeal_rail_iowa_nwgr116`, `soymeal_truck_iowa_nwgr116`, `soybeans_iowa_nwgr116` | ESMIS Iowa processor report midpoints (c/lb, $/short ton, $/bu) | 2018-11-27 .. 2022-02-01 | release = report date |

| `soyoil_iowa_ams3511`, `soymeal_iowa_ams3511` | MARS `AMS_3511`, Iowa rows, range midpoints (c/lb, $/short ton) | 2022-02-11 .. 2026-10-09 | AMS published date (mostly the report-week Friday) |

Not available: the weekly Iowa soybean oil target (2007-). MARS does not serve the old Iowa report (`NW_GR116`) and `AMS_3511` starts in 2022, so the CARD extract from the teammate is still needed. The 2022-02-07 series break is small at the one seam we can measure (oil 0.1, meal 1.0 weekly standard deviations).

## Conventions to follow
- **Information set.** At origin `t` use only rows with `release_date <= t`. Align to Fridays first, then derive. A derived series' release date is the max of its inputs'.
- **Currency.** Targets stay native: palm in MYR/t, soybean oil in USD c/lb; returns are log returns. USD/MYR is no longer a covariate (design change 2026-10-17); it is only a conversion input. `palm_usd = palm_myr / usdmyr` is used only inside POGO and as a diagnostic.
- **Current covariates.** Frozen: `brent`, `pogo`. Exploratory (`configs/exploratory_drivers.yaml`): `nino34`, `nino34_lag26`, `nino34_lag52`, `rain_palm`, `freight_ppi`, `soyoil_imf`, `soyoil_iowa`.
- **Transforms.** `log(brent)`, `pogo = log(palm_usd_t / (ulsd_usd_gal * 312.6))`. `312.6 gal/t` assumes density 0.845 kg/L and is not from an official table; it shifts POGO by a constant only.
- **Units.** 1 USD/t = c/lb x 22.0462; meal is per short ton (907.185 kg).

## Quirks
- MPOB prices are not republished by us; never commit them.
- `usdmyr_bnm` comes from data.gov.my (CC BY 4.0), a republication; 17:00 rows for the most recent day appear a day later. Spot checks against the live BNM API matched on 5 of 5 dates.
- `data/raw/bnm/exchange-rates_0900_middle_to_2026-10-16.csv` (local only, 09:00 fixing, unused) is not the 17:00 rate. Do not mix them.
- FRED releases arrive in weekly batches (Monday for DEXMAUS, Wednesday for Brent and ULSD), so a Friday origin sees these drivers about a week stale.
- FRED rows dated on or before their own observation day are moved to the next day, and in-archive rows with no first release are dropped (`data/fred.py`).
- Series break at 2022-02-07 (Iowa NW_GR116 to national AMS_3511) is flagged in `source_report`; at the one measurable seam it is small (oil 0.1, meal 1.0 weekly standard deviations).
