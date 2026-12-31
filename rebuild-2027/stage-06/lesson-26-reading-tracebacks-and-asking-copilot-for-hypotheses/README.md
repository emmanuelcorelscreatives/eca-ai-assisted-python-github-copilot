# Lesson 26. Reading Tracebacks and Asking Copilot for Hypotheses

**Stage 6: Debugging, Fixing and Documenting Code** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Read a full Python traceback backward — starting at the exception line and last frame, walking upward to your own application code (never hiding frames with `--tb=line`).
- Ask GitHub Copilot Chat for ranked hypotheses using `#file` references and the verbatim traceback while forbidding file edits until evidence confirms the cause.
- Test competing hypotheses one by one with live `python -c` REPL checks, rejecting the wrong guess and confirming the root cause before applying a minimal fix and tightening static types for `mypy`.

## Folders & Resource
- `challenge/teamlunch/` — starter repo with the seeded `teamlunch/order_totals.py` bug (234 passed, 3 failed with a 4-frame `TypeError` in `pricing_engine.py:68`).
- `solution/teamlunch/` — recorded solution with the 2-line fix in `teamlunch/order_totals.py` (`line.quantity` + `list[tuple[int, int]]`; 237 passing tests, 0 warnings, strict `mypy` clean across 16 source files).
- `resources/debugging-loop-diagram.pdf` — 1-page printable **Evidence-First Debugging Loop Diagram**.

## Quick Verification
```bash
cd solution/teamlunch
pytest -v tests/test_order_totals_debug.py
pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
```
