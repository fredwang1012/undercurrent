"""Driver study report: one card per candidate driver, following H3L's checklist.

For each driver the card gives the economic story, family, source, frequency, release
lag (measured on the rows FRED's archive of first releases dates, where it has them) and
close time, a figure of driver and target returns next to the lag 1-13 correlations, and
per target the Granger test, the lagged correlations and the 4-week predictive beta with
its bootstrap p-value (all from :mod:`undercurrent.analysis.driver_screening`). It also
lists the starred lag correlations, the driver's correlation with each kept driver and its
strongest correlation with any other driver, and the keep / drop decision read from
``configs/driver_shortlist.yaml``.

Above the cards: a cross-correlation and Granger overview (one heatmap of the lag
correlations, the univariate and multivariate Granger tests, and a driver-to-driver Granger
matrix), the final driver selection with the pre-stated corn / wheat rule
(:func:`grains_choice`), and a paired comparison of R² at 13 and 8 weeks.

Method (stated at the top of the report): decisions use only the selection window
(weeks before the first backtest origin), and every statistic comes from it; the returns
panel of each figure also shows the later weeks, shaded, as context. Driver-vs-target
statistics are on weekly changes of the values released by each Friday (log returns,
differences for non-positive series); driver-to-driver correlations place each driver in
the week its values describe. Correlation and beta intervals are 95% moving-block
bootstrap intervals (4-week blocks for correlations, blocks of twice the horizon for
betas); Granger and regression p-values are Holm-adjusted across the drivers. Figures and
tables hold returns and statistics, never price levels.

Usage
-----
::

    python -m undercurrent.analysis.driver_study --targets palm_oil_usd soybean_oil \\
        --drivers brent ulsd_nyh_fred diesel_gulf natural_gas usdmyr_bnm brl_usd \\
        cad_usd cny_usd inr_usd usd_index nino34 rain_palm corn soybeans wheat
"""

from __future__ import annotations

import argparse

import numpy as np
import pandas as pd
import yaml
from statsmodels.stats.multitest import multipletests

from undercurrent.analysis import driver_screening as ds
from undercurrent.analysis.driver_screening import (
    CORR_LAGS,
    DEFAULT_SPLIT,
    H4_BLOCK,
    HORIZON,
    HORIZONS,
    JOINT,
    MIN_ROWS_PER_PARAM,
    MIN_WEEKS,
    MV_MAX_LAG,
    TOO_SHORT,
)
from undercurrent.backtest.evaluate import SEED, markdown_table
from undercurrent.backtest.plots import GRID, INK, panel_grid, pyplot
from undercurrent.data import fred
from undercurrent.data.usd_index import prepare_usd_index
from undercurrent.data.weekly import WEEK_FREQ, load_registry
from undercurrent.paths import CONFIG_DIR, REPO_ROOT

REPORT_PATH = REPO_ROOT / "reports" / "driver_study.md"
FIG_DIR = REPO_ROOT / "reports" / "figures" / "driver_study"
SHORTLIST_PATH = CONFIG_DIR / "driver_shortlist.yaml"
PENDING_REASON = "awaiting the Nov 6 shortlist"
N_BOOT = 5000
#: Robustness checks for results that survive the Holm adjustment: the selection window cut
#: in two at this date, and the window without the 2008-09 commodity crash.
HALF_SPLIT = pd.Timestamp("2012-01-01")
CRISIS = (pd.Timestamp("2008-07-01"), pd.Timestamp("2009-06-30"))
BLOCK = 4
#: The report shows the selection window only, so only that window is computed.
SELECTION = ("selection",)

#: The overview heatmap of the lag correlations, in ``FIG_DIR``.
OVERVIEW_FIG = "cross_correlation_overview.png"
#: Significance level of the pre-stated grains rule and of the "survives Holm" lists.
ALPHA = 0.05
#: The grains family and its default member: the rule of 2026-11-10 in docs/decisions.md
#: keeps this one unless exactly one other grains driver passes the multivariate test.
GRAINS = "grains"
GRAINS_DEFAULT = "corn"
#: Horizons compared in the "13 weeks vs 8 weeks" subsection.
R2_SHORT, R2_LONG = 8, 13

DEFAULT_TARGETS = ["palm_oil_usd", "soybean_oil"]
DEFAULT_DRIVERS = [
    "brent",
    "ulsd_nyh_fred",
    "diesel_gulf",
    "natural_gas",
    "usdmyr_bnm",
    "brl_usd",
    "cad_usd",
    "cny_usd",
    "inr_usd",
    "usd_index",
    "nino34",
    "rain_palm",
    "corn",
    "soybeans",
    "wheat",
]

DRIVER_COLOR = "#2a78d6"
TARGET_COLOR = "#eb6834"
CONTEXT_COLOR = GRID  # shading of the weeks after the selection window

COVERAGE_COLUMNS = [
    "series_id",
    "start",
    "end",
    "frequency_days",
    "lag_min_days",
    "lag_median_days",
    "lag_p90_days",
    "alfred_from",
    "fallback_pct_selection",
    "unit",
    "source",
]


def _release_date_source(series_id: str) -> pd.Series | None:
    """``"alfred"`` or ``"fallback"`` for each row of a FRED-dated series, by observation date.

    None for a series that FRED's archive of first releases does not date.
    """
    if series_id == prepare_usd_index.SERIES_ID:
        return prepare_usd_index.release_date_source()
    return fred.release_date_source(series_id)


def coverage_table(
    series_ids: list[str], selection: tuple[pd.Timestamp, pd.Timestamp] | None = None
) -> pd.DataFrame:
    """Span, observation frequency and release lag of each series' clean table.

    ``frequency_days`` is the median gap between observation dates. Lags are
    ``release_date - observation_date`` in days: ``lag_min_days`` over all rows; the
    median and 90th percentile over the rows ALFRED dates (from ``alfred_from``, its first
    such observation) for a FRED series, else over all rows. A FRED series' earlier rows
    are fallback-dated; ``fallback_lag_days`` is their lag when it is one number, and
    ``fallback_pct_selection`` their share (%) of the rows observed in ``selection``
    (start included, end excluded). Both are NaN for a series ALFRED does not date.
    """
    registry = load_registry()
    rows = []
    for series_id in series_ids:
        spec = registry[series_id]
        frame = ds.clean_table(series_id, registry)
        observed = frame["observation_date"]
        obs = observed.drop_duplicates().sort_values()
        lag = (frame["release_date"] - observed).dt.days
        row = {
            "series_id": series_id,
            "start": obs.iloc[0].date().isoformat(),
            "end": obs.iloc[-1].date().isoformat(),
            "frequency_days": float(obs.diff().dt.days.median()),
            "lag_min_days": float(lag.min()),
            "alfred_from": "",
            "fallback_rows": 0,
            "fallback_lag_days": np.nan,
            "fallback_pct_selection": np.nan,
            "unit": spec.get("unit", ""),
            "source": spec.get("source", ""),
        }
        measured = lag
        source = _release_date_source(series_id)
        if source is not None:
            kind = observed.map(source)
            alfred, fallback = (kind == "alfred").to_numpy(), (kind == "fallback").to_numpy()
            measured = lag[alfred]
            row["alfred_from"] = observed[alfred].min().date().isoformat()
            row["fallback_rows"] = int(fallback.sum())
            if lag[fallback].nunique() == 1:
                row["fallback_lag_days"] = float(lag[fallback].iloc[0])
            if selection is not None:
                inside = ((observed >= selection[0]) & (observed < selection[1])).to_numpy()
                if inside.any():
                    row["fallback_pct_selection"] = 100 * (fallback & inside).sum() / inside.sum()
        row["lag_median_days"] = float(measured.median())
        row["lag_p90_days"] = float(measured.quantile(0.9))
        rows.append(row)
    return pd.DataFrame(rows)


