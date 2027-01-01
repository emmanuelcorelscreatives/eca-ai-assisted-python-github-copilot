"""Checkout order-total helpers for TeamLunch (Stage 6 Lesson 26)."""

from typing import Any

from teamlunch.contracts import Order
from teamlunch.pricing_engine import calculate_order_pricing


def extract_pricing_items(order: Order) -> list[tuple[int, int]]:
    """Convert OrderLine entries into (quantity, unit_price_cents) pairs for pricing.

    Args:
        order: Validated TeamLunch Order instance.

    Returns:
        List of (quantity, unit_price_cents) tuples.

    Examples:
        >>> from teamlunch.contracts import Order, OrderLine
        >>> extract_pricing_items(Order("ORD-1", "Ada", (OrderLine("bowl", 2, 1250),)))
        [(2, 1250)]
    """
    return [(line.quantity, line.unit_price_cents) for line in order.lines]


def normalize_promo_code(promo: str | None) -> str | None:
    """Strip surrounding whitespace and uppercase non-empty promo codes.

    Args:
        promo: Raw promo code string or None.

    Returns:
        Uppercase promo code or None if blank.

    Examples:
        >>> normalize_promo_code("  save10  ")
        'SAVE10'
    """
    if promo is None:
        return None
    cleaned = promo.strip().upper()
    return cleaned or None


def build_checkout_summary(
    order_payload: dict[str, Any],
    headcount: int,
    tip_pct: int = 0,
    tax_pct: int = 0,
) -> dict[str, Any]:
    """Parse an order payload dict and compute its full TeamLunch pricing summary.

    Args:
        order_payload: Dict with order_id, person, lines, optional promo.
        headcount: Teammates splitting the total (>= 1).
        tip_pct: Optional whole-number tip percentage.
        tax_pct: Optional whole-number tax percentage.

    Returns:
        Pricing summary dict with totals and shares in integer cents.

    Raises:
        ValueError: If order_payload fails Order.from_dict validation.

    Examples:
        >>> p = {"order_id": "ORD-9", "person": "Ada", "lines": [{"item_id": "bowl", "quantity": 2, "unit_price_cents": 1500}]}
        >>> build_checkout_summary(p, headcount=2)["total_cents"]
        3000
    """
    order = Order.from_dict(order_payload)
    promo = normalize_promo_code(order_payload.get("promo"))
    items = extract_pricing_items(order)
    quote = calculate_order_pricing(
        items,
        headcount=headcount,
        promo=promo,
        tip_pct=tip_pct,
        tax_pct=tax_pct,
    )
    return {
        "order_id": order.order_id,
        "person": order.person,
        "subtotal_cents": quote.subtotal_cents,
        "discount_cents": quote.discount_cents,
        "tax_cents": quote.tax_cents,
        "tip_cents": quote.tip_cents,
        "total_cents": quote.total_cents,
        "shares_cents": list(quote.shares_cents),
    }

