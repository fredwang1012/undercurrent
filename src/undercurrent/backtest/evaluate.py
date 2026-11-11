"""Evaluate a finished run: score tables, model comparisons with block-bootstrap CIs, regimes.

Reads ``results/<run>/forecasts.parquet`` (written by ``backtest.run``) and writes
``reports/<run>_evaluation.md``. The markdown holds aggregate scores only: no prices,
quantiles or outcomes. The forecast figures it links (``reports/figures/<run>/``, see
:func:`write_figures`) show h-week log returns only. ``--price-figures`` also draws them as
prices, into ``reports/figures/local/`` (git-ignored, never linked): the price data's terms
of use are still open, so price-level figures stay out of the repo.

What it reports, per series and horizon (and pooled over series, ``all``), every number
with a 95% moving-block bootstrap confidence interval over origins (block 4, seed of the
frozen design):

* a headline table at the primary horizon: CRPS and 90% coverage per model;
* the models ranked by mean CRPS, with each one's paired CRPS difference against M1
  (Chronos-2 alone) and a verdict, and M1's rank as a series x horizon summary;
* the mean width of the 80% and 90% central intervals by horizon;
* mean CRPS, 80/90% coverage and the share of outcomes in the PIT's bottom and top deciles;
* CRPS differences for model pairs (``baseline - candidate``, positive = candidate
  better), absolute and relative, with the AR(1) effective sample size.
  An interval that holds 0 reads "no detectable difference at this power";
* coverage differences for the same pairs (``candidate - baseline``): does one model's
  interval cover outcomes more often than the other's, tested on the same origins;
* mean CRPS by regime (calm 2018-19, volatile 2020-22, recent 2023-) and on the origins
  after the Chronos-2 release (2025-10-20), where its pretraining cannot have seen the
  outcomes (2025-10-30 as an alternative cutoff).

Fewer than two blocks of origins (8) give no interval: the bootstrap collapses there.

The primary verdict is M4 vs M2 at the 4-week horizon; every other pair and horizon is
reported as secondary.

Usage
-----
::

    python -m undercurrent.backtest.evaluate --run poc_bps
    python -m undercurrent.backtest.evaluate --run poc_bps --pair m2_chronos2_brent:m4_bps
    python -m undercurrent.backtest.evaluate --run poc_bps --no-figures
    python -m undercurrent.backtest.evaluate --run shortlist_bps --period test
    python -m undercurrent.backtest.evaluate --run shortlist_chronos_each --fans-from shortlist_bps

``--period validation`` (origins up to 2020-12-31) or ``--period test`` (from 2021-01-01)
scores only those origins, in every table, bootstrap and figure, and adds the period to the
file names (``reports/<run>_evaluation_test.md``, ``reports/figures/<run>_test/``).
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path

import numpy as np
import pandas as pd

from undercurrent.backtest.metrics import quantile_columns
from undercurrent.paths import REPO_ROOT, RESULTS_DIR

#: Regimes from the frozen design (configs/frozen_design.yaml on data/drivers).
REGIMES = {
    "calm 2018-19": ("2018-01-01", "2019-12-31"),
    "volatile 2020-22": ("2020-01-01", "2022-12-31"),
    "recent 2023-": ("2023-01-01", "2100-01-01"),
}
#: Official Chronos-2 release; later origins are free of pretraining contamination.
CHRONOS2_RELEASE = pd.Timestamp("2025-10-20")
#: Alternative cutoff from the frozen design (weights commit date on Hugging Face).
CHRONOS2_RELEASE_ALT = pd.Timestamp("2025-10-30")
#: Bootstrap seed of the frozen design (configs/frozen_design.yaml on data/drivers).
SEED = 20261016
#: The horizon the primary comparison is decided on; other horizons are secondary.
PRIMARY_HORIZON = 4
NULL_VERDICT = "no detectable difference at this power"
TOO_FEW = "too few origins to tell"
#: Prefix of the model every other model is ranked against: M1, Chronos-2 on the target alone.
REFERENCE_PREFIX = "m1_"
#: Central intervals whose mean width is reported by horizon.
WIDTH_LEVELS = (0.8, 0.9)
#: Origin periods (inclusive dates; None = open). Driver pruning uses validation origins only;
#: the final driver set is reported on test origins only. Fixed before any shortlist results.
PERIODS = {
    "all": (None, None),
    "validation": (None, "2020-12-31"),
    "test": ("2021-01-01", None),
}


def restrict_period(scored: pd.DataFrame, period: str = "all") -> pd.DataFrame:
    """Score only the origins inside ``period``; rows outside it are kept but unscored.

    Every table, ranking, bootstrap and figure reads scored rows only, so all of them use
    the period's origins alone.
    """
    if period not in PERIODS:
        raise ValueError(f"period must be one of {sorted(PERIODS)}, got {period!r}")
    start, end = PERIODS[period]
    inside = pd.Series(True, index=scored.index)
    if start is not None:
        inside &= scored["origin"] >= pd.Timestamp(start)
    if end is not None:
        inside &= scored["origin"] <= pd.Timestamp(end)
    return scored.assign(scored=scored["scored"] & inside)


def period_text(period: str) -> str:
    """``validation period: origins up to 2020-12-31`` and the like."""
    start, end = PERIODS[period]
    if start is None and end is None:
        return "all origins"
    if start is None:
        return f"{period} period: origins up to {end}"
    if end is None:
        return f"{period} period: origins from {start}"
    return f"{period} period: origins {start} to {end}"


#: Default comparisons as (baseline prefix, candidate prefix); the first is the primary one.
DEFAULT_PAIRS = [
    ("m2_", "m4_"),  # primary: BPS vs Chronos-2 with native covariates
    ("m1_", "m4_"),
    ("m5_", "m4_"),
    ("m1_", "m2_"),
    ("m0_", "m1_"),
    ("m0_", "m3_"),
]


def block_indices(n: int, block: int = 4, n_boot: int = 5000, seed: int = SEED) -> np.ndarray:
    """Moving-block bootstrap resample indices, shape ``(n_boot, n)``.

    Each row is ``n`` positions built from overlapping blocks of ``block`` consecutive
    positions, so neighbouring rows of a time-ordered sample stay together.
    """
    block = min(block, n)
    rng = np.random.default_rng(seed)
    n_blocks = -(-n // block)
    starts = rng.integers(0, n - block + 1, size=(n_boot, n_blocks))
    return (starts[:, :, None] + np.arange(block)).reshape(n_boot, -1)[:, :n]


def block_bootstrap_ci(
    values: np.ndarray,
    block: int = 4,
    n_boot: int = 5000,
    level: float = 0.95,
    seed: int = SEED,
) -> tuple[float, float]:
    """Moving-block bootstrap interval for the mean of a time-ordered series.

    Resamples overlapping blocks of ``block`` consecutive values, keeping the serial
    dependence between neighbouring origins. Same interface as ``comparison.py`` on the
    ``yifei`` branch, so the two can be merged.
    """
    values = np.asarray(values, dtype=float)
    n = len(values)
    if n == 0:
        return float("nan"), float("nan")
    means = values[block_indices(n, block, n_boot, seed)].mean(axis=1)
    tail = (1 - level) / 2 * 100
    lo, hi = np.percentile(means, [tail, 100 - tail])
    return float(lo), float(hi)


def mean_ci(
    values: np.ndarray, block: int = 4, n_boot: int = 5000, seed: int = SEED
) -> tuple[float, float, float]:
    """Mean of a time-ordered series and its block-bootstrap 95% CI (NaN below 2 blocks)."""
    values = np.asarray(values, dtype=float)
    if len(values) == 0:
        return float("nan"), float("nan"), float("nan")
    if len(values) < 2 * block:
        return float(values.mean()), float("nan"), float("nan")
    lo, hi = block_bootstrap_ci(values, block, n_boot, seed=seed)
    return float(values.mean()), lo, hi


def effective_n(values: np.ndarray) -> float:
    """AR(1) effective sample size ``n (1 - rho) / (1 + rho)``, with ``rho`` floored at 0."""
    values = np.asarray(values, dtype=float)
    n = len(values)
    if n < 3 or np.std(values) == 0:
        return float(n)
    if np.std(values[:-1]) == 0 or np.std(values[1:]) == 0:  # lag correlation undefined
        return float(n)
    rho = np.corrcoef(values[:-1], values[1:])[0, 1]
    rho = float(np.clip(rho, 0.0, 0.99))
    return n * (1 - rho) / (1 + rho)


def verdict(lo: float, hi: float, candidate: str, baseline: str, n: int, block: int = 4) -> str:
    """Plain reading of a CI on ``baseline - candidate`` CRPS.

    With fewer than two blocks of origins every resample is (nearly) the whole series and
    the interval collapses, so no verdict is given.
    """
    if n < 2 * block:
        return TOO_FEW
    if lo > 0:
        return f"{candidate} better"
    if hi < 0:
        return f"{baseline} better"
    return NULL_VERDICT


def _per_origin(scored: pd.DataFrame, metric: str) -> pd.DataFrame:
    """Scored origins as rows ``(series_id, horizon, origin)``, one column per model."""
    kept = scored[scored["scored"]]
    return kept.pivot_table(
        index=["series_id", "horizon", "origin"], columns="model", values=metric
    ).sort_index()


def compare_pair(
    scored: pd.DataFrame,
    baseline: str,
    candidate: str,
    metric: str = "crps",
    block: int = 4,
    n_boot: int = 5000,
    seed: int = SEED,
) -> pd.DataFrame:
    """``baseline - candidate`` per series and horizon, plus ``all`` (mean over series).

    Only origins scored for both models are used; ``all`` uses origins scored for both
    models in every series, so its resampling keeps commodities of one date together.
    """
    missing = {baseline, candidate} - set(scored["model"])
    if missing:
        raise KeyError(f"{sorted(missing)} not in the run")
    wide = _per_origin(scored, metric).reindex(columns=[baseline, candidate]).dropna()
    groups = []
    for (series_id, horizon), g in wide.groupby(level=["series_id", "horizon"]):
        groups.append((series_id, horizon, g.droplevel(["series_id", "horizon"])))
    for horizon, g in wide.groupby(level="horizon"):
        by_date = g.droplevel("horizon").unstack("series_id").dropna()
        if g.index.get_level_values("series_id").nunique() > 1 and len(by_date):
            pooled = pd.DataFrame(
                {m: by_date[m].mean(axis=1) for m in (baseline, candidate)}, index=by_date.index
            )
            groups.append(("all", horizon, pooled))

    rows = []
    for series_id, horizon, g in groups:
        diff = (g[baseline] - g[candidate]).to_numpy()
        lo, hi = block_bootstrap_ci(diff, block, n_boot, seed=seed)
        rows.append(
            {
                "series_id": series_id,
                "horizon": horizon,
                "baseline": baseline,
                "candidate": candidate,
                "n": len(diff),
                "n_eff": round(effective_n(diff), 1),
                "baseline_mean": g[baseline].mean(),
                "candidate_mean": g[candidate].mean(),
                "diff": diff.mean(),
                "relative": diff.mean() / g[baseline].mean(),
                "ci_low": lo,
                "ci_high": hi,
                "rel_low": lo / g[baseline].mean(),
                "rel_high": hi / g[baseline].mean(),
                "verdict": verdict(lo, hi, candidate, baseline, len(diff), block),
            }
        )
    return pd.DataFrame(rows, columns=COMPARE_COLUMNS)


COMPARE_COLUMNS = [
    "series_id",
    "horizon",
    "baseline",
    "candidate",
    "n",
    "n_eff",
    "baseline_mean",
    "candidate_mean",
    "diff",
    "relative",
    "ci_low",
    "ci_high",
    "rel_low",
    "rel_high",
    "verdict",
]


#: Per-origin quantities averaged in the score table: column -> how to get it from a row.
SCORE_METRICS = {
    "crps": lambda f: f["crps"],
    "cover80": lambda f: f["cover80"].astype(float),
    "cover90": lambda f: f["cover90"].astype(float),
    "pit_bottom10": lambda f: (f["pit"] <= 0.1).astype(float),
    "pit_top10": lambda f: (f["pit"] >= 0.9).astype(float),
}


def _series_by_origin(kept: pd.DataFrame) -> list[tuple[str, int, str, pd.DataFrame]]:
    """Per (series, horizon, model) frames ordered by origin, plus ``all`` pooled over series.

    The pooled frame holds, per origin scored in every series, the mean over series of each
    per-origin quantity, so its bootstrap keeps the commodities of one date together.
    """
    values = kept[["series_id", "horizon", "model", "origin"]].assign(
        **{name: get(kept) for name, get in SCORE_METRICS.items()}
    )
    groups = []
    for (series_id, horizon, model), g in values.groupby(["series_id", "horizon", "model"]):
        groups.append((series_id, horizon, model, g.sort_values("origin")))
    if values["series_id"].nunique() > 1:
        for (horizon, model), g in values.groupby(["horizon", "model"]):
            wide = g.pivot_table(index="origin", columns="series_id", values=list(SCORE_METRICS))
            complete = wide.dropna()
            if len(complete):
                pooled = pd.DataFrame(
                    {m: complete[m].mean(axis=1) for m in SCORE_METRICS}, index=complete.index
                )
                groups.append(("all", horizon, model, pooled.reset_index()))
    return groups


def score_table(
    scored: pd.DataFrame, block: int = 4, n_boot: int = 5000, seed: int = SEED
) -> pd.DataFrame:
    """Mean CRPS, coverage and PIT tail shares with 95% CIs per series, horizon and model.

    Each metric ``m`` comes with ``m_lo`` and ``m_hi``. Rows with ``series_id == "all"``
    average the series at each origin.
    """
    kept = scored[scored["scored"]]
    rows = []
    for series_id, horizon, model, g in _series_by_origin(kept):
        row = {"series_id": series_id, "horizon": horizon, "model": model, "n": len(g)}
        for name in SCORE_METRICS:
            row[name], row[f"{name}_lo"], row[f"{name}_hi"] = mean_ci(
                g[name].to_numpy(), block, n_boot, seed
            )
        rows.append(row)
    columns = ["series_id", "horizon", "model", "n"]
    columns += [c for m in SCORE_METRICS for c in (m, f"{m}_lo", f"{m}_hi")]
    return pd.DataFrame(rows, columns=columns)


def compare_coverage(
    scored: pd.DataFrame,
    baseline: str,
    candidate: str,
    level: float = 0.9,
    block: int = 4,
    n_boot: int = 5000,
    seed: int = SEED,
) -> pd.DataFrame:
    """Paired coverage difference ``candidate - baseline`` of the central ``level`` interval.

    Positive means the candidate's interval holds the outcome more often. Whether that is
    better depends on which side of the nominal level each model sits, so the verdict only
    says which covers more.
    """
    metric = f"cover{round(level * 100)}"
    table = compare_pair(scored, baseline, candidate, metric, block, n_boot, seed)
    out = pd.DataFrame(
        {
            "series_id": table["series_id"],
            "horizon": table["horizon"],
            "baseline": baseline,
            "candidate": candidate,
            "nominal": level,
            "n": table["n"],
            "baseline_cover": table["baseline_mean"],
            "candidate_cover": table["candidate_mean"],
            "diff": -table["diff"],
            "ci_low": -table["ci_high"],
            "ci_high": -table["ci_low"],
        }
    )
    out["verdict"] = [
        TOO_FEW
        if n < 2 * block
        else f"{candidate} covers more"
        if lo > 0
        else f"{candidate} covers less"
        if hi < 0
        else NULL_VERDICT
        for n, lo, hi in zip(out["n"], out["ci_low"], out["ci_high"], strict=True)
    ]
    return out


def regime_table(
    scored: pd.DataFrame, block: int = 4, n_boot: int = 5000, seed: int = SEED
) -> pd.DataFrame:
    """Mean CRPS with 95% CI per series, horizon and model in each regime and post-release."""
    kept = scored[scored["scored"]].copy()
    windows = {
        **{name: (pd.Timestamp(a), pd.Timestamp(b)) for name, (a, b) in REGIMES.items()},
        "post Chronos-2 release": (CHRONOS2_RELEASE, pd.Timestamp("2100-01-01")),
        "post 2025-10-30 (alt. cutoff)": (CHRONOS2_RELEASE_ALT, pd.Timestamp("2100-01-01")),
    }
    columns = ["series_id", "horizon", "model", "window", "first", "last", "n"]
    columns += ["crps", "crps_lo", "crps_hi"]
    rows = []
    for name, (start, end) in windows.items():
        part = kept[(kept["origin"] >= start) & (kept["origin"] <= end)]
        for (series_id, horizon, model), g in part.groupby(["series_id", "horizon", "model"]):
            g = g.sort_values("origin")
            crps = g["crps"].to_numpy()
            mean, lo, hi = mean_ci(crps, block, n_boot, seed)
            first, last = g["origin"].iloc[0].date(), g["origin"].iloc[-1].date()
            rows.append([series_id, horizon, model, name, first, last, len(crps), mean, lo, hi])
    return pd.DataFrame(rows, columns=columns)


def _short_verdict(text: str, candidate: str, baseline: str) -> str:
    """``compare_pair``'s verdict as better / worse / no detectable difference for the candidate."""
    if text == f"{candidate} better":
        return "better"
    if text == f"{baseline} better":
        return "worse"
    if text == NULL_VERDICT:
        return "no detectable difference"
    return text


