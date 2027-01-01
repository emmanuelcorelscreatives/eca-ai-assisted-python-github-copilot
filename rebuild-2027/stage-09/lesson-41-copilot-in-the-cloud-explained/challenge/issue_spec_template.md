# Delegation Issue Spec Template (Lesson 41 Challenge)

Use this template when assigning a GitHub issue to **Copilot in the Cloud** (`Assign to Coding Agent` in VS Code or assigning `Copilot` on GitHub.com).

```markdown
## Goal
Add a pure-Python helper `format_weekly_csv_row(order_id: str, diner_name: str, total_cents: int) -> str` to `teamlunch/receipt_formatter.py`.

## Target Files
- `teamlunch/receipt_formatter.py`
- `tests/test_receipt_formatter.py`

## Acceptance Criteria
1. Return a single RFC-4180 CSV row without a trailing newline using Python's standard `csv` module and `io.StringIO`.
2. Format `total_cents` using exact integer arithmetic (`total_cents // 100` and `total_cents % 100:02d`) with no floating-point rounding.
3. Raise `ValueError("total_cents must be non-negative")` if `total_cents < 0`.
4. Add unit tests covering normal amounts, zero cents (`0 -> 0.00`), CSV escaping (commas, quotes, newlines in `diner_name`), and negative `total_cents`.

## Out of Scope
- Do not modify existing `format_receipt_time` or `format_receipt_summary` signatures.
- Do not add third-party dependencies.
```
