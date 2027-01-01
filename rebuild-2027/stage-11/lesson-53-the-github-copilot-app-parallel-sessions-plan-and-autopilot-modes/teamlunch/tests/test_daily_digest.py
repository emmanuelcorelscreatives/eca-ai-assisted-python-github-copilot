"""Unit tests for TeamLunch daily digest formatting."""

import pytest

from teamlunch.daily_digest import format_daily_digest, format_digest_header


@pytest.mark.parametrize(
    ("count", "expected"),
    [
        (0, "Team Alpha Digest: 0 orders"),
        (1, "Team Alpha Digest: 1 order"),
        (2, "Team Alpha Digest: 2 orders"),
    ],
    ids=["zero-plural", "one-singular", "many-plural"],
)
def test_format_digest_header_count_uses_correct_label(count, expected):
    # Arrange / Act
    result = format_digest_header("Team Alpha", count)
    # Assert
    assert result == expected, "order label should be singular only for 1"


@pytest.mark.parametrize(
    ("team", "count"),
    [("Team Alpha", -1), ("  ", 1)],
    ids=["negative-count", "blank-team"],
)
def test_format_digest_header_invalid_input_raises_value_error(team, count):
    # Arrange / Act / Assert
    with pytest.raises(ValueError):
        format_digest_header(team, count)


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
