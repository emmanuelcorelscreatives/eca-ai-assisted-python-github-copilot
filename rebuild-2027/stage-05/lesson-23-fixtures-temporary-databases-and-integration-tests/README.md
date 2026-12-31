# Lesson 23 — Fixtures, Temporary Databases and Integration Tests

**Stage 5: Testing with GitHub Copilot** (Lesson 3 of 5)

## Goal
Test real SQLite persistence (`teamlunch/order_store.py`) with clean, isolated pytest fixtures (`tmp_path`, function scope, `yield` teardown, `tests/conftest.py`), catch a module-scope shared-state flaw live, and verify order independence and zero hits to `teamlunch_orders.db`.

## Folder contents
- `challenge/teamlunch/` — Starter codebase with `teamlunch/order_store.py` (209 passing tests, 0 warnings, `mypy` clean across 14 source files).
- `solution/teamlunch/` — Final Lesson 23 codebase with function-scoped `tmp_path` fixture in `tests/conftest.py` and 8 integration/isolation tests in `tests/test_order_store_integration.py` (217 passing tests, 0 warnings, `mypy` clean).

## Quick verification
```bash
cd rebuild-2027/stage-05/\
  lesson-23-fixtures-temporary-databases-and-integration-tests/\
  solution/teamlunch
python3 -m pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
```
