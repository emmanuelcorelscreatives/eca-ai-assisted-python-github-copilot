# TeamLunch — Stage 2, Lesson 8 Solution

Reference solution for Stage 2, Lesson 8: Next Edit Suggestions: Following Copilot Through a Multi-Step Change.

`MenuItem.price` (float dollars) has been migrated to `price_cents` (int cents). The sample menu
constructors store integer cents, `formatter.py` divides `price_cents` by 100 before formatting,
and `orders.py` totals and summaries use integer cents. `tests/test_menu_prices.py` checks the
migration. All 24 pytest tests pass.

```bash
uv run --with pytest python -m pytest -q
```
