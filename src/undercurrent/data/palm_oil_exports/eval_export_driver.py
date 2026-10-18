"""Test Malaysian palm oil exports as a Chronos-2 covariate.

The protocol matches the 2026-10-15 Brent driver run: Friday alignment, a
4-week log-return target, origins every 4 weeks from 2016-01-01 through
2026-09-25, and the first 26 origins left unscored.  M0 is a random walk.
M1 is Chronos-2 on the palm oil price alone.  M2 adds the log export level
as a past-only covariate.

Exports have no vintage archive.  A month is treated as public on the 15th
of the next month, or the next weekday when the 15th is a weekend.  That is
later than the one observed MPOB release (September 2026 was reported on
12–13 October), so the rule hides data rather than leaking it.  The weekly
value is the latest observation whose release date is on or before that Friday.

Usage
-----
::

    python -m undercurrent.data.palm_oil_exports.eval_export_driver
    python -m undercurrent.data.palm_oil_exports.eval_export_driver --chronos
"""

from __future__ import annotations

import argparse

import numpy as np
import pandas as pd

from undercurrent.paths import DATA_DIR

PRICE_PATH = DATA_DIR / "mpob" / "cpo_daily.parquet"
EXPORT_PATH = DATA_DIR / "mpob" / "palm_oil_exports_monthly.parquet"

ORIGIN_START = pd.Timestamp("2016-01-01")
ORIGIN_END = pd.Timestamp("2026-09-25")
WARMUP_ORIGINS = 26
HORIZON_WEEKS = 4
QUANTILES = np.round(np.arange(1, 100) / 100, 2)
CHRONOS_REVISION = "29ec3766d36d6f73f0696f85560a422f50e8498c"


def next_weekday(timestamp: pd.Timestamp) -> pd.Timestamp:
    """Return the first Monday–Friday strictly after ``timestamp``."""
    current = timestamp + pd.Timedelta(days=1)
    while current.weekday() >= 5:
        current += pd.Timedelta(days=1)
    return current


def month_release_date(month_start: pd.Timestamp) -> pd.Timestamp:
    """Return the assumed publication date of one export month."""
    fifteenth = month_start + pd.offsets.MonthBegin(1) + pd.Timedelta(days=14)
    while fifteenth.weekday() >= 5:
        fifteenth += pd.Timedelta(days=1)
    return pd.Timestamp(fifteenth)


def friday_asof(frame: pd.DataFrame, fridays: pd.DatetimeIndex, value_column: str) -> pd.Series:
    """Latest released value on each Friday."""
    released = frame.rename(columns={"release_date": "friday"}).sort_values("friday")
    grid = pd.DataFrame({"friday": fridays})
    aligned = pd.merge_asof(grid, released[["friday", value_column]], on="friday")
    return aligned.set_index("friday")[value_column]


def load_weekly() -> pd.DataFrame:
    """Build the Friday price and the lagged log-export covariate."""
    prices = pd.read_parquet(PRICE_PATH)
    prices["date"] = pd.to_datetime(prices["date"])
    prices["release_date"] = prices["date"].map(next_weekday)

    exports = pd.read_parquet(EXPORT_PATH)
    exports["date"] = pd.to_datetime(exports["date"])
    exports["release_date"] = exports["date"].map(month_release_date)
    exports["log_export"] = np.log(exports["palm_oil_tonnes"])

    start = prices["release_date"].min()
    end = max(
        prices["release_date"].max(),
        exports["release_date"].max(),
        ORIGIN_END + pd.Timedelta(weeks=HORIZON_WEEKS),
    )
    fridays = pd.date_range(start, end, freq="W-FRI")

    weekly = pd.DataFrame({"friday": fridays}).set_index("friday")
    weekly["price"] = friday_asof(prices, fridays, "myr")
    weekly["log_export"] = friday_asof(exports, fridays, "log_export")
    observed = prices.rename(columns={"date": "observed_on", "release_date": "friday"})[
        ["friday", "observed_on"]
    ]
    weekly["price_observed_on"] = pd.merge_asof(
        pd.DataFrame({"friday": fridays}), observed.sort_values("friday"), on="friday"
    ).set_index("friday")["observed_on"]
    return weekly.dropna(subset=["price"]).copy()


