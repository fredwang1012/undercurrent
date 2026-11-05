"""Download USDA Grain Transportation Report Table 2 into ``data/raw/soybeans/``.

The soybeans series is the Iowa soybean cash price (origin of the IA to Gulf route), weekly from
2004-02-06; see :mod:`undercurrent.data.gtr`.

Usage
-----
::

    python -m undercurrent.data.soybeans.fetch_soybeans
"""

from __future__ import annotations

from undercurrent.data import gtr

SERIES_ID = "soybeans"


def main() -> None:
    """Download Table 2 and save it as a dated snapshot."""
    print(f"Wrote {gtr.fetch(SERIES_ID)}")


if __name__ == "__main__":
    main()