def reference_model(models: Sequence[str], prefix: str = REFERENCE_PREFIX) -> str | None:
    """The first model whose name starts with ``prefix`` (M1, Chronos-2 alone), if any."""
    return next((m for m in sorted(models) if m.startswith(prefix)), None)


def ranking_table(
    scored: pd.DataFrame,
    scores: pd.DataFrame | None = None,
    reference: str | None = None,
    block: int = 4,
    n_boot: int = 5000,
    seed: int = SEED,
) -> pd.DataFrame:
    """Models sorted by mean CRPS per series and horizon, with a rank and a paired check vs M1.

    ``rank`` 1 is the lowest mean CRPS (ties broken by model name). ``vs_ref`` is the paired
    relative CRPS difference against ``reference`` (default: the ``m1_`` model), from
    :func:`compare_pair`: ``(reference - model) / reference``, positive = lower CRPS than the
    reference, with its 95% block-bootstrap CI and a one-word verdict. The ranking orders the
    means; the paired column says whether a gap is larger than chance.
    """
    if scores is None:
        scores = score_table(scored, block, n_boot, seed)
    models = sorted(scored["model"].unique())
    if reference is None:
        reference = reference_model(models)
    paired = {}
    if reference is not None:
        for model in models:
            if model == reference:
                continue
            table = compare_pair(scored, reference, model, block=block, n_boot=n_boot, seed=seed)
            for row in table.itertuples(index=False):
                paired[(row.series_id, row.horizon, model)] = row

    columns = [
        "series_id",
        "horizon",
        "rank",
        "n_models",
        "model",
        "n",
        "crps",
        "crps_lo",
        "crps_hi",
        "vs_ref",
        "vs_ref_lo",
        "vs_ref_hi",
        "vs_ref_n",
        "verdict",
    ]
    rows = []
    for (series_id, horizon), g in scores.groupby(["series_id", "horizon"]):
        g = g.dropna(subset=["crps"]).sort_values(["crps", "model"])
        for rank, row in enumerate(g.itertuples(index=False), start=1):
            out = {
                "series_id": series_id,
                "horizon": horizon,
                "rank": rank,
                "n_models": len(g),
                "model": row.model,
                "n": row.n,
                "crps": row.crps,
                "crps_lo": row.crps_lo,
                "crps_hi": row.crps_hi,
                "vs_ref": np.nan,
                "vs_ref_lo": np.nan,
                "vs_ref_hi": np.nan,
                "vs_ref_n": 0,
                "verdict": "",
            }
            pair = paired.get((series_id, horizon, row.model))
            if row.model == reference:
                out["verdict"] = "reference"
            elif pair is not None:
                out.update(
                    vs_ref=pair.relative,
                    vs_ref_lo=pair.rel_low,
                    vs_ref_hi=pair.rel_high,
                    vs_ref_n=pair.n,
                    verdict=_short_verdict(pair.verdict, row.model, reference),
                )
            rows.append(out)
    table = pd.DataFrame(rows, columns=columns)
    order = {sid: i for i, sid in enumerate(_series_order(table["series_id"].unique()))}
    return table.sort_values(
        ["series_id", "horizon", "rank"],
        key=lambda c: c.map(order) if c.name == "series_id" else c,
        ignore_index=True,
    )