def _frequency_label(days: float) -> str:
    if days <= 3:
        return "daily"
    if days <= 8:
        return "weekly"
    return "monthly" if days >= 28 else f"every {days:.0f} days"


def _excludes_zero(lo: float, hi: float) -> bool:
    """True when a 95% interval excludes zero: such entries are starred."""
    return lo > 0 or hi < 0


def _interval(value: float, lo: float, hi: float, digits: int = 2) -> str:
    """``value [lo, hi]``, starred when the interval excludes zero.

    While either bound rounds to zero at ``digits`` decimals, the whole entry gets one more
    decimal, at most two more, so a bound just off zero (-0.005) does not print as -0.00.
    """
    if np.isnan(value):
        return TOO_SHORT
    star = "*" if _excludes_zero(lo, hi) else ""
    most = digits + 2
    while digits < most and any(float(f"{bound:.{digits}f}") == 0 for bound in (lo, hi)):
        digits += 1
    return f"{value:+.{digits}f} [{lo:+.{digits}f}, {hi:+.{digits}f}]{star}"


def _r2_text(value: float, lo: float, hi: float) -> str:
    """R squared in percent with its interval, e.g. ``0.4% [0.0%, 2.1%]``."""
    if np.isnan(value):
        return TOO_SHORT
    return f"{100 * value:.1f}% [{100 * lo:.1f}%, {100 * hi:.1f}%]"


def _p(value: float) -> str:
    if np.isnan(value):
        return TOO_SHORT
    return f"{value:.3f}" if value >= 0.001 else "< 0.001"


def _p_floor(n_boot: int, tests: int = 1) -> float:
    """The smallest non-zero bootstrap p, 2 / ``n_boot``, times ``tests`` for a Holm p (cap 1)."""
    return min(1.0, 2 * tests / n_boot)


def _boot_p(value: float, n_boot: int, tests: int = 1) -> str:
    """A bootstrap p-value, with 0 shown as the bound it stands for.

    A p of 0 means no resampled slope fell on the other side of zero, so it is shown as
    below :func:`_p_floor`: 2 / ``n_boot``, or for a Holm-adjusted p over ``tests`` drivers
    ``tests`` times that.
    """
    if value == 0:
        return f"< {_p_floor(n_boot, tests):g}"
    return _p(value)


def plot_driver(
    changes: pd.DataFrame,
    target: str,
    driver: str,
    split: pd.Timestamp,
    corr: pd.DataFrame | None = None,
):
    """Two panels: 4-week returns of driver and target, and lag 1-13 correlations with CIs.

    The returns panel shows the pair's full history, with the weeks from ``split`` on
    shaded and labelled as context only; the correlations are the selection window's.
    ``corr`` is a :func:`lagged_corr_table` result containing this pair; it is computed
    here (5000 resamples) when omitted. Only returns and correlations are drawn.
    """
    pyplot()
    if corr is None:
        corr = ds.lagged_corr_table(changes[[target, driver]], target, split, names=SELECTION)
    corr = corr[(corr["driver"] == driver) & (corr["window"] == "selection")]

    fig, (ax_ret, ax_corr) = panel_grid(2, 2, 5.0, 3.0)
    four_week = changes[[target, driver]].dropna().rolling(HORIZON).sum().dropna()
    ax_ret.plot(four_week.index, four_week[target], color=TARGET_COLOR, lw=0.8)
    ax_ret.set_ylabel(f"{target} 4-week change", color=TARGET_COLOR)
    twin = ax_ret.twinx()
    twin.plot(four_week.index, four_week[driver], color=DRIVER_COLOR, lw=0.8)
    twin.set_ylabel(f"{driver} 4-week change", color=DRIVER_COLOR)
    twin.spines["right"].set_visible(True)
    twin.spines["right"].set_color(GRID)
    start, end = four_week.index.min(), four_week.index.max()
    ax_ret.set_xlim(start, end)
    if end > split:
        context = ax_ret.axvspan(
            max(split, start),
            end,
            color=CONTEXT_COLOR,
            lw=0,
            zorder=0,
            label=f"from {split.year}: context only, not used for selection",
        )
        ax_ret.legend(
            handles=[context],
            loc="upper left",
            bbox_to_anchor=(0, -0.1),
            frameon=False,
            fontsize=8,
            handlelength=1.5,
        )
    ax_ret.set_title("4-week returns", color=INK, fontsize=9)

    ax_corr.axhline(0, color=GRID, lw=1)
    valid = corr.dropna(subset=["corr"])
    if valid.empty:
        ax_corr.text(0.5, 0.5, TOO_SHORT, ha="center", va="center", transform=ax_corr.transAxes)
    else:
        ax_corr.errorbar(
            valid["lag"],
            valid["corr"],
            yerr=[valid["corr"] - valid["ci_low"], valid["ci_high"] - valid["corr"]],
            fmt="o",
            color=DRIVER_COLOR,
            ecolor=DRIVER_COLOR,
            capsize=3,
            ms=4,
        )
    ax_corr.set_xticks(list(CORR_LAGS))
    ax_corr.set_xlabel("driver leads by k weeks")
    ax_corr.set_ylabel("correlation (95% CI)")
    ax_corr.set_title("Selection window, weekly changes", color=INK, fontsize=9)
    return fig


def plot_cross_correlation_overview(
    tables: dict, targets: list[str], drivers: list[str], n_kept: int = 0
):
    """One heatmap per target: rows ``drivers`` (in order), columns lags, colour = correlation.

    Cells hold the selection-window lag correlations of :func:`lagged_corr_table` (driver
    leads by k weeks); a dot marks a cell whose 95% interval excludes zero. The colour
    scale is symmetric around zero, with a neutral midpoint. A line separates the first
    ``n_kept`` rows (the kept drivers) from the others.
    """
    pyplot()
    lags = list(CORR_LAGS)
    grids = {}
    for target in targets:
        c = tables[target]["corr"]
        c = c[c["window"] == "selection"]
        grids[target] = {
            key: c.pivot(index="driver", columns="lag", values=key).reindex(drivers)[lags]
            for key in ("corr", "ci_low", "ci_high")
        }
    finite = [g["corr"].abs().max().max() for g in grids.values()]
    limit = max([v for v in finite if not np.isnan(v)] or [0.1])
    fig, flat = panel_grid(len(targets), len(targets), 5.2, 0.3 * len(drivers) + 1.4, sharey=True)
    axes = list(flat)[: len(targets)]
    image = None
    for ax, target in zip(axes, targets, strict=False):
        g = grids[target]
        image = ax.imshow(
            g["corr"].to_numpy(dtype=float), cmap="RdBu_r", vmin=-limit, vmax=limit, aspect="auto"
        )
        lo, hi = g["ci_low"].to_numpy(dtype=float), g["ci_high"].to_numpy(dtype=float)
        rows, cols = np.nonzero((lo > 0) | (hi < 0))
        ax.scatter(cols, rows, s=18, color=INK, marker="o", edgecolors="white", linewidths=0.7)
        if 0 < n_kept < len(drivers):
            ax.axhline(n_kept - 0.5, color=INK, lw=1.2)
        ax.set_xticks(range(len(lags)), lags)
        ax.set_yticks(range(len(drivers)), drivers)
        ax.set_xlabel("driver leads by k weeks")
        ax.set_title(target, color=INK, fontsize=9)
        ax.tick_params(length=0)
        for spine in ax.spines.values():
            spine.set_visible(False)
    bar = fig.colorbar(image, ax=axes, shrink=0.8)
    bar.set_label("correlation (selection window)")
    bar.outline.set_visible(False)
    fig.suptitle(
        "Lag correlations of weekly changes; dot = 95% interval excludes zero",
        color=INK,
        fontsize=9,
    )
    return fig


