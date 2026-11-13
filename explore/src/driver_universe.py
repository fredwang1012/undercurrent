"""Download the candidate drivers of the wide driver search into ``explore/data``.

The universe is fixed by rule (README, "Wide driver search"): FRED daily and weekly
series by popularity and history, ECB reference rates for currencies FRED lacks, NOAA
climate indices, CFTC positions and the CARD ethanol sheet. Every series ends up in the
project's data contract (``series_id, observation_date, value, release_date``), so the
weekly as-of rule of the main package applies unchanged.

Writes
------
``explore/data/raw/driver_search/``   one file per source download (FRED: one CSV per series)
``explore/data/clean/driver_search.parquet``     contract rows of every series
``explore/data/clean/driver_search_meta.csv``    one row per series: source, title, unit, checks
``explore/data/clean/palm_oil_usd.parquet``      the palm target in USD (MPOB / BNM rate)

Usage (from the repository root; needs ``FRED_API_KEY`` in ``.env``)::

    python explore/src/driver_universe.py            # resumes: files already present are kept
"""

from __future__ import annotations

import io
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from undercurrent.data.common import get_with_retry
from undercurrent.data.fred import build_table, fred_get, get_api_key
from undercurrent.data.palm_oil_usd.prepare_palm_oil_usd import build_palm_oil_usd
from undercurrent.data.schema import read_clean, write_clean
from undercurrent.data.usdmyr_bnm.fetch_usdmyr_bnm import URL as BNM_URL
from undercurrent.data.usdmyr_bnm.fetch_usdmyr_bnm import parse_datagovmy
from undercurrent.paths import DATA_DIR as MAIN_DATA_DIR

EXPLORE_ROOT = Path(__file__).resolve().parents[1]
RAW = EXPLORE_ROOT / "data" / "raw" / "driver_search"
CLEAN = EXPLORE_ROOT / "data" / "clean"

# Universe rule for FRED (README).
MIN_POPULARITY = 10
LATEST_START = "2007-01-05"
EARLIEST_END = "2026-06-01"
VINTAGES_PER_CALL = 1500
OBS_FROM = "2004-01-01"  # history downloaded; features need one year before 2008
HEADERS = {"User-Agent": "Mozilla/5.0 (academic research)"}

ECB_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip"
ECB_CURRENCIES = ["IDR", "PHP", "TRY", "PLN", "HUF", "CZK", "ILS"]
CPC_SST_URL = "https://www.cpc.ncep.noaa.gov/data/indices/wksst9120.for"
CPC_DAILY_URL = (
    "https://ftp.cpc.ncep.noaa.gov/cwlinks/norm.daily.{name}.index.b500101.current.ascii"
)
CFTC_URL = "https://www.cftc.gov/files/dea/history/deacot{year}.zip"
CARD_URL = "https://www.card.iastate.edu/tools/operating-margins/ethanol/data/hist_eth_gm.csv"

# CFTC contract market code -> short name (legacy futures-only report).
CFTC_MARKETS = {
    "007601": "soybean_oil",
    "005602": "soybeans",
    "026603": "soybean_meal",
    "002602": "corn",
    "001602": "wheat_srw",
    "067651": "wti_crude",
    "022651": "ny_ulsd",
    "023651": "natural_gas",
    "088691": "gold",
    "080732": "sugar11",
    "033661": "cotton",
    "098662": "usd_index",
}


def download(url: str, path: Path) -> bytes:
    """GET ``url`` once and keep the bytes in ``path`` (a later run reads the file)."""
    if path.exists():
        return path.read_bytes()
    response = get_with_retry(url, headers=HEADERS)
    response.raise_for_status()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(response.content)
    return response.content


def contract(series_id: str, obs, value, release) -> pd.DataFrame:
    frame = pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": pd.to_datetime(obs),
            "value": np.asarray(value, dtype=float),
            "release_date": pd.to_datetime(release),
        }
    )
    return frame.dropna().drop_duplicates(["series_id", "observation_date"])


# ----------------------------------------------------------------------------- FRED