def four_week_return(price: pd.Series) -> pd.Series:
    """Log return from a Friday to the Friday four weeks later."""
    return np.log(price.shift(-HORIZON_WEEKS)) - np.log(price)


def origin_dates() -> pd.DatetimeIndex:
    """Non-overlapping Friday origins used in the Brent run."""
    return pd.date_range(ORIGIN_START, ORIGIN_END, freq="28D")


def m0_quantiles(history: np.ndarray) -> np.ndarray:
    """Zero-median empirical quantiles of past 4-week returns."""
    centered = history - np.median(history)
    return np.quantile(centered, QUANTILES)


def pinball(actual: float, quantile: np.ndarray) -> np.ndarray:
    """Pinball loss of each quantile forecast."""
    below = actual < quantile
    return np.where(below, (1 - QUANTILES) * (quantile - actual), QUANTILES * (actual - quantile))


def crps(actual: float, quantile: np.ndarray) -> float:
    """Approximate CRPS from quantiles at 0.01, 0.02, ..., 0.99."""
    return float(2 * np.sum(pinball(actual, quantile)) * 0.01)


def coverage(actual: float, quantile: np.ndarray, level: float) -> bool:
    """Whether ``actual`` falls inside the central interval at ``level``."""
    tail = (1 - level) / 2
    lower = quantile[np.where(QUANTILES == round(tail, 2))[0][0]]
    upper = quantile[np.where(QUANTILES == round(1 - tail, 2))[0][0]]
    return bool(lower <= actual <= upper)


def pit(actual: float, quantile: np.ndarray) -> float:
    """Interpolated predictive CDF at the realized return."""
    if actual <= quantile[0]:
        return float(QUANTILES[0] * actual / quantile[0]) if quantile[0] > 0 else 0.0
    if actual >= quantile[-1]:
        return float(QUANTILES[-1])
    return float(np.interp(actual, quantile, QUANTILES))


def block_bootstrap_ci(
    values: np.ndarray, block: int = 4, draws: int = 2000, seed: int = 0
) -> tuple[float, float]:
    """95% moving-block bootstrap interval for the mean."""
    rng = np.random.default_rng(seed)
    length = len(values)
    if length < block:
        return (float("nan"), float("nan"))
    starts = np.arange(0, length - block + 1)
    means = np.empty(draws)
    n_blocks = int(np.ceil(length / block))
    for draw in range(draws):
        chosen = rng.choice(starts, size=n_blocks, replace=True)
        sample = np.concatenate([values[start : start + block] for start in chosen])[:length]
        means[draw] = sample.mean()
    low, high = np.quantile(means, [0.025, 0.975])
    return float(low), float(high)


def score_rows(frame: pd.DataFrame, column: str) -> dict[str, float]:
    """CRPS and interval coverage for one model column of quantile forecasts."""
    losses = frame.apply(lambda row: crps(row["actual"], row[column]), axis=1)
    cover_80 = frame.apply(lambda row: coverage(row["actual"], row[column], 0.80), axis=1)
    cover_90 = frame.apply(lambda row: coverage(row["actual"], row[column], 0.90), axis=1)
    pits = frame.apply(lambda row: pit(row["actual"], row[column]), axis=1)
    return {
        "crps": float(losses.mean()),
        "cover_80": float(cover_80.mean()),
        "cover_90": float(cover_90.mean()),
        "pit_top_decile": float((pits > 0.9).mean()),
        "losses": losses.to_numpy(),
    }


