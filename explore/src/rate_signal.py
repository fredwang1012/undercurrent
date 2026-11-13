"""Rate signal backtest: the 2-year Treasury yield through both project routes, by period.

Protocol: README, "Rate signal backtest" (registered before the run). Models, origins and
scoring are the main package's (``undercurrent.backtest.runner``, ``undercurrent.models``);
this file only wires them to the driver found by the wide driver search and adds the three
models of the 2026-11-11 diagnosis (EWMA random walk, robust BPS, quantile average).

Forecast tables are cached per model and horizon in ``explore/results/rate_signal/partial``,
so a stopped run resumes.

Usage (from the repository root, after ``explore/src/driver_universe.py``)::

    python explore/src/rate_signal.py                 # registered run
    python explore/src/rate_signal.py --placebo 104   # negative control: yield shifted 104 weeks
"""

# ruff: noqa: B023  (each lambda is called inside ``cached`` before the loop moves on)

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from random_walk_ewma import RandomWalkEWMA

from undercurrent.backtest.evaluate import block_bootstrap_ci
from undercurrent.backtest.metrics import quantile_columns, score
from undercurrent.backtest.runner import (
    make_origins,
    outcomes,
    resolved_before,
    run_backtest,
    run_combination,
)
from undercurrent.data.schema import read_clean
from undercurrent.data.weekly import to_weekly_asof, weekly_calendar
from undercurrent.models.bps import BPS
from undercurrent.models.chronos2 import Chronos2
from undercurrent.models.combination import CombinationInput, LinearPool
from undercurrent.models.driver_model import DriverModel
from undercurrent.models.random_walk import RandomWalk
from undercurrent.paths import DATA_DIR as MAIN_DATA_DIR

EXPLORE_ROOT = Path(__file__).resolve().parents[1]
CLEAN = EXPLORE_ROOT / "data" / "clean"
TARGETS = {
    "soybean_oil": MAIN_DATA_DIR / "clean" / "soybean_oil.parquet",
    "palm_oil_usd": CLEAN / "palm_oil_usd.parquet",
}
DRIVER = "fred_dgs2"
HORIZONS = [13, 4]
ORIGIN_START, STEP_WEEKS, WARMUP = "2016-01-01", 4, 26
LEVELS = np.round(np.arange(0.01, 0.995, 0.01), 2)
COLS = quantile_columns(LEVELS)
CHRONOS = {"model_id": "amazon/chronos-2", "revision": "29ec3766d36d6f73f0696f85560a422f50e8498c"}
HALFLIFE, CLIP, PRIOR_VAR = 26, 3.0, 0.0625  # robust BPS, as in the 2026-11-11 diagnosis
REFERENCE = "m1_chronos2"
PERIODS = {
    "calm 2018-19": ("2017-12-01", "2019-12-31"),
    "shock 2020-22": ("2020-01-01", "2022-12-31"),
    "recent 2023-26": ("2023-01-01", "2026-12-31"),
    "test (from 2021)": ("2021-01-01", "2026-12-31"),
    "all scored": ("2017-12-01", "2026-12-31"),
}


def weekly_target(name: str, path: Path) -> pd.Series:
    """Weekly as-of prices of one target, from its first week."""
    frame = read_clean(path)
    frame = frame[frame.series_id == name]
    weeks = weekly_calendar(frame.release_date.min(), frame.release_date.max())
    prices = to_weekly_asof(frame, weeks)["value"]
    return prices.loc[prices.first_valid_index() :]


def load_data(shift_weeks: int) -> tuple[dict[str, pd.Series], dict[str, pd.DataFrame]]:
    """Weekly as-of targets and the yield on each target's weeks (optionally shifted)."""
    drivers = pd.read_parquet(CLEAN / "driver_search.parquet")
    yield_table = drivers[drivers.series_id == DRIVER]
    weekly, covariates = {}, {}
    for name, path in TARGETS.items():
        prices = weekly_target(name, path)
        weekly[name] = prices
        long_weeks = weekly_calendar("2004-01-02", prices.index.max())
        value = to_weekly_asof(yield_table, long_weeks)["value"].shift(shift_weeks)
        covariates[name] = pd.DataFrame({"dgs2": value.reindex(prices.index)})
    return weekly, covariates


