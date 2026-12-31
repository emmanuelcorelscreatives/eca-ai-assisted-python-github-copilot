# Lesson 28 Solution

The recorded solution is commit `7b2aa3f`: `fix(delivery): use local date for midnight-crossing orders (fixes #42)`.

Two regression tests were added to `tests/test_delivery_schedule.py` before the production fix:

- `test_issue_42_order_just_before_midnight_utc_uses_local_date` asserts that 23:30 UTC on Tuesday, 2027-03-09, with UTC+1, delivers on `2027-03-10`.
- `test_issue_42_friday_before_midnight_utc_rolls_to_monday` asserts that 23:30 UTC on Friday, 2027-03-12, delivers on Monday, `2027-03-15`.

On the starter, both tests fail red: `date(2027, 3, 9) != date(2027, 3, 10)` and `date(2027, 3, 12) != date(2027, 3, 15)`.

The fix in `schedule_delivery_date` inside `teamlunch/delivery_schedule.py` changes `delivery = utc_dt.date()` to `delivery = local_dt.date()`. Daytime orders are unchanged because the UTC date and the local date match. Orders placed after local midnight, but still on the previous UTC date, now start from the local calendar day.

Verification: targeted tests **5 passed**, full suite **245 passed**, `mypy --disallow-untyped-defs teamlunch/` clean across **18 source files**. Reverting only the production file makes both Issue #42 tests fail again; restoring the fix turns them green.
