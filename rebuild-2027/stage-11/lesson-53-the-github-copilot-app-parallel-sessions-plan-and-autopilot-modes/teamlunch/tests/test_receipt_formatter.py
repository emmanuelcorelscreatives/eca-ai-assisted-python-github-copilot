"""Stage 6 Lesson 29 receipt formatter tests for TeamLunch."""

from datetime import datetime, timezone

import pytest

from teamlunch.receipt_formatter import (
    format_receipt_footer,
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


@pytest.mark.parametrize(
    ("count", "currency", "expected"),
    [
        (0, "USD", "0 items | Currency: USD"),
        (1, "USD", "1 item | Currency: USD"),
        (5, "EUR", "5 items | Currency: EUR"),
    ],
    ids=["zero-plural", "one-singular", "many-custom-currency"],
)
def test_format_receipt_footer_counts_returns_expected(
    count: int, currency: str, expected: str
) -> None:
    """Footer pluralizes the noun and shows the currency."""
    assert format_receipt_footer(count, currency) == expected, "unexpected footer"


def test_format_receipt_footer_default_currency_returns_usd() -> None:
    """Currency defaults to USD."""
    assert format_receipt_footer(2) == "2 items | Currency: USD", "default should be USD"


def test_format_receipt_footer_negative_count_raises_value_error() -> None:
    """Negative counts are rejected."""
    with pytest.raises(ValueError, match="item_count"):
        format_receipt_footer(-1)
