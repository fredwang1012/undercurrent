"""``usd_index`` chain-links the goods-only and the goods-and-services dollar indexes.

Synthetic contract tables only: no network, no files.
"""

import numpy as np
import pandas as pd

from undercurrent.data.usd_index.prepare_usd_index import build_usd_index

SWITCH = pd.Timestamp("2019-02-04")


def _table(series_id, dates, values, releases):
    return pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": pd.to_datetime(dates),
            "value": values,
            "release_date": pd.to_datetime(releases),
        }
    )


def _inputs():
    days = pd.bdate_range("2019-01-28", "2019-02-12")
    n = len(days)
    # Goods was published at the time: one day after each observation.
    goods = _table("usd_goods", days, 100 + np.arange(n) ** 1.3, days + pd.Timedelta(days=1))
    # Broad is on a different level and was launched on the switch day: every earlier
    # row is released then, later rows the next day.
    broad_release = [max(d + pd.Timedelta(days=1), SWITCH) for d in days]
    broad = _table("usd_broad", days, 80 + np.arange(n) ** 1.1 * 1.5, broad_release)
    return goods, broad


def test_usd_index_returns_match_each_source():
    goods, broad = _inputs()
    out = build_usd_index(goods, broad).set_index("observation_date")["value"]
    g = goods.set_index("observation_date")["value"]
    b = broad.set_index("observation_date")["value"]

    before = out[out.index < SWITCH]
    after = out[out.index >= SWITCH]
    assert len(before) >= 3 and len(after) >= 3
    np.testing.assert_allclose(np.diff(np.log(before)), np.diff(np.log(g[before.index])))
    np.testing.assert_allclose(np.diff(np.log(after)), np.diff(np.log(b[after.index])))
    # Before the switch the goods values are untouched; the series is continuous at the switch.
    np.testing.assert_allclose(before, g[before.index])
    np.testing.assert_allclose(out[SWITCH], g[SWITCH])
    assert (build_usd_index(goods, broad)["series_id"] == "usd_index").all()


def test_usd_index_never_releases_early():
    goods, broad = _inputs()
    out = build_usd_index(goods, broad)
    g = goods.set_index("observation_date")["release_date"]
    b = broad.set_index("observation_date")["release_date"]
    pre = out[out["observation_date"] < SWITCH]
    post = out[out["observation_date"] >= SWITCH]

    # Every row is released no earlier than its own source row.
    assert (pre["release_date"].to_numpy() >= g[pre["observation_date"]].to_numpy()).all()
    assert (post["release_date"].to_numpy() >= b[post["observation_date"]].to_numpy()).all()
    # Pre-launch rows keep goods release dates, so none borrows the 2019 broad launch.
    assert (pre["release_date"] < SWITCH).any()
    # Rows from the switch on need k, which needs both source rows at the ratio day.
    ratio_day = max(g[SWITCH], b[SWITCH])
    assert (post["release_date"] >= ratio_day).all()


def test_ratio_day_is_last_common_day_on_or_before_the_switch():
    goods, broad = _inputs()
    # Broad has no row on the switch day: k comes from the last day both have.
    broad = broad[broad["observation_date"] != SWITCH]
    out = build_usd_index(goods, broad).set_index("observation_date")["value"]
    day = pd.Timestamp("2019-02-01")
    k = (
        goods.set_index("observation_date")["value"][day]
        / broad.set_index("observation_date")["value"][day]
    )
    first_after = broad[broad["observation_date"] > SWITCH].iloc[0]
    assert np.isclose(out[first_after["observation_date"]], first_after["value"] * k)


def test_release_date_source_takes_goods_rows_before_the_switch_and_broad_rows_after(
    monkeypatch,
):
    from undercurrent.data.usd_index import prepare_usd_index

    days = pd.to_datetime(["2014-03-17", "2019-02-01", "2019-02-04", "2019-02-05"])
    sources = {
        "usd_goods": pd.Series(["fallback", "alfred", "alfred", "alfred"], index=days),
        "usd_broad": pd.Series(["fallback", "fallback", "alfred", "alfred"], index=days),
    }
    monkeypatch.setattr(prepare_usd_index, "fred_release_date_source", sources.get)
    source = prepare_usd_index.release_date_source()
    assert list(source.index) == list(days)
    # goods before the switch, broad (all ALFRED-dated from its launch) from it on
    assert list(source) == ["fallback", "alfred", "alfred", "alfred"]
    monkeypatch.setattr(prepare_usd_index, "fred_release_date_source", lambda name: None)
    assert prepare_usd_index.release_date_source() is None