def _family(driver: str, shortlist: dict, registry: dict) -> str:
    """The driver's family: from its shortlist entry when it names one, else the registry."""
    for entry in shortlist["drivers"]:
        if entry.get("id") == driver and entry.get("family"):
            return entry["family"]
    return registry.get(driver, {}).get("family", "")


def grains_choice(
    multivariate: dict[str, pd.DataFrame],
    candidates: list[str],
    default: str = GRAINS_DEFAULT,
    alpha: float = ALPHA,
) -> tuple[str, list[str]]:
    """The grains member under the rule fixed on 2026-11-10, before the results existed.

    ``multivariate`` maps each target to its :func:`multivariate_granger_table` on set (a).
    If exactly one of ``candidates`` has a Holm p below ``alpha`` on at least one target, that
    one is kept; otherwise ``default`` (rule step 2, the decision of 2026-11-05). Returns the
    choice and the candidates that passed.
    """
    passed = [
        c
        for c in candidates
        if any(((t["driver"] == c) & (t["p_holm"] < alpha)).any() for t in multivariate.values())
    ]
    return (passed[0] if len(passed) == 1 else default), passed


def _strongest_corr(corr: pd.DataFrame, driver: str) -> str:
    """The lag correlation with the largest absolute value: ``lag k: value [lo, hi]``."""
    c = corr[(corr["driver"] == driver) & (corr["window"] == "selection")].dropna(subset=["corr"])
    if c.empty:
        return TOO_SHORT
    row = c.loc[c["corr"].abs().idxmax()]
    return f"lag {int(row['lag'])}: {_interval(row['corr'], row['ci_low'], row['ci_high'])}"


def _surviving(horizons: pd.DataFrame, driver: str, n_boot: int) -> str:
    """The h-week regressions of ``driver`` with a Holm p below ``ALPHA``, or ``none``."""
    hz = horizons[(horizons["window"] == "selection") & (horizons["driver"] == driver)]
    hz = hz[hz["p_holm"] < ALPHA].sort_values("horizon")
    return (
        "; ".join(
            f"h={int(r['horizon'])}: {_interval(r['beta'], r['ci_low'], r['ci_high'])}, "
            f"R² {_r2_text(r['r2'], r['r2_low'], r['r2_high'])}, "
            f"Holm p {_boot_p(r['p_holm'], n_boot, int(r['holm_tests']))}"
            for _, r in hz.iterrows()
        )
        or "none"
    )


def _mv_lookup(table: pd.DataFrame | None, driver: str, column: str = "p_holm") -> str:
    if table is None or driver not in set(table["driver"]):
        return "not in the model"
    row = table[table["driver"] == driver].iloc[0]
    return row["note"] or _p(row[column])


def _mv_table(table: pd.DataFrame) -> str:
    rows = []
    for _, r in table.iterrows():
        joint = r["driver"] == JOINT
        rows.append(
            {
                "driver": r["driver"],
                "lag order p": "" if np.isnan(r["lags"]) else int(r["lags"]),
                "n (weeks)": int(r["n"]),
                "chi2": "" if np.isnan(r["stat"]) else f"{r['stat']:.2f}",
                "p": r["note"] or _p(r["p_value"]),
                "Holm p": "one test" if joint and not r["note"] else r["note"] or _p(r["p_holm"]),
            }
        )
    return markdown_table(pd.DataFrame(rows))


def _glance_section(
    tables: dict,
    targets: list[str],
    order: list[str],
    decisions: dict[str, str],
    multivariate: dict[str, dict[str, pd.DataFrame]],
    sets: dict[str, list[str]],
    pairwise: pd.DataFrame | None,
    focus: list[str],
) -> str:
    """Lag-correlation heatmap, univariate and multivariate Granger, and driver-to-driver Granger.

    ``multivariate[name][target]`` is the multivariate table of driver set ``name`` (``a`` or
    ``b``), whose drivers are ``sets[name]``; ``pairwise`` is a :func:`driver_granger_table`
    of ``focus``, or None when ``focus`` has fewer than two drivers.
    """
    lines = [
        "## Cross-correlation and Granger at a glance",
        "",
        "The lag correlations and the univariate Granger test were in the Nov 6 report too, on "
        "each driver's card, and are now summarised here; the lag correlations now run to "
        f"lag {max(CORR_LAGS)} instead of 8. The multivariate Granger test and the "
        "driver-to-driver Granger matrix are new. Everything here uses the selection window "
        "only.",
        "",
        f"![Lag correlations, every driver and target](figures/driver_study/{OVERVIEW_FIG})",
        "",
        f"Each cell is corr(target change at t, driver change at t - k), k = 1 to "
        f"{max(CORR_LAGS)} weeks; a dot marks a cell whose 95% interval excludes zero. Kept "
        "drivers are the rows above the line. With no relationship at all, about 1 cell in 20 "
        "would get a dot by chance, and neighbouring lags are correlated, so dots cluster.",
        "",
        "**Granger tests, selection window.** Univariate: does the driver's past add to an AR "
        "model of the target (lag order by BIC, 1 to 13; Holm across the "
        f"{len(order)} drivers). Multivariate, set (a): the same question given the other "
        "drivers of set (a) (next subsection).",
        "",
    ]
    rows = []
    for driver in order:
        row = {"driver": driver, "decision": decisions[driver]}
        for target in targets:
            g = tables[target]["granger"]
            g = g[(g["driver"] == driver) & (g["window"] == "selection") & (g["lag_rule"] == "bic")]
            r = g.iloc[0]
            mv = multivariate.get("a", {}).get(target)
            row |= {
                f"{target} lag": "" if np.isnan(r["lags"]) else int(r["lags"]),
                f"{target} p": _p(r["p_value"]),
                f"{target} Holm p": _p(r["p_holm"]),
                f"{target} multivariate Holm p (a)": _mv_lookup(mv, driver),
            }
        rows.append(row)
    lines += [markdown_table(pd.DataFrame(rows)), ""]

    lines += [
        "### Multivariate Granger",
        "",
        "One model per target: the target's weekly change on a constant, its own lags 1 to p "
        "and lags 1 to p of every driver in the set together; p is chosen by BIC from 1 to "
        f"{MV_MAX_LAG} on the same rows for every p (the weeks where the target and every "
        "driver's lags are present). For each driver, an HC3 Wald test (chi2) that all its p "
        "lag coefficients are zero; Holm adjusts across the drivers in the model. The last "
        "row tests all drivers' lags together. The model is fitted only when it has at least "
        f"{MIN_ROWS_PER_PARAM} rows per parameter at p = {MV_MAX_LAG}.",
        "",
        "How to read it: the univariate test asks whether a driver's past helps predict the "
        "target on its own; the multivariate test asks whether it still helps once the other "
        "drivers' past is known. A driver that passes alone but not here may only be standing "
        "in for another driver it moves with; one that passes here adds something the others "
        "do not. usdmyr_bnm is mechanically linked to palm_oil_usd (the palm price in USD is "
        "the ringgit price divided by this rate), so its palm result is not evidence of an "
        "economic effect.",
        "",
    ]
    labels = {
        "a": "Set (a), kept drivers outside grains plus every grains driver",
        "b": "Set (b), every studied driver",
    }
    for name, by_target in multivariate.items():
        drivers = sets[name]
        lines += [f"**{labels.get(name, name)}** ({len(drivers)}: {', '.join(drivers)}).", ""]
        for target, table in by_target.items():
            first = table.iloc[0]
            size = (
                f"{int(first['params'])} parameters, {first['rows_per_param']:.1f} rows per "
                "parameter"
            )
            lines += [f"{target} ({size}):", "", _mv_table(table), ""]

    lines += ["### Driver-to-driver Granger", ""]
    if pairwise is None:
        lines.append("Fewer than two drivers to compare.")
        return "\n".join(lines)
    matrix = pairwise.pivot(index="cause", columns="effect", values="p_holm")
    matrix = matrix.reindex(index=focus, columns=focus)
    cells = pd.DataFrame(
        [
            {"past of ↓ predicts →": cause}
            | {
                effect: ""
                if cause == effect
                else (
                    TOO_SHORT
                    if np.isnan(matrix.loc[cause, effect])
                    else f"{_p(matrix.loc[cause, effect])}"
                    + ("*" if matrix.loc[cause, effect] < ALPHA else "")
                )
                for effect in focus
            }
            for cause in focus
        ]
    )
    n_tests, total = int(pairwise["holm_tests"].iloc[0]), len(pairwise)
    family = (
        f"all {total} off-diagonal cells"
        if n_tests == total
        else f"the {n_tests} of {total} off-diagonal cells with at least {MIN_WEEKS} weeks"
    )
    weeks = pairwise["n"]
    lines += [
        f"For the kept drivers and the other grains candidate: each cell is the Holm p of a "
        f"Granger test (the univariate test above, but with lag order by BIC from 1 to "
        f"{MV_MAX_LAG} rather than 1 to {ds.MAX_LAG}; HC3) of whether the row driver's past "
        "weekly changes help predict the "
        f"column driver's weekly change. Holm adjusts across {family}; "
        f"`*` marks a Holm p below {ALPHA}. Drivers sit in the "
        "week their values describe, as for the driver-to-driver correlations "
        f"({int(weeks.min())} to {int(weeks.max())} weeks per pair).",
        "",
        "How to read it: a starred cell means one driver's moves tend to precede the other's "
        "in this window, so the two carry partly the same information with a delay; it does "
        "not show that one causes the other.",
        "",
        markdown_table(cells),
    ]
    return "\n".join(lines)


