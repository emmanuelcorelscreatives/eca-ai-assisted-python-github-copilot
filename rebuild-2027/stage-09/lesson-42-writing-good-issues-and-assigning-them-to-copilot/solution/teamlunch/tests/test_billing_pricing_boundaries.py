"""Parameterized boundary and exception tests for billing and pricing."""

import pytest

from teamlunch.billing import (
    apply_team_discount,
    percent_of_cents,
    split_bill_even,
    split_with_tip,
)
from teamlunch.pricing_engine import calculate_order_pricing, validate_pricing_inputs


@pytest.mark.parametrize(
    ("amount_cents", "percent", "expected"),
    [
        (0, 10, 0),
        (55, 10, 6),
        (100, 0, 0),
        (100, 100, 100),
        (49, 1, 0),
        (50, 1, 1),
        (5, 10, 1),
        (25, 10, 3),
    ],
)
def test_percent_of_cents_boundaries_and_rounding(amount_cents, percent, expected):
    assert percent_of_cents(amount_cents, percent) == expected


@pytest.mark.parametrize(
    ("total_cents", "num_people", "expected"),
    [
        (0, 1, [0]),
        (0, 3, [0, 0, 0]),
        (1000, 3, [334, 333, 333]),
        (55, 5, [11, 11, 11, 11, 11]),
        (2, 5, [1, 1, 0, 0, 0]),
    ],
)
def test_split_bill_even_boundaries_and_rounding(total_cents, num_people, expected):
    assert split_bill_even(total_cents, num_people) == expected


@pytest.mark.parametrize(
    ("total_cents", "num_people", "message"),
    [
        (-1, 2, "total_cents"),
        (100, 0, "num_people"),
        (100, -1, "num_people"),
        (-10, 0, "total_cents"),
    ],
)
def test_split_bill_even_rejects_negative_boundaries(total_cents, num_people, message):
    patterns = {
        "total_cents": r"^total_cents must be non-negative$",
        "num_people": r"^num_people must be at least 1$",
    }
    with pytest.raises(ValueError, match=patterns[message]):
        split_bill_even(total_cents, num_people)


@pytest.mark.parametrize(
    ("total_cents", "num_people", "tip_percent", "expected"),
    [
        (0, 3, 0, [0, 0, 0]),
        (55, 5, 10, [13, 12, 12, 12, 12]),
        (100, 3, 0, [34, 33, 33]),
        (0, 3, 15, [0, 0, 0]),
    ],
)
def test_split_with_tip_boundaries_and_rounding(
    total_cents, num_people, tip_percent, expected
):
    assert split_with_tip(total_cents, num_people, tip_percent) == expected


@pytest.mark.parametrize("tip_percent", [-1, -100])
def test_split_with_tip_rejects_negative_tip(tip_percent):
    with pytest.raises(ValueError, match=r"^tip_percent must be non-negative$"):
        split_with_tip(100, 2, tip_percent)


@pytest.mark.parametrize(
    ("total_cents", "num_people", "tip_percent", "message"),
    [
        (-1, 2, 0, r"^total_cents must be non-negative$"),
        (100, 0, 10, r"^num_people must be at least 1$"),
        (100, -1, 10, r"^num_people must be at least 1$"),
    ],
)
def test_split_with_tip_propagates_negative_and_zero_boundaries(
    total_cents, num_people, tip_percent, message
):
    with pytest.raises(ValueError, match=message):
        split_with_tip(total_cents, num_people, tip_percent)


@pytest.mark.parametrize(
    (
        "subtotal_cents",
        "num_people",
        "discount_percent",
        "min_people",
        "expected",
    ),
    [
        (0, 5, 10, 5, 0),
        (1000, 4, 10, 5, 1000),
        (4155, 5, 10, 5, 3739),
        (5, 5, 10, 5, 4),
        (2000, 5, 0, 5, 2000),
        (2000, 5, 100, 5, 0),
    ],
)
def test_apply_team_discount_boundaries_and_rounding(
    subtotal_cents,
    num_people,
    discount_percent,
    min_people,
    expected,
):
    assert (
        apply_team_discount(
            subtotal_cents,
            num_people,
            discount_percent=discount_percent,
            min_people=min_people,
        )
        == expected
    )


@pytest.mark.parametrize(
    ("subtotal_cents", "num_people", "discount_percent", "min_people", "message"),
    [
        (-1, 5, 10, 5, "subtotal_cents"),
        (1000, 0, 10, 5, "num_people"),
        (1000, 5, 10, 0, "min_people"),
        (1000, 5, -1, 5, "discount_percent"),
        (1000, 5, 101, 5, "discount_percent"),
    ],
)
def test_apply_team_discount_rejects_invalid_boundaries(
    subtotal_cents,
    num_people,
    discount_percent,
    min_people,
    message,
):
    patterns = {
        "subtotal_cents": r"^subtotal_cents must be non-negative$",
        "num_people": r"^num_people must be at least 1$",
        "min_people": r"^min_people must be at least 1$",
        "discount_percent": r"^discount_percent must be between 0 and 100$",
    }
    with pytest.raises(ValueError, match=patterns[message]):
        apply_team_discount(
            subtotal_cents,
            num_people,
            discount_percent=discount_percent,
            min_people=min_people,
        )


