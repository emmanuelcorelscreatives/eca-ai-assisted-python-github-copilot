# Lesson 42 — Writing Good Issues and Assigning Them to Copilot

**Stage 9: Copilot in the Cloud — Delegating Issues to Pull Requests**

This lesson shows how to write a GitHub issue that Copilot in the cloud can implement, and how to assign that issue to Copilot. It follows Lesson 41 and uses a separate feature: a weekly lunch orders CSV export.

## What You Will Learn

1. Treat the issue you assign to Copilot as a prompt.
2. Write four blocks: the problem, the target files, testable acceptance criteria, and non-goals plus verification commands.
3. Choose bounded tasks for the cloud agent, and keep ambiguous, security-sensitive, or learning tasks for yourself.
4. Assign a real issue to Copilot from VS Code, audit the draft pull request against the criteria, and verify the branch locally before merge.

## Live Demo Trace

- **GitHub Issue:** [#10 — feat(teamlunch): add weekly_csv_export module for weekly lunch orders CSV (Lesson 42)](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot/issues/10)
- **Copilot Draft Pull Request:** [#11 — Add weekly lunch orders CSV export](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot/pull/11)
- **Copilot Branch:** `copilot/feat-teamlunch-add-weekly-csv-export-module`
- **Verified Commits:**
  - `82693a5` — `Initial plan`
  - `618063a` — `Add weekly orders CSV export`
- **Cloud session:** finished in 18 steps; 5 targeted tests passed; full suite 265 passed; zero CodeQL alerts; 2 files changed.
- **Local verification on the checked-out branch:**
  - `git diff --stat origin/main` → 2 files changed, 72 insertions, 0 deletions
  - focused pytest on `tests/test_weekly_csv_export.py` → **5 passed in 0.03s**
  - full suite → **265 passed in 0.58s**
  - `mypy --disallow-untyped-defs teamlunch/weekly_csv_export.py` → **Success: no issues found in 1 source file**

The draft pull request was not merged, and workflows were not approved.

## Lesson Files

- `templates/copilot-task.md` — reusable issue template with Problem / Goal, Target Files, Acceptance Criteria, and Non-Goals & Verification.
- `resources/copilot-issue-template.pdf` — one-page printable copy of the same template.
- `challenge/teamlunch` — TeamLunch starter without the CSV export module. Write the issue, then compare your result with the solution.
- `solution/teamlunch` — Copilot's implementation from draft pull request #11: `teamlunch/weekly_csv_export.py` and `tests/test_weekly_csv_export.py`.

## Challenge

1. Copy `templates/copilot-task.md` into your repository as `.github/ISSUE_TEMPLATE/copilot-task.md`.
2. Write an issue that asks Copilot to add `export_weekly_orders_csv` for weekly lunch orders.
3. Name the target files, reuse `weekly_summary` and `format_price`, and state acceptance criteria for the CSV header, newline endings, empty input, and unit tests.
4. Add non-goals: do not modify existing TeamLunch modules or existing tests.
5. Assign the issue to Copilot only if you intend to open a real cloud session. Review the draft pull request against every criterion before merge.

## Verify the Solution

```bash
cd solution/teamlunch
python -m pytest -q tests/test_weekly_csv_export.py
python -m pytest -q
python -m mypy --disallow-untyped-defs teamlunch/weekly_csv_export.py
```
