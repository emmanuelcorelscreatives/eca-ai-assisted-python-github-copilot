"""Lunch delivery date scheduling helpers for TeamLunch (Stage 6 Lesson 28)."""

from datetime import date, datetime, timedelta, timezone


def _next_business_day(day: date) -> date:
    """Advance past Saturday (5) and Sunday (6) to Monday.

    Args:
        day: Candidate delivery date.

    Returns:
        The same date when it is Monday-Friday, otherwise the following Monday.

    Examples:
        >>> from datetime import date
        >>> _next_business_day(date(2027, 3, 13))
        datetime.date(2027, 3, 15)
        >>> _next_business_day(date(2027, 3, 9))
        datetime.date(2027, 3, 9)
    """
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

    Orders placed before the local cutoff on a weekday deliver that same
    local day. Orders placed at or after the cutoff deliver on the next
    business day (Monday-Friday). The local date is computed from the UTC
    timestamp plus utc_offset_hours, so an order just before midnight UTC
    uses the next local calendar day.

    Args:
        placed_at_utc: Timezone-aware UTC datetime when the order was placed.
        utc_offset_hours: Fixed kitchen offset from UTC in hours.
        cutoff_hour: Local hour of the same-day delivery cutoff.
        cutoff_minute: Local minute of the same-day delivery cutoff.

    Returns:
        Local delivery date, advanced to Monday when the candidate falls on a weekend.

    Raises:
        ValueError: If placed_at_utc has no timezone info.

    Examples:
        >>> from datetime import datetime, timezone
        >>> schedule_delivery_date(datetime(2027, 3, 9, 8, 30, tzinfo=timezone.utc))
        datetime.date(2027, 3, 9)
        >>> schedule_delivery_date(datetime(2027, 3, 12, 14, 0, tzinfo=timezone.utc))
        datetime.date(2027, 3, 15)
    """
    if placed_at_utc.tzinfo is None:
        raise ValueError("placed_at_utc must be timezone-aware")

    utc_dt = placed_at_utc.astimezone(timezone.utc)
    local_dt = utc_dt + timedelta(hours=utc_offset_hours)
    delivery = local_dt.date()

    if (local_dt.hour, local_dt.minute) >= (cutoff_hour, cutoff_minute):
        delivery += timedelta(days=1)

    return _next_business_day(delivery)


def delivery_fee_cents(order_count: int, distance_km: float) -> int:
    """Return total delivery fee in cents for a scheduled TeamLunch drop."""
    if order_count <= 0:
        raise ValueError("order_count must be positive")
    if distance_km < 0:
        raise ValueError("distance_km must be non-negative")
    base_cents = 350
    per_km_cents = int(distance_km * 120 + 0.5)
    return base_cents + per_km_cents
