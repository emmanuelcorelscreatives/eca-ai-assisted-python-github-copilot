"""Tiered group-order discount helpers for TeamLunch (Stage 6 Lesson 27)."""

from typing import Any

TIER_THRESHOLD_CENTS = 5000
TIER_DISCOUNT_PCT = 10


def compute_line_discount_cents(line_subtotal: int, cumulative_subtotal: int) -> int:
    """Return 10% line discount once cumulative order spend reaches 5000 cents."""
    if cumulative_subtotal >= TIER_THRESHOLD_CENTS:
        return (line_subtotal * TIER_DISCOUNT_PCT) // 100
    return 0


def apply_tiered_item_discounts(
    items: list[tuple[str, int, int]],
) -> dict[str, Any]:
    """Compute per-item tiered discounts across a group order.

    Once cumulative spend reaches TIER_THRESHOLD_CENTS (5000 cents), the item
    that crosses the threshold and every subsequent item receive 10% off.
    """
    running_subtotal = 0
    total_discount = 0
    breakdown: list[dict[str, int | str]] = []

    for idx, (name, quantity, unit_cents) in enumerate(items):
        line_subtotal = quantity * unit_cents
        discount = compute_line_discount_cents(line_subtotal, running_subtotal)
        running_subtotal += line_subtotal
        total_discount += discount
        breakdown.append(
            {
                "index": idx,
                "item": name,
                "line_subtotal_cents": line_subtotal,
                "discount_cents": discount,
            }
        )

    return {
        "subtotal_cents": running_subtotal,
        "total_discount_cents": total_discount,
        "net_total_cents": running_subtotal - total_discount,
        "breakdown": breakdown,
    }
