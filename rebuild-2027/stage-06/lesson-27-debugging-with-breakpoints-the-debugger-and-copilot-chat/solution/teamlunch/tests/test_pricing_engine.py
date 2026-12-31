"""Tests locking TeamLunch pricing_engine behavior for the Stage 4 Finale."""
import re
import pytest
from teamlunch.pricing_engine import calc_order_prc, fmt_prc_quote


def test_calc_order_prc_basic_no_discount():
    q = calc_order_prc([(2, 1200), (1, 600)], headcount=3, tip_pct=10, tax_pct=8)
    assert q["sub"] == 3000
    assert q["disc"] == 0
    assert q["tax"] == 240
    assert q["tip"] == 300
    assert q["total"] == 3540
    assert q["shares"] == [1180, 1180, 1180]
    assert sum(q["shares"]) == q["total"]
    assert re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", q["ts"])


def test_calc_order_prc_team_discount_and_promo():
    q = calc_order_prc([(5, 1000)], headcount=5, promo="launch10", tip_pct=15, tax_pct=8)
    # sub=5000 -> team 10% = 500 -> after_td=4500 -> promo 10% = 450 -> net=4050
    # tax 8% of 4050 = 324; tip 15% of 4050 = 608 (half-up: 607.5 -> 608)
    assert q["sub"] == 5000
    assert q["disc"] == 950
    assert q["tax"] == 324
    assert q["tip"] == 608
    assert q["total"] == 4982
    assert q["shares"] == [997, 997, 996, 996, 996]
    assert sum(q["shares"]) == 4982


def test_calc_order_prc_blank_promo_ignored():
    q = calc_order_prc([(2, 1000)], headcount=2, promo="   ")
    assert q["disc"] == 0
    assert q["total"] == 2000


def test_calc_order_prc_half_up_rounding():
    # 55 cents * 10% = 5.5 -> 6 cents
    q = calc_order_prc([(1, 55)], headcount=5, tip_pct=10, tax_pct=10)
    # team disc = 6 -> net = 49 -> tax 10% = 5, tip 10% = 5 -> total = 59
    assert q["disc"] == 6
    assert q["tax"] == 5
    assert q["tip"] == 5
    assert q["total"] == 59
    assert sum(q["shares"]) == 59


def test_calc_order_prc_empty_items():
    q = calc_order_prc([], headcount=2, tip_pct=10, tax_pct=5)
    assert q["sub"] == 0
    assert q["total"] == 0
    assert q["shares"] == [0, 0]


def test_calc_order_prc_validation_errors():
    with pytest.raises(ValueError, match="headcount"):
        calc_order_prc([(1, 1000)], headcount=0)
    with pytest.raises(ValueError, match="tip_pct"):
        calc_order_prc([(1, 1000)], headcount=1, tip_pct=-1)
    with pytest.raises(ValueError, match="tax_pct"):
        calc_order_prc([(1, 1000)], headcount=1, tax_pct=-2)
    with pytest.raises(ValueError, match="non-negative"):
        calc_order_prc([(-1, 1000)], headcount=1)
    with pytest.raises(ValueError, match="unknown promo"):
        calc_order_prc([(1, 1000)], headcount=1, promo="BADCODE")


def test_fmt_prc_quote_lines():
    q = calc_order_prc([(2, 1000)], headcount=2, promo="TEAM5", tip_pct=10, tax_pct=5)
    text = fmt_prc_quote(q)
    assert "Subtotal: $20.00" in text
    assert "Discount: -$1.00" in text
    assert "Tax: $0.95" in text
    assert "Tip: $1.90" in text
    assert "Total: $21.85" in text
    assert "Per person (2): $10.93, $10.92" in text
