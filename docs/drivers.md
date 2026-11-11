# Drivers

Candidate drivers for the vegetable oil forecasts, each a series in the data contract (`docs/pipeline.md`) with its own folder under `src/undercurrent/data/`. The first block was screened on palm oil: `configs/chronos2_drivers.yaml` runs the random walk, Chronos-2 alone, Chronos-2 with each driver alone, and with all of them together. The FX and energy block at the end comes from H3L's candidate driver list (Oct 23) and is screened with `undercurrent.analysis.driver_screening` (below).

| Series | What | Source | Frequency | Release date |
|---|---|---|---|---|
| `brent` | Brent crude, USD/bbl | FRED `DCOILBRENTEU` | daily | ALFRED first release (see `docs/brent.md`) |
| `pogo` | palm vs diesel price ratio (both USD/t); the model takes its log | derived from `palm_oil`, `usdmyr_bnm`, `ulsd_nyh_fred` | weekly | the Friday it is built for |
| `usdmyr_bnm` | USD/MYR: converts palm to USD (`palm_oil_usd`, `pogo`) and is on the driver shortlist for palm (`docs/decisions.md`) | Bank Negara Malaysia via data.gov.my (CC BY 4.0) | daily | observation + 1 day |
| `ulsd_nyh_fred` | NY Harbor ULSD diesel, USD/gal, the other half of `pogo` | FRED `DDFUELNYH` (EIA) | daily | ALFRED first release |
| `nino34` | Niño 3.4 sea-surface-temperature anomaly, deg C | NOAA CPC `wksst9120.for` | weekly | week centre + 7 days |
| `nino34_lag26`, `nino34_lag52` | the same series moved 26 / 52 weeks later (dry spells hit yields months later) | derived in `prepare_nino34` | weekly | release + 26 / 52 weeks |
| `rain_palm` | palm-belt rainfall, mm/day | NASA POWER, mean of 5 points | weekly | week end + 7 days |
| `freight_ppi` | US deep sea freight producer price index | FRED `PCU483111483111` (BLS) | monthly | ALFRED first release |
| `soyoil_imf` | global soybean oil price, USD/t | FRED `PSOILUSDM` (IMF) | monthly | ALFRED first release |
| `soyoil_iowa` | Iowa crude soybean oil, cents/lb, from 2018-11 | USDA AMS `NW_GR116`, then `AMS_3511` | weekly | report release date |
| `palm_oil_exports` | Malaysian palm oil export volume, tonnes; the model takes its log | MPOB monthly export table | monthly | 15th of the next month, or the next weekday (conservative; no archive) |
| `brl_usd` | Brazilian real per USD; Brazil is the largest soybean exporter | FRED `DEXBZUS` (Fed H.10) | daily | ALFRED first release |
| `cny_usd` | Chinese yuan per USD; China is the largest soybean importer | FRED `DEXCHUS` (Fed H.10) | daily | ALFRED first release |
| `usd_broad` | nominal broad US dollar index, Jan 2006 = 100 | FRED `DTWEXBGS` (Fed H.10) | daily | ALFRED first release; launched 2019-02-04, so every earlier value is released that day |
| `cad_usd` | Canadian dollar per USD; Canada is the largest canola exporter | FRED `DEXCAUS` (Fed H.10) | daily | ALFRED first release |
| `inr_usd` | Indian rupee per USD; India is the largest vegetable oil importer | FRED `DEXINUS` (Fed H.10) | daily | ALFRED first release |
| `usd_goods` | goods-only broad US dollar index, Jan 1997 = 100, 1995 to 2019-12-31 | FRED `DTWEXB` (Fed H.10) | daily | ALFRED first release (from 2014-03) |
| `usd_index` | broad US dollar index: `usd_goods` before 2019-02-04, `usd_broad` rescaled by k after | derived in `prepare_usd_index` | daily | each row keeps its source's release date |
| `diesel_gulf` | US Gulf Coast ULSD diesel, USD/gal | FRED `DDFUELUSGULF` (EIA) | daily | ALFRED first release |
| `natural_gas` | Henry Hub natural gas spot, USD/MMBtu | FRED `DHHNGSP` (EIA) | daily | ALFRED first release |
| `corn` | Iowa corn cash price, USD/bushel | CARD (Iowa State) ethanol operating margins sheet, `hist_eth_gm.csv` (CARD does not name its source) | daily | observation + 7 days (conservative; no vintages) |
| `soybeans` | Iowa soybean cash price, USD/bushel | USDA AMS Grain Transportation Report, Table 2 (`GTRTable2A_B.xlsx`), IA to Gulf origin price | weekly | observation + 7 days (the report comes out the next Thursday) |
| `wheat` | Kansas hard red winter wheat cash price, USD/bushel | USDA AMS Grain Transportation Report, Table 2, KS to Gulf origin price | weekly | observation + 7 days |

## Run

Each series has `fetch_<id>.py` (downloads to `data/raw/<id>/` with a manifest) and `prepare_<id>.py` (builds `data/clean/<id>.parquet` offline). Order matters only for `pogo`, which needs its three inputs first. `FRED_API_KEY` and, for `soyoil_iowa`, `MARS_API_KEY` go in `.env`.

```bash
for s in brent palm_oil ulsd_nyh_fred usdmyr_bnm freight_ppi soyoil_imf nino34 rain_palm soyoil_iowa; do
  python -m undercurrent.data.$s.fetch_$s
  python -m undercurrent.data.$s.prepare_$s
done
python -m undercurrent.data.pogo.prepare_pogo
python -m undercurrent.backtest.run --config configs/chronos2_drivers.yaml
```