def ewma_sigma(prices: pd.Series, horizon: int) -> pd.Series:
    """EWMA volatility of weekly log returns known at each week, on the h-week scale."""
    returns = np.log(prices.dropna()).diff()
    return np.sqrt((returns**2).ewm(halflife=HALFLIFE, min_periods=26).mean()) * np.sqrt(horizon)


def robust_bps(
    table, weekly, origins, horizon, name, agents, step_weeks=STEP_WEEKS, warmup=WARMUP
) -> pd.DataFrame:
    """Main's BPS on volatility-standardised forecasts, with clipped learning outcomes."""
    frames = []
    for series, prices in weekly.items():
        rows = table[table.series_id == series]
        per_agent = [rows[rows.model == a].set_index("origin")[COLS] for a in agents]
        dates = pd.DatetimeIndex(per_agent[0].index.sort_values())
        stack = np.stack([a.loc[dates].to_numpy() for a in per_agent], axis=1)
        realized = outcomes(prices, dates, horizon)
        sigma = ewma_sigma(prices, horizon).reindex(dates).to_numpy()
        bps = BPS(name=name, agents=agents, c0_weight=PRIOR_VAR, c0_intercept=PRIOR_VAR)
        q = np.empty((len(dates), len(LEVELS)))
        for i, origin in enumerate(dates):
            past = resolved_before(dates, origin, horizon) & ~np.isnan(realized)
            inp = CombinationInput(
                series,
                origin,
                stack[i] / sigma[i],
                stack[past] / sigma[past][:, None, None],
                np.clip(realized[past] / sigma[past], -CLIP, CLIP),
                dates[past],
                origin_step=pd.Timedelta(weeks=step_weeks),
            )
            q[i] = bps.combine(inp, LEVELS) * sigma[i]
        index = origins.get_indexer(dates)
        frame = pd.DataFrame(q, columns=COLS)
        frame.insert(0, "series_id", series)
        frame.insert(1, "model", name)
        frame.insert(2, "origin", dates)
        frame.insert(3, "origin_index", index)
        frame.insert(4, "horizon", horizon)
        frame.insert(5, "scored", (index >= warmup) & ~np.isnan(realized))
        frame.insert(6, "y_true", realized)
        frames.append(frame)
    return pd.concat(frames, ignore_index=True)


def quantile_average(table: pd.DataFrame, name: str, agents: list[str]) -> pd.DataFrame:
    """Equal-weight average of the agents' quantiles, origin by origin."""
    keys = ["series_id", "origin", "origin_index", "horizon", "scored", "y_true"]
    rows = table[table.model.isin(agents)]
    out = rows.groupby(keys, as_index=False)[COLS].mean()
    out.insert(1, "model", name)
    return out


def run(shift_weeks: int, out_dir: Path) -> pd.DataFrame:
    """The registered rate run: the yield for both routes, main's four-weekly origins."""
    weekly, covariates = load_data(shift_weeks)
    return run_models(
        weekly,
        covariates,
        covariates,
        out_dir,
        horizons=HORIZONS,
        feature={"dgs2": "change"},
        transform={"dgs2": "none"},
        m2_name="m2_chronos2_rate",
    )