def reference_rank_table(ranking: pd.DataFrame, reference: str) -> pd.DataFrame:
    """Series as rows, horizons as columns: the reference model's rank, ``"k of n"``."""
    sub = ranking[ranking["model"] == reference]
    horizons = sorted(ranking["horizon"].unique())
    out = pd.DataFrame({"series_id": _series_order(ranking["series_id"].unique())})
    for h in horizons:
        cells = {
            r.series_id: f"{r.rank} of {r.n_models}"
            for r in sub[sub["horizon"] == h].itertuples(index=False)
        }
        out[f"h = {h}"] = [cells.get(s, "") for s in out["series_id"]]
    return out


def interval_width_table(
    scored: pd.DataFrame,
    levels: Sequence[float] = WIDTH_LEVELS,
    block: int = 4,
    n_boot: int = 5000,
    seed: int = SEED,
) -> pd.DataFrame:
    """Mean width of the central intervals per series, model and horizon, with 95% CIs.

    Width is ``q(1 - (1 - level) / 2) - q((1 - level) / 2)`` of the h-week log return, per
    scored origin; its mean over origins gets the same block bootstrap as the scores. Empty
    when the table has no quantile columns for these levels.
    """
    columns = ["series_id", "model", "interval", "horizon", "n", "width", "width_lo", "width_hi"]
    kept = scored[scored["scored"]]
    rows = []
    for level in levels:
        lo_col, hi_col = quantile_columns(np.array([(1 - level) / 2, (1 + level) / 2]))
        if lo_col not in kept or hi_col not in kept:
            return pd.DataFrame(columns=columns)
        width = kept[hi_col] - kept[lo_col]
        frame = kept[["series_id", "model", "horizon", "origin"]].assign(width=width)
        for (series_id, model, horizon), g in frame.groupby(["series_id", "model", "horizon"]):
            values = g.sort_values("origin")["width"].to_numpy()
            mean, lo, hi = mean_ci(values, block, n_boot, seed)
            label = f"{round(level * 100)}%"
            rows.append([series_id, model, label, horizon, len(values), mean, lo, hi])
    return pd.DataFrame(rows, columns=columns)


