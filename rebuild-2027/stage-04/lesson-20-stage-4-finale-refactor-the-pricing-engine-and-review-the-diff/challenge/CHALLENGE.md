# Stage 4 Finale Challenge: Refactor the Pricing Engine and Review the Diff

## Scenario

TeamLunch now has a legacy module at `teamlunch/pricing_engine.py` that calculates order totals, team discounts, promo codes, tax, tips, and per-person splits. All 118 tests currently pass (`pytest -q`), but:

- `pricing_engine.py` duplicates rounding, team-discount, and bill-splitting math that already lives in `teamlunch/billing.py`.
- Its function and variable names are cryptic (`calc_order_prc`, `fmt_prc_quote`, `itms`, `dsc_t`).
- It lacks PEP 585/604 type annotations (`mypy --disallow-untyped-defs teamlunch/` fails on `pricing_engine.py`).
- It uses deprecated `datetime.utcnow()`, producing 6 `DeprecationWarning`s under Python 3.13.

## Rules

1. **Do not modify any file under `tests/`** — behavior stays locked by the existing 118 tests.
2. **Keep backwards compatibility** — `calc_order_prc` and `fmt_prc_quote` must remain importable with their exact signatures, dictionary keys, and error messages.
3. **Make two focused commits** — Commit 1 for the refactor + modernization, Commit 2 for polish fixes caught during your hunk-by-hunk diff review.

## Acceptance checklist

Run these commands inside `teamlunch/`:

```bash
mypy --disallow-untyped-defs teamlunch/
# Expect: Success: no issues found in 13 source files

python3 -m pytest -W error::DeprecationWarning -q
# Expect: 118 passed

git diff --name-only HEAD~2 -- tests/ | wc -l
# Expect: 0
```
