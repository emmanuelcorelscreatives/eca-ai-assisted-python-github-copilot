"""Tests for TeamLunch bill-splitting helpers."""
import pytest
from teamlunch.billing import split_bill_even, split_with_tip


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


def test_split_with_tip():
    assert split_with_tip(2000, 2, tip_percent=15) == [1150, 1150]
    shares = split_with_tip(2500, 3, tip_percent=10)
    assert shares == [917, 917, 916]
    assert sum(shares) == 2750


def test_split_with_tip_rejects_negative_tip():
    with pytest.raises(ValueError, match="tip_percent"):
        split_with_tip(2000, 2, tip_percent=-5)
