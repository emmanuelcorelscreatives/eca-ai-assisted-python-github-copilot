# Lesson 37 — Requesting Copilot Code Review on a Pull Request

**Stage 8: Code Review with GitHub Copilot (2027)**

## Goal
Request, read, and apply GitHub Copilot Code Review comments on a real Pull Request in Visual Studio Code.

## Practice
1. Inspect `challenge/teamlunch/teamlunch/order_history.py` — notice `average_order_cents` promises to return `0` when there are no orders, yet line 16 divides directly by `len(orders)` while `python -m pytest -q tests/test_order_history.py` passes (`4 passed`).
2. Push your feature branch and open a Pull Request targeting `main` in the VS Code **GitHub Pull Requests** panel.
3. Under **Reviewers**, click **Request review from Copilot**.
4. Read Copilot's review summary (**Changes recommended**, **1 open issue · Medium**, **Review effort: Balanced**) and jump via **Comments (1)** to the inline comment on line 16.
5. Apply `if not orders: return 0` in `order_history.py`, add `test_average_order_cents_returns_zero_when_store_is_empty` in `tests/test_order_history.py`, rerun `pytest` (`5 passed`), and push your fix commit to the open Pull Request.

## Folder Contents
- `challenge/teamlunch/` — starter state with the seeded empty-store bug (`4 passed`)
- `solution/teamlunch/` — fixed state with the empty-orders guard and regression test (`5 passed`)
- `resources/lesson37_pr_review_checklist.pdf` — 1-page PR Code Review quick reference
