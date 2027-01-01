"""Stage 6 Lesson 29 receipt formatter tests for TeamLunch."""

import csv
from datetime import datetime, timezone
from io import StringIO

import pytest

from teamlunch.receipt_formatter import (
    format_receipt_summary,
    format_receipt_time,
    format_weekly_csv_row,
)


def test_format_receipt_time_before_midnight_utc() -> None:
    """23:30 UTC is 00:30 next day in the kitchen's UTC+1 timezone."""
    placed = datetime(2027, 3, 9, 23, 30, tzinfo=timezone.utc)
    assert format_receipt_time(placed) == "2027-03-10 00:30"


def test_format_receipt_time_daytime() -> None:
    """10:15 UTC is 11:15 in the kitchen's UTC+1 timezone."""
    placed = datetime(2027, 3, 9, 10, 15, tzinfo=timezone.utc)
    assert format_receipt_time(placed) == "2027-03-09 11:15"


def test_format_receipt_summary_currency_label() -> None:
    """Receipt summary line formats order ID and dollar total."""
    assert format_receipt_summary("ORD-104", 18.5) == "Order ORD-104 | Total (USD): $18.50"


@pytest.mark.parametrize(
    ("total_cents", "expected"),
    [(0, "0.00"), (5, "0.05"), (1850, "18.50"), (10**20 + 1, "1000000000000000000.01")],
)
def test_format_weekly_csv_row_amount(total_cents: int, expected: str) -> None:
    """Format cents exactly as dollars with two decimal places."""
    assert format_weekly_csv_row("ORD-104", "Ada", total_cents) == f"ORD-104,Ada,{expected}"


@pytest.mark.parametrize(
    ("order_id", "diner_name"),
    [('ORD,"104"', 'Ada, "Countess"'), ("order\r\n42", "Ada\nLovelace"), ("", "")],
)
def test_format_weekly_csv_row_escapes_fields(order_id: str, diner_name: str) -> None:
    """CSV-special characters and empty fields round-trip without losing data."""
    row = format_weekly_csv_row(order_id, diner_name, 1850)
    assert list(csv.reader(StringIO(row, newline=""))) == [[order_id, diner_name, "18.50"]]


def test_format_weekly_csv_row_rejects_negative_total() -> None:
    """Negative totals raise the specified error."""
    with pytest.raises(ValueError, match="^total_cents must be non-negative$"):
        format_weekly_csv_row("ORD-104", "Ada", -1)
