# Stage 3 Finale Challenge — Understand and Extend `legacy_reports.py`

## Starting state
- `challenge/teamlunch/` starts from the Lesson 14 end state (**87 passing tests**) plus an undocumented legacy module: `teamlunch/legacy_reports.py`.
- `legacy_reports.py` works, but has cryptic names (`calc_rpt`, `top_sp`, `fmt_r`), short dict keys (`d`, `p`, `it`, `n`), duplicated math, magic numbers (`5`, `10`, `50`, `2500`, `100`), and zero docstrings.

## Your 4-step mission
1. **Read-only audit (Ask mode):** Open `teamlunch/legacy_reports.py` in VS Code with Copilot Chat set to **Ask** mode. Use `/explain` and `#codebase` to decode every function, key, and magic number, and identify which logic duplicates existing TeamLunch helpers (`billing.apply_team_discount`, `formatter.format_price`, `contracts.Order.total_cents`, `orders.summarize_orders`). Verify in the real files.
2. **Document in your own words:** Add a clear module docstring and function docstrings to `teamlunch/legacy_reports.py` without changing a single executable line or function signature.
3. **Characterization tests:** Create `tests/test_legacy_reports.py` with pytest characterization tests pinning empty input, skipped empty-item rows, no discount below 5 people, 10% half-up discount at 5+ people, post-discount `>= 2500` ($25.00) high-value threshold, whitespace-stripped person names, first-seen tie-breaking in `top_sp`, and exact `fmt_r` output.
4. **Safe extension:** Using the 4-part prompt formula (Goal, Context, Constraints, Expected Output), add `weekly_summary(rows)` (returning `order_count`, `total_cents`, `formatted_total`, `by_day`, `busiest_day`) and `format_weekly_summary(rows)` reusing `apply_team_discount` and `format_price` while keeping `calc_rpt`, `top_sp`, and `fmt_r` untouched. Add unit tests and verify all **103 tests** pass with `python -m pytest -v`.
