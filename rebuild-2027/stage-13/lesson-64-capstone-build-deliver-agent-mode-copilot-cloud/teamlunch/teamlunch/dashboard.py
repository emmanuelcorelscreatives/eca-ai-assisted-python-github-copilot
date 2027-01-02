"""Administrator-only daily dashboard summaries for TeamLunch."""

from collections.abc import Sequence
from typing import TypedDict

from teamlunch.reporting_core import ReportRow, iter_valid_row_totals


class DashboardSummary(TypedDict):
    order_count: int
    revenue_cents: int
    menu_item_count: int


def get_daily_dashboard_summary(
    rows: Sequence[ReportRow],
    day: str,
    *,
    is_admin: bool,
) -> DashboardSummary:
    """Return a day's order, revenue, and item-unit totals for an administrator.

    Report rows store each item as ``(quantity, unit_price_cents)`` without an
    item identifier, so ``menu_item_count`` is the total quantity sold.
    """
    if not is_admin:
        raise PermissionError("Administrator access required")

    wanted_day = day.strip()
    daily_rows = [
        row
        for row in rows
        if str(row.get("d", "")).strip() == wanted_day
    ]

    order_count = 0
    revenue_cents = 0
    menu_item_count = 0
    for row, row_total in iter_valid_row_totals(daily_rows):
        order_count += 1
        revenue_cents += row_total
        menu_item_count += sum(quantity for quantity, _ in row.get("it", ()))

    return {
        "order_count": order_count,
        "revenue_cents": revenue_cents,
        "menu_item_count": menu_item_count,
    }