def _ranking_display(ranking: pd.DataFrame, reference: str | None) -> pd.DataFrame:
    out = pd.DataFrame(
        {
            "series_id": ranking["series_id"],
            "horizon": ranking["horizon"],
            "rank": ranking["rank"],
            "model": ranking["model"],
            "n": ranking["n"],
            "CRPS [95% CI]": _ci_column(ranking, "crps"),
        }
    )
    if reference is not None:
        out[f"CRPS gain vs {reference} [95% CI]"] = [
            "" if np.isnan(r) else ci_text(r, lo, hi, pct=True)
            for r, lo, hi in zip(
                ranking["vs_ref"], ranking["vs_ref_lo"], ranking["vs_ref_hi"], strict=True
            )
        ]
        out["verdict"] = ranking["verdict"]
    return out


def _width_display(widths: pd.DataFrame) -> pd.DataFrame:
    keys = ["series_id", "model", "interval"]
    order = {sid: i for i, sid in enumerate(_series_order(widths["series_id"].unique()))}
    groups = sorted(widths.groupby(keys).groups, key=lambda k: (order[k[0]], k[1], k[2]))
    horizons = sorted(widths["horizon"].unique())
    indexed = widths.set_index([*keys, "horizon"])
    rows = []
    for key in groups:
        row = dict(zip(keys, key, strict=True))
        for h in horizons:
            if (*key, h) in indexed.index:
                r = indexed.loc[(*key, h)]
                row[f"h = {h}"] = ci_text(r["width"], r["width_lo"], r["width_hi"])
            else:
                row[f"h = {h}"] = ""
        rows.append(row)
    return pd.DataFrame(rows, columns=[*keys, *(f"h = {h}" for h in horizons)])


