"""Unit tests for teamlunch.pricing_engine."""

from dataclasses import FrozenInstanceError
from datetime import datetime, timedelta, timezone

import pytest

from teamlunch.pricing_engine import (
    PricingQuote,
    calculate_order_pricing,
    compute_order_subtotal_cents,
    compute_promo_discount_cents,
    format_pricing_quote,
    validate_pricing_inputs,
)


@pytest.mark.parametrize(
    ("timestamp", "expected"),
    [
        (
            datetime(2027, 1, 2, 15, 30, 45, tzinfo=timezone(timedelta(hours=-5))),
            "2027-01-02T20:30:45Z",
        ),
        (
            datetime(2027, 6, 3, 13, 4, 5, tzinfo=timezone(timedelta(hours=1))),
            "2027-06-03T12:04:05Z",
        ),
    ],
)
def test_pricing_quote_as_dict_normalizes_timestamp_to_utc(timestamp, expected):
    quote = PricingQuote(
        subtotal_cents=2000,
        discount_cents=200,
        tax_cents=150,
        tip_cents=180,
        total_cents=2130,
        shares_cents=(1065, 1065),
        timestamp=timestamp,
    )

    assert quote.as_dict() == {
        "sub": 2000,
        "disc": 200,
        "tax": 150,
        "tip": 180,
        "total": 2130,
        "shares": [1065, 1065],
        "ts": expected,
    }


def test_pricing_quote_is_immutable():
    quote = PricingQuote(100, 0, 0, 0, 100, (50, 50), datetime.now(timezone.utc))

    with pytest.raises(FrozenInstanceError):
        quote.total_cents = 101


@pytest.mark.parametrize(
    ("items", "headcount", "promo", "tip_pct", "tax_pct"),
    [
        ([], 1, None, 0, 0),
        ([(0, 500), (3, 0)], 5, "team5", 10, 8),
        ([(2, 1200), (1, 600)], 3, "  ", 15, 7),
    ],
)
def test_validate_pricing_inputs_accepts_valid_inputs(items, headcount, promo, tip_pct, tax_pct):
    validate_pricing_inputs(items, headcount, promo, tip_pct, tax_pct)


@pytest.mark.parametrize(
    ("items", "headcount", "promo", "tip_pct", "tax_pct", "message"),
    [
        ([(1, 100)], 0, None, 0, 0, "headcount"),
        ([(1, 100)], 1, None, -1, 0, "tip_pct"),
        ([(1, 100)], 1, None, 0, -1, "tax_pct"),
        ([(-1, 100)], 1, None, 0, 0, "non-negative"),
        ([(1, -100)], 1, None, 0, 0, "non-negative"),
        ([(1, 100)], 1, "UNKNOWN", 0, 0, "unknown promo"),
    ],
)
def test_validate_pricing_inputs_rejects_invalid_inputs(
    items, headcount, promo, tip_pct, tax_pct, message
):
    with pytest.raises(ValueError, match=message):
        validate_pricing_inputs(items, headcount, promo, tip_pct, tax_pct)


def test_validate_pricing_inputs_accepts_promo_case_insensitively():
    validate_pricing_inputs([(1, 100)], 1, " launch10 ", 0, 0)


def test_compute_order_subtotal_cents_sums_quantities():
    assert compute_order_subtotal_cents([(2, 1200), (3, 450), (0, 999)]) == 3750
    assert compute_order_subtotal_cents([]) == 0


@pytest.mark.parametrize(
    ("subtotal", "promo", "expected"),
    [
        (1000, None, 0),
        (1000, "", 0),
        (1000, "   ", 0),
        (1000, "TEAM5", 50),
        (1000, "launch10", 100),
        (1000, " vIp15 ", 150),
        (55, "TEAM5", 3),
    ],
)
def test_compute_promo_discount_cents(subtotal, promo, expected):
    assert compute_promo_discount_cents(subtotal, promo) == expected


