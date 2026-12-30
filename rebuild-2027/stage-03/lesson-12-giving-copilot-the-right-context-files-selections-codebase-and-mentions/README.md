# Lesson 12. Giving Copilot the Right Context: Files, Selections, #codebase and Mentions

Emmanuel Corels Academy

Stage 3: Copilot Chat: Context, Prompting and Understanding Code

Control what GitHub Copilot Chat sees before you press Enter: compare the exact same TeamLunch question with wrong/stale context (`formatter.py`) versus targeted selection and file attachments (`orders.py:12-22` + `#contracts.py` + `#order_entry.py`), use live selection chips, inline `#` + `Tab` file pickers, the `+` Add Context menu, and `#codebase` to locate every total and tip calculation across the repository, understand what replaced `@workspace` in 2027 VS Code, and verify every claim live in Python. Then run pytest (80 passed).

[Course repository](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot)

- [Copilot Chat Context Checklist (1-page PDF)](resources/copilot-context-checklist.pdf)
- [TeamLunch: code continuing from Lesson 11 (80 tests)](teamlunch/)
- [Commands and Explanations for Lesson 12](../../../COMMANDS_AND_EXPLANATIONS.md#lesson-12-giving-copilot-the-right-context-files-selections-codebase-and-mentions)

## Codebase used

This lesson continues directly on the **TeamLunch** codebase from Lesson 11 (80 tests passing; no new starter files are added in Lesson 12).

- `teamlunch/formatter.py` — unrelated active file used to demonstrate stale-context noise
- `teamlunch/orders.py` — legacy `Order` and `calculate_order_total` (lines 12–22) + `summarize_orders` (lines 25–27)
- `teamlunch/contracts.py` — modern `OrderLine`, `_check_int`, and `Order.total_cents` (lines 82–85)
- `teamlunch/order_entry.py` — `build_order` connecting menu lookup, sold-out checks, and `contracts.Order`
- `teamlunch/billing.py` — `split_with_tip` (lines 19–25) discovered via `#codebase`
- `teamlunch/menu.py` — active file with no total/tip logic used during the `#codebase` discovery test

## Commands used to verify Chat's claims

```bash
python -c "from teamlunch.menu import SAMPLE_MENU; from teamlunch.orders import Order, calculate_order_total; print(calculate_order_total(Order('Ada', ('jollof', 'jollof')), SAMPLE_MENU))"
python -c "from teamlunch.menu import SAMPLE_MENU; from teamlunch.orders import Order, calculate_order_total; calculate_order_total(Order('Ada', ('salad',)), SAMPLE_MENU)"
python -c "from teamlunch.menu import SAMPLE_MENU; from teamlunch.order_entry import build_order; print(build_order('ord-101', 'Ada', [('jollof', 2), ('suya', 1)], SAMPLE_MENU).total_cents())"
python -c "from teamlunch.menu import SAMPLE_MENU; from teamlunch.order_entry import build_order; build_order('ord-102', 'Ada', [('salad', 1)], SAMPLE_MENU)"
python -c "from teamlunch.contracts import Order, OrderLine; print(Order('ord-103', 'Ada', (OrderLine('salad', 2, 1200),)).total_cents())"
python -c "from teamlunch.billing import split_with_tip; shares = split_with_tip(4150, 3, 15); print(shares, sum(shares))"
python -m pytest -q
git status
```

Run these commands from the `teamlunch/` folder of this lesson, with its virtual environment active.
