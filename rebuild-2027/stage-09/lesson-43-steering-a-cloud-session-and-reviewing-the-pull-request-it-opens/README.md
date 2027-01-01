# Lesson 43 — Steering a Cloud Session and Reviewing the Pull Request It Opens

**Stage 9: Copilot in the Cloud — Delegating Issues to Pull Requests**

This lesson follows Lesson 42. It uses the same draft pull request, #11, `Add weekly lunch orders CSV export`, and shows how to follow the Cloud Session, steer Copilot with a follow-up instruction, and review the pull request it updates.

## What You Will Learn

1. Read a live Cloud Session log: steps, targeted tests, the full suite, and CodeQL.
2. Steer a running or finished cloud session with a follow-up instruction without discarding commits already on the branch.
3. Review the updated draft pull request, including Verified commits and workflows that stay paused until a maintainer approves them.
4. Request a focused change with an `@copilot` comment.
5. Check out the branch and verify the diff, tests, and types locally before merge.

## Live Demo Trace

- **Copilot Draft Pull Request:** #11 — `Add weekly lunch orders CSV export`
- **Copilot Branch:** `copilot/feat-teamlunch-add-weekly-csv-export-module`
- **Steering prompt:** add an optional keyword-only `include_total_row: bool = False` to `export_weekly_orders_csv`, append a `TOTAL` row only when valid day totals exist, omit it on empty input, add unit tests, and touch only `weekly_csv_export.py` and `test_weekly_csv_export.py`.
- **Cloud Session after steering:** completed 9 steps in 3 minutes 6 seconds. Copilot reported focused tests 5 passed, CodeQL no alerts, and changes committed as `53c9b30`.
- **Steered commit:** `53c9b30` — `Add optional weekly CSV total row` (Verified).
- **Review comment posted on the pull request:** `@copilot Nice scoped diff for include_total_row. Please add a one-line docstring on export_weekly_orders_csv noting that include_total_row=True appends a TOTAL row only when valid day totals exist.`
- **Local verification at `53c9b30`:**
  - `git diff --stat origin/main...HEAD` → 2 files changed, 89 insertions
  - focused pytest on `tests/test_weekly_csv_export.py` → **5 passed**
  - full suite → **265 passed**
  - `mypy --disallow-untyped-defs teamlunch/weekly_csv_export.py` → **Success: no issues found in 1 source file**

The draft pull request was not merged, and workflows awaiting approval were not approved.

## Lesson Files

- `templates/pr-review-checklist.md` — reusable checklist for session review, pull request review, and local verification.
- `resources/copilot-pr-review-checklist.pdf` — one-page printable copy of the checklist.
- `challenge/teamlunch` — TeamLunch with the Lesson 42 CSV export, before the steering change.
- `solution/teamlunch` — the steered pull request at `53c9b30`, with `include_total_row` and its tests.

## Challenge

1. Start from `challenge/teamlunch`, which already has `export_weekly_orders_csv`.
2. In the Cloud Session for the draft pull request, send a follow-up that adds optional `include_total_row` without changing unrelated files.
3. Read Copilot's session response and confirm the new commit is Verified.
4. Review the diff against `templates/pr-review-checklist.md`.
5. Compare your result with `solution/teamlunch`.

## Verify the Solution

```bash
cd solution/teamlunch
python -m pytest -q tests/test_weekly_csv_export.py
python -m pytest -q
python -m mypy --disallow-untyped-defs teamlunch/weekly_csv_export.py
```