def fred_universe(key: str) -> pd.DataFrame:
    """Every daily or weekly FRED series that meets the universe rule."""
    path = RAW / "fred_universe.csv"
    if path.exists():
        return pd.read_csv(path)
    rows = []
    for tag in ("daily", "weekly"):
        offset = 0
        while True:
            page = fred_get(
                "tags/series",
                key,
                tag_names=tag,
                limit=1000,
                offset=offset,
                order_by="popularity",
                sort_order="desc",
            )
            rows += page["seriess"]
            offset += 1000
            # Pages come in falling popularity, so stop at the first page below the threshold.
            if len(page["seriess"]) < 1000 or page["seriess"][-1]["popularity"] < MIN_POPULARITY:
                break
            time.sleep(0.6)
    frame = pd.DataFrame(rows).drop_duplicates("id")
    keep = (
        (frame["popularity"] >= MIN_POPULARITY)
        & (pd.to_datetime(frame["observation_start"]) <= LATEST_START)
        & (pd.to_datetime(frame["observation_end"]) >= EARLIEST_END)
        & frame["frequency_short"].isin(["D", "W"])
    )
    frame = frame.loc[
        keep,
        [
            "id",
            "title",
            "frequency_short",
            "units",
            "popularity",
            "observation_start",
            "observation_end",
        ],
    ].sort_values("id")
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False)
    return frame


def _observations(key: str, fred_id: str, column: str, **params) -> pd.DataFrame:
    payload = fred_get(
        "series/observations", key, series_id=fred_id, observation_start=OBS_FROM, **params
    )
    rows = [
        (o["date"], float(o["value"]), o["realtime_start"])
        for o in payload["observations"]
        if o.get("value") not in (None, ".")
    ]
    frame = pd.DataFrame(rows, columns=["observation_date", column, "realtime_start"])
    frame["observation_date"] = pd.to_datetime(frame["observation_date"])
    frame["realtime_start"] = pd.to_datetime(frame["realtime_start"])
    return frame


def _first_release(key: str, fred_id: str) -> pd.DataFrame:
    """First-release rows; FRED refuses more than 2,000 vintage dates per call, so long
    archives are read in slices of vintage dates and the earliest release per day is kept."""
    try:
        return _observations(
            key,
            fred_id,
            "value_first_release",
            output_type=4,
            realtime_start="1776-07-04",
            realtime_end="9999-12-31",
        )
    except SystemExit as exc:
        if "vintage dates" not in str(exc):
            raise
    vintages = fred_get("series/vintagedates", key, series_id=fred_id, limit=10000)["vintage_dates"]
    parts = []
    for i in range(0, len(vintages), VINTAGES_PER_CALL):
        chunk = vintages[i : i + VINTAGES_PER_CALL]
        parts.append(
            _observations(
                key,
                fred_id,
                "value_first_release",
                output_type=4,
                realtime_start=chunk[0],
                realtime_end=chunk[-1],
            )
        )
    rows = pd.concat(parts).sort_values(["observation_date", "realtime_start"])
    return rows.drop_duplicates("observation_date", keep="first").reset_index(drop=True)


def _fetch_one(key: str, fred_id: str, path: Path) -> str:
    """Download one series to ``path`` (latest vintage, first releases, release dates)."""
    try:
        latest = _observations(key, fred_id, "value_latest").drop(columns="realtime_start")
        first = _first_release(key, fred_id).rename(columns={"realtime_start": "release_date"})
        table, stats = build_table(latest, first)
        table["archive_start"] = stats["archive_start"]
        path.parent.mkdir(parents=True, exist_ok=True)
        table.to_csv(path, index=False, date_format="%Y-%m-%d")
        return "ok"
    except (SystemExit, ValueError, RuntimeError, KeyError) as exc:
        return f"skipped: {type(exc).__name__}: {str(exc)[:80]}"


def fetch_fred(key: str, universe: pd.DataFrame) -> tuple[list[pd.DataFrame], list[dict]]:
    """First-release values and release dates for every universe series (one CSV each).

    Two downloads run side by side, inside FRED's limit of 120 calls a minute.
    """
    paths = {row.id: RAW / "fred" / f"{row.id}.csv" for row in universe.itertuples(index=False)}
    todo = [fid for fid, path in paths.items() if not path.exists()]
    status = dict.fromkeys(paths, "ok")
    with ThreadPoolExecutor(max_workers=2) as pool:
        for n, (fid, result) in enumerate(
            zip(todo, pool.map(lambda f: _fetch_one(key, f, paths[f]), todo), strict=True), 1
        ):
            status[fid] = result
            if n % 25 == 0:
                print(f"  FRED {n}/{len(todo)}", flush=True)
    frames, meta = [], []
    for row in universe.itertuples(index=False):
        sid = f"fred_{row.id.lower()}"
        info = {
            "series_id": sid,
            "source": "FRED",
            "source_id": row.id,
            "title": row.title,
            "units": row.units,
            "frequency": row.frequency_short,
            "popularity": row.popularity,
            "status": status[row.id],
        }
        if paths[row.id].exists():
            table = pd.read_csv(paths[row.id], parse_dates=["observation_date", "release_date"])
            frames.append(
                contract(
                    sid,
                    table["observation_date"],
                    table["value_first_release"],
                    table["release_date"],
                )
            )
            window = table[
                (table["observation_date"] >= "2007-01-01")
                & (table["observation_date"] <= "2020-12-31")
            ]
            info["archive_start"] = str(table["archive_start"].iloc[0])
            info["fallback_share_2007_2020"] = float(
                (window["release_date_source"] == "fallback").mean()
            )
        meta.append(info)
    return frames, meta


