"""Unit tests for TeamLunch loyalty tier discounts."""

import pytest

from teamlunch.group_discounts import loyalty_tier_discount_cents


def test_small_team_gets_no_loyalty_discount() -> None:
    assert loyalty_tier_discount_cents(8_000, 4) == 0


def test_medium_team_gets_five_percent_discount() -> None:
    assert loyalty_tier_discount_cents(10_000, 6) == 500


def test_large_team_gets_fifteen_percent_discount() -> None:
    assert loyalty_tier_discount_cents(12_000, 12) == 1_800