def resolve_pairs(models: Sequence[str], pairs: Sequence[str] | None) -> list[tuple[str, str]]:
    """Explicit ``baseline:candidate`` pairs, or the defaults that exist in the run."""
    if pairs:
        out = []
        for pair in pairs:
            baseline, sep, candidate = pair.partition(":")
            if not sep:
                raise ValueError(f"pair {pair!r} must look like baseline:candidate")
            out.append((baseline, candidate))
        return out
    out = []
    for base_prefix, cand_prefix in DEFAULT_PAIRS:
        bases = [m for m in models if m.startswith(base_prefix)]
        cands = [m for m in models if m.startswith(cand_prefix)]
        out.extend((b, c) for b in bases for c in cands)
    return out


def markdown_table(frame: pd.DataFrame, digits: int = 4) -> str:
    """A GitHub markdown table (no ``tabulate`` dependency)."""

    def fmt(value: object) -> str:
        if isinstance(value, float | np.floating):
            return "" if np.isnan(value) else f"{value:.{digits}f}"
        return str(value)

    header = "| " + " | ".join(map(str, frame.columns)) + " |"
    rule = "|" + "|".join("---" for _ in frame.columns) + "|"
    body = ["| " + " | ".join(fmt(v) for v in row) + " |" for row in frame.itertuples(index=False)]
    return "\n".join([header, rule, *body])


def ci_text(mean: float, lo: float, hi: float, digits: int = 4, pct: bool = False) -> str:
    """``mean [lo, hi]`` for a report cell; no interval when there were too few origins."""

    def f(v: float) -> str:
        v = v + 0.0  # no "-0.000"
        text = f"{100 * v:+.1f}%" if pct else f"{v:.{digits}f}"
        return text.replace("-0.0%", "0.0%").replace("+0.0%", "0.0%") if pct else text

    if np.isnan(mean):
        return ""
    if np.isnan(lo) or np.isnan(hi):
        return f"{f(mean)} (too few origins for a CI)"
    return f"{f(mean)} [{f(lo)}, {f(hi)}]"


def _ci_column(frame: pd.DataFrame, metric: str, digits: int = 4) -> list[str]:
    return [
        ci_text(m, lo, hi, digits)
        for m, lo, hi in zip(
            frame[metric], frame[f"{metric}_lo"], frame[f"{metric}_hi"], strict=True
        )
    ]


def _series_order(series: Sequence[str]) -> list[str]:
    return sorted(s for s in set(series) if s != "all") + (["all"] if "all" in series else [])


def headline_table(
    scores: pd.DataFrame, horizon: int = PRIMARY_HORIZON, include_all: bool = True
) -> pd.DataFrame:
    """Models as rows; CRPS and 90% coverage with CIs per series at one horizon."""
    at_h = scores[scores["horizon"] == horizon]
    if not include_all:
        at_h = at_h[at_h["series_id"] != "all"]
    out = pd.DataFrame({"model": sorted(at_h["model"].unique())})
    for series_id in _series_order(at_h["series_id"].unique()):
        sub = at_h[at_h["series_id"] == series_id].set_index("model").reindex(out["model"])
        out[f"{series_id} CRPS"] = _ci_column(sub, "crps")
        out[f"{series_id} cover 90%"] = _ci_column(sub, "cover90", digits=2)
    return out


def _comparison_display(table: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "series_id": table["series_id"],
            "horizon": table["horizon"],
            "n": table["n"],
            "n_eff": table["n_eff"],
            "diff [95% CI]": [
                ci_text(d, lo, hi)
                for d, lo, hi in zip(table["diff"], table["ci_low"], table["ci_high"], strict=True)
            ],
            "relative [95% CI]": [
                ci_text(r, lo, hi, pct=True)
                for r, lo, hi in zip(
                    table["relative"], table["rel_low"], table["rel_high"], strict=True
                )
            ],
            "verdict": table["verdict"],
        }
    )


def _coverage_display(table: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "series_id": table["series_id"],
            "horizon": table["horizon"],
            "level": table["nominal"].map(lambda v: f"{round(100 * v)}%"),
            "n": table["n"],
            "baseline": table["baseline_cover"].map(lambda v: f"{v:.2f}"),
            "candidate": table["candidate_cover"].map(lambda v: f"{v:.2f}"),
            "candidate - baseline [95% CI]": [
                ci_text(d, lo, hi, digits=3)
                for d, lo, hi in zip(table["diff"], table["ci_low"], table["ci_high"], strict=True)
            ],
            "verdict": table["verdict"],
        }
    )


