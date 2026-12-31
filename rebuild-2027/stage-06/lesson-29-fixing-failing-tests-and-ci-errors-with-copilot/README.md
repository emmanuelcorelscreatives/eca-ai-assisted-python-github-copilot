# Lesson 29. Fixing Failing Tests and CI Errors with Copilot

**Stage 6: Debugging, Fixing and Documenting Code** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Explain why a test can pass locally and fail in GitHub Actions: timezone and locale, a missing dependency, a Python-version difference in a matrix, or a test-order dependency.
- Push a feature branch, open the failing Actions run, and read the first real error instead of the final exit code.
- Reproduce the CI environment locally with `TZ=UTC pytest`.
- Paste the CI failure into Copilot Chat, collect root-cause hypotheses, and verify them against the code before editing.
- Fix the root cause instead of skipping the failing test.
- Decide whether a genuinely failing unit test means the production code is wrong or the test is outdated after an intentional spec change.
- Re-run pytest, strict mypy, and ruff locally, push, and confirm the GitHub Actions run is green.

## Folders & Resource
- `challenge/teamlunch/` — starter on branch `feat/lesson-29-receipt-ci` (commit `bc11f5d`). `format_receipt_time` calls `placed_at_utc.astimezone()` with no timezone, so the three receipt tests pass on a UTC+1 machine and fail on the `ubuntu-latest` runner, which uses UTC. The workflow `.github/workflows/ci.yml` runs pytest, strict mypy, and ruff.
- `solution/teamlunch/` — recorded solution (commit `6c87201`). `format_receipt_time` converts with an explicit `timezone(timedelta(hours=utc_offset_hours))`, and `format_receipt_summary` plus its test use the intentional `Total (USD):` label from `RECEIPT_SPEC_CHANGE.md`.
- `resources/ci-debugging-checklist.pdf` — 1-page printable **CI Debugging Checklist**.

## Quick Verification
```bash
cd solution/teamlunch
TZ=UTC pytest -v tests/test_receipt_formatter.py
TZ=UTC pytest -q
mypy --disallow-untyped-defs teamlunch/
ruff check --select F teamlunch/
```
