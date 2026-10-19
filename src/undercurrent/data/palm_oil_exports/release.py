"""Assumed publication date for one MPOB export month.

MPOB publishes no vintage archive. A month is treated as public on the 15th of
the next month, or the next weekday when the 15th is a weekend. That is later
than the one observed release (September 2026 was reported on 12–13 October,
while this rule dates it 15 October), so the lag hides data rather than
leaking it.

This module uses the standard library only so the date rule can be tested in
CI, which does not install pandas.
"""

from __future__ import annotations

from datetime import date, timedelta


def month_release_date(month_start: date) -> date:
    """Return the assumed publication date of the export month starting ``month_start``."""
    if month_start.month == 12:
        fifteenth = date(month_start.year + 1, 1, 15)
    else:
        fifteenth = date(month_start.year, month_start.month + 1, 15)
    if fifteenth.weekday() == 5:  # Saturday
        return fifteenth + timedelta(days=2)
    if fifteenth.weekday() == 6:  # Sunday
        return fifteenth + timedelta(days=1)
    return fifteenth
