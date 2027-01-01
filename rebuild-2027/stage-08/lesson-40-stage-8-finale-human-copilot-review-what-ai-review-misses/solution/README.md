# Stage 8 Challenge Solution: Human + Copilot Review

This solution is the live fix commit `5715afb` from pull request #7.

`teamlunch/group_discounts.py` now:
- raises `ValueError` when `subtotal_cents` is negative
- raises `ValueError` when `team_size` is not positive
- uses `team_size >= 10` for the 15 percent tier
- uses integer half-up arithmetic: `(subtotal_cents * 15 + 50) // 100` and `(subtotal_cents * 5 + 50) // 100`
- caps the 15 percent discount with `min(..., 2_500)`

`tests/test_loyalty_tier_discount.py` keeps the three original tests and adds:
- `test_ten_person_boundary_gets_fifteen_percent`
- `test_discount_is_capped_at_twenty_five_dollars`
- `test_half_up_rounding_matches_billing_convention`
- `test_rejects_negative_subtotal_or_non_positive_team`

From `solution/teamlunch/`:

```bash
python -m pytest -q tests/test_loyalty_tier_discount.py
python -m pytest -q
```

Verified result: **7 passed** in the focused file and **267 passed** across the full suite.
