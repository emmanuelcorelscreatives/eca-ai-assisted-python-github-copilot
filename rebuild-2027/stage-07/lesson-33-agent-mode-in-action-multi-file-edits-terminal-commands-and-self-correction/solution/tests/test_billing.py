"""Tests for TeamLunch bill-splitting helpers."""
import pytest

from teamlunch.billing import (
    apply_team_discount,
    split_bill_even,
    split_group_order,
    split_with_tip,
)


def test_split_bill_even_exact():
    assert split_bill_even(3000, 3) == [1000, 1000, 1000]


def test_split_bill_even_with_remainder():
    shares = split_bill_even(1000, 3)
    assert shares == [334, 333, 333]
    assert sum(shares) == 1000


def test_split_bill_even_rejects_invalid_inputs():
    with pytest.raises(ValueError, match="num_people"):
        split_bill_even(1000, 0)
    with pytest.raises(ValueError, match="total_cents"):
        split_bill_even(-50, 2)


def test_split_group_order_with_remainder():
    shares = split_group_order(1000, ["Ada", "Ben", "Cleo"])
    assert shares == [("Ada", 334), ("Ben", 333), ("Cleo", 333)]
    assert sum(share for _, share in shares) == 1000


def test_split_group_order_exact_and_zero_total():
    assert split_group_order(600, ["Ada", "Ben"]) == [("Ada", 300), ("Ben", 300)]
    assert split_group_order(0, ["Ada", "Ben"]) == [("Ada", 0), ("Ben", 0)]


@pytest.mark.parametrize("name", ["", " ", "\t\n"])
def test_split_group_order_rejects_blank_names(name):
    with pytest.raises(ValueError, match="name"):
        split_group_order(1000, ["Ada", name])


def test_split_group_order_rejects_duplicate_names():
    with pytest.raises(ValueError, match="name"):
        split_group_order(3, ["Ada", "Ben", "Ada"])


def test_split_group_order_rejects_invalid_inputs():
    with pytest.raises(ValueError, match="num_people"):
        split_group_order(1000, [])
    with pytest.raises(ValueError, match="total_cents"):
        split_group_order(-1, ["Ada"])


def test_split_with_tip():
    assert split_with_tip(2000, 2, tip_percent=15) == [1150, 1150]
    shares = split_with_tip(2500, 3, tip_percent=10)
    assert shares == [917, 917, 916]
    assert sum(shares) == 2750


def test_split_with_tip_rejects_negative_tip():
    with pytest.raises(ValueError, match="tip_percent"):
        split_with_tip(2000, 2, tip_percent=-5)


def test_apply_team_discount_qualifying_order():
    assert apply_team_discount(2000, 5) == 1800


def test_apply_team_discount_below_threshold():
    assert apply_team_discount(2000, 4) == 2000


def test_apply_team_discount_rounds_half_up():
    assert apply_team_discount(4155, 5, discount_percent=10) == 3739
    assert apply_team_discount(5, 5, discount_percent=10) == 4


def test_apply_team_discount_percentage_bounds():
    assert apply_team_discount(2000, 5, discount_percent=0) == 2000
    assert apply_team_discount(2000, 5, discount_percent=100) == 0


def test_apply_team_discount_rejects_invalid_inputs():
    with pytest.raises(ValueError, match="subtotal_cents"):
        apply_team_discount(-1, 5)
    with pytest.raises(ValueError, match="num_people"):
        apply_team_discount(2000, 0)
    with pytest.raises(ValueError, match="min_people"):
        apply_team_discount(2000, 5, min_people=0)
    with pytest.raises(ValueError, match="discount_percent"):
        apply_team_discount(2000, 4, discount_percent=-1)
    with pytest.raises(ValueError, match="discount_percent"):
        apply_team_discount(2000, 4, discount_percent=101)


def test_apply_team_discount_with_tip():
    discounted = apply_team_discount(4155, 5)
    shares = split_with_tip(discounted, 5, tip_percent=10)
    assert shares == [823, 823, 823, 822, 822]
    assert sum(shares) == 4113

def test_apply_team_discount_additional_edge_cases():
    assert apply_team_discount(1000, 3, min_people=3) == 900
    assert apply_team_discount(4, 5, discount_percent=10) == 4
    assert apply_team_discount(0, 5) == 0
