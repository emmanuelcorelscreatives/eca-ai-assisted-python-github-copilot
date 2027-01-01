# Stage 8 Challenge: Review Pull Request #7 Yourself

Start in `challenge/teamlunch/`. This folder is the live starting state of pull request #7, commit `012c888`: `teamlunch/group_discounts.py` adds `loyalty_tier_discount_cents`, and `tests/test_loyalty_tier_discount.py` has the three initial happy-path tests.

Those three tests pass. The full suite in this folder is **263 passed**. Passing tests do not mean the review is finished.

## The business rule
`loyalty_tier_discount_cents(subtotal_cents, team_size)` should:
- return 0 when `team_size` is below 5
- return 5 percent of the subtotal when `team_size` is from 5 through 9
- return 15 percent of the subtotal when `team_size` is 10 or more
- use half-up rounding, matching `teamlunch/billing.py`, not Python's ties-to-even `round()`
- cap the 15 percent discount at 2,500 cents (25 dollars)
- raise `ValueError` when `subtotal_cents` is negative or `team_size` is not positive

## Setup
Use Python 3.11 or newer. From `challenge/teamlunch/`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt pytest
```

## Tasks
1. Run the local checks before you trust the pull request:

```bash
python -m pytest -q tests/test_loyalty_tier_discount.py
python -m pytest -q
```

2. In VS Code, run Copilot Chat `/review` on the loyalty discount change.
3. Open the pull request the way the lesson did, or review the code in this folder against the business rule above. If you generate a Copilot pull request summary, start from a blank description.
4. Read Copilot's review as comments only. Copilot does not approve the pull request and does not replace your merge decision.
5. Check the findings a human still has to own:
   - `if team_size > 10:` excludes a team of exactly 10
   - there is no 2,500-cent maximum discount
   - a negative `subtotal_cents` or a non-positive `team_size` is not rejected
   - `int(round(...))` uses ties-to-even rounding
6. Fix `loyalty_tier_discount_cents` and add regression tests for the 10-person boundary, the 25-dollar cap, the half-up midpoint (8,150 cents with 12 people returns 1,223), and `ValueError` for invalid inputs.
7. Run the focused file and the full suite again, then compare your result with `solution/teamlunch/`.

The challenge is finished when the four policy and rounding fixes are in the helper, the four regression tests pass, and your own full test run is green.