# ----------------------------------------------------------------------------- other sources


def fetch_ecb() -> tuple[list[pd.DataFrame], list[dict]]:
    raw = download(ECB_URL, RAW / "ecb_eurofxref_hist.zip")
    wide = pd.read_csv(
        zipfile.ZipFile(io.BytesIO(raw)).open("eurofxref-hist.csv"), na_values=["N/A"]
    )
    wide["Date"] = pd.to_datetime(wide["Date"])
    wide = wide[wide["Date"] >= OBS_FROM].sort_values("Date")
    frames, meta = [], []
    for cur in ECB_CURRENCIES:
        per_usd = pd.to_numeric(wide[cur], errors="coerce") / pd.to_numeric(
            wide["USD"], errors="coerce"
        )
        sid = f"ecb_{cur.lower()}_usd"
        frames.append(contract(sid, wide["Date"], per_usd, wide["Date"] + pd.Timedelta(days=1)))
        meta.append(
            {
                "series_id": sid,
                "source": "ECB reference rates",
                "source_id": cur,
                "title": f"{cur} per US dollar (cross of ECB euro reference rates)",
                "units": f"{cur} per USD",
                "frequency": "D",
                "status": "ok",
            }
        )
    return frames, meta


def fetch_cpc() -> tuple[list[pd.DataFrame], list[dict]]:
    frames, meta = [], []
    text = download(CPC_SST_URL, RAW / "cpc_wksst9120.for").decode()
    rows = []
    for line in text.splitlines()[4:]:
        date = pd.to_datetime(line[1:10], format="%d%b%Y", errors="coerce")
        if pd.isna(date):
            continue
        # Fixed width: each region is "SST" (9 chars) then "SSTA" (4 chars).
        rows.append([date] + [float(line[19 + 13 * k : 23 + 13 * k]) for k in range(4)])
    sst = pd.DataFrame(rows, columns=["date", "nino12", "nino3", "nino34", "nino4"])
    for name in ["nino12", "nino3", "nino34", "nino4"]:
        sid = f"cpc_{name}_ssta"
        frames.append(contract(sid, sst["date"], sst[name], sst["date"] + pd.Timedelta(days=7)))
        meta.append(
            {
                "series_id": sid,
                "source": "NOAA CPC",
                "source_id": name,
                "title": f"Weekly SST anomaly, region {name}",
                "units": "degrees C anomaly",
                "frequency": "W",
                "status": "ok",
            }
        )
    for name in ["ao", "nao", "pna"]:
        text = download(CPC_DAILY_URL.format(name=name), RAW / f"cpc_daily_{name}.txt").decode()
        daily = pd.read_csv(io.StringIO(text), sep=r"\s+", header=None, names=["y", "m", "d", "v"])
        dates = pd.to_datetime(dict(year=daily.y, month=daily.m, day=daily.d), errors="coerce")
        ok = dates >= OBS_FROM
        sid = f"cpc_{name}_daily"
        frames.append(
            contract(
                sid,
                dates[ok],
                pd.to_numeric(daily.v, errors="coerce")[ok],
                dates[ok] + pd.Timedelta(days=7),
            )
        )
        meta.append(
            {
                "series_id": sid,
                "source": "NOAA CPC",
                "source_id": name,
                "title": f"Daily {name.upper()} index",
                "units": "standardized index",
                "frequency": "D",
                "status": "ok",
            }
        )
    return frames, meta


CFTC_COLUMNS = [
    "As of Date in Form YYYY-MM-DD",
    "Open Interest (All)",
    "Noncommercial Positions-Long (All)",
    "Noncommercial Positions-Short (All)",
]


