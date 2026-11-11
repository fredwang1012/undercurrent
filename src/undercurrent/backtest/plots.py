"""Figures for the notebook and report, drawn from a scored forecast table.

Each model keeps one colour everywhere (by its M-number, never by rank), and every
mark is labelled with the model name, so no figure relies on colour alone. The score
figures show scores only. The forecast figures (``forecast_fan``, ``forecast_compare``) show
h-week log returns; given ``prices`` they also draw the target price and the forecasts as
prices (kept out of git while the price data's terms of use are open). matplotlib is imported
lazily, so the rest of the package imports without it.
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


# --------------------------------------------------------------------------- forecast figures

#: Plain names for figure titles and legends, by M-number.
MODEL_LABELS = {
    "m0": "random walk",
    "m1": "Chronos-2 zero-shot (no drivers)",
    "m2": "Chronos-2 with drivers as covariates",
    "m3": "driver model",
    "m4": "BPS of Chronos-2 and the driver model",
    "m5": "linear pool of Chronos-2 and the driver model",
}
SERIES_LABELS = {
    "palm_oil_usd": "palm oil",
    "palm_oil": "palm oil (MYR)",
    "soybean_oil": "soybean oil",
}
#: Quantile levels drawn: the median and the central 80% and 90% intervals.
BAND_LEVELS = {"q05": 0.05, "q10": 0.1, "q50": 0.5, "q90": 0.9, "q95": 0.95}


def model_label(model: str) -> str:
    """Plain name of a model; models sharing an M-number keep their id in brackets."""
    prefix = model.split("_")[0]
    label = MODEL_LABELS.get(prefix)
    if label is None:
        return model
    standard = {"m0_random_walk", "m1_chronos2", "m3_driver", "m4_bps", "m5_linear_pool"}
    return label if model in standard else f"{label} ({model})"


def return_quantiles(
    scored: pd.DataFrame, series_id: str, model: str, horizon: int
) -> pd.DataFrame:
    """One row per scored origin: ``target_week`` (t + h), ``y_true`` and ``q05 ... q95``.

    The quantiles are of the h-week log return ``log P[t+h] - log P[t]``, as in the table.
    """
    from undercurrent.backtest.metrics import quantile_columns

    rows = scored[
        scored["scored"]
        & (scored["series_id"] == series_id)
        & (scored["model"] == model)
        & (scored["horizon"] == horizon)
    ].sort_values("origin")
    if rows.empty:
        raise ValueError(f"no scored forecasts for {model}, {series_id}, h = {horizon}")
    origins = pd.DatetimeIndex(rows["origin"])
    out = pd.DataFrame(
        {"target_week": origins + pd.Timedelta(weeks=horizon), "y_true": rows["y_true"].to_numpy()},
        index=origins,
    )
    columns = quantile_columns(np.array(list(BAND_LEVELS.values())))
    for name, column in zip(BAND_LEVELS, columns, strict=True):
        out[name] = rows[column].to_numpy()
    out.index.name = "origin"
    return out


def price_quantiles(
    scored: pd.DataFrame, prices: pd.Series, series_id: str, model: str, horizon: int
) -> pd.DataFrame:
    """:func:`return_quantiles` plus the forecasts as prices at t + h.

    Adds ``p_origin`` (P_t), ``realised`` (P_{t+h}) and ``price_q05 ... price_q95``, where
    ``price_q = P_t * exp(q)`` (the forecast is of ``log P[t+h] - log P[t]``).
    """
    out = return_quantiles(scored, series_id, model, horizon)
    out["p_origin"] = prices.reindex(out.index).to_numpy()
    out["realised"] = prices.reindex(out["target_week"]).to_numpy()
    for name in BAND_LEVELS:
        out[f"price_{name}"] = out["p_origin"] * np.exp(out[name])
    return out


def _draw_bands(ax, x, frame: pd.DataFrame, prefix: str, color: str, label: str, both=True):
    """Median line and 80% (and 90%) bands of ``frame`` columns ``<prefix>q..``."""
    if both:
        ax.fill_between(
            x,
            frame[f"{prefix}q05"],
            frame[f"{prefix}q95"],
            color=color,
            alpha=0.15,
            linewidth=0,
            label=f"{label}: 90% interval",
        )
    ax.fill_between(
        x,
        frame[f"{prefix}q10"],
        frame[f"{prefix}q90"],
        color=color,
        alpha=0.35 if both else 0.18,
        linewidth=0,
        label=f"{label}: 80% interval",
    )
    ax.plot(x, frame[f"{prefix}q50"], color=color, linewidth=1.4, label=f"{label}: median")


def _price_line(ax, prices: pd.Series, start, end, unit: str | None):
    shown = prices.loc[start:end]
    ax.plot(shown.index, shown.to_numpy(), color=MUTED, linewidth=0.8, label="weekly price")
    ax.set_ylabel(f"price ({unit})" if unit else "price")
    ax.grid(axis="y", color=GRID, linewidth=0.6)


def _return_axis(ax, horizon: int):
    ax.axhline(0, color=MUTED, linewidth=0.8)
    ax.set_ylabel(f"{horizon}-week log return")
    ax.set_xlabel("forecast origin t")
    ax.grid(axis="y", color=GRID, linewidth=0.6)


def _axes(with_prices: bool):
    """Price and return panels, or the return panel alone: (fig, price ax or None, return ax)."""
    plt = pyplot()
    if with_prices:
        fig, (top, bottom) = plt.subplots(2, 1, figsize=(9.0, 6.4), layout="constrained")
        return fig, top, bottom
    fig, ax = plt.subplots(figsize=(9.0, 3.6), layout="constrained")
    return fig, None, ax


def forecast_fan(
    scored: pd.DataFrame,
    series_id: str,
    model: str,
    horizon: int,
    prices: pd.Series | None = None,
    unit: str | None = None,
    title: str | None = None,
):
    """One model's forecasts for one series and horizon.

    Always: the forecast median, 80% and 90% bands of the h-week log return by origin, with
    the realised return as dots. With ``prices``, a price panel on top: the weekly target
    price and, at each scored origin t, the forecast for t + h as a price,
    ``P_t * exp(quantile)``, drawn at t + h with the realised price as dots.
    """
    frame = return_quantiles(scored, series_id, model, horizon)
    color = model_color(model)
    fig, top, bottom = _axes(prices is not None)
    if top is not None:
        frame = price_quantiles(scored, prices, series_id, model, horizon)
        _price_line(top, prices, frame.index.min(), frame["target_week"].max(), unit)
        _draw_bands(top, frame["target_week"], frame, "price_", color, "forecast")
        top.scatter(
            frame["target_week"], frame["realised"], s=9, color=INK, zorder=3, label="realised"
        )
        top.set_xlabel(f"target week t + {horizon}")
        top.legend(frameon=False, labelcolor=MUTED, fontsize=7, ncols=3, loc="upper left")

    _draw_bands(bottom, frame.index, frame, "", color, "forecast")
    bottom.scatter(frame.index, frame["y_true"], s=9, color=INK, zorder=3, label="realised")
    _return_axis(bottom, horizon)
    if top is None:
        bottom.legend(frameon=False, labelcolor=MUTED, fontsize=7, ncols=4, loc="upper left")

    name = SERIES_LABELS.get(series_id, series_id)
    fig.suptitle(
        title or f"{model_label(model)}, {name}, {horizon}-week forecasts",
        color=INK,
        x=0.01,
        ha="left",
    )
    return fig


def forecast_compare(
    scored: pd.DataFrame,
    series_id: str,
    models: list[str],
    horizon: int,
    prices: pd.Series | None = None,
    unit: str | None = None,
    title: str | None = None,
):
    """Several models' medians and 80% bands overlaid: returns by origin, and with
    ``prices`` also a price panel on top (as in :func:`forecast_fan`)."""
    fig, top, bottom = _axes(prices is not None)
    frames = {m: return_quantiles(scored, series_id, m, horizon) for m in models}
    for model, frame in frames.items():
        _draw_bands(bottom, frame.index, frame, "", model_color(model), model, both=False)
    first = next(iter(frames.values()))
    bottom.scatter(first.index, first["y_true"], s=9, color=INK, zorder=3, label="realised")
    _return_axis(bottom, horizon)
    if top is not None:
        priced = {m: price_quantiles(scored, prices, series_id, m, horizon) for m in models}
        start = min(f.index.min() for f in priced.values())
        end = max(f["target_week"].max() for f in priced.values())
        _price_line(top, prices, start, end, unit)
        for model, frame in priced.items():
            color = model_color(model)
            _draw_bands(top, frame["target_week"], frame, "price_", color, model, both=False)
        p_first = next(iter(priced.values()))
        top.scatter(
            p_first["target_week"], p_first["realised"], s=9, color=INK, zorder=3, label="realised"
        )
        top.set_xlabel(f"target week t + {horizon}")
    # One legend below the panels: inside the axes it covered the overlaid bands.
    handles, labels = bottom.get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="outside lower center",
        ncols=4,
        frameon=False,
        labelcolor=MUTED,
        fontsize=7,
    )
    name = SERIES_LABELS.get(series_id, series_id)
    fig.suptitle(
        title
        or f"{name}, {horizon}-week forecasts: medians and 80% intervals of {', '.join(models)}",
        color=INK,
        x=0.01,
        ha="left",
    )
    return fig
