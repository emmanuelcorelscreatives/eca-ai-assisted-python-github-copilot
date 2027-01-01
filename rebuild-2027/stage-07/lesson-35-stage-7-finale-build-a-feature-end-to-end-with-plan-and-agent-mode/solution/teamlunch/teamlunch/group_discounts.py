"""Tiered group-order discount helpers for TeamLunch (Stage 6 Lesson 27)."""

from typing import Any

TIER_THRESHOLD_CENTS = 5000
TIER_DISCOUNT_PCT = 10


def compute_line_discount_cents(line_subtotal: int, cumulative_subtotal: int) -> int:
    """Return 10% line discount once cumulative order spend reaches 5000 cents.

    Args:
        line_subtotal: Line item subtotal in integer cents.
        cumulative_subtotal: Running order subtotal in cents.

    Returns:
        Integer discount in cents (0 below 5000, 10% at or above).

    Examples:
        >>> compute_line_discount_cents(2000, 5000)
        200
    """
    if cumulative_subtotal >= TIER_THRESHOLD_CENTS:
        return (line_subtotal * TIER_DISCOUNT_PCT) // 100
    return 0


def apply_tiered_item_discounts(
    items: list[tuple[str, int, int]],
) -> dict[str, Any]:
    """Compute per-item tiered discounts across a group order.

    Once cumulative spend reaches TIER_THRESHOLD_CENTS (5000 cents), the item
    that crosses the threshold and every subsequent item receive 10% off.

    Args:
        items: List of (name, quantity, unit_cents) tuples in cents.

    Returns:
        Dict with subtotal_cents, total_discount_cents, net_total_cents, breakdown.

    Examples:
        >>> apply_tiered_item_discounts([("Bowl", 2, 1500), ("Wrap", 2, 1500)])["net_total_cents"]
        5700
    """
    running_subtotal = 0
    total_discount = 0
    breakdown: list[dict[str, int | str]] = []

    for idx, (name, quantity, unit_cents) in enumerate(items):
        line_subtotal = quantity * unit_cents
        running_subtotal += line_subtotal
        discount = compute_line_discount_cents(line_subtotal, running_subtotal)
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


def loyalty_tier_discount_cents(subtotal_cents: int, team_size: int) -> int:
    """Return the TeamLunch loyalty discount in cents for a group order."""
    if subtotal_cents < 0:
        raise ValueError("subtotal_cents must be non-negative")
    if team_size <= 0:
        raise ValueError("team_size must be positive")
    if team_size >= 10:
        return min((subtotal_cents * 15 + 50) // 100, 2_500)
    if team_size >= 5:
        return (subtotal_cents * 5 + 50) // 100
    return 0
