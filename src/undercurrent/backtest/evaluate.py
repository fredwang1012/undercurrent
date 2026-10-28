"""Evaluate a finished run: score tables, model comparisons with block-bootstrap CIs, regimes.

Reads ``results/<run>/forecasts.parquet`` (written by ``backtest.run``) and writes
``reports/<run>_evaluation.md``. Only aggregate scores leave ``results/``: no prices,
quantiles or outcomes, so the report can be shared without republishing source data.

What it reports, per series and horizon:

* mean CRPS, 80/90% coverage and the share of outcomes in the PIT's bottom and top deciles;
* CRPS differences for model pairs (``baseline - candidate``, positive = candidate
  better), also pooled over series (``all``), with a moving-block bootstrap 95% CI over
  origins and the AR(1) effective sample size.
  An interval that holds 0 reads "no detectable difference at this power";
* the same mean CRPS by regime (calm 2018-19, volatile 2020-22, recent 2023-) and on the
  origins after the Chronos-2 release (2025-10-20), where its pretraining cannot have seen
  the outcomes (2025-10-30 as an alternative cutoff).

The primary verdict is M4 vs M2 at the 4-week horizon; every other pair and horizon is
reported as secondary.

Usage
-----
::

    python -m undercurrent.backtest.evaluate --run poc_bps
    python -m undercurrent.backtest.evaluate --run poc_bps --pair m2_chronos2_brent:m4_bps
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path

import numpy as np
import pandas as pd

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

#: Default comparisons as (baseline prefix, candidate prefix); the first is the primary one.
DEFAULT_PAIRS = [
    ("m2_", "m4_"),  # primary: BPS vs Chronos-2 with native covariates
    ("m1_", "m4_"),
    ("m5_", "m4_"),
    ("m1_", "m2_"),
    ("m0_", "m1_"),
    ("m0_", "m3_"),
]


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
    block = min(block, n)
    rng = np.random.default_rng(seed)
    n_blocks = -(-n // block)
    starts = rng.integers(0, n - block + 1, size=(n_boot, n_blocks))
    idx = (starts[:, :, None] + np.arange(block)).reshape(n_boot, -1)[:, :n]
    means = values[idx].mean(axis=1)
    tail = (1 - level) / 2 * 100
    lo, hi = np.percentile(means, [tail, 100 - tail])
    return float(lo), float(hi)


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
    "verdict",
]


def score_table(scored: pd.DataFrame) -> pd.DataFrame:
    """Mean CRPS, coverage and PIT tail shares per series, horizon and model."""
    kept = scored[scored["scored"]]
    g = kept.groupby(["series_id", "horizon", "model"])
    return pd.DataFrame(
        {
            "n": g.size(),
            "crps": g["crps"].mean(),
            "cover80": g["cover80"].mean(),
            "cover90": g["cover90"].mean(),
            "pit_bottom10": g["pit"].apply(lambda p: float((p <= 0.1).mean())),
            "pit_top10": g["pit"].apply(lambda p: float((p >= 0.9).mean())),
        }
    ).reset_index()


def regime_table(scored: pd.DataFrame) -> pd.DataFrame:
    """Mean CRPS per series, horizon and model in each regime and after the Chronos-2 release."""
    kept = scored[scored["scored"]].copy()
    windows = {
        **{name: (pd.Timestamp(a), pd.Timestamp(b)) for name, (a, b) in REGIMES.items()},
        "post Chronos-2 release": (CHRONOS2_RELEASE, pd.Timestamp("2100-01-01")),
        "post 2025-10-30 (alt. cutoff)": (CHRONOS2_RELEASE_ALT, pd.Timestamp("2100-01-01")),
    }
    frames = []
    for name, (start, end) in windows.items():
        part = kept[(kept["origin"] >= start) & (kept["origin"] <= end)]
        if part.empty:
            continue
        g = part.groupby(["series_id", "horizon", "model"])["crps"].agg(["size", "mean"])
        frames.append(g.rename(columns={"size": "n", "mean": "crps"}).assign(window=name))
    if not frames:
        return pd.DataFrame(columns=["series_id", "horizon", "model", "window", "n", "crps"])
    return pd.concat(frames).reset_index()[["series_id", "horizon", "model", "window", "n", "crps"]]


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


def build_report(
    scored: pd.DataFrame, run_name: str, pairs: Sequence[str] | None = None, n_boot: int = 5000
) -> str:
    """The evaluation report for one run, as markdown."""
    models = sorted(scored["model"].unique())
    resolved = resolve_pairs(models, pairs)
    kept = scored[scored["scored"]]
    lines = [
        f"# Evaluation: {run_name}",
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
        "## Scores",
        "",
        markdown_table(score_table(scored)),
        "",
        "## Comparisons",
        "",
        "`diff` = baseline CRPS - candidate CRPS (positive = candidate better); `relative` = "
        "diff / baseline. 95% CI from a moving-block bootstrap (block 4 origins, "
        f"{n_boot} resamples, seed {SEED}); `n_eff` is the AR(1) effective sample size of "
        "the differences. `all` averages the series at each origin. Fewer than 8 origins: "
        f"'{TOO_FEW}'.",
        "",
    ]
    cols = ["series_id", "horizon", "n", "n_eff", "diff", "relative", "ci_low", "ci_high"]
    primary_base, primary_cand = DEFAULT_PAIRS[0]
    tables = {pair: compare_pair(scored, *pair, n_boot=n_boot) for pair in resolved}
    for (baseline, candidate), table in tables.items():
        if not (baseline.startswith(primary_base) and candidate.startswith(primary_cand)):
            continue
        main_rows = table[table["horizon"] == PRIMARY_HORIZON]
        lines += [
            f"### Primary: {candidate} vs {baseline}, h = {PRIMARY_HORIZON} weeks",
            "",
            markdown_table(main_rows[[*cols, "verdict"]])
            if len(main_rows)
            else f"No origins at h = {PRIMARY_HORIZON} scored for both models.",
            "",
        ]
    lines += [
        "### All pairs and horizons (secondary)",
        "",
    ]
    if not tables:
        lines += ["No model pairs to compare.", ""]
    for (baseline, candidate), table in tables.items():
        lines += [
            f"#### {candidate} vs {baseline}",
            "",
            markdown_table(table[[*cols, "verdict"]])
            if len(table)
            else "No origins scored for both models.",
            "",
        ]
    lines += [
        "## By regime",
        "",
        "Mean CRPS by window, with origins assigned by their date (at long horizons an "
        "origin near a boundary resolves in the next window). The post-release windows are "
        "the only ones where Chronos-2's pretraining cannot have seen the outcomes; they are "
        "small, so read them as a check, not a verdict.",
        "",
        markdown_table(regime_table(scored)),
        "",
    ]
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> Path:
    parser = argparse.ArgumentParser(description="Evaluate a backtest run.")
    parser.add_argument("--run", required=True, help="run name under results/")
    parser.add_argument(
        "--pair", action="append", help="baseline:candidate model names (repeatable)"
    )
    parser.add_argument("--n-boot", type=int, default=5000)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)

    scored = pd.read_parquet(RESULTS_DIR / args.run / "forecasts.parquet")
    report = build_report(scored, args.run, args.pair, args.n_boot)
    out = args.out or REPO_ROOT / "reports" / f"{args.run}_evaluation.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(report + "\n", encoding="utf-8")
    print(f"Wrote {out}")
    return out


if __name__ == "__main__":
    main()