def run_models(
    weekly: dict[str, pd.Series],
    cov_chronos: dict[str, pd.DataFrame],
    cov_driver: dict[str, pd.DataFrame],
    out_dir: Path,
    *,
    horizons: list[int],
    feature: dict[str, str],
    transform: dict[str, str],
    m2_name: str,
    step_weeks: int = STEP_WEEKS,
    warmup: int = WARMUP,
) -> pd.DataFrame:
    """Every model of the backtest, for any driver: ``cov_chronos`` feeds M2, ``cov_driver`` M3."""
    origins = make_origins(ORIGIN_START, min(s.index.max() for s in weekly.values()), step_weeks)
    partial = out_dir / "partial"
    partial.mkdir(parents=True, exist_ok=True)
    agents = [REFERENCE, "m3_driver"]

    def cached(name: str, horizon: int, compute) -> pd.DataFrame:
        path = partial / f"{name}_h{horizon}.parquet"
        if not path.exists():
            print(f"  {name}, h = {horizon} ...", flush=True)
            compute().to_parquet(path, index=False)
        return pd.read_parquet(path)

    chronos: dict[str, Chronos2] = {}

    def chronos_model(name: str, with_yield: bool) -> Chronos2:
        if name not in chronos:
            extra = {"use_covariates": True, "covariate_transform": transform}
            chronos[name] = Chronos2(
                name=name, device="cpu", **CHRONOS, **(extra if with_yield else {})
            )
        return chronos[name]

    tables = []
    for h in horizons:
        args = (weekly, origins, h, LEVELS, warmup)
        base = [
            cached("m0_random_walk", h, lambda: run_backtest(RandomWalk(), *args)),
            cached("ewma_rw", h, lambda: run_backtest(RandomWalkEWMA("ewma_rw", HALFLIFE), *args)),
            cached(REFERENCE, h, lambda: run_backtest(chronos_model(REFERENCE, False), *args)),
            cached(
                m2_name,
                h,
                lambda: run_backtest(chronos_model(m2_name, True), *args, cov_chronos),
            ),
            cached(
                "m3_driver",
                h,
                lambda: run_backtest(
                    DriverModel(features=feature, own_lag=False), *args, cov_driver
                ),
            ),
        ]
        table = pd.concat(base, ignore_index=True)
        combos = [
            cached("m4_bps", h, lambda: run_combination(BPS(agents=agents), table, *args)),
            cached(
                "m5_linear_pool",
                h,
                lambda: run_combination(LinearPool(agents=agents), table, *args),
            ),
            cached(
                "m4_bps_robust",
                h,
                lambda: robust_bps(
                    table, weekly, origins, h, "m4_bps_robust", agents, step_weeks, warmup
                ),
            ),
            cached(
                "quantile_average",
                h,
                lambda: quantile_average(table, "quantile_average", [*agents, "ewma_rw"]),
            ),
        ]
        tables += [table, *combos]
    return score(pd.concat(tables, ignore_index=True), LEVELS)


def period_table(scored: pd.DataFrame, block: int = 4) -> pd.DataFrame:
    """CRPS gain over the reference model, per series, horizon, period and model."""
    kept = scored[scored.scored]
    rows = []
    for (series, h), group in kept.groupby(["series_id", "horizon"]):
        for period, (start, end) in PERIODS.items():
            sub = group[group.origin.between(pd.Timestamp(start), pd.Timestamp(end))]
            ref = sub[sub.model == REFERENCE].set_index("origin")
            for model, rows_m in sub.groupby("model"):
                m = rows_m.set_index("origin").reindex(ref.index)
                diff = (ref.crps - m.crps).to_numpy()
                lo, hi = block_bootstrap_ci(diff, block=block)
                rows.append(
                    {
                        "series_id": series,
                        "horizon": h,
                        "period": period,
                        "model": model,
                        "n": len(ref),
                        "crps": m.crps.mean(),
                        "cover90": m.cover90.mean(),
                        "gain_pct": 100 * diff.mean() / ref.crps.mean(),
                        "gain_lo": 100 * lo / ref.crps.mean(),
                        "gain_hi": 100 * hi / ref.crps.mean(),
                    }
                )
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--placebo", type=int, default=0, help="shift the yield by this many weeks")
    args = parser.parse_args()
    name = "rate_signal" + (f"_placebo{args.placebo}" if args.placebo else "")
    out_dir = EXPLORE_ROOT / "results" / name
    scored = run(args.placebo, out_dir)
    scored.to_parquet(out_dir / "forecasts.parquet", index=False)
    table = period_table(scored)
    table.to_csv(out_dir / "periods.csv", index=False)
    with pd.option_context("display.width", 200, "display.max_rows", 400):
        show = table[table.period.isin(["test (from 2021)"])]
        print(show.round(4).to_string(index=False))
    print(f"\nResults: {out_dir}")


if __name__ == "__main__":
    main()
