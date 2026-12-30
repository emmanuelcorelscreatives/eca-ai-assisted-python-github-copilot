# Lesson 20. Stage 4 Finale: Refactor the Pricing Engine and Review the Diff

Stage 4: Refactoring, Editing and Maintaining Code Quality (Lesson 5 of 5)

## What you practice in this capstone

Combine every Stage 4 refactoring skill on TeamLunch's legacy pricing engine (`teamlunch/pricing_engine.py`), then review the entire AI-assisted diff hunk by hunk before committing:

1. **Read-only audit with Copilot Chat (`#codebase`):** inspect `teamlunch/pricing_engine.py` alongside `teamlunch/billing.py` and `tests/test_pricing_engine.py` to list duplicated math, cryptic names, missing type hints, and deprecated `datetime.utcnow()` usage.
2. **Commit 1 — Extract, rename, and modernize:**
   - Reuse `percent_of_cents`, `apply_team_discount`, and `split_bill_even` from `teamlunch.billing`.
   - Extract `validate_pricing_inputs`, `compute_order_subtotal_cents`, and `compute_promo_discount_cents`.
   - Introduce a frozen `PricingQuote` dataclass with an `as_dict()` compatibility adapter, `calculate_order_pricing`, and `format_pricing_quote`.
   - Add PEP 585/604 type hints and `collections.abc` `Mapping` / `Sequence`, replace `datetime.utcnow()` with `datetime.now(timezone.utc)`, and keep `calc_order_prc` and `fmt_prc_quote` backwards compatible.
3. **Critical diff review & Commit 2 — Catch what green tests miss:**
   - Read the full `git diff` hunk by hunk and ask Copilot Chat to critique edge cases.
   - Catch the subtle non-UTC aware timestamp bug in `PricingQuote.as_dict()` (normalize via `astimezone(timezone.utc)` before formatting with `Z`) and add an explicit `__all__` export list.
4. **Strict verification gate:** confirm `mypy --disallow-untyped-defs teamlunch/` passes on all 13 files, `pytest -W error::DeprecationWarning -q` passes all 118 tests with zero warnings, and zero test files were modified.

## Folder layout

- `challenge/CHALLENGE.md` — step-by-step capstone brief and acceptance checklist
- `challenge/teamlunch/` — starter project (118 tests passing, 6 `DeprecationWarning`s, 1 `mypy` error)
- `solution/teamlunch/` — completed reference solution (118 tests passing, 0 warnings, 0 `mypy` errors)
- `resources/stage-4-cheat-sheet.pdf` — 1-page printable Stage 4 Cheat Sheet summarizing Lessons 16–20
