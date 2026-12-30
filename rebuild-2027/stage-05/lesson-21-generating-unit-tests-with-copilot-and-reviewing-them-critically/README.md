# Lesson 21. Generating Unit Tests with Copilot and Reviewing Them Critically

Stage 5: Testing with GitHub Copilot (Lesson 1 of 5)

## What you practice in this lesson

1. **Generate an initial pytest suite with Copilot Chat (`/tests`):** create `tests/test_pricing_engine_unit.py` targeting the modernized `teamlunch/pricing_engine.py` API (`PricingQuote`, `calculate_order_pricing`, `compute_order_subtotal_cents`, `compute_promo_discount_cents`, `validate_pricing_inputs`, `format_pricing_quote`) without editing production code (Commit 1: 29 new tests, 147 total passing).
2. **Critically audit every generated assertion:** catch four real weaknesses even though every test is green:
   - Broad `AttributeError` instead of `dataclasses.FrozenInstanceError`.
   - Weak `sum(quote.shares_cents) == quote.total_cents` instead of exact `(12, 12, 12, 12, 11)`.
   - Missing `headcount=4` vs `headcount=5` team-discount boundary test.
   - Missing explicit `VIP15` discount-stacking test with independent hand-calculated cents, plus 2027 negative (`-05:00`) and positive (`+01:00`) UTC normalization.
3. **Harden and verify with a live mutation check (Commit 2):** reach 150 passing tests (0 warnings, mypy clean across 13 files) and prove that mutating `min_people=5` to `4` immediately fails `test_team_discount_boundary_requires_five_people`.

## Folder layout

- `challenge/CHALLENGE.md` — step-by-step lab brief and acceptance checklist
- `challenge/teamlunch/` — starter project (118 tests passing, modernized `pricing_engine.py`, no dedicated unit tests for the modern API yet)
- `solution/teamlunch/` — completed reference solution (150 tests passing, 0 warnings, 0 `mypy` errors)
- `resources/test-review-checklist.pdf` — 1-page printable Test Review Checklist PDF
