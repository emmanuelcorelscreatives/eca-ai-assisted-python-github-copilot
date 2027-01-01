"""Unit tests for TeamLunch loyalty tier discounts."""

import pytest

from teamlunch.group_discounts import loyalty_tier_discount_cents


def test_small_team_gets_no_loyalty_discount() -> None:
    assert loyalty_tier_discount_cents(8_000, 4) == 0


def test_medium_team_gets_five_percent_discount() -> None:
    assert loyalty_tier_discount_cents(10_000, 6) == 500


def test_large_team_gets_fifteen_percent_discount() -> None:
    assert loyalty_tier_discount_cents(12_000, 12) == 1_800

def test_ten_person_boundary_gets_fifteen_percent() -> None:
    assert loyalty_tier_discount_cents(10_000, 10) == 1_500
def test_discount_is_capped_at_twenty_five_dollars() -> None:
    assert loyalty_tier_discount_cents(30_000, 12) == 2_500
def test_half_up_rounding_matches_billing_convention() -> None:
    assert loyalty_tier_discount_cents(8_150, 12) == 1_223
def test_rejects_negative_subtotal_or_non_positive_team() -> None:
    with pytest.raises(ValueError):
        loyalty_tier_discount_cents(-100, 6)