"""Stage 6 Lesson 29 receipt header and total formatting for TeamLunch."""

from datetime import date, datetime, timedelta, timezone


def format_receipt_time(placed_at_utc: datetime, utc_offset_hours: int = 1) -> str:
    """Format an order timestamp for the kitchen receipt header.

    Args:
        placed_at_utc: Timezone-aware UTC datetime when placed.
        utc_offset_hours: Fixed kitchen offset from UTC in hours.

    Returns:
        Formatted timestamp string in YYYY-MM-DD HH:MM format.

    Raises:
        ValueError: If placed_at_utc has no timezone info.

    Examples:
        >>> from datetime import datetime, timezone
        >>> dt = datetime(2027, 3, 9, 23, 30, tzinfo=timezone.utc)
        >>> format_receipt_time(dt)
        '2027-03-10 00:30'
    """
    if placed_at_utc.tzinfo is None:
        raise ValueError("placed_at_utc must be timezone-aware")
    local_dt = placed_at_utc.astimezone(timezone(timedelta(hours=utc_offset_hours)))
    return local_dt.strftime("%Y-%m-%d %H:%M")


def format_receipt_summary(order_id: str, total_usd: float) -> str:
    """Format the receipt total line.

    Args:
        order_id: Unique TeamLunch order identifier.
        total_usd: Order total in US dollars.

    Returns:
        Formatted summary string with explicit USD label.

    Examples:
        >>> format_receipt_summary("ORD-104", 18.5)
        'Order ORD-104 | Total (USD): $18.50'
    """
    return f"Order {order_id} | Total (USD): ${total_usd:.2f}"


def format_kitchen_note(order_id: str, delivery_date: date) -> str:
    """Format a kitchen note with the order ID and delivery date.

    Args:
        order_id: Unique TeamLunch order identifier.
        delivery_date: Scheduled delivery date.

    Returns:
        Formatted kitchen note string.

    Examples:
        >>> from datetime import date
        >>> format_kitchen_note("ORD-104", date(2027, 3, 10))
        'Kitchen: ORD-104 | Delivery: 2027-03-10'
    """
    return f"Kitchen: {order_id} | Delivery: {delivery_date.isoformat()}"