def fetch_cftc() -> tuple[list[pd.DataFrame], list[dict]]:
    parts = []
    for year in range(2005, 2027):
        raw = download(CFTC_URL.format(year=year), RAW / "cftc" / f"deacot{year}.zip")
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            table = pd.read_csv(
                archive.open(archive.namelist()[0]),
                low_memory=False,
                dtype={"CFTC Contract Market Code": str},
            )
        table.columns = [c.strip() for c in table.columns]
        code = table["CFTC Contract Market Code"].str.strip().str.zfill(6)
        table = table.loc[code.isin(CFTC_MARKETS), CFTC_COLUMNS]
        parts.append(
            pd.DataFrame(
                {
                    "code": code[code.isin(CFTC_MARKETS)],
                    "date": pd.to_datetime(table["As of Date in Form YYYY-MM-DD"]),
                    "oi": pd.to_numeric(table["Open Interest (All)"], errors="coerce"),
                    "net": pd.to_numeric(
                        table["Noncommercial Positions-Long (All)"], errors="coerce"
                    )
                    - pd.to_numeric(table["Noncommercial Positions-Short (All)"], errors="coerce"),
                }
            )
        )
    cot = pd.concat(parts).dropna().sort_values(["code", "date"])
    frames, meta = [], []
    for code, name in CFTC_MARKETS.items():
        sub = cot[cot["code"] == code].drop_duplicates("date")
        release = sub["date"] + pd.Timedelta(days=4)
        for kind, values, unit in [
            ("spec_net_share", sub["net"] / sub["oi"], "share of open interest"),
            ("open_interest", sub["oi"], "contracts"),
        ]:
            sid = f"cftc_{name}_{kind}"
            frames.append(contract(sid, sub["date"], values, release))
            meta.append(
                {
                    "series_id": sid,
                    "source": "CFTC COT legacy futures-only",
                    "source_id": code,
                    "title": f"{name}: {kind.replace('_', ' ')}",
                    "units": unit,
                    "frequency": "W",
                    "status": "ok",
                }
            )
    return frames, meta


def fetch_card() -> tuple[list[pd.DataFrame], list[dict]]:
    raw = download(CARD_URL, RAW / "card_hist_eth_gm.csv")
    sheet = pd.read_csv(io.BytesIO(raw))
    dates = pd.to_datetime(sheet["date"], format="%m/%d/%Y")
    frames, meta = [], []
    columns = {
        "ethanol_price": "USD per gallon",
        "ddgs_price": "USD per ton",
        "ng_price": "USD per MMBtu",
        "margin_opcost": "USD per gallon margin",
    }
    for column, unit in columns.items():
        sid = f"card_{column}"
        frames.append(contract(sid, dates, sheet[column], dates + pd.Timedelta(days=7)))
        meta.append(
            {
                "series_id": sid,
                "source": "CARD ethanol operating margins",
                "source_id": column,
                "title": f"Iowa {column.replace('_', ' ')}",
                "units": unit,
                "frequency": "D",
                "status": "ok",
            }
        )
    return frames, meta


def build_palm_usd() -> None:
    """The palm target in USD, as on main, from the local MPOB table and the BNM rate."""
    raw = download(BNM_URL, RAW / "bnm_daily_1700.parquet")
    usdmyr = parse_datagovmy(raw)
    palm = read_clean(MAIN_DATA_DIR / "clean" / "palm_oil.parquet")
    out = write_clean(build_palm_oil_usd(palm, usdmyr), CLEAN / "palm_oil_usd.parquet")
    print(f"palm_oil_usd: {len(out)} rows to {out.observation_date.max().date()}")


def main() -> None:
    key = get_api_key()
    build_palm_usd()
    frames, meta = [], []
    for name, fetch in [
        ("ECB", fetch_ecb),
        ("CPC", fetch_cpc),
        ("CFTC", fetch_cftc),
        ("CARD", fetch_card),
    ]:
        f, m = fetch()
        frames += f
        meta += m
        print(f"{name}: {len(f)} series", flush=True)
    universe = fred_universe(key)
    print(f"FRED universe: {len(universe)} series", flush=True)
    f, m = fetch_fred(key, universe)
    frames += f
    meta += m
    table = pd.concat(frames, ignore_index=True)
    table = table[table["release_date"] >= table["observation_date"]]
    table.to_parquet(CLEAN / "driver_search.parquet", index=False)
    pd.DataFrame(meta).to_csv(CLEAN / "driver_search_meta.csv", index=False)
    done = pd.DataFrame(meta)
    print(
        f"{table.series_id.nunique()} series written; "
        f"{(done.status != 'ok').sum()} FRED series skipped"
    )


if __name__ == "__main__":
    main()
