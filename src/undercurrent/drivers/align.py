"""Friday alignment under the information-set rule.

The value for Friday ``t`` is the latest observation with ``release_date <= t``. Ties on
release date are broken by the latest ``observation_date``. Carry-forward happens here and
only here; raw tables are never forward-filled.
"""

from __future__ import annotations

import pandas as pd


def friday_grid(start: str, end: str) -> pd.DatetimeIndex:
    """All Fridays between ``start`` and ``end`` inclusive."""
    return pd.date_range(start, end, freq="W-FRI")


def align_to_fridays(table: pd.DataFrame, fridays: pd.DatetimeIndex) -> pd.DataFrame:
    """Align one long table to a Friday grid.

    Parameters
    ----------
    table : pd.DataFrame
        Long table for a single series (``observation_date``, ``value``, ``release_date``).
    fridays : pd.DatetimeIndex
        Target grid.

    Returns
    -------
    pd.DataFrame
        Indexed by Friday with ``value``, ``observation_date`` and ``release_date`` of the
        observation used. Fridays before the first release are NaN/NaT.
    """
    src = table[["observation_date", "value", "release_date"]].copy()
    src["release_date"] = pd.to_datetime(src["release_date"]).astype("datetime64[ns]")
    src["observation_date"] = pd.to_datetime(src["observation_date"]).astype("datetime64[ns]")
    # Among rows released by each date, the newest observation wins; a later-released but
    # older observation must not overwrite a newer one.
    src = src.sort_values(["release_date", "observation_date"])
    src["best_obs"] = src["observation_date"].cummax()
    src = src[src["observation_date"] == src["best_obs"]].drop(columns="best_obs")
    src = src.drop_duplicates("release_date", keep="last")

    grid = pd.DataFrame({"friday": pd.DatetimeIndex(fridays).astype("datetime64[ns]")})
    out = pd.merge_asof(
        grid.sort_values("friday"),
        src,
        left_on="friday",
        right_on="release_date",
        direction="backward",
    )
    return out.set_index("friday")[["value", "observation_date", "release_date"]]


def build_panel(tables: dict[str, pd.DataFrame], fridays: pd.DatetimeIndex) -> pd.DataFrame:
    """Align several series; columns ``<name>`` (value) and ``<name>__release``."""
    cols = {}
    for name, table in tables.items():
        aligned = align_to_fridays(table, fridays)
        cols[name] = aligned["value"]
        cols[f"{name}__release"] = aligned["release_date"]
        cols[f"{name}__obs"] = aligned["observation_date"]
    return pd.DataFrame(cols, index=pd.DatetimeIndex(fridays, name="friday"))