def build_report(
    scored: pd.DataFrame,
    run_name: str,
    pairs: Sequence[str] | None = None,
    n_boot: int = 5000,
    figures: Sequence[tuple[str, str]] | None = None,
    period: str = "all",
) -> str:
    """The evaluation report for one run, as markdown.

    ``figures`` lists ``(caption, relative path)`` of forecast figures to link. ``period``
    (a key of :data:`PERIODS`) restricts every number to the origins in that period.
    """
    scored = restrict_period(scored, period)
    if not scored["scored"].any():
        raise ValueError(f"no scored origins in the {period_text(period)}")
    models = sorted(scored["model"].unique())
    resolved = resolve_pairs(models, pairs)
    kept = scored[scored["scored"]]
    scores = score_table(scored, n_boot=n_boot)
    title = f"# Evaluation: {run_name}"
    lines = [
        title if period == "all" else f"{title} ({period_text(period)})",
        "",
        f"This report covers the {period_text(period)}. Every table, ranking, interval and "
        "figure below uses these origins only. The split is by origin date, so at h = 8 and "
        "13 the outcomes of the last 2020 origins are prices from early 2021."
        if period != "all"
        else "This report covers all origins after the warm-up.",
        "",
        f"Models: {', '.join(models)}. Horizons (weeks): "
        f"{', '.join(map(str, sorted(scored['horizon'].unique())))}. Scored origins "
        f"{kept['origin'].min().date()} to {kept['origin'].max().date()}.",
        "",
        "Target: h-week log return. CRPS is twice the mean pinball loss over 99 quantiles "
        "(lower is better). Coverage is the share of outcomes inside the central interval "
        "(nominal 0.80 / 0.90). PIT tails are the shares of outcomes in the bottom and top "
        "decile of the forecast (nominal 0.10 each).",
        "",
        "Every number is shown as `value [95% CI]`: a moving-block bootstrap over origins "
        f"(block 4 origins, {n_boot} resamples, seed {SEED}), which keeps the serial "
        "dependence between neighbouring origins. `all` averages the series at each origin "
        "and resamples them together. Fewer than 8 origins give no interval.",
        "",
    ]
    if PRIMARY_HORIZON in set(scores["horizon"]):
        lines += [
            f"## Headline: h = {PRIMARY_HORIZON} weeks",
            "",
            "Per-model CIs say how precisely each score is known. To compare two models use "
            "the paired differences below: they share origins, so they are much tighter than "
            "the overlap of two separate intervals suggests.",
            "",
            markdown_table(headline_table(scores)),
            "",
        ]
    reference = reference_model(models)
    ranking = ranking_table(scored, scores, reference, n_boot=n_boot)
    if reference is not None and len(ranking):
        lines += [
            "## Chronos-2's rank",
            "",
            f"Rank of {reference} (Chronos-2 on the target alone, zero-shot) by mean CRPS, "
            "out of the number of models scored at that series and horizon (1 = lowest CRPS). "
            "A rank orders the means only; whether a gap is larger than chance is in the "
            "paired column of the model ranking below.",
            "",
            markdown_table(reference_rank_table(ranking, reference)),
            "",
        ]
    if figures:
        lines += [
            "## Forecast figures",
            "",
            "Each figure shows forecasts of the h-week log return, log P(t+h) - log P(t), by "
            "forecast origin t: the median line, the 80% and 90% bands, and the realised return "
            "as dots. The bands join forecasts made 4 weeks apart. A return of 0.10 is about a "
            "10% price change. The figures show returns only, not prices.",
            "",
        ]
        for caption, path in figures:
            lines += [f"![{caption}]({path})", ""]
    n_compared = int(ranking["verdict"].isin(["better", "worse", "no detectable difference"]).sum())
    lines += [
        "## Model ranking",
        "",
        "Per series and horizon, models sorted by mean CRPS (rank 1 = lowest). "
        + (
            f"`CRPS gain vs {reference}` is the paired difference against {reference} on the "
            f"origins scored for both, ({reference} CRPS - model CRPS) / {reference} mean CRPS: "
            f"positive = lower CRPS than {reference}. `better` / `worse` mean the 95% CI "
            "excludes 0; otherwise there is no detectable difference at this power. "
            f"Each verdict is a separate comparison, not adjusted for the {n_compared} "
            "comparisons in this table, so about 5% of them (about "
            f"{round(0.05 * n_compared)}) may read better or worse by chance alone."
            if reference is not None
            else "No m1_ model in the run, so there is no paired column."
        ),
        "",
        markdown_table(_ranking_display(ranking, reference)),
        "",
    ]

    display = scores[["series_id", "horizon", "model", "n"]].copy()
    for metric, label, digits in [
        ("crps", "CRPS", 4),
        ("cover80", "cover 80%", 2),
        ("cover90", "cover 90%", 2),
        ("pit_bottom10", "PIT bottom 10%", 2),
        ("pit_top10", "PIT top 10%", 2),
    ]:
        display[label] = _ci_column(scores, metric, digits)
    lines += ["## Scores", "", markdown_table(display), ""]

    widths = interval_width_table(scored, n_boot=n_boot)
    lines += [
        "## Interval width by horizon",
        "",
        "Mean width of the central 80% and 90% forecast intervals, in h-week log-return units "
        "(0.10 is roughly a 10% price range), over scored origins, with 95% block-bootstrap "
        "CIs. Narrower is better only when coverage (above) stays near the nominal level.",
        "",
        markdown_table(_width_display(widths))
        if len(widths)
        else "Not available: the forecast table has no quantile columns for these intervals.",
        "",
    ]

    lines += [
        "## CRPS comparisons",
        "",
        "`diff` = baseline CRPS - candidate CRPS per origin (positive = candidate better); "
        "`relative` = diff / baseline mean CRPS. `n_eff` is the AR(1) effective sample size "
        "of the differences.",
        "",
    ]
    primary_base, primary_cand = DEFAULT_PAIRS[0]
    tables = {pair: compare_pair(scored, *pair, n_boot=n_boot) for pair in resolved}
    for (baseline, candidate), table in tables.items():
        if not (baseline.startswith(primary_base) and candidate.startswith(primary_cand)):
            continue
        main_rows = table[table["horizon"] == PRIMARY_HORIZON]
        lines += [
            f"### Primary: {candidate} vs {baseline}, h = {PRIMARY_HORIZON} weeks",
            "",
            markdown_table(_comparison_display(main_rows))
            if len(main_rows)
            else f"No origins at h = {PRIMARY_HORIZON} scored for both models.",
            "",
        ]
    lines += ["### All pairs and horizons (secondary)", ""]
    if not tables:
        lines += ["No model pairs to compare.", ""]
    for (baseline, candidate), table in tables.items():
        lines += [
            f"#### {candidate} vs {baseline}",
            "",
            markdown_table(_comparison_display(table))
            if len(table)
            else "No origins scored for both models.",
            "",
        ]

    lines += [
        "## Calibration comparisons",
        "",
        "Coverage of the central 80% and 90% intervals, paired on the same origins: "
        "`candidate - baseline` > 0 means the candidate's interval holds the outcome more "
        "often. Which is better depends on where each sits against the nominal level, so "
        "read it with the per-model coverage CIs above.",
        "",
    ]
    for baseline, candidate in resolved:
        parts = [
            compare_coverage(scored, baseline, candidate, level, n_boot=n_boot)
            for level in (0.8, 0.9)
        ]
        table = pd.concat(parts, ignore_index=True)
        order = {sid: i for i, sid in enumerate(_series_order(table["series_id"].unique()))}
        table = table.sort_values(
            ["series_id", "horizon", "nominal"],
            key=lambda c: c.map(order) if c.name == "series_id" else c,
        )
        lines += [
            f"### {candidate} vs {baseline}",
            "",
            markdown_table(_coverage_display(table))
            if len(table)
            else "No origins scored for both models.",
            "",
        ]

    regimes = regime_table(scored, n_boot=n_boot)
    regime_display = regimes[["series_id", "horizon", "model", "window", "n"]].copy()
    regime_display.insert(
        4,
        "origins",
        [f"{a} to {b}" for a, b in zip(regimes["first"], regimes["last"], strict=True)],
    )
    regime_display["CRPS [95% CI]"] = _ci_column(regimes, "crps")
    lines += [
        "## By regime",
        "",
        "Mean CRPS by window, with origins assigned by their date (at long horizons an "
        "origin near a boundary resolves in the next window). `origins` gives the first and "
        "last origin each row covers"
        + (
            f"; windows are cut at the bounds of the {period} period, so a window's name can "
            "span more years than its rows"
            if period != "all"
            else ""
        )
        + ". The post-release windows are the only ones where Chronos-2's pretraining cannot "
        "have seen the outcomes; they are small, so read them as a check, not a verdict.",
        "",
        markdown_table(regime_display),
        "",
    ]
    return "\n".join(lines)