def _final_section(
    tables: dict,
    targets: list[str],
    focus: list[str],
    decisions: dict[str, str],
    mv_a: dict[str, pd.DataFrame],
    candidates: list[str],
    n_boot: int,
) -> str:
    """Evidence per kept driver and grains candidate, then the grains rule and its outcome."""
    rows = []
    for driver in focus:
        for target in targets:
            g = tables[target]["granger"]
            g = g[(g["driver"] == driver) & (g["window"] == "selection") & (g["lag_rule"] == "bic")]
            rows.append(
                {
                    "driver": driver,
                    "decision": decisions[driver],
                    "target": target,
                    "univariate Granger Holm p": _p(g.iloc[0]["p_holm"]),
                    "multivariate Granger Holm p (a)": _mv_lookup(mv_a.get(target), driver),
                    "strongest lag correlation [95% CI]": _strongest_corr(
                        tables[target]["corr"], driver
                    ),
                    "regressions with Holm p < 0.05": _surviving(
                        tables[target]["horizons"], driver, n_boot
                    ),
                }
            )
    lines = [
        "## Final driver selection",
        "",
        "Per kept driver and the other grains candidate, on the selection window: the "
        "univariate and multivariate (set a) Granger Holm p, the lag correlation (lags 1 to "
        f"{max(CORR_LAGS)}) with the largest absolute value, and the h-week regressions whose "
        "Holm p (across drivers, within the horizon) is below 0.05.",
        "",
        markdown_table(pd.DataFrame(rows)),
        "",
    ]
    if not candidates:
        lines.append("No grains driver is in the study, so the grains rule does not apply.")
        return "\n".join(lines)
    choice, passed = grains_choice(mv_a, candidates, GRAINS_DEFAULT)
    names = " and ".join(candidates)
    outcome = (
        f"none of {names} has a multivariate Holm p below {ALPHA} on either target"
        if not passed
        else f"{' and '.join(passed)} {'has' if len(passed) == 1 else 'have'} a multivariate "
        f"Holm p below {ALPHA} on at least one target"
    )
    kept = [d for d in candidates if decisions[d] == "keep"]
    match = (
        "The shortlist decision matches."
        if kept == [choice]
        else f"The shortlist keeps {', '.join(kept) or 'no grains driver'}, which does not match."
    )
    lines += [
        "**Rule (set on 2026-11-10 in our notes, before these results existed, and committed "
        "together with them; not blind to the univariate results above; see "
        "[`docs/decisions.md`](../docs/decisions.md)):** the 2026-11-03 shortlist rule "
        "stands, and the only open choice is the grains member. Using set (a), if exactly "
        f"one of {names} has a multivariate Granger Holm p below {ALPHA} on at least one "
        f"target, keep that one; otherwise keep {GRAINS_DEFAULT} (rule step 2, the decision "
        "of 2026-11-05). No other decision depends on these tests.",
        "",
        f"**Selection:** {outcome}, so the grains member is **{choice}**. {match} Kept: "
        f"{', '.join(d for d in focus if decisions[d] == 'keep')}.",
    ]
    return "\n".join(lines)


def _load_shortlist() -> dict:
    if not SHORTLIST_PATH.exists():
        return {"drivers": [], "sources": []}
    loaded = yaml.safe_load(SHORTLIST_PATH.read_text(encoding="utf-8")) or {}
    return {"drivers": loaded.get("drivers") or [], "sources": loaded.get("sources") or []}


def _decision(shortlist: dict, driver: str) -> tuple[str, str]:
    for entry in shortlist["drivers"]:
        if entry.get("id") == driver:
            return entry.get("decision", "pending"), entry.get("reason", "")
    return "pending", PENDING_REASON


def _shortlist_section(shortlist: dict, drivers: list[str], registry: dict, n_targets: int) -> str:
    """Every shortlist entry as a table row, including candidates that have no card.

    Family comes from the entry when it names one, else from the series registry. Drivers
    in the study with no entry are listed as pending after the entries. Each card has
    ``len(CORR_LAGS)`` lag correlations per target, ``n_targets`` targets.
    """
    rows = []
    for entry in shortlist["drivers"]:
        driver = entry.get("id", "")
        family = entry.get("family") or registry.get(driver, {}).get("family", "")
        rows.append(
            {
                "id": driver,
                "family": family,
                "decision": entry.get("decision", "pending"),
                "reason": entry.get("reason", ""),
            }
        )
    listed = {row["id"] for row in rows}
    for driver in drivers:
        if driver not in listed:
            decision, reason = _decision(shortlist, driver)
            family = registry.get(driver, {}).get("family", "")
            rows.append({"id": driver, "family": family, "decision": decision, "reason": reason})
    n_lags = len(CORR_LAGS) * n_targets
    return "\n".join(
        [
            "## Shortlist",
            "",
            "Every candidate with its decision and reason, including candidates that have no "
            "data and so no card. The rule, and when it was set, are in "
            "[`docs/decisions.md`](../docs/decisions.md); statistics are cited in the reasons "
            f"but do not gate the decision. Each card has {n_lags} lag correlations "
            f"({len(CORR_LAGS)} lags, {n_targets} target{'' if n_targets == 1 else 's'}), each "
            "starred when its 95% interval excludes zero. With no relationship at all, chance "
            f"alone would star about {0.05 * n_lags:.1f} of them per card ({n_lags} × 0.05), "
            "and neighbouring lags are correlated, so stars tend to cluster. Stars are "
            "described here, not tested.",
            "",
            markdown_table(pd.DataFrame(rows).astype(str)),
        ]
    )


