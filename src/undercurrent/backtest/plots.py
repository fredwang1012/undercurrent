"""Figures for the notebook and report, drawn from a scored forecast table.

Each model keeps one colour everywhere (by its M-number, never by rank), and every
mark is labelled with the model name, so no figure relies on colour alone. Figures
show scores only, never prices. matplotlib is imported lazily, so the rest of the package
imports without it.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

#: Categorical slots in fixed order (validated palette, adjacent pairs), keyed by M-number.
MODEL_COLORS = {
    "m0": "#2a78d6",
    "m1": "#eb6834",
    "m2": "#1baf7a",
    "m3": "#eda100",
    "m4": "#e87ba4",
    "m5": "#008300",
}
INK = "#0b0b0b"
MUTED = "#52514e"
GRID = "#e4e3df"


def model_color(model: str) -> str:
    """Colour of a model from its ``m<k>_`` prefix (grey for anything else)."""
    return MODEL_COLORS.get(model.split("_")[0], "#8a8984")


def pyplot():
    """``matplotlib.pyplot`` with the house style (muted axes, no top or right spine)."""
    import matplotlib.pyplot as plt

    plt.rcParams.update(
        {
            "axes.edgecolor": GRID,
            "axes.labelcolor": MUTED,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "font.size": 9,
        }
    )
    return plt


def panel_grid(n: int, ncols: int, width: float, height: float, sharey: bool = False):
    """A figure with ``n`` panels on a grid of ``ncols`` columns; returns (fig, flat axes)."""
    plt = pyplot()
    ncols = min(ncols, n)
    nrows = -(-n // ncols)
    fig, axes = plt.subplots(
        nrows,
        ncols,
        figsize=(width * ncols, height * nrows),
        squeeze=False,
        sharey=sharey,
        layout="constrained",
    )
    for ax in axes.flat[n:]:
        ax.set_visible(False)
    return fig, axes.flat


def crps_skill(scored: pd.DataFrame, reference: str = "m0_random_walk"):
    """CRPS improvement over ``reference`` (%) per model, one panel per series and horizon.

    Positive = better than the reference. Bars are labelled with their value.
    """
    kept = scored[scored["scored"]]
    table = kept.groupby(["series_id", "horizon", "model"])["crps"].mean()
    panels = sorted({(s, h) for s, h, _ in table.index})
    fig, axes = panel_grid(len(panels), 2, 4.2, 2.4)
    for ax, (series_id, horizon) in zip(axes, panels, strict=False):
        sub = table.loc[(series_id, horizon)]
        if reference not in sub:
            raise KeyError(f"reference model {reference!r} missing for {series_id}, h={horizon}")
        skill = 100 * (1 - sub / sub[reference])
        skill = skill.drop(reference).sort_index()
        y = np.arange(len(skill))[::-1]
        ax.barh(y, skill.to_numpy(), color=[model_color(m) for m in skill.index], height=0.6)
        ax.axvline(0, color=MUTED, linewidth=1)
        ax.set_yticks(y, skill.index)
        span = max(abs(skill).max(), 1.0)
        for yi, value in zip(y, skill.to_numpy(), strict=True):
            ax.annotate(
                f"{value:+.1f}%",
                (value, yi),
                xytext=(4 if value >= 0 else -4, 0),
                textcoords="offset points",
                ha="left" if value >= 0 else "right",
                va="center",
                color=INK,
            )
        ax.set_xlim(-1.6 * span, 1.6 * span)
        ax.grid(axis="x", color=GRID, linewidth=0.6)
        ax.set_axisbelow(True)
        ax.set_title(f"{series_id}, h = {horizon} weeks", color=INK, loc="left")
        ax.set_xlabel(f"CRPS better than {reference} (%)")
    return fig


def coverage(scored: pd.DataFrame, horizon: int):
    """80% and 90% interval coverage per model and series, against the nominal level."""
    kept = scored[scored["scored"] & (scored["horizon"] == horizon)]
    table = kept.groupby(["series_id", "model"])[["cover80", "cover90"]].mean()
    series = sorted(table.index.get_level_values(0).unique())
    fig, axes = panel_grid(len(series), 2, 4.2, 2.6)
    for ax, series_id in zip(axes, series, strict=False):
        sub = table.loc[series_id].sort_index()
        y = np.arange(len(sub))[::-1]
        for col, nominal, marker in [("cover80", 0.8, "o"), ("cover90", 0.9, "s")]:
            ax.axvline(nominal, color=GRID, linewidth=1.5, zorder=0)
            ax.scatter(
                sub[col],
                y,
                s=40,
                marker=marker,
                c=[model_color(m) for m in sub.index],
                edgecolors="white",
                linewidths=1.5,
                zorder=2,
            )
            # Legend entry in neutral ink: the shape, not the colour, encodes the interval.
            ax.scatter(
                [], [], s=40, marker=marker, c=MUTED, label=f"{int(nominal * 100)}% interval"
            )
        ax.set_yticks(y, sub.index)
        ax.set_xlim(0.6, 1.0)
        ax.set_title(f"{series_id}, h = {horizon} weeks", color=INK, loc="left")
        ax.set_xlabel("share of outcomes inside the interval")
        ax.legend(loc="lower left", frameon=False, labelcolor=MUTED)
    return fig


def pit_histograms(scored: pd.DataFrame, models: list[str], horizon: int, bins: int = 10):
    """PIT histograms (flat = calibrated) per model and series; dashed line = nominal."""
    kept = scored[scored["scored"] & (scored["horizon"] == horizon)]
    series = sorted(kept["series_id"].unique())
    panels = [(s, m) for s in series for m in models]
    fig, axes = panel_grid(len(panels), len(models), 2.6, 2.0, sharey=True)
    edges = np.linspace(0, 1, bins + 1)
    for ax, (series_id, model) in zip(axes, panels, strict=False):
        pit = kept[(kept["series_id"] == series_id) & (kept["model"] == model)]["pit"]
        counts, _ = np.histogram(pit, bins=edges)
        share = counts / max(len(pit), 1)
        ax.bar(
            edges[:-1],
            share,
            width=1 / bins,
            align="edge",
            color=model_color(model),
            edgecolor="white",
            linewidth=2,
        )
        ax.axhline(1 / bins, color=MUTED, linestyle="--", linewidth=1)
        ax.set_xlim(0, 1)
        ax.set_title(f"{model}\n{series_id}", color=INK, loc="left", fontsize=8)
        ax.set_xlabel("PIT")
    return fig


def cumulative_difference(
    scored: pd.DataFrame, baseline: str, candidate: str, horizon: int, metric: str = "crps"
):
    """Running sum of ``baseline - candidate`` over origins: rising = candidate winning."""
    plt = pyplot()
    kept = scored[scored["scored"] & (scored["horizon"] == horizon)]
    wide = kept.pivot_table(index="origin", columns=["series_id", "model"], values=metric)
    fig, ax = plt.subplots(figsize=(7.5, 3.0), layout="constrained")
    series = sorted({s for s, _ in wide.columns})
    styles = ["-", "--", ":", "-."]
    for i, series_id in enumerate(series):
        if (series_id, baseline) not in wide or (series_id, candidate) not in wide:
            continue
        diff = (wide[(series_id, baseline)] - wide[(series_id, candidate)]).dropna().cumsum()
        ax.plot(
            diff.index,
            diff.to_numpy(),
            color=model_color(candidate),
            linestyle=styles[i % len(styles)],
            linewidth=2,
            label=series_id,
        )
        ax.annotate(
            series_id,
            (diff.index[-1], diff.iloc[-1]),
            xytext=(4, 0),
            textcoords="offset points",
            va="center",
            color=INK,
        )
    ax.axhline(0, color=MUTED, linewidth=1)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_ylabel(f"cumulative {metric}: {baseline} - {candidate}")
    ax.set_title(
        f"{candidate} vs {baseline}, h = {horizon} weeks (rising = {candidate} better)",
        color=INK,
        loc="left",
    )
    ax.legend(frameon=False, labelcolor=MUTED)
    return fig