@pytest.mark.parametrize(
    ("items", "headcount", "promo", "tip_pct", "tax_pct"),
    [
        ([], 1, None, 0, 0),
        ([(0, 500), (3, 0)], 5, "TEAM5", 0, 0),
        ([(1, 55)], 5, "  ", 10, 10),
    ],
)
def test_validate_pricing_inputs_accepts_zero_and_rounding_boundaries(
    items, headcount, promo, tip_pct, tax_pct
):
    validate_pricing_inputs(items, headcount, promo, tip_pct, tax_pct)


@pytest.mark.parametrize(
    ("items", "headcount", "promo", "tip_pct", "tax_pct", "message"),
    [
        ([(1, 100)], 0, None, 0, 0, r"^headcount must be at least 1$"),
        ([(1, 100)], -2, None, 0, 0, r"^headcount must be at least 1$"),
        ([(1, 100)], 1, None, -1, 0, r"^tip_pct must be non-negative$"),
        ([(1, 100)], 1, None, 0, -1, r"^tax_pct must be non-negative$"),
        ([(-1, 100)], 1, None, 0, 0, r"^item quantity and unit_cents must be non-negative$"),
        ([(1, -100)], 1, None, 0, 0, r"^item quantity and unit_cents must be non-negative$"),
        ([(2, 500), (1, -1)], 1, None, 0, 0, r"^item quantity and unit_cents must be non-negative$"),
        ([(2, 500), (-1, 500)], 1, None, 0, 0, r"^item quantity and unit_cents must be non-negative$"),
        ([(1, 100)], 1, "UNKNOWN", 0, 0, r"^unknown promo code: UNKNOWN$"),
    ],
)
def test_validate_pricing_inputs_rejects_negative_and_invalid_boundaries(
    items, headcount, promo, tip_pct, tax_pct, message
):
    with pytest.raises(ValueError, match=message):
        validate_pricing_inputs(items, headcount, promo, tip_pct, tax_pct)


@pytest.mark.parametrize(
    (
        "items",
        "headcount",
        "promo",
        "tip_pct",
        "tax_pct",
        "expected_subtotal",
        "expected_discount",
        "expected_tax",
        "expected_tip",
        "expected_total",
        "expected_shares",
    ),
    [
        ([], 2, None, 10, 5, 0, 0, 0, 0, 0, (0, 0)),
        ([(1, 55)], 5, None, 10, 10, 55, 6, 5, 5, 59, (12, 12, 12, 12, 11)),
        ([(1, 1000)], 4, None, 0, 0, 1000, 0, 0, 0, 1000, (250, 250, 250, 250)),
        ([(1, 1000)], 5, "TEAM5", 0, 0, 1000, 145, 0, 0, 855, (171, 171, 171, 171, 171)),
        ([(1, 1000)], 4, "   ", 0, 0, 1000, 0, 0, 0, 1000, (250, 250, 250, 250)),
    ],
)
def test_calculate_order_pricing_zero_team_promo_and_rounding_boundaries(
    items,
    headcount,
    promo,
    tip_pct,
    tax_pct,
    expected_subtotal,
    expected_discount,
    expected_tax,
    expected_tip,
    expected_total,
    expected_shares,
):
    quote = calculate_order_pricing(
        items,
        headcount=headcount,
        promo=promo,
        tip_pct=tip_pct,
        tax_pct=tax_pct,
    )

    assert quote.subtotal_cents == expected_subtotal
    assert quote.discount_cents == expected_discount
    assert quote.tax_cents == expected_tax
    assert quote.tip_cents == expected_tip
    assert quote.total_cents == expected_total
    assert quote.shares_cents == expected_shares


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"headcount": 0}, r"^headcount must be at least 1$"),
        ({"headcount": -2}, r"^headcount must be at least 1$"),
        ({"headcount": 1, "tip_pct": -1}, r"^tip_pct must be non-negative$"),
        ({"headcount": 1, "tax_pct": -1}, r"^tax_pct must be non-negative$"),
        ({"headcount": 1, "promo": "BADCODE"}, r"^unknown promo code: BADCODE$"),
    ],
)
def test_calculate_order_pricing_rejects_invalid_boundaries(kwargs, message):
    with pytest.raises(ValueError, match=message):
        calculate_order_pricing([(1, 100)], **kwargs)
