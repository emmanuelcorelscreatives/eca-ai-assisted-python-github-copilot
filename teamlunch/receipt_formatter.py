"""Stage 6 Lesson 29 receipt header and total formatting for TeamLunch."""

from datetime import datetime


def format_receipt_time(placed_at_utc: datetime) -> str:
    """Format an order timestamp for the kitchen receipt header."""
    if placed_at_utc.tzinfo is None:
        raise ValueError("placed_at_utc must be timezone-aware")
    local_dt = placed_at_utc.astimezone()
    return local_dt.strftime("%Y-%m-%d %H:%M")


def format_receipt_summary(order_id: str, total_usd: float) -> str:
    """Format the receipt total line."""
    return f"Order {order_id} | Total: ${total_usd:.2f}"
