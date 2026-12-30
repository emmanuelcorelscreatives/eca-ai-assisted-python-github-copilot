"""Legacy TeamLunch order reporting module (refactored & extended in Stage 4).

Accepts a sequence of raw order dictionaries with short keys:
- "d": optional day label such as "Mon" or "Tue"
- "p": person name (leading/trailing whitespace is stripped)
- "it": list of (quantity, unit_price_cents) tuples; rows with missing or
  empty "it" are silently skipped
- "n": optional headcount (defaults to 1); when n >= 5, a 10% team
  discount is applied via teamlunch.billing.apply_team_discount

An order counts as high-value when its post-discount total is at least 2500
cents ($25.00). Dollar formatting reuses teamlunch.formatter.format_price.
"""

from teamlunch.billing import apply_team_discount
from teamlunch.formatter import format_price

HIGH_VALUE_THRESHOLD_CENTS = 2500


def _legacy_row_total_cents(row: dict) -> int:
    """Compute one valid legacy row's post-discount total using apply_team_discount."""
    subtotal = sum(qty * unit_cents for qty, unit_cents in row["it"])
    headcount = row.get("n", 1)
    if headcount < 1:
        return subtotal
    return apply_team_discount(subtotal, headcount, discount_percent=10, min_people=5)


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
        if not x.get("it"):
            continue
        s = _legacy_row_total_cents(x)
        tot += s
        cnt += 1
        if s >= HIGH_VALUE_THRESHOLD_CENTS:
            big += 1
        p = x.get("p", "").strip()
        by_p[p] = by_p.get(p, 0) + s
    return (tot, cnt, big, by_p)


def top_sp(d):
    """Return (person, total_cents) for the highest spender, or (None, 0).

    Reuses _legacy_row_total_cents for consistent discount calculation.
    Ties keep the first person encountered in insertion order (strict >).
    """
    by_p = {}
    for x in d:
        if not x.get("it"):
            continue
        s = _legacy_row_total_cents(x)
        p = x.get("p", "").strip()
        by_p[p] = by_p.get(p, 0) + s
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
        f"Total: {format_price(tot)}",
        f"High-value (>= $25.00): {big}",
        f"Top spender: {bp} ({format_price(bv)})",
    ]
    return "\n".join(lines)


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


def top_spenders(rows: list[dict], limit: int = 3) -> list[tuple[str, int]]:
    """Return up to `limit` (person, total_cents) pairs sorted by spend descending.

    Skips rows with missing or empty "it", strips person whitespace, applies the
    5-person 10% team discount via _legacy_row_total_cents, and preserves
    first-seen order when totals tie. Raises ValueError if limit <= 0.
    """
    if limit <= 0:
        raise ValueError("limit must be at least 1")
    _, _, _, by_person = calc_rpt(rows)
    ranked = sorted(by_person.items(), key=lambda pair: -pair[1])
    return ranked[:limit]
