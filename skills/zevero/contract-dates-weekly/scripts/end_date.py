#!/usr/bin/env python3
"""Work out a contract end date.

  python3 -I end_date.py <start YYYY-MM-DD> <term months> [free months]

End date = start + term + free months - 1 day. Month ends are clamped
(31 Jan + 1 month = 28/29 Feb). Prints the end date as YYYY-MM-DD.
Stdlib only.
"""
import calendar
import sys
from datetime import date, timedelta


def add_months(d, months):
    m = d.month - 1 + months
    y = d.year + m // 12
    m = m % 12 + 1
    day = min(d.day, calendar.monthrange(y, m)[1])
    return date(y, m, day)


def end_date(start, term, free=0):
    return add_months(start, term + free) - timedelta(days=1)


def term_months(period):
    """'P12M' -> 12, 'P2Y' -> 24, '' -> 0."""
    p = (period or "").upper().lstrip("P")
    if p.endswith("M"):
        return int(p[:-1] or 0)
    if p.endswith("Y"):
        return int(p[:-1] or 0) * 12
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    s = date.fromisoformat(sys.argv[1][:10])
    t = term_months(sys.argv[2]) if sys.argv[2].upper().startswith("P") else int(sys.argv[2])
    f = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] else 0
    print(end_date(s, t, f).isoformat())
