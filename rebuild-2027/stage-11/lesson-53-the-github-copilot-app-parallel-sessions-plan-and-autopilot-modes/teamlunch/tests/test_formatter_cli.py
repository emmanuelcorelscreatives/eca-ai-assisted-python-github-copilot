"""Unit tests for `teamlunch.formatter.format_item_count`."""

import pytest

from teamlunch.formatter import format_item_count


def test_format_item_count_one_returns_1_item():
    """Test singular form for count of one."""
    # Arrange
    count = 1
    # Act
    result = format_item_count(count)
    # Assert
    assert result == "1 item", "format_item_count(1) should return '1 item'"


@pytest.mark.parametrize(
    "count,expected",
    [
        (0, "0 items"),
        (2, "2 items"),
        (10, "10 items"),
    ],
    ids=["zero", "two", "ten"],
)
def test_format_item_count_other_returns_n_items(count: int, expected: str):
    """Test plural form for counts other than one."""
    # Arrange / Act
    result = format_item_count(count)
    # Assert
    assert result == expected, f"format_item_count({count}) should return '{expected}'"


def test_format_item_count_negative_raises_valueerror():
    """Test error for negative count."""
    # Arrange
    count = -1
    # Act / Assert
    with pytest.raises(ValueError, match="count must be >= 0"):
        format_item_count(count)
