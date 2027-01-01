# Issue #42: Orders placed just before midnight UTC get yesterday's delivery date

**Reported:** 2027-03-10  
**Module:** `teamlunch/delivery_schedule.py`  
**Severity:** High (wrong lunch delivery date sent to kitchen)

## Summary
A customer in Lagos (UTC+1) placed a lunch order at **23:30 UTC on Tuesday, 2027-03-09**, which is **00:30 local time on Wednesday, 2027-03-10** (well before the 10:30 AM cutoff).

- **Expected delivery date:** `2027-03-10` (Wednesday, same local business day)
- **Actual delivery date:** `2027-03-09` (Tuesday — already in the past!)

## Additional Edge Case
An order placed at **23:30 UTC on Friday, 2027-03-12** (00:30 Saturday local time) should roll forward to **Monday, 2027-03-15**, not return Friday `2027-03-12`.

## Acceptance Criteria
1. Write a failing regression test named after Issue #42 before touching production code.
2. Fix `schedule_delivery_date` so midnight-crossing UTC orders use the local date.
3. Verify full `pytest` suite, strict `mypy`, and a mutation check (reverting the fix makes the test fail again).
