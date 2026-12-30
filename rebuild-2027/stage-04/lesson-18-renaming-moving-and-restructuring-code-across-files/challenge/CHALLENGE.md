# Lesson 18 Challenge — Renaming, Moving and Restructuring Code Across Files

Starting from `challenge/teamlunch/` (108 passing tests), clean up `teamlunch/legacy_reports.py` without breaking any existing import or modifying any test file.

## Goals

1. **Pre-flight safety gate:** Confirm `pytest -q` passes (**108 passed**) and `git status -s` is clean.
2. **Read-only Copilot Chat audit:** Ask Copilot Chat (`#codebase`) to inventory cryptic symbol and local-variable names in `teamlunch/legacy_reports.py` and propose a cycle-free three-file split without editing any files yet.
3. **Deterministic + Copilot semantic renames:**
   - Rename `_legacy_row_total_cents` to `compute_row_total_cents` (`F2` with Pylance or `Ctrl+F2` in-file).
   - Use Copilot Inline Chat (`Ctrl+I`) and Next Edit Suggestions (NES) to clarify cryptic locals (`d`, `tot`, `cnt`, `big`, `by_p`, `x`, `s`, `p`, `bp`, `bv`) and rename `calc_rpt` / `top_sp` / `fmt_r` to `calculate_report` / `top_spender` / `format_report`.
   - **Never** rename raw order dictionary keys (`'d'`, `'p'`, `'it'`, `'n'`).
4. **Split across three cycle-free modules:**
   - Create `teamlunch/reporting_core.py` (imports only `teamlunch.billing.apply_team_discount`) with `HIGH_VALUE_THRESHOLD_CENTS`, `compute_row_total_cents`, `iter_valid_row_totals`, `highest_total_entry`, and `calculate_report`.
   - Create `teamlunch/weekly_reports.py` (imports from `teamlunch.reporting_core` and `teamlunch.formatter`) with `weekly_summary`, `format_weekly_summary`, and `top_spenders`.
   - Slim `teamlunch/legacy_reports.py` into a backwards-compatible facade defining `top_spender` and `format_report`, re-exporting moved functions, and declaring `calc_rpt = calculate_report`, `top_sp = top_spender`, and `fmt_r = format_report` plus `__all__`.
5. **Verify & commit:**
   - `pytest -q` -> **108 passed**.
   - `git diff --name-only -- tests/` -> empty (0 test files modified).
   - Confirm `calc_rpt is calculate_report`, `top_sp is top_spender`, and `fmt_r is format_report`.
   - Commit only the structural refactor: `git commit -m "refactor: rename report symbols and split reporting modules"`.
