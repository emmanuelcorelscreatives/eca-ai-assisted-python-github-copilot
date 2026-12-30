# Lesson 15. Stage 3 Finale: Understand and Extend a Legacy Module Using Chat

Emmanuel Corels Academy

Stage 3: Copilot Chat: Context, Prompting and Understanding Code

Finish Stage 3 by taking on a realistic legacy Python reporting module (`teamlunch/legacy_reports.py`) with cryptic names (`calc_rpt`, `top_sp`, `fmt_r`), zero docstrings, duplicated discount and formatting math, and unexplained magic numbers (`5`, `10`, `50`, `2500`, `100`). Apply every Stage 3 skill in sequence: audit in read-only Ask mode with `/explain` and `#codebase`, document the module in your own words without altering runtime behavior, pin every edge case with 9 characterization tests in `tests/test_legacy_reports.py`, and safely add `weekly_summary(rows)` and `format_weekly_summary(rows)` using the 4-part prompt formula (Goal, Context, Constraints, Expected Output) — reusing `billing.apply_team_discount` and `formatter.format_price` while leaving all legacy functions untouched. Verify everything live with pytest (**103 passed**).

[Course repository](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot)

- [Stage 3 Cheat Sheet (1-page PDF)](resources/stage-3-cheat-sheet.pdf)
- [Challenge instructions](challenge/CHALLENGE.md)
- [Challenge: TeamLunch with undocumented legacy_reports.py (87 tests passing)](challenge/teamlunch/)
- [Solution: Documented legacy_reports.py + 9 characterization tests + weekly_summary extension (103 tests passing)](solution/teamlunch/)
