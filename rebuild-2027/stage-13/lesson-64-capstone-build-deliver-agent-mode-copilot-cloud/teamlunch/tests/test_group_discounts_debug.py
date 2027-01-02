"""Stage 6 Lesson 27 tests for TeamLunch tiered group discounts."""

from teamlunch.group_discounts import apply_tiered_item_discounts


def test_tiered_discount_applies_on_threshold_crossing_item() -> None:
    items = [
        ("jollof", 2, 1500),    # 3000 -> cumulative 3000 (below 5000, disc 0)
        ("suya", 1, 1500),      # 1500 -> cumulative 4500 (below 5000, disc 0)
        ("plantain", 2, 500),   # 1000 -> cumulative 5500 (crosses 5000, disc 100)
        ("chapman", 2, 1000),   # 2000 -> cumulative 7500 (above 5000, disc 200)
    ]
    result = apply_tiered_item_discounts(items)
    assert result["subtotal_cents"] == 7500
    assert result["total_discount_cents"] == 300
    assert result["net_total_cents"] == 7200
    assert result["breakdown"][2]["discount_cents"] == 100


def test_tiered_discount_applies_when_order_hits_exact_threshold() -> None:
    items = [
        ("rice", 2, 1500),      # 3000 -> cumulative 3000 (disc 0)
        ("chicken", 2, 1000),   # 2000 -> cumulative 5000 (exact threshold, disc 200)
    ]
    result = apply_tiered_item_discounts(items)
    assert result["subtotal_cents"] == 5000
    assert result["total_discount_cents"] == 200
    assert result["net_total_cents"] == 4800


def test_tiered_discount_is_zero_below_threshold() -> None:
    items = [
        ("jollof", 1, 1500),
        ("chapman", 2, 1000),
    ]
    result = apply_tiered_item_discounts(items)
    assert result["subtotal_cents"] == 3500
    assert result["total_discount_cents"] == 0
    assert result["net_total_cents"] == 3500
