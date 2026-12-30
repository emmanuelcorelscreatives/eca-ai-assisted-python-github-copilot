# Lesson 17. Extracting Functions and Removing Duplication with Copilot

Emmanuel Corels Academy

Stage 4: Refactoring, Editing and Maintaining Code Quality

Find genuinely duplicated business rules in TeamLunch and extract them into shared functions with GitHub Copilot Chat and Inline Chat, without changing behaviour. Starting from the Lesson 16 solution (**108 passing tests**), you run a read-only `#codebase` duplication audit, separate genuine duplication from accidental similarity, and extract four helpers:

- `require_available_item(item_id, menu=None)` in `teamlunch/menu.py`, reused by `calculate_order_total` and `build_order`
- `percent_of_cents(amount_cents, percent)` in `teamlunch/billing.py`, reused by `split_with_tip` and `apply_team_discount`
- `_iter_valid_row_totals(rows)` and `_highest_total_entry(totals)` in `teamlunch/legacy_reports.py`, reused by `calc_rpt`, `top_sp` and `weekly_summary`

The refactor touches five source files (**49 insertions, 46 deletions**) and **zero test files**. The same **108 tests** pass before and after, and the change is recorded as one focused refactor-only commit.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot)

- [Refactor Checklist (1-page PDF)](resources/refactor-checklist.pdf)
- [Challenge instructions](challenge/CHALLENGE.md)
- [Challenge: TeamLunch from Lesson 16 (108 tests passing)](challenge/teamlunch/)
- [Solution: Extracted helpers, 108 tests still passing, no test edits](solution/teamlunch/)
- [Step-by-step commands and explanations](../../../COMMANDS_AND_EXPLANATIONS.md#lesson-17--extracting-functions-and-removing-duplication-with-copilot)
