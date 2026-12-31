# Lesson 30. Stage 6 Finale: Documentation, Docstrings, README and API Docs

**Stage 6: Debugging, Fixing and Documenting Code** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Ask GitHub Copilot for Google-style docstrings, then review them for wrong parameter types, invented behavior, and missing Raises sections.
- Verify docstrings with ruff D rules set to the Google convention, and run every docstring example with `pytest --doctest-modules`.
- Upgrade a stale README and run every setup, test, lint, and documentation command before trusting it.
- Generate local HTML API docs with pdoc and inspect the rendered pages.
- Commit the verified documentation.

## Folders & Resource
- `challenge/teamlunch/` — starter copied from the recorded Lesson 30 documentation commit. `order_totals.py`, `group_discounts.py`, and `receipt_formatter.py` already have verified Google-style docstrings. `delivery_schedule.py` still has short one-line docstrings.
- `solution/teamlunch/` — separate solution that adds Google-style docstrings, a Raises clause, and runnable doctests to `delivery_schedule.py`. The full suite plus doctests reports 257 passed.
- `resources/stage-6-cheat-sheet.pdf` — 1-page **Stage 6 Cheat Sheet** covering Lessons 26–30.

## Quick Verification
```bash
cd solution/teamlunch
ruff check --select F,D --config 'lint.pydocstyle.convention = "google"' teamlunch/delivery_schedule.py teamlunch/order_totals.py teamlunch/group_discounts.py teamlunch/receipt_formatter.py
TZ=UTC pytest --doctest-modules teamlunch/ tests/ -q
mypy --disallow-untyped-defs teamlunch/
python -m pdoc teamlunch.delivery_schedule teamlunch.order_totals teamlunch.group_discounts teamlunch.receipt_formatter -o docs/api
```
