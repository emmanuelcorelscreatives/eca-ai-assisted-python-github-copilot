"""Stage 6 Lesson 29 receipt formatter tests for TeamLunch."""

from datetime import date, datetime, timezone

from teamlunch.receipt_formatter import (
    format_kitchen_note,
    format_receipt_summary,
    format_receipt_time,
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


def test_format_kitchen_note() -> None:
    """Kitchen note includes order ID and ISO-formatted delivery date."""
    assert format_kitchen_note("ORD-104", date(2027, 3, 10)) == (
        "Kitchen: ORD-104 | Delivery: 2027-03-10"
    )
