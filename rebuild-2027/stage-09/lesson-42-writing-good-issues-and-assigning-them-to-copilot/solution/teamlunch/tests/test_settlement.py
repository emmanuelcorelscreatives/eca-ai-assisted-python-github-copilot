"""Tests for TeamLunch weighted bill splitting."""
import pytest
from teamlunch.settlement import split_by_weights


def test_split_by_weights_proportional():
    assert split_by_weights(1000, [1, 1, 2]) == [250, 250, 500]


def test_split_by_weights_largest_remainder():
    shares = split_by_weights(10, [1, 2])
    assert shares == [3, 7]
    assert sum(shares) == 10


def test_split_by_weights_tie_goes_to_earlier_person():
    shares = split_by_weights(100, [1, 1, 1])
    assert shares == [34, 33, 33]
    assert sum(shares) == 100


def test_split_by_weights_zero_total():
    assert split_by_weights(0, [2, 3]) == [0, 0]


def test_split_by_weights_rejects_invalid_inputs():
    with pytest.raises(ValueError, match="total_cents"):
        split_by_weights(-1, [1, 2])
    with pytest.raises(ValueError, match="empty"):
        split_by_weights(100, [])
    with pytest.raises(ValueError, match="positive"):
        split_by_weights(100, [1, 0])