def _pair_lookup(pairs: pd.DataFrame) -> dict[tuple[str, str], pd.Series]:
    """Each row of a :func:`driver_corr_table` result, keyed by its pair in both orders."""
    lookup = {}
    for _, row in pairs.iterrows():
        lookup[(row["driver"], row["other"])] = row
        lookup[(row["other"], row["driver"])] = row
    return lookup


def _corr_text(row: pd.Series) -> str:
    return f"{_interval(row['corr'], row['ci_low'], row['ci_high'])} (n = {int(row['n'])} weeks)"


def _overlap_lines(
    driver: str, drivers: list[str], kept: list[str], lookup: dict[tuple[str, str], pd.Series]
) -> list[str]:
    """Card lines: the correlation with each kept driver, then the strongest with any driver."""
    others = [d for d in drivers if d != driver]
    if not others:
        return ["- **Correlation with other drivers:** no other driver in the study"]
    listed = [d for d in kept if d != driver]
    label = "the other kept drivers" if driver in kept else "the kept drivers"
    cells = "; ".join(f"{d} {_corr_text(lookup[(driver, d)])}" for d in listed)
    lines = [
        f"- **Correlation with {label}** (selection window, weekly changes by observation "
        f"week): {cells or 'no other kept driver in the study'}"
    ]
    strength = {d: abs(lookup[(driver, d)]["corr"]) for d in others}
    strength = {d: value for d, value in strength.items() if not np.isnan(value)}
    if not strength:
        strongest = TOO_SHORT
    else:
        top = max(strength, key=strength.__getitem__)
        if top in listed:
            strongest = f"{top}, listed above"
        else:
            strongest = f"{top}, {_corr_text(lookup[(driver, top)])}"
    lines.append(f"- **Strongest correlation with any other studied driver:** {strongest}")
    return lines


def _stars_line(driver: str, targets: list[str], tables: dict) -> str:
    """Card line: how many lag correlations are starred, with target, lag and sign of each."""
    total, short, starred, parts = 0, 0, 0, []
    for target in targets:
        c = tables[target]["corr"]
        c = c[(c["driver"] == driver) & (c["window"] == "selection")]
        total += len(c)
        short += int(c["corr"].isna().sum())
        stars = [
            f"lag {row.lag} {'positive' if row.ci_low > 0 else 'negative'}"
            for row in c.dropna(subset=["corr"]).itertuples()
            if _excludes_zero(row.ci_low, row.ci_high)
        ]
        starred += len(stars)
        if stars:
            parts.append(f"{target} {', '.join(stars)}")
    if short == total:
        return f"- **Starred lag correlations:** {TOO_SHORT}"
    text = f"{starred} of {total}"
    if parts:
        text += f": {'; '.join(parts)}"
    if short:
        text += f" ({short} {TOO_SHORT})"
    return f"- **Starred lag correlations:** {text}"


def _days(value: float) -> str:
    return f"{value:.0f} day" + ("" if round(value) == 1 else "s")


def _release_lag_line(cov: pd.Series, selection: tuple[pd.Timestamp, pd.Timestamp]) -> str:
    """Card line: the release lag, and how much of the selection window is fallback-dated."""
    text = (
        f"median {_days(cov['lag_median_days'])}, 90th percentile "
        f"{_days(cov['lag_p90_days'])} after the observation date"
    )
    if not cov["alfred_from"]:
        return f"- **Release lag:** {text}, over all rows (no ALFRED dates)"
    text += (
        ", over the rows dated by ALFRED, FRED's archive of first releases (observations "
        f"from {cov['alfred_from']})"
    )
    if not cov["fallback_rows"]:
        return f"- **Release lag:** {text}. No row is fallback-dated."
    fallback = "observation date + the 90th-percentile measured lag"
    if not np.isnan(cov["fallback_lag_days"]):
        days = _days(cov["fallback_lag_days"])
        fallback = f"observation date + {days}, the 90th-percentile measured lag"
    share = ""
    if not np.isnan(cov["fallback_pct_selection"]):
        last = (selection[1] - pd.Timedelta(days=1)).date()
        share = (
            f": {cov['fallback_pct_selection']:.0f}% of the rows in the selection window "
            f"({selection[0].date()} to {last})"
        )
    return f"- **Release lag:** {text}. Earlier rows are fallback-dated ({fallback}){share}."