def prepare() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return the weekly panel and the origin table with M0 forecasts."""
    weekly = load_weekly()
    weekly["forward_return"] = four_week_return(weekly["price"])
    weekly["realized_return"] = np.log(weekly["price"]) - np.log(
        weekly["price"].shift(HORIZON_WEEKS)
    )

    age = weekly.index.to_series() - weekly["price_observed_on"]
    weekly["price_current"] = age.le(pd.Timedelta(days=6)) & weekly["price_observed_on"].notna()
    current_end = weekly["price_current"]
    current_start = weekly["price_current"].shift(HORIZON_WEEKS).fillna(False).astype(bool)
    weekly["return_current"] = current_end & current_start

    rows = []
    for index, origin in enumerate(origin_dates()):
        future = origin + pd.Timedelta(weeks=HORIZON_WEEKS)
        if origin not in weekly.index or future not in weekly.index:
            continue
        if not bool(weekly.at[origin, "price_current"]) or not bool(
            weekly.at[future, "price_current"]
        ):
            continue
        actual = weekly.at[origin, "forward_return"]
        if pd.isna(actual):
            continue
        history = (
            weekly.loc[:origin]
            .loc[lambda frame: frame["return_current"], "realized_return"]
            .dropna()
            .to_numpy()
        )
        log_export = weekly.at[origin, "log_export"]
        rows.append(
            {
                "origin": origin,
                "warmup": index < WARMUP_ORIGINS,
                "actual": float(actual),
                "price": float(weekly.at[origin, "price"]),
                "log_export": float(log_export) if pd.notna(log_export) else np.nan,
                "m0": m0_quantiles(history),
            }
        )
    origins = pd.DataFrame(rows)
    return weekly, origins


def leakage_report(weekly: pd.DataFrame) -> None:
    """Check that a cutoff does not change values already released by that Friday."""
    cutoff = pd.Timestamp("2020-01-03")
    prices = pd.read_parquet(PRICE_PATH)
    prices["date"] = pd.to_datetime(prices["date"])
    prices = prices.loc[prices["date"].map(next_weekday) <= cutoff]
    exports = pd.read_parquet(EXPORT_PATH)
    exports["date"] = pd.to_datetime(exports["date"])
    exports = exports.loc[exports["date"].map(month_release_date) <= cutoff]

    fridays = weekly.loc[:cutoff].index
    price_ok = np.allclose(
        friday_asof(
            prices.assign(release_date=prices["date"].map(next_weekday)), fridays, "myr"
        ).to_numpy(),
        weekly.loc[fridays, "price"].to_numpy(),
    )
    export_ok = np.allclose(
        friday_asof(
            exports.assign(
                release_date=exports["date"].map(month_release_date),
                log_export=np.log(exports["palm_oil_tonnes"]),
            ),
            fridays,
            "log_export",
        ).to_numpy(),
        weekly.loc[fridays, "log_export"].to_numpy(),
    )
    print(f"  price unchanged at {cutoff.date()}   : {price_ok}")
    print(f"  export unchanged at {cutoff.date()}  : {export_ok}")


def print_alignment(weekly: pd.DataFrame) -> None:
    """Show whether Friday's price is usually Thursday's print."""
    lag_days = (weekly.index.to_series() - weekly["price_observed_on"]).dt.days
    print(f"  friday price is previous Thursday : {(lag_days == 1).mean():.1%}")
    print(
        "  price span                        : "
        f"{weekly.index.min().date()} -> {weekly.index.max().date()}"
    )


def print_scores(scored: pd.DataFrame, models: list[tuple[str, str]]) -> None:
    """Print the results table and the block-bootstrap comparisons."""
    print(
        f"\n  scored origins : {len(scored)}   "
        f"{scored.origin.min().date()} -> {scored.origin.max().date()}"
    )
    print(f"\n  {'model':<8} {'CRPS':>8} {'Cover 80%':>10} {'Cover 90%':>10} {'PIT > 0.9':>10}")
    losses = {}
    for name, column in models:
        metrics = score_rows(scored, column)
        losses[name] = metrics["losses"]
        print(
            f"  {name:<8} {metrics['crps']:8.4f} {metrics['cover_80']:10.2f} "
            f"{metrics['cover_90']:10.2f} {metrics['pit_top_decile']:10.2f}"
        )

    print(
        "\n  CRPS difference, positive means the second model is better.  "
        "95% block-bootstrap CI."
    )
    for left, right in zip(models, models[1:], strict=False):
        gap = losses[left[0]] - losses[right[0]]
        low, high = block_bootstrap_ci(gap)
        relative = gap.mean() / losses[left[0]].mean()
        print(
            f"  {right[0]} vs {left[0]} : {relative:+.1%}   "
            f"raw {gap.mean():+.4f}  [{low:+.4f}, {high:+.4f}]"
        )


def context_frame(weekly: pd.DataFrame, origin: pd.Timestamp, with_export: bool) -> pd.DataFrame:
    """History visible on ``origin``, one row per Friday."""
    history = weekly.loc[:origin, ["price", "log_export"]].reset_index()
    frame = pd.DataFrame(
        {
            "item_id": origin.strftime("%Y-%m-%d"),
            "timestamp": history["friday"],
            "target": history["price"],
        }
    )
    if with_export:
        frame["log_export"] = history["log_export"]
    return frame


def _quantile_columns(predicted: pd.DataFrame) -> list[str]:
    """Column names Chronos uses for the requested quantile levels."""
    return [str(level) for level in QUANTILES]


def _return_quantiles(predicted: pd.DataFrame, prices: pd.Series) -> list[np.ndarray]:
    """Convert each series' week-4 price quantiles into a log return."""
    columns = _quantile_columns(predicted)
    converted = []
    for item_id, group in predicted.groupby("item_id", sort=False):
        price_quantiles = group.iloc[-1][columns].to_numpy(dtype=float)
        if np.any(price_quantiles <= 0):
            raise RuntimeError(f"Non-positive price quantile for {item_id}.")
        converted.append(np.log(price_quantiles) - np.log(float(prices[item_id])))
    return converted


