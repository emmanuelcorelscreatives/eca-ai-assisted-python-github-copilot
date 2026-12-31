# Lesson 29 Solution: Fixing Failing Tests and CI Errors with Copilot

Recorded solution commit `6c87201` (`fix(receipt): use explicit timezone and USD summary label`).

## What changed
- `teamlunch/receipt_formatter.py`: `format_receipt_time` now takes `utc_offset_hours: int = 1` and converts with `timezone(timedelta(hours=utc_offset_hours))` instead of the host timezone from `astimezone()`.
- `format_receipt_summary` returns `Total (USD):` because `RECEIPT_SPEC_CHANGE.md` records an intentional label change.
- `tests/test_receipt_formatter.py`: `test_format_receipt_summary_currency_label` asserts `Order ORD-104 | Total (USD): $18.50`.

## Verify
```bash
cd teamlunch
TZ=UTC pytest -v tests/test_receipt_formatter.py
TZ=UTC pytest -q
mypy --disallow-untyped-defs teamlunch/
ruff check --select F teamlunch/
```

Expected: the three receipt tests pass under UTC, the full suite passes with no skipped tests, strict mypy is clean, and ruff reports no selected errors.
