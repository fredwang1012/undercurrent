"""Unrestricted forecast: every series we can obtain, a linear and a tree model, vs the random walk.

Protocol: README, "Unrestricted forecast: any data, any model" (registered before the run).
Each model predicts the h-week log return (in units of the EWMA volatility at the origin); the
forecast distribution is the EWMA random walk's, shifted by that prediction. Internal
exploration only (Yahoo Finance data).

Usage (from the repository root, after ``futures_data.py``, ``market_data.py`` and
``driver_universe.py``)::

    python explore/src/unrestricted.py
"""

from __future__ import annotations

import driver_search as ds
import numpy as np
import pandas as pd
import rate_signal as rs
from random_walk_ewma import RandomWalkEWMA
from sklearn.ensemble import HistGradientBoostingRegressor

from undercurrent.backtest.evaluate import block_bootstrap_ci
from undercurrent.backtest.metrics import score
from undercurrent.backtest.runner import make_origins, run_backtest
from undercurrent.data.schema import read_clean
from undercurrent.data.weekly import to_weekly_asof, weekly_calendar
from undercurrent.models.random_walk import RandomWalk

OUT = rs.EXPLORE_ROOT / "results" / "unrestricted"
HORIZONS = [1, 4, 13]
OWN_FUTURES = {"soybean_oil": "soybean_oil_fut", "palm_oil_usd": "palm_oil_fut"}
FUTURES_FILES = ["soybeans_fut", "soybean_meal_fut", "heating_oil_fut"]
VALIDATION_END, TEST_FROM = pd.Timestamp("2020-12-25"), pd.Timestamp("2021-01-01")
REFIT_WEEKS = 4
ALPHAS = 10.0 ** np.arange(0, 7)
CLIP = 5.0  # standard deviations
TREES = {"max_depth": 2, "max_iter": 150, "learning_rate": 0.02, "min_samples_leaf": 20}
SEED = 20261111


def asof(frame: pd.DataFrame, weeks: pd.DatetimeIndex) -> pd.Series:
    return to_weekly_asof(frame, weeks)["value"]


def feature_sets(name: str, weekly: dict[str, pd.Series]) -> dict[str, pd.DataFrame]:
    """The three nested feature tables of one target, on the target's weeks."""
    prices = weekly[name]
    weeks = prices.index
    lp = np.log(prices)
    own = pd.DataFrame({f"own_ret_{k}": lp - lp.shift(k) for k in (1, 4, 13, 52)})

    markets = pd.read_parquet(rs.CLEAN / "markets.parquet")
    logs = {sid: np.log(asof(frame, weeks)) for sid, frame in markets.groupby("series_id")}
    for sid in [OWN_FUTURES[name], *FUTURES_FILES]:
        logs[sid] = np.log(asof(read_clean(rs.CLEAN / f"{sid}.parquet"), weeks))
    other = next(n for n in weekly if n != name)
    logs[other] = np.log(weekly[other].reindex(weeks))
    cols = {f"{sid}_ret_{k}": v - v.shift(k) for sid, v in logs.items() for k in (1, 4, 13)}
    oil_fut = np.log(asof(read_clean(rs.CLEAN / "soybean_oil_fut.parquet"), weeks))
    oils = lp - logs[other]
    energy = oil_fut - logs["heating_oil_fut"]
    cols["basis_own_futures"] = lp - logs[OWN_FUTURES[name]]
    cols["spread_oils"] = oils - oils.shift(1).rolling(52).mean()
    cols["spread_energy"] = energy - energy.shift(1).rolling(52).mean()
    market = pd.concat([own, pd.DataFrame(cols)], axis=1)

    long_weeks = weekly_calendar("2006-01-06", weeks.max())
    panel, meta = ds.weekly_panel(long_weeks)
    feats = ds.features(panel, meta)
    wide = pd.concat(
        [
            feats[("chg_1", 2)].add_suffix("_chg_1"),
            feats[("chg_h", 13)].add_suffix("_chg_13"),
            feats[("lvl", 1)].add_suffix("_lvl"),
        ],
        axis=1,
    ).reindex(weeks)
    return {"A_own": own, "B_markets": market, "C_all": pd.concat([market, wide], axis=1)}


def first_complete_week(x: pd.DataFrame) -> pd.Timestamp:
    """First week from which every column has started."""
    return x.apply(pd.Series.first_valid_index).max()


