"""Palm oil and its two most useful drivers as price levels, all in USD per tonne, one axis.

Soybean oil: US cents/lb x 22.0462. Diesel: NY Harbor ULSD USD/gallon x 312.6 (the POGO leg,
same factor as src/undercurrent/data/pogo/prepare_pogo.py). Weekly as-of values.
"""

import sys
import warnings

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from undercurrent.data.weekly import load_weekly  # noqa: E402

warnings.filterwarnings("ignore")
OUT = sys.argv[1]
palm = load_weekly("palm_oil_usd")["value"].dropna()
cal = palm.index
soy = load_weekly("soybean_oil", weeks=cal)["value"] * 22.0462
dsl = load_weekly("ulsd_nyh_fred", weeks=cal)["value"] * 312.6
print(
    "weekly-return correlation with palm, same week:",
    round(np.log(palm).diff().corr(np.log(soy).diff()), 2),
    "(soybean oil),",
    round(np.log(palm).diff().corr(np.log(dsl).diff()), 2),
    "(diesel)",
)
print(
    "level correlation (log):",
    round(np.log(palm).corr(np.log(soy)), 2),
    "(soybean oil),",
    round(np.log(palm).corr(np.log(dsl)), 2),
    "(diesel)",
)

BLUE, ORANGE, AQUA, INK, INK2, GRID, SURF = (
    "#2a78d6",
    "#eb6834",
    "#1baf7a",
    "#0b0b0b",
    "#52514e",
    "#e6e5e1",
    "#fcfcfb",
)
plt.rcParams.update(
    {
        "font.size": 10,
        "axes.edgecolor": GRID,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "axes.labelcolor": INK2,
        "figure.facecolor": SURF,
        "axes.facecolor": SURF,
    }
)
fig, ax = plt.subplots(figsize=(12, 5.6))
for s, name, col in (
    (palm, "Palm oil (target)", BLUE),
    (soy, "Soybean oil", ORANGE),
    (dsl, "Diesel (NY Harbor ULSD)", AQUA),
):
    ax.plot(s.index, s, color=col, lw=2 if col == BLUE else 1.5, label=name)
ax.axvspan(pd.Timestamp("2017-12-29"), pd.Timestamp("2020-12-31"), color=INK2, alpha=0.05, lw=0)
ax.axvspan(pd.Timestamp("2021-01-01"), cal[-1], color=BLUE, alpha=0.05, lw=0)
ax.text(pd.Timestamp("2018-02-01"), 2580, "validation", color=INK2, fontsize=9)
ax.text(pd.Timestamp("2021-02-01"), 2580, "test", color=INK2, fontsize=9)
ax.set_ylabel("USD per tonne")
ax.set_ylim(0, 2700)
ax.set_xlim(cal[0], cal[-1] + pd.Timedelta(days=60))
ax.set_title(
    "Palm oil and its two most useful drivers, weekly price levels (USD per tonne)",
    loc="left",
    fontsize=11,
    color=INK,
)
ax.legend(frameon=False, loc="lower left", ncol=3)
ax.grid(axis="y", color=GRID, lw=0.8)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
fig.savefig(f"{OUT}/fig6_palm_drivers_levels.png", dpi=130, bbox_inches="tight")
