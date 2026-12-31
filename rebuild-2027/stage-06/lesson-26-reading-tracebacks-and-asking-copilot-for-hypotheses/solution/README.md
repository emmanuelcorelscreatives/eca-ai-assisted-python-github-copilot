# Lesson 26 Solution

The recorded fix updates `extract_pricing_items` in `teamlunch/order_totals.py` (commit `8baf134`):
- Replaces `line.item_id` with `line.quantity` in the returned tuple.
- Tightens the return annotation from `list[Any]` to `list[tuple[int, int]]` so strict `mypy` catches the mismatch statically before `pytest` runs.

Verification: **237 passed**, 0 deprecation warnings, `mypy --disallow-untyped-defs teamlunch/` clean across **16 source files**.