On a laptop CPU set `OMP_NUM_THREADS=2` first: full-core runs have shut a laptop down. A 7-origin smoke test of all 11 models takes about 35 seconds on 2 threads.

The FX and energy block:

```bash
for s in brl_usd cny_usd cad_usd inr_usd usd_goods usd_broad diesel_gulf natural_gas; do
  python -m undercurrent.data.$s.fetch_$s
  python -m undercurrent.data.$s.prepare_$s
done
python -m undercurrent.data.usd_index.prepare_usd_index
```

Corn, from the same CARD site as the soybean oil target:

```bash
python -m undercurrent.data.corn.fetch_corn
python -m undercurrent.data.corn.prepare_corn
```

Soybeans and wheat, from USDA's Grain Transportation Report (`data/gtr.py`). Each prepare drops one-week basis spikes, weeks where the cash price jumps for one week against the futures price in the same file and then returns; it prints the weeks it drops:

```bash
for s in soybeans wheat; do
  python -m undercurrent.data.$s.fetch_$s
  python -m undercurrent.data.$s.prepare_$s
done
```

## Screening

`python -m undercurrent.analysis.driver_screening --target <id> --drivers <id> ... [--split 2016-01-01]` tests each driver against one target on weekly changes: log returns for always-positive series, plain differences for Niño 3.4 and rainfall (`positive: false` in `configs/series.yaml`). It runs a Granger test (does the driver's past add to an AR model of the target; HC3 errors), the cross-correlation at lags −13 to 13 weeks (raw, and after prewhitening with an AR filter fitted to the driver), the lag 1 to 13 correlations (95% moving-block bootstrap interval, 4-week blocks) and a predictive regression at 1, 2, 4, 8 and 13 weeks (slope and R², 95% moving-block bootstrap intervals, blocks of twice the horizon and at least 4 weeks). P-values are Holm-adjusted across drivers. These use each driver's values as released by each Friday; only the driver-to-driver correlations (`driver_corr.csv`) place each driver in the week its values describe. Drivers are chosen on the selection window only, the weeks before the first backtest origin (`--split`, 2016-01-01); the later windows are descriptive. Tables go to `results/driver_screening/<target>/`.

`python -m undercurrent.analysis.driver_study --targets <id> ... --drivers <id> ... [--split 2016-01-01]` writes the driver study, `reports/driver_study.md`: one card per driver with the Granger test, the lag 1 to 13 correlations, the predictive regression at 1, 2, 4, 8 and 13 weeks and its correlations with the kept drivers, all on the selection window only, and one figure per driver and target in `reports/figures/driver_study/`. Above the cards: a heatmap of every lag correlation (`cross_correlation_overview.png`), the univariate Granger tests, a multivariate Granger test (each driver's lags given the other drivers' lags, lag order by BIC up to 4), a driver-to-driver Granger matrix, the final driver selection with the corn / wheat rule of 2026-11-10 (`docs/decisions.md`), and R² at 13 vs 8 weeks with a paired bootstrap interval. Decisions and reasons come from `configs/driver_shortlist.yaml`. Without arguments it runs the study's two targets (`palm_oil_usd`, `soybean_oil`) and 15 drivers.

## Notes and limits

- **Information set.** Every value enters at its release date. FRED series use first releases from ALFRED; before the archive starts, release is observation + the measured 90th-percentile lag (`data/fred.py`). Months with no first release inside the archive are dropped.
- **No vintages.** Niño 3.4, rainfall, corn, soybeans and wheat are republished and revised without a history, so they use a conservative 7-day lag and today's values. The rain points (Johor, Pahang, Sabah, Riau, Central Kalimantan) are hand-picked and unweighted.
- **Early IMF months.** The IMF series was backfilled in bulk, so its measured lag is 328 days: months before 2015-11 enter very late. Safe, but it blunts this driver at early forecast dates.
- **POGO constant.** `GAL_PER_TONNE_ULSD = 312.6` assumes a diesel density of 0.845 kg/L and is not from an official table. It shifts log POGO by a constant, which the model rescales away.
- **Freight.** The PPI is a US index, a weak proxy for the tanker freight that moves vegetable oils; free weekly freight data (Baltic Dry, Freightos) is licensed.
- **Iowa seam.** `NW_GR116` ends 2022-02-01 and `AMS_3511` starts 2022-02-11; the one measurable seam moved oil by 0.5%.
- **Dollar index.** Use `usd_index`, not `usd_broad`. The Federal Reserve launched `DTWEXBGS` on 2019-02-04 and back-calculated it to 2006, so `usd_broad` releases every earlier value that day (`introduced` in `data/fred.py`) and is missing at earlier origins. `usd_index` is the goods-only `usd_goods` (`DTWEXB`, published at the time) before 2019-02-04 and the goods-and-services `usd_broad` after, times k, the goods / broad ratio on the last common day on or before the switch. Pre-switch rows keep goods release dates, so k never reaches back into them.
- **Diesel twice.** `diesel_gulf` and `ulsd_nyh_fred` are the same product at two US hubs, near duplicates. A model should use one of them.
- **Earlier result.** In a longer study on the `data/drivers` branch (114 scored origins, 95% moving-block bootstrap), none of these drivers, alone or together, gave a detectable improvement over Chronos-2 alone.
