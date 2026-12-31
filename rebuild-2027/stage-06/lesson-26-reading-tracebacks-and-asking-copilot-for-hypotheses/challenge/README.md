# Lesson 26 Challenge: Reading Tracebacks and Asking Copilot for Hypotheses

Start in `teamlunch/`. Three tests in `tests/test_order_totals_debug.py` fail with a 4-frame `TypeError`.

## Tasks
1. Run `pytest tests/test_order_totals_debug.py -k promo_tax_and_tip` (full traceback, do not use `--tb=line`).
2. Read the traceback backward from `teamlunch/pricing_engine.py:68` up to `teamlunch/order_totals.py`.
3. Ask GitHub Copilot Chat (with `#file:teamlunch/order_totals.py`, `#file:teamlunch/pricing_engine.py`, and the pasted traceback) for 3 ranked hypotheses and a 1-line `python -c` check for each — without editing any files yet.
4. Run the checks live in the integrated terminal to reject the wrong hypothesis and confirm the right one.
5. Apply the minimal fix in `teamlunch/order_totals.py`, tighten `extract_pricing_items`'s return annotation to `list[tuple[int, int]]`, and verify `pytest -W error::DeprecationWarning -q` (237 passed) and `mypy --disallow-untyped-defs teamlunch/` (16 source files clean).
