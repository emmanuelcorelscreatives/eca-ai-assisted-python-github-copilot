"""Daily text digest for TeamLunch weekly orders."""

from collections.abc import Sequence

from teamlunch.formatter import format_price
from teamlunch.reporting_core import ReportRow
from teamlunch.weekly_reports import weekly_summary


def format_daily_digest(rows: Sequence[ReportRow], *, include_grand_total: bool = True) -> str:
    """Return a multi-line daily summary digest for TeamLunch orders."""
    summary = weekly_summary(rows)
    day_count = len(summary["by_day"])
    day_label = "day" if day_count == 1 else "days"
    lines = [f"TeamLunch Daily Digest ({day_count} {day_label})"]
    for day, cents in summary["by_day"].items():
        lines.append(f"- {day}: {format_price(cents)}")
    if include_grand_total and rows:
        lines.append(f"TOTAL: {format_price(summary['total_cents'])}")
    return "\n".join(lines)
