"""Download USDA Grain Transportation Report Table 2 into ``data/raw/wheat/``.

The wheat series is the Kansas hard red winter wheat cash price (origin of the KS to Gulf
route), weekly from 2004-02-06; see :mod:`undercurrent.data.gtr`.

Usage
-----
::

    python -m undercurrent.data.wheat.fetch_wheat
"""

from __future__ import annotations

from undercurrent.data import gtr

SERIES_ID = "wheat"


def main() -> None:
    """Download Table 2 and save it as a dated snapshot."""
    print(f"Wrote {gtr.fetch(SERIES_ID)}")


if __name__ == "__main__":
    main()