README_START = "<!-- evaluate:headline:start -->"
README_END = "<!-- evaluate:headline:end -->"
README_MODEL_NAMES = {
    "m0_random_walk": "M0 random walk",
    "m1_chronos2": "M1 Chronos-2",
    "m2_chronos2_brent": "M2 Chronos-2 + Brent (Path A)",
    "m3_driver": "M3 driver model",
    "m4_bps": "M4 BPS of M1 + M3 (Path B)",
    "m5_linear_pool": "M5 linear pool of M1 + M3",
}
README_SERIES_NAMES = {"palm_oil_usd": "Palm (USD)", "soybean_oil": "Soybean"}


def _readme_labels(table: pd.DataFrame) -> pd.DataFrame:
    """Readable model and series names for the README; unknown ids are kept as they are."""
    out = table.copy()
    out["model"] = out["model"].map(lambda m: README_MODEL_NAMES.get(m, m))
    columns = {}
    for col in out.columns:
        for series_id, name in README_SERIES_NAMES.items():
            if col.startswith(f"{series_id} "):
                columns[col] = name + col[len(series_id) :]
    return out.rename(columns={"model": "Model", **columns})


def update_readme(readme: Path, scored: pd.DataFrame, run_name: str, n_boot: int = 5000) -> None:
    """Rewrite the block between the README markers with the headline table and its CIs."""
    text = readme.read_text(encoding="utf-8")
    if text.count(README_START) != 1 or text.count(README_END) != 1:
        raise ValueError(f"{readme} needs exactly one {README_START} ... {README_END} block")
    before, rest = text.split(README_START)
    _, after = rest.split(README_END)
    table = _readme_labels(headline_table(score_table(scored, n_boot=n_boot), include_all=False))
    block = (
        f"{README_START}\n"
        f"_{PRIMARY_HORIZON}-week horizon, value [95% CI] (moving-block bootstrap over origins). "
        f"Generated from `results/{run_name}` by "
        f"`python -m undercurrent.backtest.evaluate --run {run_name} --readme README.md`._\n\n"
        f"{markdown_table(table)}\n"
        f"{README_END}"
    )
    readme.write_text(before + block + after, encoding="utf-8")


#: Horizons (weeks) of the M1 forecast figures, and of the model comparison figure.
FAN_HORIZONS = (1, 4, 13)
COMPARE_HORIZON = PRIMARY_HORIZON
#: Models overlaid in the comparison figure, by prefix (each must match exactly one model).
COMPARE_PREFIXES = ("m1_", "m2_", "m4_")
#: Quantile levels the forecast figures need.
FIGURE_LEVELS = (0.05, 0.1, 0.5, 0.9, 0.95)


def write_figures(
    scored: pd.DataFrame,
    run_name: str,
    fig_dir: Path,
    link_dir: str,
    price_dir: Path | None = None,
    fans_from: tuple[Path, str] | None = None,
) -> list[tuple[str, str]]:
    """Write the forecast figures of a run as PNG; return ``(caption, link)`` for the report.

    Per series: the M1 (Chronos-2 alone) forecasts at h = 1, 4 and 13 weeks (those in the
    run), and one figure at h = 4 overlaying the medians and 80% bands of M1, M2 and M4
    (prefixes that match more than one model are left out). These show h-week log returns
    and need only the forecast table.

    With ``price_dir``, the same figures are also drawn with a price panel into
    ``price_dir`` (not linked). Prices come from the same weekly tables the run used
    (``load_weekly``); a mismatch with the run's outcomes is reported, since it means the
    data changed after the run.

    With ``fans_from = (directory, link directory)``, the M1 figures are not drawn again:
    the report links the copies already in ``directory`` (another run's figures, whose M1
    forecasts :func:`check_same_reference` has found identical), which must exist.
    """
    needed = quantile_columns(np.array(FIGURE_LEVELS))
    missing = [c for c in needed if c not in scored]
    if missing:
        print(f"No forecast figures: the forecast table has no {', '.join(missing)} columns.")
        return []
    models = sorted(scored["model"].unique())
    reference = reference_model(models)
    compare = []
    for prefix in COMPARE_PREFIXES:
        matches = [m for m in models if m.startswith(prefix)]
        if len(matches) == 1:
            compare.extend(matches)
    if reference is None and len(compare) < 2:
        return []

    import matplotlib

    matplotlib.use("Agg")
    from undercurrent.backtest import plots

    kept = scored[scored["scored"]]
    series = sorted(kept["series_id"].unique())
    horizons = set(kept["horizon"])
    figures = []  # (file name, caption, fan model or None, comparison models or None, sid, h)
    for sid in series:
        label = plots.SERIES_LABELS.get(sid, sid)
        if reference is not None:
            for h in FAN_HORIZONS:
                if h in horizons:
                    caption = f"{plots.model_label(reference)}, {label}, {h}-week forecasts"
                    figures.append(
                        (f"{reference}_{sid}_h{h}.png", caption, reference, None, sid, h)
                    )
        if len(compare) >= 2 and COMPARE_HORIZON in horizons:
            h = COMPARE_HORIZON
            caption = f"{', '.join(compare)}, {label}, {h}-week forecasts"
            figures.append((f"compare_{sid}_h{h}.png", caption, None, compare, sid, h))

    def draw(model, models_, sid, h, prices=None, unit=None):
        if model is not None:
            return plots.forecast_fan(scored, sid, model, h, prices, unit)
        return plots.forecast_compare(scored, sid, models_, h, prices, unit)

    links = []
    drawn = 0
    for name, caption, model, models_, sid, h in figures:
        if model is not None and fans_from is not None:
            source, source_link = fans_from
            if not (source / name).exists():
                raise FileNotFoundError(f"{source / name} is missing: evaluate that run first")
            links.append((caption, f"{source_link}/{name}"))
            continue
        fig_dir.mkdir(parents=True, exist_ok=True)
        fig = draw(model, models_, sid, h)
        fig.savefig(fig_dir / name, dpi=150)
        plots.pyplot().close(fig)
        links.append((caption, f"{link_dir}/{name}"))
        drawn += 1
    print(f"Wrote {drawn} forecast figures (returns) to {fig_dir}; linked {len(links) - drawn}")

    if price_dir is not None:
        prices, units = _load_prices(series, kept)
        if prices:
            price_dir.mkdir(parents=True, exist_ok=True)
            for name, _, model, models_, sid, h in figures:
                fig = draw(model, models_, sid, h, prices[sid], units.get(sid))
                fig.savefig(price_dir / name, dpi=150)
                plots.pyplot().close(fig)
            print(f"Wrote {len(figures)} price-level figures to {price_dir} (not for git)")
    return links


