"""Unit tests for scoped order-total helper behavior."""

import pytest

from teamlunch.contracts import Order, OrderLine
from teamlunch.order_totals import extract_pricing_items, normalize_promo_code


@pytest.fixture
def multi_line_order() -> Order:
    return Order(
        "TL-4701",
        "Ada",
        (
            OrderLine("jollof", 2, 1250),
            OrderLine("suya", 1, 1500),
            OrderLine("plantain", 3, 600),
        ),
    )


@pytest.mark.parametrize(
    ("promo", "expected"),
    [
        ("  save10  ", "SAVE10"),
        ("   ", None),
        ("", None),
        (None, None),
    ],
    ids=[
        "surrounding-whitespace-and-case",
        "whitespace-only",
        "empty-string",
        "none",
    ],
)
def test_normalize_promo_code_input_expected(
    promo: str | None, expected: str | None
) -> None:
    result = normalize_promo_code(promo)

    assert result == expected, "Promo code normalization should strip, uppercase, and blank to None"


def test_extract_pricing_items_multiline_order_preserves_lines(
    multi_line_order: Order,
) -> None:
    result = extract_pricing_items(multi_line_order)

    assert result == [
        (2, 1250),
        (1, 1500),
        (3, 600),
    ], "Every order line should become a quantity and unit-price pair in order"
