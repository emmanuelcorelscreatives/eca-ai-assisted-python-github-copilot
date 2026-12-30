# Lesson 21 Challenge: Generate Unit Tests with Copilot and Review Them Critically

## Goal

Generate a dedicated `tests/test_pricing_engine_unit.py` suite for TeamLunch's modernized `teamlunch/pricing_engine.py` API using Copilot Chat (`/tests`), then critically audit every generated assertion to catch weak checks, tautologies, and missing boundary values.

## Rules

1. **Do not modify `teamlunch/pricing_engine.py` or `tests/test_pricing_engine.py`.**
2. **Commit 1:** save Copilot's initial generated unit test suite.
3. **Commit 2:** harden every weak or incomplete assertion you find during your review (exact exception types, exact share tuples, `headcount=4` vs `headcount=5` boundary, independent hand-calculated `VIP15` stacking, and 2027 UTC normalization).
4. **Mutation proof:** verify that flipping `min_people=5` to `4` causes your boundary test to fail with `AssertionError`.

## Acceptance checklist

```bash
python3 -m pytest -W error::DeprecationWarning -q
# Expect: 150 passed

mypy --disallow-untyped-defs teamlunch/
# Expect: Success: no issues found in 13 source files
```
