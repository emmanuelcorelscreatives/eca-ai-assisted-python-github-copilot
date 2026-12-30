# Stage 4 Challenge — Extract Functions and Remove Duplication

## Starting state
- `challenge/teamlunch/` is the Lesson 16 solution (**108 passing tests**).
- Three business rules are written more than once:
  - The menu lookup plus unknown-item and sold-out checks appear in `orders.calculate_order_total` and `order_entry.build_order`.
  - The half-up percentage formula `(amount * percent + 50) // 100` appears in `billing.split_with_tip` and `billing.apply_team_discount`.
  - The valid-row filter and the first-seen strict-`>` maximum appear in `legacy_reports.calc_rpt`, `top_sp` and `weekly_summary`.

## Your mission
1. Copy the challenge folder outside this course repository, initialize a Git repository, and commit the baseline. Run `pytest -q` and confirm **108 passed**.
2. In Copilot Chat, ask for a read-only audit: "Do not edit any files yet. Audit #codebase in teamlunch/ for genuinely duplicated business logic worth extracting into shared functions, and note any accidental similarity we should leave alone." Decide which candidates are genuine shared rules. Leave `split_bill_even` and weighted splitting alone: they look related but use different algorithms.
3. Select the duplicated block in `orders.py`, press **Ctrl+I**, and ask Copilot Inline Chat to extract `require_available_item` into `menu.py`. Update both callers. Keep the exact `ValueError` messages.
4. Extract `percent_of_cents` in `billing.py` and call it from `split_with_tip` and `apply_team_discount`.
5. Extract `_iter_valid_row_totals` and `_highest_total_entry` in `legacy_reports.py`. Make `top_sp` reuse `calc_rpt` and `_highest_total_entry`. Keep the strict `>` tie-break so the first-seen key still wins.
6. Run `pytest -q` (**108 passed**) and `git diff --name-only -- tests/` (no output). Then commit with `git commit -am "refactor: extract shared lookup, rounding, and report helpers"`.
7. Compare your diff with `solution/teamlunch/` and explain why each extracted helper lives in the module it does.
