# Lesson 28. Writing a Regression Test Before the Fix

**Stage 6: Debugging, Fixing and Documenting Code** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Turn a GitHub-issue-style bug report into a minimal reproduction before changing production code.
- Explain why the failing regression test comes first: it reproduces the bug, proves the fix, and stops the bug from coming back.
- Ask Copilot Chat to draft regression tests, then review them critically: they must fail for the right reason, use exact date assertions, and be named after the bug.
- Watch the new tests fail red with a readable `AssertionError`, apply the one-line fix, and watch them turn green.
- Verify the targeted tests, the full pytest suite, and strict mypy, then run one mutation check that reverting the fix makes the regression tests fail again.
- Commit the regression tests and the fix together with a message that references Issue #42.

## Folders & Resource
- `challenge/teamlunch/` — starter repo with Issue #42 in `teamlunch/delivery_schedule.py` and the bug ticket `BUG_REPORT_ISSUE_42.md` (3 targeted tests passed, 243 suite passed; the midnight repro prints `2027-03-09`).
- `solution/teamlunch/` — recorded solution that adds two Issue #42 regression tests and changes `delivery = utc_dt.date()` to `delivery = local_dt.date()` (commit `7b2aa3f`; 5 targeted passed; 245 suite passed; strict `mypy` clean across 18 source files).
- `resources/regression-test-recipe.pdf` — 1-page printable **Regression Test Recipe** (bug report → repro → failing test → fix → guard).

## Quick Verification
```bash
cd solution/teamlunch
pytest -v tests/test_delivery_schedule.py
pytest -q
mypy --disallow-untyped-defs teamlunch/
```
