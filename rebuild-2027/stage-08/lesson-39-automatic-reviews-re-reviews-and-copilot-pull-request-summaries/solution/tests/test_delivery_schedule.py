import pytest
"""Stage 6 Lesson 28 delivery schedule tests for TeamLunch."""

from datetime import date, datetime, timezone

from teamlunch.delivery_schedule import schedule_delivery_date


def test_weekday_order_before_cutoff_delivers_same_day() -> None:
    # 08:30 UTC -> 09:30 local (UTC+1), before 10:30 cutoff
    placed = datetime(2027, 3, 9, 8, 30, tzinfo=timezone.utc)
    assert schedule_delivery_date(placed, utc_offset_hours=1) == date(2027, 3, 9)


def test_weekday_order_after_cutoff_delivers_next_business_day() -> None:
    # 11:00 UTC -> 12:00 local (UTC+1), after 10:30 cutoff
    placed = datetime(2027, 3, 9, 11, 0, tzinfo=timezone.utc)
    assert schedule_delivery_date(placed, utc_offset_hours=1) == date(2027, 3, 10)


def test_friday_afternoon_order_rolls_to_monday() -> None:
    # Friday 14:00 UTC -> Friday 15:00 local -> Monday 2027-03-15
    placed = datetime(2027, 3, 12, 14, 0, tzinfo=timezone.utc)
    assert schedule_delivery_date(placed, utc_offset_hours=1) == date(2027, 3, 15)


def test_issue_42_order_just_before_midnight_utc_uses_local_date() -> None:
    """Issue #42: 23:30 UTC Tuesday is 00:30 local Wednesday (UTC+1) -> same local day."""
    placed = datetime(2027, 3, 9, 23, 30, tzinfo=timezone.utc)
    assert schedule_delivery_date(placed, utc_offset_hours=1) == date(2027, 3, 10)


def test_issue_42_friday_before_midnight_utc_rolls_to_monday() -> None:
    """Issue #42 edge case: 23:30 UTC Friday is 00:30 local Saturday -> Monday."""
    placed = datetime(2027, 3, 12, 23, 30, tzinfo=timezone.utc)
    assert schedule_delivery_date(placed, utc_offset_hours=1) == date(2027, 3, 15)


from teamlunch.delivery_schedule import delivery_fee_cents


def test_delivery_fee_standard_order() -> None:
    assert delivery_fee_cents(order_count=4, distance_km=6) == 600


def test_delivery_fee_waived_for_large_team() -> None:
    assert delivery_fee_cents(order_count=10, distance_km=12) == 0


def test_delivery_fee_rejects_negative_distance() -> None:
    with pytest.raises(ValueError, match="distance_km"):
        delivery_fee_cents(order_count=4, distance_km=-2)
