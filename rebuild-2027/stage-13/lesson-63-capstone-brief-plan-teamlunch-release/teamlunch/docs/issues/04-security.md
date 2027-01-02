# Run security and regression checks for TeamLunch 1.0

Type: Task

Milestone: TeamLunch 1.0

## Goal
Verify that the capstone features preserve existing TeamLunch behavior and do not expose order data.

## Acceptance criteria
- Run the full test suite with TZ=UTC python3 -m pytest -q.
- Review administrator access, CSV formula handling, and notification failures.
- Run secret scanning and code scanning and record the results.
- No unresolved high-severity finding remains.
