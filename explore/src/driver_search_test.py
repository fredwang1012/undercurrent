"""Third stage of the wide driver search: do the passes hold on origins from 2021?

Every test that passed discovery (2008-2015) and confirmation (2016-2020) is recomputed, with
the same feature and statistic, on weekly origins from 2021-01-01 whose outcome is known. A
pass "holds" if its test-window t value has the discovery sign and is at least 1.645 in
absolute value. The same share over all tests that did not pass is the base rate.

This is the only step that reads origins from 2021, and it is run once per search output.

Usage (from the repository root, after ``explore/src/driver_search.py``)::

    python explore/src/driver_search_test.py                 # registered run
    python explore/src/driver_search_test.py --drop-crises   # robustness run
"""

from __future__ import annotations

import argparse

import driver_search as ds
import numpy as np
import pandas as pd

from undercurrent.data.schema import read_clean
from undercurrent.data.weekly import to_weekly_asof, weekly_calendar

TEST_FROM = "2021-01-01"
T_TEST = 1.645


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--drop-crises", action="store_true", help="read the robustness run's tests"
    )
    args = parser.parse_args()
    run_dir = ds.OUT.with_name(ds.OUT.name + ("_no_crises" if args.drop_crises else ""))
    tests = pd.read_csv(run_dir / "tests.csv")

    targets, last = {}, []
    for name, path in ds.TARGETS.items():
        frame = read_clean(path)
        frame = frame[frame.series_id == name]
        last.append(frame.release_date.max())
        targets[name] = frame
    weeks = weekly_calendar(ds.PANEL[0], min(last))
    targets = {
        name: np.log(to_weekly_asof(frame, weeks)["value"]) for name, frame in targets.items()
    }
    panel, meta = ds.weekly_panel(weeks)
    feats = ds.features(panel, meta)

    rows = []
    for (kind, h, target), group in tests.groupby(["feature", "horizon", "target"]):
        log_price = targets[target]
        y = (log_price.shift(-h) - log_price).to_numpy()
        names = [n for n in group.series_id if n in panel.columns]
        x = feats[(kind, h)][names].to_numpy()
        keep = np.flatnonzero((weeks >= TEST_FROM) & ~np.isnan(y) & ~np.isnan(x).any(axis=1))
        t = ds.hac_t(x[keep], y[keep], max(2 * h, 4))
        rows.append(
            pd.DataFrame(
                {
                    "series_id": names,
                    "feature": kind,
                    "horizon": h,
                    "target": target,
                    "t_test": t,
                    "n_test": len(keep),
                }
            )
        )
    out = tests.merge(pd.concat(rows), on=["series_id", "feature", "horizon", "target"])
    out["holds"] = np.sign(out.t_discovery) * out.t_test >= T_TEST
    out["same_sign"] = np.sign(out.t_discovery) * out.t_test > 0
    out.to_csv(run_dir / "tests_with_test_window.csv", index=False)

    print(f"{run_dir.name}: test window {TEST_FROM} to {weeks[-1].date()}")
    for label, sub in [("all targets", out), *[(t, out[out.target == t]) for t in targets]]:
        p, rest = sub[sub.passed], sub[~sub.passed]
        print(
            f"  {label:13s} passes {len(p):3d}: hold {p.holds.sum():3d} ({p.holds.mean():.0%}), "
            f"same sign {p.same_sign.mean():.0%} | other tests {len(rest)}: "
            f"hold {rest.holds.mean():.0%}, "
            f"same sign {rest.same_sign.mean():.0%}"
        )


if __name__ == "__main__":
    main()
