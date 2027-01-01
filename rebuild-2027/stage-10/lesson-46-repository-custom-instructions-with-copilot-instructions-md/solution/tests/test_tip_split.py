from __future__ import annotations

"""Tests for group lunch tip calculation and splitting."""

from dataclasses import FrozenInstanceError

import pytest

from teamlunch.tip_split import calculate_tip_split


def test_tip_split_rounds_tip_and_distributes_remainder() -> None:
    # Arrange
    subtotal_cents, tip_percent, num_people = 1005, 10, 3

    # Act
    result = calculate_tip_split(subtotal_cents, tip_percent, num_people)

    # Assert
    assert result.tip_cents == 101
    assert result.total_cents == 1106
    assert result.shares_cents == (369, 369, 368)
    assert sum(result.shares_cents) == result.total_cents
    assert result.summary == "Tip: $1.01 | Total: $11.06 | Per person: $3.69, $3.69, $3.68"
    with pytest.raises(FrozenInstanceError):
        result.tip_cents = 0  # type: ignore[misc]


@pytest.mark.parametrize(
    ("subtotal_cents", "num_people", "shares", "summary"),
    [
        (1000, 2, (500, 500), "Tip: $0.00 | Total: $10.00 | Per person: $5.00, $5.00"),
        (0, 1, (0,), "Tip: $0.00 | Total: $0.00 | Per person: $0.00"),
    ],
)
def test_tip_split_with_zero_tip(
    subtotal_cents: int, num_people: int, shares: tuple[int, ...], summary: str
) -> None:
    # Arrange / Act
    result = calculate_tip_split(subtotal_cents, 0, num_people)

    # Assert
    assert result.tip_cents == 0
    assert result.total_cents == subtotal_cents
    assert result.shares_cents == shares
    assert result.summary == summary


@pytest.mark.parametrize(
    ("subtotal_cents", "tip_percent", "num_people", "invalid_name"),
    [
        (-1, 0, 1, "subtotal_cents"),
        (100, -1, 1, "tip_percent"),
        (100, 0, 0, "num_people"),
        (100, 0, -1, "num_people"),
        (1.5, 0, 1, "subtotal_cents"),
        (100, 1.5, 1, "tip_percent"),
        (100, 0, 1.5, "num_people"),
        (True, 0, 1, "subtotal_cents"),
    ],
)
def test_tip_split_rejects_invalid_inputs(
    subtotal_cents: int, tip_percent: int, num_people: int, invalid_name: str
) -> None:
    # Arrange / Act / Assert
    with pytest.raises(ValueError, match=invalid_name):
        calculate_tip_split(subtotal_cents, tip_percent, num_people)
