# Stage 7 Challenge Solution: Order Count

This solution starts from the Lesson 35 order-history feature and adds one more planned feature.

- `teamlunch/order_count.py` defines `order_count(store)`, which returns `len(store.list_orders())`.
- `tests/test_order_count.py` checks an empty database and two saved orders, using a temporary SQLite database.
- Existing modules, including `teamlunch/order_history.py`, stay unchanged.

From `solution/teamlunch/`:

```bash
python -m pytest -q
mypy --disallow-untyped-defs teamlunch/order_count.py
ruff check teamlunch/order_count.py tests/test_order_count.py
```
