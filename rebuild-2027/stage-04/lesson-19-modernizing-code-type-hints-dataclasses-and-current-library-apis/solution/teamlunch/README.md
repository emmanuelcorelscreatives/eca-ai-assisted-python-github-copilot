# TeamLunch — Stage 2, Lesson 9 Solution

Reference solution for Stage 2, Lesson 9: Generating Functions, Classes and Data Models from a Specification.

`teamlunch/contracts.py` implements the TeamLunch order data contract:
- `OrderLine`: `item_id` (non-empty str), `quantity` (int >= 1), `unit_price_cents` (int >= 0)
- `Order`: `order_id`, `person`, and at least one `OrderLine`
- Validation runs in `__post_init__`, so both the constructor and `from_dict()` reject invalid data with `ValueError`
- `Order.total_cents()` returns the sum of `quantity * unit_price_cents`
- `from_dict()` is a class method on both models

All 55 pytest tests pass: the 24 earlier TeamLunch tests plus 31 spec tests.

```bash
uv run --with pytest python -m pytest -q
```