def _predict(pipeline: object, context: pd.DataFrame) -> pd.DataFrame:
    """Forecast four Fridays ahead.  Each item is a separate origin, with no cross-learning."""
    return pipeline.predict_df(
        context,
        prediction_length=HORIZON_WEEKS,
        quantile_levels=[float(level) for level in QUANTILES],
        id_column="item_id",
        timestamp_column="timestamp",
        target="target",
        freq="W-FRI",
        cross_learning=False,
        batch_size=16,
    )


def run_chronos(weekly: pd.DataFrame, origins: pd.DataFrame) -> pd.DataFrame:
    """Forecast the week-4 price with and without the export covariate."""
    from chronos import Chronos2Pipeline

    pipeline = Chronos2Pipeline.from_pretrained(
        "amazon/chronos-2", revision=CHRONOS_REVISION, device_map="cpu"
    )
    prices = pd.Series(origins["price"].to_numpy(), index=origins["origin"].dt.strftime("%Y-%m-%d"))
    contexts = {
        "m1": pd.concat(
            [context_frame(weekly, origin, False) for origin in origins["origin"]],
            ignore_index=True,
        ),
        "m2": pd.concat(
            [context_frame(weekly, origin, True) for origin in origins["origin"]],
            ignore_index=True,
        ),
    }
    forecasts = {}
    for name, context in contexts.items():
        print(f"  forecasting {name} across {origins.shape[0]} origins", flush=True)
        forecasts[name] = _return_quantiles(_predict(pipeline, context), prices)

    cutoff = origins["origin"].iloc[len(origins) // 2]
    shifted = weekly.copy()
    shifted.loc[shifted.index > cutoff, "log_export"] = float(weekly.at[cutoff, "log_export"]) + 5
    original = _predict(pipeline, context_frame(weekly, cutoff, True))
    rerun = _predict(pipeline, context_frame(shifted, cutoff, True))
    columns = _quantile_columns(original)
    identical = np.allclose(
        original.iloc[-1][columns].to_numpy(dtype=float),
        rerun.iloc[-1][columns].to_numpy(dtype=float),
    )
    print(f"  forecast at {cutoff.date()} unchanged when later exports are replaced : {identical}")

    result = origins.copy()
    result["m1"] = forecasts["m1"]
    result["m2"] = forecasts["m2"]
    return result


def main() -> None:
    """Score M0, and Chronos with and without exports when requested."""
    parser = argparse.ArgumentParser(
        description="Evaluate palm oil exports as a forecasting driver."
    )
    parser.add_argument("--chronos", action="store_true", help="Also run Chronos-2 M1 and M2.")
    args = parser.parse_args()

    weekly, origins = prepare()
    print("Alignment")
    print_alignment(weekly)
    print("\nLeakage check on the aligned series")
    leakage_report(weekly)

    scored = origins.loc[~origins["warmup"]].reset_index(drop=True)
    models = [("M0", "m0")]
    if args.chronos:
        print("\nChronos-2")
        forecast = run_chronos(weekly, origins)
        scored = forecast.loc[~forecast["warmup"]].reset_index(drop=True)
        models.extend([("M1", "m1"), ("M2", "m2")])
        median_gap = np.mean(
            [abs(row.m2[49] - row.m1[49]) for row in scored.itertuples(index=False)]
        )
        print(f"  mean absolute median-forecast gap, M2 vs M1 : {median_gap:.4f}")

    print_scores(scored, models)


if __name__ == "__main__":
    main()
