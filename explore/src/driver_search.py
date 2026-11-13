"""Wide driver search: screen every candidate driver, with a placebo for chance passes.

Protocol: README, "Wide driver search" (registered before the first run). In short, each
driver feature known at the origin is tested as a predictor of the target's next h-week log
return, on a discovery window (2008-2015) and a confirmation window (2016-2020). A test
passes with |t| >= 3 in discovery and a same-sign |t| >= 1.645 in confirmation. The same
search on circularly shifted drivers gives the number of passes expected by chance.

Usage (from the repository root, after ``explore/src/driver_universe.py``)::

    python explore/src/driver_search.py
    python explore/src/driver_search.py --drop-crises    # robustness, added after the first run
    python explore/src/driver_search.py --common-shift   # stricter placebo, added after the first run
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from undercurrent.data.schema import read_clean
from undercurrent.data.weekly import to_weekly_asof, weekly_calendar
from undercurrent.paths import DATA_DIR as MAIN_DATA_DIR

EXPLORE_ROOT = Path(__file__).resolve().parents[1]
CLEAN = EXPLORE_ROOT / "data" / "clean"
OUT = EXPLORE_ROOT / "results" / "driver_search"

HORIZONS = [1, 2, 4, 8, 13]
PANEL = ("2006-01-06", "2020-12-25")  # weeks loaded (features need a year of history)
COVER_FROM = "2007-01-05"  # every driver must have a value from this week
DISCOVERY = ("2008-01-04", "2015-12-25")
CONFIRMATION = ("2016-01-01", "2020-12-25")
T_DISCOVERY, T_CONFIRMATION = 3.0, 1.645
MIN_DISTINCT = 100
N_PLACEBO, MIN_SHIFT, SEED = 200, 52, 20261111
#: Robustness run (added after the first result): origins inside the two crisis episodes are
#: left out, 2008-07 to 2009-06 as in main's driver study and the 2020 pandemic months.
CRISES = [("2008-07-01", "2009-06-30"), ("2020-02-01", "2020-06-30")]
TARGETS = {
    "soybean_oil": MAIN_DATA_DIR / "clean" / "soybean_oil.parquet",
    "palm_oil_usd": CLEAN / "palm_oil_usd.parquet",
}


def weekly_panel(weeks: pd.DatetimeIndex) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Weekly as-of value of every driver (weeks x drivers) and the metadata of those kept."""
    table = pd.read_parquet(CLEAN / "driver_search.parquet")
    meta = pd.read_csv(CLEAN / "driver_search_meta.csv").set_index("series_id")
    columns = {
        sid: to_weekly_asof(frame, weeks)["value"] for sid, frame in table.groupby("series_id")
    }
    panel = pd.DataFrame(columns, index=weeks)
    covered = panel.loc[COVER_FROM:].notna().all()
    return panel.loc[:, covered], meta.loc[covered[covered].index]


def features(panel: pd.DataFrame, meta: pd.DataFrame) -> dict[tuple[str, int], pd.DataFrame]:
    """Feature tables keyed by (kind, horizon); ``lvl`` and ``chg_1`` do not depend on h."""
    positive = panel.min() > 0
    percent = meta["units"].fillna("").str.lower().str.contains("percent|%")
    use_log = positive & ~percent.reindex(panel.columns).fillna(False)
    v = panel.copy()
    v.loc[:, use_log] = np.log(panel.loc[:, use_log])
    past = v.shift(1).rolling(52)
    level = (v - past.mean()) / past.std().replace(0, np.nan)
    out = {}
    for h in HORIZONS:
        out[("chg_h", h)] = v - v.shift(h)
        out[("lvl", h)] = level
        if h > 1:
            out[("chg_1", h)] = v - v.shift(1)
    return out


def hac_t(x: np.ndarray, y: np.ndarray, lags: int) -> np.ndarray:
    """Newey-West t value of the OLS slope of ``y`` on each column of ``x``."""
    xc = x - x.mean(axis=0)
    yc = y - y.mean()
    sxx = (xc**2).sum(axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):  # a constant column gives NaN
        beta = xc.T @ yc / sxx
        u = xc * (yc[:, None] - xc * beta)
        s = (u**2).sum(axis=0)
        for lag in range(1, lags + 1):
            s += 2 * (1 - lag / (lags + 1)) * (u[lag:] * u[:-lag]).sum(axis=0)
        return beta / (np.sqrt(s) / sxx)


