# Lesson 22 — Boundary Cases, Parameterized Tests and Expected Exceptions

**Stage 5: Testing with GitHub Copilot** (Lesson 2 of 5)

## Goal
Cover the edge cases that AI-generated tests often miss using `@pytest.mark.parametrize` and anchored `pytest.raises(ValueError, match=r"^...$")` assertions across TeamLunch's `teamlunch/billing.py` and `teamlunch/pricing_engine.py`.

## Folder contents
- `challenge/teamlunch/` — Starter codebase from Lesson 21 (150 passing tests, 0 warnings, `mypy` clean).
- `solution/teamlunch/` — Final Lesson 22 codebase with `tests/test_billing_pricing_boundaries.py` hardened across two commits (209 passing tests, 0 warnings, `mypy` clean).

## Quick verification
```bash
cd rebuild-2027/stage-05/\
  lesson-22-boundary-cases-parameterized-tests-and-expected-exceptions/\
  solution/teamlunch
python3 -m pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
```