def _method(
    split: pd.Timestamp,
    n_boot: int,
    first_weeks: dict[str, pd.Timestamp],
    differenced: list[str],
    min_lag: float,
) -> str:
    """The Method section; dates, counts and series come from the study's inputs."""
    last = (split - pd.Timedelta(days=1)).date()
    last_friday = pd.date_range(end=last, periods=1, freq=WEEK_FREQ)[0].date()
    starts = ", ".join(f"{t} {week:%Y-%m}" for t, week in first_weeks.items())
    latest = max(first_weeks, key=first_weeks.__getitem__)
    transform = "Changes are log returns"
    if differenced:
        transform += (
            " for always-positive series and plain differences for the others "
            f"({', '.join(differenced)})"
        )
    lines = [
        "## Method",
        "",
        f"- **Selection window:** from each target's first week ({starts}) to {last}. Every "
        "statistic uses this window only, so no backtest data steers the choice. The returns "
        "panel of each figure also shows the later period, shaded, for context. The coverage "
        "table lists each series' full span to show source availability, not results.",
        f"- **Weekly changes:** driver values are as released by each Friday. {transform}. "
        "Lag k pairs the target change with the driver change k weeks earlier. Every "
        "driver-vs-target statistic uses these Fridays, so it uses only what was known at "
        "each origin.",
    ]
    if min_lag >= 1:
        lines.append(
            "- **Close times (H3L's rule 4):** every driver value enters at least one day after "
            "the day it describes (`lag_min_days` in the coverage table), so a same-day close "
            "from a later market cannot reach a Friday origin."
        )
    lines += [
        "- **Driver-to-driver correlations:** these compare drivers only, so each driver is "
        "placed in the week its values describe, not the week they were released: its last "
        "observation in each Friday-ending week, by observation date. On the Fridays above, "
        "two drivers with different release lags would show the same move in different "
        f"weeks. Weekly changes as above, on the weeks from {first_weeks[latest].date()} "
        f"({latest}'s first week, from which every target has data) to {last_friday}; each "
        "pair uses the weeks where both drivers have a change, and its n is shown.",
        f"- **Correlations:** lags 1 to {max(CORR_LAGS)} (driver leads); each has a 95% "
        f"moving-block bootstrap interval (block {BLOCK}, {n_boot} resamples, seed {SEED}).",
        "- **h = 4 beta:** the target's next 4-week change regressed on the driver's past "
        "4-week change, with a 95% moving-block bootstrap interval "
        f"({H4_BLOCK}-week blocks, {n_boot} resamples, seed {SEED}) over the regression "
        "rows. A block is twice the 4-week horizon, so most of the overlap between "
        "consecutive 4-week returns stays inside a block. Only rows whose 4 forward weeks "
        "also end inside the selection window are used. `h=4 p` is two-sided: twice the "
        "smaller share of resampled slopes at or below zero and at or above zero, capped "
        "at 1; `h=4 Holm p` adjusts it across the drivers, separately for each target. A p "
        f"of 0 (no resampled slope on the other side of zero) is shown as < {_p_floor(n_boot):g}, "
        f"the smallest non-zero p with {n_boot} resamples (2/{n_boot}), and a Holm p of 0 as "
        "that bound times the number of drivers. `h = 4 R²` is the share of the variance of "
        "the target's next 4-week change that the line explains (the squared correlation of "
        "the regression rows), in percent, with a 95% interval from the same resamples. An "
        "R² cannot be negative and resampling pushes it up a little, so an interval that "
        "starts near 0% means the driver explains about nothing.",
        "- **Other horizons:** the same regression for h = "
        f"{', '.join(str(h) for h in HORIZONS)} weeks: the target's next h-week change on the "
        "driver's past h-week change, on the rows whose h forward weeks end inside the "
        "selection window. Its bootstrap blocks are twice the horizon and at least 4 weeks "
        f"({', '.join(f'{ds.horizon_block(h)} for h = {h}' for h in HORIZONS)}). The Holm "
        "adjustment is across the drivers within each horizon and target; the robustness "
        "section also gives, for the results that survive it, the Holm p across all "
        f"{len(HORIZONS)} horizons. Neighbouring rows share h - 1 of their h weeks, so a "
        "13-week regression has only about 30 non-overlapping periods in the window and wide "
        "intervals.",
        "- **Granger test:** does the driver's past add to an AR model of the target "
        f"(lag order chosen by BIC from 1 to {ds.MAX_LAG}, HC3 Wald test)? `Granger Holm p` "
        "adjusts the Granger p-values across the drivers in this study, separately for each "
        "target. The multivariate and driver-to-driver Granger tests are described in their "
        "subsections.",
        "- **Reading the tables:** `*` marks an interval that excludes zero. An interval "
        "with a bound that would print as 0.00 gets 3 decimals, or 4 if needed. With "
        f"fewer than {MIN_WEEKS} weeks in the window there is no statistic (`{TOO_SHORT}`).",
        "- **Figures and tables:** returns and statistics only, never price levels.",
    ]
    return "\n".join(lines)


def _coverage_section(coverage: pd.DataFrame, selection: tuple[pd.Timestamp, pd.Timestamp]) -> str:
    last = (selection[1] - pd.Timedelta(days=1)).date()
    return "\n".join(
        [
            "## Coverage",
            "",
            "Span of each clean table. `frequency_days` is the median gap between "
            "observations. The lag columns are days from observation to release: "
            "`lag_min_days` over all rows; `lag_median_days` and `lag_p90_days` over the rows "
            "dated by ALFRED, FRED's archive of first releases, for a series it covers from "
            "`alfred_from` on, and over all rows for the others. A FRED series' earlier rows "
            "are fallback-dated (observation date + the 90th-percentile measured lag); "
            "`fallback_pct_selection` is their share of the rows observed in the selection "
            f"window ({selection[0].date()} to {last}).",
            "",
            markdown_table(coverage[COVERAGE_COLUMNS], digits=1),
        ]
    )


def _sources_section(shortlist: dict) -> str:
    lines = ["## Sources checked", ""]
    if shortlist["sources"]:
        columns = [
            "candidate",
            "source",
            "frequency",
            "history_start",
            "release_delay",
            "terms",
            "verdict",
        ]
        table = pd.DataFrame(shortlist["sources"]).reindex(columns=columns).fillna("")
        table = table.rename(columns={"verdict": "Source verdict"})
        lines += ["Driver decisions are in the Shortlist above.", ""]
        lines.append(markdown_table(table.astype(str)))
    else:
        lines.append("_To be filled for the Nov 6 shortlist: no source checks recorded yet._")
    return "\n".join(lines)


def _card(
    driver: str,
    targets: list[str],
    registry: dict,
    coverage: pd.DataFrame,
    tables: dict[str, dict[str, pd.DataFrame]],
    overlap: list[str],
    shortlist: dict,
    selection: tuple[pd.Timestamp, pd.Timestamp],
    n_boot: int = N_BOOT,
) -> str:
    spec = registry[driver]
    cov = coverage.set_index("series_id").loc[driver]
    decision, reason = _decision(shortlist, driver)
    terms = next((s.get("terms") for s in shortlist["sources"] if s.get("id") == driver), None)
    transform = "log return" if spec.get("positive", True) else "difference"
    lines = [
        f"### {driver}",
        "",
        f"**Decision: {decision}.** {reason}",
        "",
        f"- **Story:** {spec.get('story', 'not documented')}",
        f"- **Family:** {spec.get('family', 'not documented')}",
        f"- **Source:** {spec.get('source', 'not documented')}; "
        f"terms: {terms or 'see Sources checked'}",
        f"- **Frequency:** {_frequency_label(cov['frequency_days'])}, "
        f"{cov['start']} to {cov['end']} (weekly change: {transform})",
        _release_lag_line(cov, selection),
        f"- **Close time:** {spec.get('close', 'not documented')}",
        _stars_line(driver, targets, tables),
        *overlap,
        "",
    ]
    for target in targets:
        t = tables[target]
        g = t["granger"]
        g = g[(g["driver"] == driver) & (g["window"] == "selection") & (g["lag_rule"] == "bic")]
        row = g.iloc[0]
        h4 = t["predictive"]
        p = h4[(h4["window"] == "selection") & (h4["driver"] == driver)].iloc[0]
        summary = pd.DataFrame(
            [
                {
                    "Granger BIC lag": "" if np.isnan(row["lags"]) else int(row["lags"]),
                    "Granger p": _p(row["p_value"]),
                    "Granger Holm p": _p(row["p_holm"]),
                    "h = 4 beta [95% CI]": _interval(p["beta"], p["ci_low"], p["ci_high"]),
                    "h=4 p": _boot_p(p["p_value"], n_boot),
                    "h=4 Holm p": _boot_p(p["p_holm"], n_boot, int(p["holm_tests"])),
                    "h = 4 R² [95% CI]": _r2_text(p["r2"], p["r2_low"], p["r2_high"]),
                    "n (weeks)": int(p["n"]),
                }
            ]
        )
        c = t["corr"]
        c = c[(c["driver"] == driver) & (c["window"] == "selection")].set_index("lag")
        corr_row = {
            f"lag {k}": _interval(c.loc[k, "corr"], c.loc[k, "ci_low"], c.loc[k, "ci_high"])
            for k in CORR_LAGS
        }
        hz = t["horizons"]
        hz = hz[(hz["window"] == "selection") & (hz["driver"] == driver)].sort_values("horizon")
        by_horizon = pd.DataFrame(
            [
                {
                    "h (weeks)": int(r["horizon"]),
                    "beta [95% CI]": _interval(r["beta"], r["ci_low"], r["ci_high"]),
                    "p": _boot_p(r["p_value"], n_boot),
                    "Holm p": _boot_p(r["p_holm"], n_boot, int(r["holm_tests"])),
                    "R² [95% CI]": _r2_text(r["r2"], r["r2_low"], r["r2_high"]),
                    "n (weeks)": int(r["n"]),
                }
                for _, r in hz.iterrows()
            ]
        )
        lines += [
            f"![{driver} and {target}](figures/driver_study/{driver}_{target}.png)",
            "",
            f"**{driver} vs {target}**, statistics on the selection window",
            "",
            markdown_table(summary),
            "",
            markdown_table(pd.DataFrame([corr_row])),
            "",
            f"By horizon: {target}'s next h-week change on {driver}'s past h-week change",
            "",
            markdown_table(by_horizon),
            "",
        ]
    return "\n".join(lines)


