"""Lunch delivery date scheduling helpers for TeamLunch (Stage 6 Lesson 28)."""

from datetime import date, datetime, timedelta, timezone


def _next_business_day(day: date) -> date:
    """Advance past Saturday (5) and Sunday (6) to Monday."""
    while day.weekday() >= 5:
        day += timedelta(days=1)
    return day


def schedule_delivery_date(
    placed_at_utc: datetime,
    utc_offset_hours: int = 1,
    cutoff_hour: int = 10,
    cutoff_minute: int = 30,
) -> date:
    """Return the local lunch delivery date for an order timestamped in UTC.

    Orders placed before the local 10:30 cutoff on a weekday deliver that same
    local day. Orders placed at or after the cutoff deliver on the next
    business day (Monday-Friday).
    """
    if placed_at_utc.tzinfo is None:
        raise ValueError("placed_at_utc must be timezone-aware")

    utc_dt = placed_at_utc.astimezone(timezone.utc)
    local_dt = utc_dt + timedelta(hours=utc_offset_hours)
    delivery = local_dt.date()

    if (local_dt.hour, local_dt.minute) >= (cutoff_hour, cutoff_minute):
        delivery += timedelta(days=1)

    return _next_business_day(delivery)
