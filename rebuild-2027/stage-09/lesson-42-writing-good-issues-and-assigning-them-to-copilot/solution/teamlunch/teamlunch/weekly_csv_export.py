"""CSV export for weekly TeamLunch orders."""

import csv
from collections.abc import Sequence
from io import StringIO

from teamlunch.formatter import format_price
from teamlunch.reporting_core import ReportRow
from teamlunch.weekly_reports import weekly_summary


def export_weekly_orders_csv(rows: Sequence[ReportRow]) -> str:
    """Return daily weekly order totals as CSV."""
    output = StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("day", "total_cents", "formatted_total"))
    for day, cents in weekly_summary(rows)["by_day"].items():
        writer.writerow((day, cents, format_price(cents)))
    return output.getvalue()
