"""Tests for administrator-only daily dashboard summaries."""

from collections.abc import Iterator

import pytest

from teamlunch.dashboard import get_daily_dashboard_summary
from teamlunch.reporting_core import ReportRow


def test_daily_dashboard_summary_counts_orders_revenue_and_items() -> None:
    rows = [
        {"d": "Mon", "p": "Ada", "it": [(2, 1000), (1, 500)], "n": 1},
        {"d": " Mon ", "p": "Ben", "it": [(1, 2505)], "n": 5},
        {"d": "Tue", "p": "Chi", "it": [(3, 800)], "n": 1},
        {"d": "Mon", "p": "Dee", "it": [], "n": 1},
    ]

    assert get_daily_dashboard_summary(rows, "Mon", is_admin=True) == {
        "order_count": 2,
        "revenue_cents": 4754,
        "menu_item_count": 4,
    }


def test_daily_dashboard_summary_returns_zeroes_for_empty_day() -> None:
    rows = [{"d": "Tue", "p": "Ada", "it": [(1, 500)], "n": 1}]

    assert get_daily_dashboard_summary(rows, "Mon", is_admin=True) == {
        "order_count": 0,
        "revenue_cents": 0,
        "menu_item_count": 0,
    }


def test_daily_dashboard_summary_denies_non_admin_before_reading_orders() -> None:
    class UnreadableRows(list[ReportRow]):
        def __iter__(self) -> Iterator[ReportRow]:
            raise AssertionError("order rows must not be read for a non-admin")

    with pytest.raises(PermissionError, match="Administrator access required"):
        get_daily_dashboard_summary(UnreadableRows(), "Mon", is_admin=False)