def check_same_reference(scored: pd.DataFrame, other: pd.DataFrame) -> None:
    """Raise unless both tables hold the same M1 forecasts, outcomes and scored origins."""
    reference = reference_model(sorted(scored["model"].unique()))
    if reference is None or reference not in set(other["model"]):
        raise ValueError(f"both runs need the same reference model, got {reference!r}")
    columns = [
        "series_id",
        "horizon",
        "origin",
        "scored",
        "y_true",
        *quantile_columns(np.array(FIGURE_LEVELS)),
    ]

    def rows(table: pd.DataFrame) -> pd.DataFrame:
        kept = table.loc[table["model"] == reference, columns]
        return kept.sort_values(["series_id", "horizon", "origin"]).reset_index(drop=True)

    try:
        pd.testing.assert_frame_equal(rows(scored), rows(other), check_exact=True)
    except AssertionError as err:
        raise ValueError(f"the two runs' {reference} forecasts differ: {err}") from None


def _load_prices(
    series: list[str], kept: pd.DataFrame
) -> tuple[dict[str, pd.Series], dict[str, str]]:
    """Weekly target prices and units, checked against the run's outcomes ({} if missing)."""
    from undercurrent.data.weekly import load_registry, load_weekly

    registry = load_registry()
    try:
        prices = {sid: load_weekly(sid, registry)["value"] for sid in series}
    except (FileNotFoundError, KeyError) as err:
        print(f"No price-level figures: cannot load the target prices ({err}).")
        return {}, {}
    for sid in series:
        rows = kept[kept["series_id"] == sid].drop_duplicates(["origin", "horizon"])
        later = pd.DatetimeIndex(rows["origin"]) + pd.to_timedelta(rows["horizon"] * 7, "D")
        p = prices[sid]
        recomputed = np.log(p.reindex(later).to_numpy()) - np.log(
            p.reindex(rows["origin"]).to_numpy()
        )
        gap = np.nanmax(np.abs(recomputed - rows["y_true"].to_numpy()), initial=0.0)
        if not np.isfinite(recomputed).all() or gap > 1e-9:
            print(
                f"Warning: {sid} prices in data/clean no longer match the run's outcomes "
                f"(largest gap {gap:.2e} in log return); the figures use today's prices."
            )
    units = {sid: registry.get(sid, {}).get("unit") for sid in series}
    return prices, units


def main(argv: Sequence[str] | None = None) -> Path:
    parser = argparse.ArgumentParser(description="Evaluate a backtest run.")
    parser.add_argument("--run", required=True, help="run name under results/")
    parser.add_argument(
        "--pair", action="append", help="baseline:candidate model names (repeatable)"
    )
    parser.add_argument("--n-boot", type=int, default=5000)
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument(
        "--readme", type=Path, default=None, help="also refresh the headline table in this file"
    )
    parser.add_argument(
        "--period",
        choices=sorted(PERIODS),
        default="all",
        help="validation: origins up to 2020-12-31; test: from 2021-01-01; all (default)",
    )
    parser.add_argument(
        "--no-figures",
        action="store_true",
        help="skip the forecast figures (written next to the report)",
    )
    parser.add_argument(
        "--fans-from",
        default=None,
        metavar="RUN",
        help="link RUN's M1 figures (same period) instead of drawing identical copies; "
        "RUN's M1 forecasts must match this run's",
    )
    parser.add_argument(
        "--price-figures",
        action="store_true",
        help="also draw the forecast figures as prices, into reports/figures/local/ (git-ignored)",
    )
    args = parser.parse_args(argv)
    if args.readme and args.period != "all":
        parser.error("--readme takes the headline over all origins; drop --period")

    scored = restrict_period(
        pd.read_parquet(RESULTS_DIR / args.run / "forecasts.parquet"), args.period
    )
    suffix = "" if args.period == "all" else f"_{args.period}"
    out = args.out or REPO_ROOT / "reports" / f"{args.run}_evaluation{suffix}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    figures = []
    if not args.no_figures:
        link_dir = f"figures/{args.run}{suffix}"
        price_dir = (
            out.parent / "figures" / "local" / f"{args.run}{suffix}" if args.price_figures else None
        )
        fans_from = None
        if args.fans_from:
            other = pd.read_parquet(RESULTS_DIR / args.fans_from / "forecasts.parquet")
            check_same_reference(scored, restrict_period(other, args.period))
            fans_from = (
                out.parent / "figures" / f"{args.fans_from}{suffix}",
                f"figures/{args.fans_from}{suffix}",
            )
        figures = write_figures(
            scored, args.run, out.parent / link_dir, link_dir, price_dir, fans_from
        )
    report = build_report(scored, args.run, args.pair, args.n_boot, figures, args.period)
    out.write_text(report + "\n", encoding="utf-8")
    print(f"Wrote {out}")
    if args.readme:
        update_readme(args.readme, scored, args.run, args.n_boot)
        print(f"Updated the headline table in {args.readme}")
    return out


if __name__ == "__main__":
    main()
