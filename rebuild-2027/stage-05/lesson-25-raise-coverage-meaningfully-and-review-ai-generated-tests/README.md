# Lesson 25. Stage 5 Finale: Raise Coverage Meaningfully and Review AI-Generated Tests

**Stage 5: Testing with GitHub Copilot** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Use branch coverage to find genuinely untested branches, then strengthen the suite instead of chasing a percentage.
- Review AI-generated tests for weak assertions such as bare `assert result`, `assert len(...) > 0`, and mocks that never inspect the request payload.
- Show that 100% line coverage is not the goal: a covered line can still ship a wrong value if no assertion checks it.

## Folders & Resource
- `challenge/teamlunch/` — starter repo from the recorded Lesson 25 baseline (224 passing tests, 98.5% combined branch coverage).
- `solution/teamlunch/` — recorded solution with `tests/test_stage5_coverage_review.py` (10 tests, 234 passing tests, 100.0% combined statement and branch coverage, strict mypy clean across 15 source files).
- `resources/stage-5-cheat-sheet.pdf` — 1-page **Stage 5 Cheat Sheet** summarizing Lessons 21–25.

## Quick Verification
```bash
cd solution/teamlunch
python -m coverage run --branch --source=teamlunch -m pytest -W error::DeprecationWarning -q
python -m coverage report --show-missing --precision=1
mypy --disallow-untyped-defs teamlunch/
```