def test_calculate_order_pricing_without_discounts():
    quote = calculate_order_pricing(
        [(2, 1200), (1, 600)],
        headcount=3,
        tip_pct=10,
        tax_pct=8,
    )

    assert quote.subtotal_cents == 3000
    assert quote.discount_cents == 0
    assert quote.tax_cents == 240
    assert quote.tip_cents == 300
    assert quote.total_cents == 3540
    assert quote.shares_cents == (1180, 1180, 1180)
    assert isinstance(quote.timestamp, datetime)
    assert quote.timestamp.tzinfo == timezone.utc


def test_team_discount_boundary_requires_five_people():
    four_people = calculate_order_pricing([(1, 1000)], headcount=4)
    five_people = calculate_order_pricing([(1, 1000)], headcount=5)

    assert four_people.discount_cents == 0
    assert four_people.total_cents == 1000
    assert five_people.discount_cents == 100
    assert five_people.total_cents == 900


def test_calculate_order_pricing_applies_team_and_promo_discounts():
    quote = calculate_order_pricing(
        [(5, 1000)],
        headcount=5,
        promo="launch10",
        tip_pct=15,
        tax_pct=8,
    )

    assert quote.subtotal_cents == 5000
    assert quote.discount_cents == 950
    assert quote.tax_cents == 324
    assert quote.tip_cents == 608
    assert quote.total_cents == 4982
    assert quote.shares_cents == (997, 997, 996, 996, 996)
    assert sum(quote.shares_cents) == quote.total_cents


def test_calculate_order_pricing_stacks_team_then_vip15_discount():
    quote = calculate_order_pricing([(1, 1000)], headcount=5, promo="VIP15")

    # Hand calculation: $10.00 subtotal; team 10% gives 100 cents off,
    # leaving 900 cents; VIP15 then gives 135 cents off, leaving 765 cents.
    assert quote.subtotal_cents == 1000
    assert quote.discount_cents == 235
    assert quote.total_cents == 765
    assert quote.shares_cents == (153, 153, 153, 153, 153)


def test_calculate_order_pricing_rounds_half_up_and_handles_empty_items():
    quote = calculate_order_pricing([(1, 55)], headcount=5, tip_pct=10, tax_pct=10)
    empty = calculate_order_pricing([], headcount=2, tip_pct=10, tax_pct=5)

    assert (quote.discount_cents, quote.tax_cents, quote.tip_cents, quote.total_cents) == (
        6,
        5,
        5,
        59,
    )
    assert quote.shares_cents == (12, 12, 12, 12, 11)
    assert empty.subtotal_cents == 0
    assert empty.total_cents == 0
    assert empty.shares_cents == (0, 0)


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"headcount": 0}, "headcount"),
        ({"headcount": 1, "tip_pct": -1}, "tip_pct"),
        ({"headcount": 1, "tax_pct": -1}, "tax_pct"),
        ({"headcount": 1, "promo": "NOPE"}, "unknown promo"),
    ],
)
def test_calculate_order_pricing_validates_inputs(kwargs, message):
    with pytest.raises(ValueError, match=message):
        calculate_order_pricing([(1, 100)], **kwargs)


def test_format_pricing_quote_formats_pricing_quote():
    quote = PricingQuote(
        subtotal_cents=2000,
        discount_cents=100,
        tax_cents=95,
        tip_cents=190,
        total_cents=2185,
        shares_cents=(1093, 1092),
        timestamp=datetime.now(timezone.utc),
    )

    assert format_pricing_quote(quote) == (
        "Subtotal: $20.00\n"
        "Discount: -$1.00\n"
        "Tax: $0.95\n"
        "Tip: $1.90\n"
        "Total: $21.85\n"
        "Per person (2): $10.93, $10.92"
    )


def test_format_pricing_quote_formats_legacy_mapping():
    legacy = {
        "sub": 200,
        "disc": 20,
        "tax": 10,
        "tip": 15,
        "total": 205,
        "shares": [103, 102],
    }

    assert format_pricing_quote(legacy) == (
        "Subtotal: $2.00\n"
        "Discount: -$0.20\n"
        "Tax: $0.10\n"
        "Tip: $0.15\n"
        "Total: $2.05\n"
        "Per person (2): $1.03, $1.02"
    )