def _holm_all_horizons(horizons: pd.DataFrame) -> pd.DataFrame:
    """Selection-window rows of one target with ``p_holm_all``: Holm across every horizon and
    driver at once, and ``holm_all_tests``, the size of that family."""
    hz = horizons[horizons["window"] == "selection"].copy()
    valid = hz["p_value"].notna()
    hz["p_holm_all"], hz["holm_all_tests"] = np.nan, int(valid.sum())
    if valid.any():
        hz.loc[valid, "p_holm_all"] = multipletests(hz.loc[valid, "p_value"], method="holm")[1]
    return hz


def _survivors(tables: dict, targets: list[str]) -> list[tuple[str, str, list[int]]]:
    """(target, driver, horizons) for each pair with a Holm p below ``ALPHA`` at any horizon."""
    out = []
    for target in targets:
        hz = tables[target]["horizons"]
        hits = hz[(hz["window"] == "selection") & (hz["p_holm"] < ALPHA)]
        for driver in dict.fromkeys(hits["driver"]):
            out.append((target, driver, sorted(hits.loc[hits["driver"] == driver, "horizon"])))
    return out


def _horizon_pair_section(
    tables: dict, targets: list[str], split: pd.Timestamp, n_boot: int
) -> str:
    """R² at ``R2_SHORT`` and ``R2_LONG`` weeks and their paired difference, per survivor."""
    block = ds.horizon_block(R2_LONG)
    rows = []
    for target, driver, horizons in _survivors(tables, targets):
        d = ds.r2_difference(
            tables[target]["changes"], target, driver, split, R2_SHORT, R2_LONG, n_boot, block, SEED
        )
        rows.append(
            {
                "target": target,
                "driver": driver,
                "Holm p < 0.05 at h": ", ".join(str(h) for h in horizons),
                f"R² h={R2_SHORT} [95% CI]": _r2_text(
                    d["r2_short"], d["r2_short_low"], d["r2_short_high"]
                ),
                f"R² h={R2_LONG} [95% CI]": _r2_text(
                    d["r2_long"], d["r2_long_low"], d["r2_long_high"]
                ),
                f"R²({R2_LONG}) − R²({R2_SHORT}) [95% CI]": "too short"
                if np.isnan(d["diff"])
                else f"{100 * d['diff']:+.1f} [{100 * d['diff_low']:+.1f}, "
                f"{100 * d['diff_high']:+.1f}] points"
                + ("*" if _excludes_zero(d["diff_low"], d["diff_high"]) else ""),
                "n (weeks)": d["n"],
            }
        )
    lines = [
        f"### {R2_LONG} weeks vs {R2_SHORT} weeks",
        "",
        f"At the Nov 6 meeting H3L said that {R2_LONG} weeks is on the long side but should "
        "still be kept, that a longer horizon means more uncertainty and wider intervals, and "
        f"asked how much better {R2_LONG} weeks is than "
        f"{R2_SHORT}: a small gain might not hold on another sample. For every regression above "
        f"with a Holm p below 0.05 at any horizon: R² at "
        f"{R2_SHORT} and at {R2_LONG} weeks on the same Fridays (those with rows at both "
        f"horizons whose {R2_LONG} forward weeks end inside the selection window, so the values "
        "can differ a little from the cards), and the difference in percentage points. Each "
        "resample draws one set of moving-block indices and applies it to both horizons "
        f"(paired; block {block}, twice the longer horizon; {n_boot} resamples, seed {SEED}). "
        "`*` marks a difference whose interval excludes zero.",
        "",
    ]
    if not rows:
        lines.append("No regression has a Holm p below 0.05.")
        return "\n".join(lines)
    starred = sum(row[f"R²({R2_LONG}) − R²({R2_SHORT}) [95% CI]"].endswith("*") for row in rows)
    lines += [
        markdown_table(pd.DataFrame(rows)),
        "",
        f"In {starred} of {len(rows)} rows the interval of the difference excludes zero. "
        f"Our reading: where the interval includes zero, this window does not show {R2_LONG} "
        f"weeks to be better than {R2_SHORT}; where it excludes zero, the regression is in "
        "this table because its fit stood out at some horizon, and the horizons other than 4 weeks "
        "were added after the 4-week results were known, so the difference is not an "
        "independent test. The Task 2 backtest is that test.",
    ]
    return "\n".join(lines)


def _robustness_section(tables: dict, targets: list[str], split: pd.Timestamp, n_boot: int) -> str:
    """Each regression with Holm p < 0.05, refitted on parts of the selection window."""
    rows = []
    all_horizons = {t: _holm_all_horizons(tables[t]["horizons"]) for t in targets}
    for h in HORIZONS:
        step = pd.Timedelta(weeks=h)
        for target in targets:
            hz = tables[target]["horizons"]
            hits = hz[(hz["window"] == "selection") & (hz["horizon"] == h) & (hz["p_holm"] < 0.05)]
            for driver in hits["driver"]:
                data = ds.regression_rows(tables[target]["changes"], target, driver, h)
                data = data[data.index + step < split]
                crisis = (data.index >= CRISIS[0]) & (data.index <= CRISIS[1])
                samples = {
                    "whole window": data,
                    f"to {HALF_SPLIT.year - 1}": data[data.index + step < HALF_SPLIT],
                    f"from {HALF_SPLIT.year}": data[data.index >= HALF_SPLIT],
                    f"without {CRISIS[0]:%Y-%m} to {CRISIS[1]:%Y-%m}": data[~crisis],
                }
                every = all_horizons[target]
                every = every[(every["horizon"] == h) & (every["driver"] == driver)].iloc[0]
                across = _boot_p(every["p_holm_all"], n_boot, int(every["holm_all_tests"]))
                for name, part in samples.items():
                    y, x = part["y"].to_numpy(), part["x"].to_numpy()
                    fit = ds.predictive_fit(y, x, n_boot, ds.horizon_block(h), SEED)
                    rows.append(
                        {
                            "h (weeks)": h,
                            "target": target,
                            "driver": driver,
                            "sample": name,
                            "beta [95% CI]": _interval(fit["beta"], fit["ci_low"], fit["ci_high"]),
                            "R² [95% CI]": _r2_text(fit["r2"], fit["r2_low"], fit["r2_high"]),
                            "p": _boot_p(fit["p_value"], n_boot),
                            "Holm p, all horizons": across if name == "whole window" else "",
                            "n (weeks)": fit["n"],
                        }
                    )
    lines = [
        "## Robustness of the results that survive adjustment",
        "",
        "Every regression above with a Holm p below 0.05, refitted on parts of the selection "
        f"window: before and from {HALF_SPLIT.year} (rows whose forward weeks cross "
        f"{HALF_SPLIT.year} are left out of the first half), and without the 2008-09 commodity "
        f"crash ({CRISIS[0]:%Y-%m-%d} to {CRISIS[1]:%Y-%m-%d}). Same bootstrap as the full fit; "
        "p is not adjusted. `Holm p, all horizons` adjusts the whole-window p across every "
        "horizon and driver of the target at once "
        f"({len(HORIZONS)} horizons × the drivers), the strictest adjustment. A result that "
        "keeps its sign and stays away from zero in each part does not rest on one period, but "
        "a 13-week regression still has only about 15 non-overlapping periods in each half.",
        "",
    ]
    if rows:
        lines.append(markdown_table(pd.DataFrame(rows)))
    else:
        lines.append("No regression has a Holm p below 0.05.")
    lines += ["", _horizon_pair_section(tables, targets, split, n_boot)]
    return "\n".join(lines)


