"""Weekly and ranked spender reporting for TeamLunch.

Moved out of legacy_reports.py in Stage 4 (Lesson 18) so modern reporting
features live in a focused module while legacy_reports.py re-exports them
for backwards compatibility.
"""

from collections.abc import Sequence
from typing import TypedDict

from teamlunch.formatter import format_price
from teamlunch.reporting_core import (
    ReportRow,
    calculate_report,
    highest_total_entry,
    iter_valid_row_totals,
)


class WeeklySummary(TypedDict):
    order_count: int
    total_cents: int
    formatted_total: str
    by_day: dict[str, int]
    busiest_day: str | None


def weekly_summary(rows: Sequence[ReportRow]) -> WeeklySummary:
    """Summarize order dicts by day.

    Skips rows with missing or empty "it". Rows without a "d" key or
    with a blank day string are grouped under "Unknown". Reuses
    teamlunch.reporting_core and teamlunch.formatter.format_price.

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

    for row, row_total in iter_valid_row_totals(rows):
        day = str(row.get("d", "")).strip() or "Unknown"
        by_day[day] = by_day.get(day, 0) + row_total
        total_cents += row_total
        order_count += 1

    busiest_day, _ = highest_total_entry(by_day)

    return {
        "order_count": order_count,
        "total_cents": total_cents,
        "formatted_total": format_price(total_cents),
        "by_day": by_day,
        "busiest_day": busiest_day,
    }


def format_weekly_summary(rows: Sequence[ReportRow]) -> str:
    """Format weekly_summary(rows) into a readable multi-line weekly report."""
    summary = weekly_summary(rows)
    if summary["order_count"] == 0:
        return "No weekly orders."
    busiest_day = summary["busiest_day"]
    assert busiest_day is not None
    lines = [
        f"Weekly Orders: {summary['order_count']}",
        f"Weekly Total: {summary['formatted_total']}",
        f"Busiest Day: {busiest_day} ({format_price(summary['by_day'][busiest_day])})",
    ]
    for day, cents in summary["by_day"].items():
        lines.append(f"  - {day}: {format_price(cents)}")
    return "\n".join(lines)


def top_spenders(
    rows: Sequence[ReportRow],
    limit: int = 3,
) -> list[tuple[str, int]]:
    """Return up to `limit` (person, total_cents) pairs sorted by spend descending.

    Skips rows with missing or empty "it", strips person whitespace, applies the
    5-person 10% team discount via compute_row_total_cents, and preserves
    first-seen order when totals tie. Raises ValueError if limit <= 0.
    """
    if limit <= 0:
        raise ValueError("limit must be at least 1")
    _, _, _, by_person = calculate_report(rows)
    ranked = sorted(by_person.items(), key=lambda pair: -pair[1])
    return ranked[:limit]
