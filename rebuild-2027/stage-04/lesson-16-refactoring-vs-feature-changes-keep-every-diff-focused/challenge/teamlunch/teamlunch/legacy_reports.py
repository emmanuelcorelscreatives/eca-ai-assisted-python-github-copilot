"""Legacy TeamLunch order reporting module (documented in Stage 3 Finale).

Own-words explanation of how this module works:
This module was written before TeamLunch had typed dataclasses in contracts.py.
It accepts a sequence of raw order dictionaries with short keys:
- "d": optional day label such as "Mon" or "Tue"
- "p": person name (leading/trailing whitespace is stripped)
- "it": list of (quantity, unit_price_cents) tuples; rows with missing or
  empty "it" are silently skipped
- "n": optional headcount (defaults to 1); when n >= 5, a 10% team
  discount is subtracted using integer half-up rounding (s * 10 + 50) // 100
  — duplicating teamlunch.billing.apply_team_discount

An order counts as high-value when its post-discount total is at least 2500
cents ($25.00). Dollar formatting divides by 100 inline, duplicating
teamlunch.formatter.format_price. All three legacy functions below are kept
behavior-compatible and pinned by characterization tests in
tests/test_legacy_reports.py.
"""


def calc_rpt(d):
    """Aggregate legacy order dicts into (total_cents, count, high_value_count, by_person).

    Rows with a missing or empty "it" list are skipped. When "n" >= 5,
    a 10% half-up rounded discount is applied before checking the 2500-cent
    ($25.00) high-value threshold and adding to per-person totals.
    """
    tot = 0
    cnt = 0
    big = 0
    by_p = {}
    for x in d:
        it = x.get("it")
        if not it:
            continue
        s = 0
        for q, c in it:
            s += q * c
        n = x.get("n", 1)
        if n >= 5:
            s = s - ((s * 10 + 50) // 100)
        tot += s
        cnt += 1
        if s >= 2500:
            big += 1
        p = x.get("p", "").strip()
        if p in by_p:
            by_p[p] += s
        else:
            by_p[p] = s
    return (tot, cnt, big, by_p)


def top_sp(d):
    """Return (person, total_cents) for the highest spender, or (None, 0).

    Duplicates the subtotal and 5-person/10% discount loop from calc_rpt.
    Ties keep the first person encountered in insertion order (strict >).
    """
    by_p = {}
    for x in d:
        it = x.get("it")
        if not it:
            continue
        s = 0
        for q, c in it:
            s += q * c
        n = x.get("n", 1)
        if n >= 5:
            s = s - ((s * 10 + 50) // 100)
        p = x.get("p", "").strip()
        if p in by_p:
            by_p[p] += s
        else:
            by_p[p] = s
    if not by_p:
        return (None, 0)
    best_p = None
    best_v = -1
    for k, v in by_p.items():
        if v > best_v:
            best_p = k
            best_v = v
    return (best_p, best_v)


def fmt_r(d):
    """Format legacy order dicts as a 4-line text summary, or 'No orders.'."""
    tot, cnt, big, _ = calc_rpt(d)
    if cnt == 0:
        return "No orders."
    bp, bv = top_sp(d)
    lines = [
        f"Orders: {cnt}",
        f"Total: ${tot / 100:.2f}",
        f"High-value (>= $25.00): {big}",
        f"Top spender: {bp} (${bv / 100:.2f})",
    ]
    return "\n".join(lines)

# --- Safe Stage 3 Finale extension (legacy functions above left untouched) ---

from teamlunch.billing import apply_team_discount
from teamlunch.formatter import format_price


def _legacy_row_total_cents(row: dict) -> int:
    """Compute one valid legacy row's post-discount total using apply_team_discount."""
    subtotal = sum(qty * unit_cents for qty, unit_cents in row["it"])
    headcount = row.get("n", 1)
    if headcount < 1:
        return subtotal
    return apply_team_discount(subtotal, headcount, discount_percent=10, min_people=5)


def weekly_summary(rows: list[dict]) -> dict:
    """Summarize legacy order dicts by day without modifying legacy functions.

    Skips rows with missing or empty "it". Rows without a "d" key or
    with a blank day string are grouped under "Unknown". Reuses
    teamlunch.billing.apply_team_discount and teamlunch.formatter.format_price.

    Returns a dict with:
    - order_count: int count of valid orders
    - total_cents: int grand total across all days
    - formatted_total: str formatted via format_price
    - by_day: dict[str, int] mapping day label -> total cents in first-seen order
    - busiest_day: str | None day with highest total cents (first-seen wins ties)
    """
    by_day: dict[str, int] = {}
    order_count = 0
    total_cents = 0

    for row in rows:
        items = row.get("it")
        if not items:
            continue
        row_total = _legacy_row_total_cents(row)
        day = str(row.get("d", "")).strip() or "Unknown"
        by_day[day] = by_day.get(day, 0) + row_total
        total_cents += row_total
        order_count += 1

    busiest_day = None
    best_day_cents = -1
    for day, cents in by_day.items():
        if cents > best_day_cents:
            busiest_day = day
            best_day_cents = cents

    return {
        "order_count": order_count,
        "total_cents": total_cents,
        "formatted_total": format_price(total_cents),
        "by_day": by_day,
        "busiest_day": busiest_day,
    }


def format_weekly_summary(rows: list[dict]) -> str:
    """Format weekly_summary(rows) into a readable multi-line weekly report."""
    summary = weekly_summary(rows)
    if summary["order_count"] == 0:
        return "No weekly orders."
    lines = [
        f"Weekly Orders: {summary['order_count']}",
        f"Weekly Total: {summary['formatted_total']}",
        f"Busiest Day: {summary['busiest_day']} ({format_price(summary['by_day'][summary['busiest_day']])})",
    ]
    for day, cents in summary["by_day"].items():
        lines.append(f"  - {day}: {format_price(cents)}")
    return "\n".join(lines)