def predict_returns(
    x: pd.DataFrame, y: pd.Series, origins: pd.DatetimeIndex, h: int, start: pd.Timestamp
):
    """Expanding-window predictions of ``y`` at every origin: ridge (per alpha) and trees.

    Rows run from ``start`` to the last origin; a column with a gap in that span is dropped
    (wide-panel levels are undefined while a series is constant for a year).
    """
    x = x.replace([np.inf, -np.inf], np.nan).loc[start : origins.max()]
    x = x.loc[:, x.notna().all()]
    weeks = x.index
    xv, yv = x.to_numpy(), y.reindex(weeks).to_numpy()
    pos = weeks.get_indexer(origins)
    ridge = np.full((len(origins), len(ALPHAS)), np.nan)
    trees = np.full(len(origins), np.nan)
    for first in range(0, len(origins), REFIT_WEEKS):
        t = pos[first]
        rows = np.arange(0, t - h + 1)
        rows = rows[~np.isnan(yv[rows])]
        batch = pos[first : first + REFIT_WEEKS]
        mean, std = xv[rows].mean(axis=0), xv[rows].std(axis=0)
        keep = std > 0
        # Standardised features are clipped (ridge only; added after the first run, see README)
        xs = np.clip((xv[rows][:, keep] - mean[keep]) / std[keep], -CLIP, CLIP)
        xb = np.clip((xv[batch][:, keep] - mean[keep]) / std[keep], -CLIP, CLIP)
        y_mean = yv[rows].mean()
        u, s, vt = np.linalg.svd(xs, full_matrices=False)
        uty = u.T @ (yv[rows] - y_mean)
        for j, alpha in enumerate(ALPHAS):
            ridge[first : first + REFIT_WEEKS, j] = y_mean + xb @ (
                vt.T @ (s / (s**2 + alpha) * uty)
            )
        model = HistGradientBoostingRegressor(**TREES, random_state=SEED)
        trees[first : first + REFIT_WEEKS] = model.fit(xv[rows], yv[rows]).predict(xv[batch])
    return ridge, trees, x.shape[1]


def shifted(ewma: pd.DataFrame, name: str, shift: pd.Series) -> pd.DataFrame:
    """The EWMA random walk's forecast table with every quantile moved by ``shift``."""
    out = ewma.copy()
    out["model"] = name
    out[rs.COLS] = out[rs.COLS].to_numpy() + shift.reindex(out.origin).to_numpy()[:, None]
    return out


def main() -> None:
    weekly = {name: rs.weekly_target(name, path) for name, path in rs.TARGETS.items()}
    origins = make_origins(rs.ORIGIN_START, min(s.index.max() for s in weekly.values()), 1)
    features = {name: feature_sets(name, weekly) for name in weekly}
    tables, notes = [], []
    for h in HORIZONS:
        base = {
            "m0_random_walk": run_backtest(RandomWalk(), weekly, origins, h, rs.LEVELS, 0),
            "ewma_rw": run_backtest(
                RandomWalkEWMA("ewma_rw", rs.HALFLIFE), weekly, origins, h, rs.LEVELS, 0
            ),
        }
        tables += list(base.values())
        for name, prices in weekly.items():
            lp = np.log(prices)
            scale = rs.ewma_sigma(prices, h)
            y = (lp.shift(-h) - lp) / scale
            ewma = base["ewma_rw"][base["ewma_rw"].series_id == name]
            in_validation = np.asarray(origins + pd.Timedelta(weeks=h) <= VALIDATION_END)
            actual = y.reindex(origins).to_numpy()
            for set_name, x in features[name].items():
                print(f"h = {h}, {name}, {set_name} ...", flush=True)
                # the wide panel starts in 2007, so set C trains from the same week as set B
                start = first_complete_week(
                    x if set_name == "A_own" else features[name]["B_markets"]
                )
                ridge, trees, width = predict_returns(x, y, origins, h, start)
                errors = ((ridge - actual[:, None]) ** 2)[in_validation].mean(axis=0)
                best = int(np.argmin(errors))
                sigma = scale.reindex(origins)
                preds = {"ridge": ridge[:, best], "trees": trees}
                for model, pred in preds.items():
                    label = f"{model}_{set_name}"
                    tables.append(shifted(ewma, label, pd.Series(pred, index=origins) * sigma))
                    notes.append(
                        {
                            "series_id": name,
                            "horizon": h,
                            "model": label,
                            "features": width,
                            "train_start": start.date(),
                            "ridge_alpha": ALPHAS[best] if model == "ridge" else np.nan,
                        }
                    )
    scored = score(pd.concat(tables, ignore_index=True), rs.LEVELS)
    OUT.mkdir(parents=True, exist_ok=True)
    scored.to_parquet(OUT / "forecasts.parquet", index=False)

    rows = []
    test = scored[scored.scored & (scored.origin >= TEST_FROM)]
    for (name, h), group in test.groupby(["series_id", "horizon"]):
        by_model = {m: g.set_index("origin") for m, g in group.groupby("model")}
        for model, table in by_model.items():
            row = {"series_id": name, "horizon": h, "model": model, "n": len(table)}
            for ref in ("ewma_rw", "m0_random_walk"):
                base_crps = by_model[ref].crps.reindex(table.index)
                diff = (base_crps - table.crps).to_numpy()
                lo, hi = block_bootstrap_ci(diff, block=max(13, 2 * h))
                tag = "ewma" if ref == "ewma_rw" else "m0"
                row[f"gain_{tag}"] = 100 * diff.mean() / base_crps.mean()
                row[f"lo_{tag}"] = 100 * lo / base_crps.mean()
                row[f"hi_{tag}"] = 100 * hi / base_crps.mean()
            row["r2_oos"] = (
                1 - ((table.y_true - table["q0.5"]) ** 2).sum() / (table.y_true**2).sum()
            )
            rows.append(row)
    out = pd.DataFrame(rows).merge(
        pd.DataFrame(notes), on=["series_id", "horizon", "model"], how="left"
    )
    out.to_csv(OUT / "comparisons.csv", index=False)
    with pd.option_context("display.width", 250, "display.max_rows", 400):
        print(out.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
