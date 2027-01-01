"""Tests for TeamLunch daily digest formatting."""

from teamlunch.daily_digest import format_daily_digest


def test_format_daily_digest_multi_day_with_total():
    rows = [
        {"d": "Mon", "it": [(2, 1000)]},
        {"d": "Tue", "it": [(1, 500)]},
    ]
    assert format_daily_digest(rows) == (
        "TeamLunch Daily Digest (2 days)\n"
        "- Mon: $20.00\n"
        "- Tue: $5.00\n"
        "TOTAL: $25.00"
    )


def test_format_daily_digest_empty_input_omits_total():
    assert format_daily_digest([]) == "TeamLunch Daily Digest (0 days)"


def test_format_daily_digest_without_grand_total():
    rows = [{"d": "Wed", "it": [(1, 750)]}]
    assert format_daily_digest(rows, include_grand_total=False) == (
        "TeamLunch Daily Digest (1 day)\n"
        "- Wed: $7.50"
    )


def test_format_daily_digest_counts_distinct_valid_days():
    rows = [
        {"d": "Mon", "it": [(1, 100)]},
        {"d": "Mon", "it": [(1, 200)]},
        {"d": "Tue", "it": []},
    ]
    assert format_daily_digest(rows) == (
        "TeamLunch Daily Digest (1 day)\n"
        "- Mon: $3.00\n"
        "TOTAL: $3.00"
    )


def test_format_daily_digest_nonempty_rows_without_valid_orders():
    assert format_daily_digest([{"d": "Mon", "it": []}]) == (
        "TeamLunch Daily Digest (0 days)\n"
        "TOTAL: $0.00"
    )
