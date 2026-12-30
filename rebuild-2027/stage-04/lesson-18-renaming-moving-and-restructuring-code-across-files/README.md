# Lesson 18. Renaming, Moving and Restructuring Code Across Files

**Stage 4: Refactoring, Editing and Maintaining Code Quality (Lesson 3 of 5)**

Continue TeamLunch from the Lesson 17 solution (108 passing tests). In this lesson you combine VS Code's deterministic renaming (`F2` / `Ctrl+F2`), Copilot Inline Chat (`Ctrl+I`), and Next Edit Suggestions (NES) to replace cryptic legacy names and split an overloaded reporting module into a cycle-free three-file hierarchy—while keeping every existing caller and all 108 tests green with zero test edits.

## What is in this folder

- `challenge/CHALLENGE.md` — step-by-step hands-on rename & module-split exercise
- `challenge/teamlunch/` — starter project (Lesson 17 solution, 108/108 tests passing)
- `solution/teamlunch/` — reference refactored solution (108/108 tests passing, 0 test files modified)
- `resources/safe-rename-move-checklist.pdf` — 1-page printable Safe Rename & Move Checklist

## Architecture after Lesson 18 (Zero Circular Imports)

```
billing.py & formatter.py
        |
        v
reporting_core.py   (HIGH_VALUE_THRESHOLD_CENTS, compute_row_total_cents,
        |            iter_valid_row_totals, highest_total_entry, calculate_report)
        v
weekly_reports.py   (weekly_summary, format_weekly_summary, top_spenders)
        |
        v
legacy_reports.py   (top_spender, format_report, re-exports,
                     backwards-compatible aliases: calc_rpt, top_sp, fmt_r)
```

## Quick start

```bash
cd challenge/teamlunch
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```