def window_rows(
    weeks: pd.DatetimeIndex,
    window: tuple[str, str],
    h: int,
    y: np.ndarray,
    drop_crises: bool = False,
) -> np.ndarray:
    """Rows inside ``window`` whose h-week outcome is known by the window's end."""
    last_origin = pd.Timestamp(window[1]) - pd.Timedelta(weeks=h)
    keep = (weeks >= window[0]) & (weeks <= last_origin) & ~np.isnan(y)
    if drop_crises:
        for start, end in CRISES:
            keep &= ~((weeks >= start) & (weeks <= end))
    return np.flatnonzero(keep)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--drop-crises",
        action="store_true",
        help="leave out origins in 2008-07 to 2009-06 and 2020-02 to 2020-06",
    )
    parser.add_argument(
        "--common-shift",
        action="store_true",
        help="placebo shifts every driver by the same offset (all offsets are run), "
        "which keeps the drivers' correlation with each other",
    )
    args = parser.parse_args()
    suffix = ("_no_crises" if args.drop_crises else "") + (
        "_common_shift" if args.common_shift else ""
    )
    out_dir = OUT.with_name(OUT.name + suffix)
    weeks = weekly_calendar(*PANEL)
    panel, meta = weekly_panel(weeks)
    feats = features(panel, meta)
    inside = weeks >= DISCOVERY[0]  # rows the placebo shifts within
    span = int(inside.sum())
    print(f"{panel.shape[1]} drivers with full coverage; {span} weeks from {DISCOVERY[0]}")

    targets = {}
    for name, path in TARGETS.items():
        frame = read_clean(path)
        targets[name] = np.log(to_weekly_asof(frame[frame.series_id == name], weeks)["value"])

    # Features that are testable (enough distinct values in discovery), as arrays.
    disc_mask = (weeks >= DISCOVERY[0]) & (weeks <= DISCOVERY[1])
    arrays = {}
    for key, table in feats.items():
        block = table.loc[inside]
        ok = block.notna().all() & (table.loc[disc_mask].nunique() >= MIN_DISTINCT)
        arrays[key] = (block.loc[:, ok].to_numpy(), list(block.columns[ok]))
    weeks_in = weeks[inside]

    def run(shift: dict[str, int] | None) -> pd.DataFrame:
        rows = []
        for (kind, h), (x, names) in arrays.items():
            if shift is not None:
                offsets = np.array([shift[n] for n in names])
                x = x[(np.arange(span)[:, None] - offsets[None, :]) % span, np.arange(len(names))]
            lags = max(2 * h, 4)
            for target, log_price in targets.items():
                y = (log_price.shift(-h) - log_price).to_numpy()[inside]
                d = window_rows(weeks_in, DISCOVERY, h, y, args.drop_crises)
                c = window_rows(weeks_in, CONFIRMATION, h, y, args.drop_crises)
                rows.append(
                    pd.DataFrame(
                        {
                            "series_id": names,
                            "feature": kind,
                            "horizon": h,
                            "target": target,
                            "t_discovery": hac_t(x[d], y[d], lags),
                            "t_confirmation": hac_t(x[c], y[c], lags),
                            "n_discovery": len(d),
                            "n_confirmation": len(c),
                        }
                    )
                )
        out = pd.concat(rows, ignore_index=True)
        out["hit_discovery"] = out.t_discovery.abs() >= T_DISCOVERY
        out["passed"] = out.hit_discovery & (
            np.sign(out.t_discovery) * out.t_confirmation >= T_CONFIRMATION
        )
        return out

    real = run(None)
    rng = np.random.default_rng(SEED)
    if args.common_shift:
        shifts = [
            dict.fromkeys(panel.columns, offset)
            for offset in range(MIN_SHIFT, span - MIN_SHIFT + 1)
        ]
    else:
        shifts = [
            {name: int(rng.integers(MIN_SHIFT, span - MIN_SHIFT)) for name in panel.columns}
            for _ in range(N_PLACEBO)
        ]
    placebo = []
    for rep, shift in enumerate(shifts):
        fake = run(shift)
        placebo.append(
            {
                "replication": rep,
                "hits_discovery": int(fake.hit_discovery.sum()),
                "passes": int(fake.passed.sum()),
                "drivers_passing": int(fake[fake.passed].series_id.nunique()),
                **{f"passes_{t}": int(fake[fake.target == t].passed.sum()) for t in targets},
            }
        )
    placebo = pd.DataFrame(placebo)

    out_dir.mkdir(parents=True, exist_ok=True)
    real.to_csv(out_dir / "tests.csv", index=False)
    placebo.to_csv(out_dir / "placebo.csv", index=False)
    passes = real[real.passed].merge(
        meta.rename_axis("series_id").reset_index(), on="series_id", how="left"
    )
    passes = passes.sort_values("t_discovery", key=np.abs, ascending=False)
    keep = [
        "series_id",
        "title",
        "source",
        "feature",
        "horizon",
        "target",
        "t_discovery",
        "t_confirmation",
        "archive_start",
        "fallback_share_2007_2020",
    ]
    passes[[c for c in keep if c in passes.columns]].to_csv(out_dir / "passes.csv", index=False)

    def line(label: str, value: int, column: str) -> str:
        p = placebo[column]
        return (
            f"{label}: real {value}; placebo mean {p.mean():.1f}, median {p.median():.0f}, "
            f"95th percentile {p.quantile(0.95):.0f}, share of placebo runs >= real "
            f"{(p >= value).mean():.3f}"
        )

    print(f"{len(real)} tests on {real.series_id.nunique()} drivers")
    print(line("discovery hits (|t| >= 3)", int(real.hit_discovery.sum()), "hits_discovery"))
    print(line("passes (discovery and confirmation)", int(real.passed.sum()), "passes"))
    print(
        line("drivers with a pass", int(real[real.passed].series_id.nunique()), "drivers_passing")
    )
    for t in targets:
        print(line(f"passes, {t}", int(real[real.target == t].passed.sum()), f"passes_{t}"))


if __name__ == "__main__":
    main()
