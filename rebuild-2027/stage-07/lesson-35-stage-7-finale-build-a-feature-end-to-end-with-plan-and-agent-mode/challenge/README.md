# Stage 7 Challenge: Plan and Build an Order Count

Start in `challenge/teamlunch/`. This folder is the recorded Lesson 35 solution: `teamlunch/order_history.py` lists stored orders and formats a receipt, and `tests/test_order_history.py` covers that feature. The full suite recorded in the lesson is 258 passed.

## Setup

Use Python 3.11 or newer. From `challenge/teamlunch/`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt pytest mypy ruff
```

## Tasks

1. Switch Copilot Chat to Plan. Ask it to plan one small feature: add `order_count(store)` in a new file `teamlunch/order_count.py`, returning how many orders `SQLiteOrderStore.list_orders()` returns, plus focused tests in `tests/test_order_count.py` that use a temporary SQLite database.
2. Answer any clarifying questions before approving the plan. Do not let Plan edit files.
3. Open the full plan. Confirm the scope creates only those two files and does not modify existing modules, including `order_history.py`.
4. Ask Agent to implement only the planned files. Read each terminal approval and choose Allow Once for the commands you want to run.
5. Review the new module and the focused tests line by line. Check Source Control, then review the diff.
6. Run the full test suite yourself:

```bash
python -m pytest -q
mypy --disallow-untyped-defs teamlunch/order_count.py
ruff check teamlunch/order_count.py tests/test_order_count.py
```

7. Compare your result with `solution/teamlunch/`.

The feature is finished when the two planned files exist, existing modules are unchanged, and your own full test run passes.
