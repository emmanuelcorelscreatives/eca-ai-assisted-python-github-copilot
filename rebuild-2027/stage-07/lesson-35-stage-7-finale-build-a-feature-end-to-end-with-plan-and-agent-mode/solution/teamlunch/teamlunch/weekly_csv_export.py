"""CSV export for weekly TeamLunch orders."""

import csv
from collections.abc import Sequence
from io import StringIO

from teamlunch.formatter import format_price
from teamlunch.reporting_core import ReportRow
from teamlunch.weekly_reports import weekly_summary


def export_weekly_orders_csv(
    rows: Sequence[ReportRow],
    *,
    include_total_row: bool = False,
) -> str:
    """Return daily weekly order totals as CSV; optionally append TOTAL when valid days exist."""
    output = StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("day", "total_cents", "formatted_total"))
    summary = weekly_summary(rows)
    for day, cents in summary["by_day"].items():
        writer.writerow((day, cents, format_price(cents)))
    if include_total_row and summary["by_day"]:
        total_cents = summary["total_cents"]
        writer.writerow(("TOTAL", total_cents, format_price(total_cents)))
    return output.getvalue()
