# Lesson 28 Challenge: Writing a Regression Test Before the Fix

Start in `teamlunch/`. Read `BUG_REPORT_ISSUE_42.md`. The three existing daytime tests in `tests/test_delivery_schedule.py` pass, but orders placed just before midnight UTC get yesterday's delivery date.

## Tasks
1. Run `pytest -v tests/test_delivery_schedule.py` and confirm 3 passed.
2. Reproduce Issue #42 with a one-line command. An order at 23:30 UTC on Tuesday, 2027-03-09, with `utc_offset_hours=1`, prints `2027-03-09` instead of `2027-03-10`.
3. Ask Copilot Chat to draft two pytest regression tests named after Issue #42, with exact date assertions for the Tuesday case (`2027-03-10`) and the Friday 23:30 UTC case (`2027-03-15`). Tell it not to edit production code.
4. Review the draft: it must fail for the right reason, assert exact dates, and use names that reference Issue #42. Add both tests, then run pytest and confirm they fail red with `AssertionError`.
5. Apply the minimal fix in `schedule_delivery_date`, confirm the targeted tests pass, then run the full suite and `mypy --disallow-untyped-defs teamlunch/`.
6. Mutation check: revert only `teamlunch/delivery_schedule.py`, confirm the Issue #42 tests fail again, restore the fix, and commit the tests and the fix together with `fixes #42` in the message.