def _horizon_section(tables: dict, targets: list[str], n_boot: int) -> str:
    """One row per horizon and target: what the h-week regressions found across drivers."""
    rows = []
    for h in HORIZONS:
        for target in targets:
            hz = tables[target]["horizons"]
            hz = hz[(hz["window"] == "selection") & (hz["horizon"] == h)].dropna(subset=["beta"])
            if hz.empty:
                continue
            bounds = zip(hz["ci_low"], hz["ci_high"], strict=True)
            starred = hz[[_excludes_zero(lo, hi) for lo, hi in bounds]]
            best_p = hz.loc[hz["p_holm"].idxmin()]
            best_r2 = hz.loc[hz["r2"].idxmax()]
            rows.append(
                {
                    "h (weeks)": h,
                    "target": target,
                    "slopes excluding zero": "; ".join(
                        f"{r['driver']} {_interval(r['beta'], r['ci_low'], r['ci_high'])}"
                        for _, r in starred.iterrows()
                    )
                    or "none",
                    "smallest Holm p": f"{best_p['driver']} "
                    f"{_boot_p(best_p['p_holm'], n_boot, int(best_p['holm_tests']))}",
                    "largest R² [95% CI]": f"{best_r2['driver']} "
                    f"{_r2_text(best_r2['r2'], best_r2['r2_low'], best_r2['r2_high'])}",
                }
            )
    return "\n".join(
        [
            "## Results by horizon",
            "",
            "The predictive regression at each horizon, across all drivers, on the selection "
            "window. Each driver's numbers are on its card. Holm p adjusts across the drivers "
            "within one horizon and target.",
            "",
            markdown_table(pd.DataFrame(rows)),
        ]
    )


def build_driver_study(
    targets: list[str],
    drivers: list[str],
    split: pd.Timestamp,
    n_boot: int = N_BOOT,
) -> str:
    """Build the markdown report and write one figure per (driver, target).

    Figures go to ``FIG_DIR`` as ``<driver>_<target>.png``; the markdown links to them
    relative to ``reports/``. ``n_boot`` is lowered only by tests.
    """
    registry = load_registry()
    shortlist = _load_shortlist()
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    tables: dict[str, dict[str, pd.DataFrame]] = {}
    first_weeks = {}
    for target in targets:
        changes = ds.weekly_changes(target, drivers)
        first_weeks[target] = changes.index[0]
        tables[target] = {
            "changes": changes,
            "granger": ds.granger_table(changes, target, split, names=SELECTION),
            "predictive": ds.predictive_h4_table(
                changes, target, split, n_boot=n_boot, names=SELECTION
            ),
            "corr": ds.lagged_corr_table(
                changes, target, split, n_boot=n_boot, block=BLOCK, names=SELECTION
            ),
        }
        others = [
            ds.predictive_table(changes, target, split, h, n_boot=n_boot, names=SELECTION)
            for h in HORIZONS
            if h != HORIZON
        ]
        tables[target]["horizons"] = pd.concat(
            [tables[target]["predictive"], *others], ignore_index=True
        )
        for driver in drivers:
            fig = plot_driver(changes, target, driver, split, corr=tables[target]["corr"])
            fig.savefig(FIG_DIR / f"{driver}_{target}.png", dpi=110)
            pyplot().close(fig)

    selection = (min(first_weeks.values()), split)
    coverage = coverage_table([*targets, *drivers], selection)
    pairs = ds.driver_corr_table(
        ds.observation_week_changes(drivers),
        drivers,
        max(first_weeks.values()),
        split,
        n_boot=n_boot,
        block=BLOCK,
    )
    lookup = _pair_lookup(pairs)
    decisions = {d: _decision(shortlist, d)[0] for d in drivers}
    kept = [d for d in drivers if decisions[d] == "keep"]
    differenced = [d for d in drivers if not registry[d].get("positive", True)]
    min_lag = coverage.set_index("series_id").loc[drivers, "lag_min_days"].min()

    # Set (a): the kept drivers outside grains plus every grains driver; set (b): all drivers.
    grains = [d for d in drivers if _family(d, shortlist, registry) == GRAINS]
    sets = {"a": [d for d in drivers if d in kept or d in grains]}
    if len(drivers) > len(sets["a"]):
        sets["b"] = list(drivers)
    multivariate = {
        name: {
            t: ds.multivariate_granger_table(tables[t]["changes"], t, members, split)
            for t in targets
        }
        for name, members in sets.items()
        if members
    }
    focus = kept + [d for d in grains if d not in kept]
    pairwise = None
    if len(focus) >= 2:
        pairwise = ds.driver_granger_table(
            ds.observation_week_changes(focus), focus, max(first_weeks.values()), split
        )
    order = kept + [d for d in drivers if d not in kept]
    fig = plot_cross_correlation_overview(tables, targets, order, len(kept))
    fig.savefig(FIG_DIR / OVERVIEW_FIG, dpi=110)
    pyplot().close(fig)

    parts = [
        "# Driver study",
        "",
        f"Targets: {', '.join(targets)}. Drivers: {', '.join(drivers)}. One card per driver, "
        "following H3L's checklist (Oct 23). Decisions and reasons come from "
        "`configs/driver_shortlist.yaml`.",
        "",
        _glance_section(tables, targets, order, decisions, multivariate, sets, pairwise, focus),
        "",
        _final_section(
            tables, targets, focus, decisions, multivariate.get("a", {}), grains, n_boot
        ),
        "",
        _shortlist_section(shortlist, drivers, registry, len(targets)),
        "",
        _method(split, n_boot, first_weeks, differenced, min_lag),
        "",
        _horizon_section(tables, targets, n_boot),
        "",
        _robustness_section(tables, targets, split, n_boot),
        "",
        _coverage_section(coverage, selection),
        "",
        _sources_section(shortlist),
        "",
        "## Cards",
        "",
    ]
    for driver in drivers:
        overlap = _overlap_lines(driver, drivers, kept, lookup)
        parts.append(
            _card(
                driver, targets, registry, coverage, tables, overlap, shortlist, selection, n_boot
            )
        )
    return "\n".join(parts)


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Write the driver study report.")
    parser.add_argument("--targets", nargs="+", default=DEFAULT_TARGETS)
    parser.add_argument("--drivers", nargs="+", default=DEFAULT_DRIVERS)
    parser.add_argument("--split", default=DEFAULT_SPLIT)
    return parser.parse_args()


def main() -> None:
    """Generate ``reports/driver_study.md`` and its figures."""
    import matplotlib

    matplotlib.use("Agg")
    args = parse_args()
    text = build_driver_study(args.targets, args.drivers, pd.Timestamp(args.split))
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(text + "\n", encoding="utf-8")
    n_figures = len(args.targets) * len(args.drivers) + 1
    print(f"Wrote {REPORT_PATH} and {n_figures} figures to {FIG_DIR}")


if __name__ == "__main__":
    main()
