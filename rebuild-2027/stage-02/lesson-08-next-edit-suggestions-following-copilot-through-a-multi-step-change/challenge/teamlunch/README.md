# TeamLunch — Stage 2, Lesson 8 Challenge

Challenge for Stage 2, Lesson 8: Next Edit Suggestions: Following Copilot Through a Multi-Step Change.

This folder starts from the Lesson 7 solution, with one deliberate change: `MenuItem` still stores
`price` as float dollars (for example `13.50`), and `formatter.py` and `orders.py` still read
`item.price`. The new file `tests/test_menu_prices.py` describes the target: `price_cents` as an
integer number of cents. Those tests fail until the migration is done.

Your task: rename `price` to `price_cents` in `teamlunch/menu.py`, then follow GitHub Copilot
Next Edit Suggestions through the dataclass, the sample menu, `formatter.py`, `orders.py` and the
tests. Review every suggested edit before you accept it with Tab, and dismiss anything wrong with Esc.

```bash
uv run --with pytest python -m pytest -q
```
