"""Unit tests for teamlunch.group_discounts prompt coverage."""

import pytest

from teamlunch.group_discounts import (
    apply_tiered_item_discounts,
    compute_line_discount_cents,
)


@pytest.fixture
def sample_order_items() -> list[tuple[str, int, int]]:
    return [
        ("Jollof", 2, 1500),
        ("Suya", 1, 1500),
        ("Plantain", 2, 500),
        ("Chapman", 2, 1000),
    ]


@pytest.mark.parametrize(
    ("line_subtotal_cents", "cumulative_subtotal_cents", "expected_discount_cents"),
    [
        (2000, 4999, 0),
        (2000, 5000, 200),
        (1500, 6500, 150),
        (0, 5000, 0),
    ],
    ids=[
        "below-threshold",
        "exact-threshold",
        "above-threshold",
        "zero-line-subtotal",
    ],
)
def test_compute_line_discount_cents_boundary_table(
    line_subtotal_cents: int,
    cumulative_subtotal_cents: int,
    expected_discount_cents: int,
) -> None:
    # Arrange is provided by the parametrized boundary table.

    # Act
    actual_discount_cents = compute_line_discount_cents(
        line_subtotal_cents,
        cumulative_subtotal_cents,
    )

    # Assert
    assert actual_discount_cents == expected_discount_cents, (
        f"Expected {expected_discount_cents} cents of discount but got "
        f"{actual_discount_cents} cents for subtotal={line_subtotal_cents} "
        f"and cumulative={cumulative_subtotal_cents}"
    )


def test_apply_tiered_item_discounts_threshold_crossing_item_breakdown(
    sample_order_items: list[tuple[str, int, int]],
) -> None:
    # Arrange
    items = sample_order_items

    # Act
    result = apply_tiered_item_discounts(items)

    # Assert
    assert result["subtotal_cents"] == 7500, (
        "Expected the fixture subtotal to be 7500 cents, got "
        f"{result['subtotal_cents']} cents"
    )
    assert result["total_discount_cents"] == 300, (
        "Expected total discounts of 300 cents, got "
        f"{result['total_discount_cents']} cents"
    )
    assert result["net_total_cents"] == 7200, (
        "Expected the net total to be 7200 cents, got "
        f"{result['net_total_cents']} cents"
    )

    breakdown = result["breakdown"]
    assert isinstance(breakdown, list), (
        f"Expected breakdown to be a list, got {type(breakdown).__name__}"
    )
    assert breakdown[2]["discount_cents"] == 100, (
        "Expected the threshold-crossing Plantain line to receive 100 cents, "
        f"got {breakdown[2]['discount_cents']} cents"
    )
    assert breakdown[3]["discount_cents"] == 200, (
        "Expected the subsequent Chapman line to receive 200 cents, "
        f"got {breakdown[3]['discount_cents']} cents"
    )


def test_apply_tiered_item_discounts_empty_order_zero_totals() -> None:
    # Arrange
    items: list[tuple[str, int, int]] = []

    # Act
    result = apply_tiered_item_discounts(items)

    # Assert
    assert result["subtotal_cents"] == 0, (
        f"Expected an empty order subtotal of 0 cents, got {result['subtotal_cents']} cents"
    )
    assert result["total_discount_cents"] == 0, (
        "Expected an empty order discount of 0 cents, got "
        f"{result['total_discount_cents']} cents"
    )
    assert result["net_total_cents"] == 0, (
        f"Expected an empty order net total of 0 cents, got {result['net_total_cents']} cents"
    )
    assert result["breakdown"] == [], (
        f"Expected an empty breakdown, got {result['breakdown']}"
    )
