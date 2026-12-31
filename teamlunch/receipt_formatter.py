"""Stage 6 Lesson 29 receipt header and total formatting for TeamLunch."""

from datetime import datetime, timedelta, timezone


def format_receipt_time(placed_at_utc: datetime, utc_offset_hours: int = 1) -> str:
    """Format an order timestamp for the kitchen receipt header."""
    if placed_at_utc.tzinfo is None:
        raise ValueError("placed_at_utc must be timezone-aware")
    local_dt = placed_at_utc.astimezone(timezone(timedelta(hours=utc_offset_hours)))
    return local_dt.strftime("%Y-%m-%d %H:%M")


def format_receipt_summary(order_id: str, total_usd: float) -> str:
    """Format the receipt total line."""
    return f"Order {order_id} | Total (USD): ${total_usd:.2f}"
