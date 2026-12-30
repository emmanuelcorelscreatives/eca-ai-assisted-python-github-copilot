# Lesson 14. Exploring an Unfamiliar Codebase and Onboarding with Chat

Emmanuel Corels Academy

Stage 3: Copilot Chat: Context, Prompting and Understanding Code

Onboard rapidly onto an unfamiliar Python repository using GitHub Copilot Chat in **Ask** mode with `#codebase` and file context—and verify every single claim directly in the code and terminal. Starting from Lesson 13's TeamLunch repository (8 package modules, 7 test files, 87 passing tests), you map the module responsibilities, confirm truthfully what is **not** built yet (no HTTP API, CLI entry point, or database/storage layer), trace an order end to end across composable helpers, uncover the two-`Order`-class collision (`orders.Order` vs `contracts.Order`) and the `summarize_orders()` duplicate-person overwrite gotcha, and prove every finding live with `grep`, `pytest`, and Python.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot)

- [Codebase Map Notes (1-page PDF: blank template + verified TeamLunch map)](resources/codebase-map-notes.pdf)
- [TeamLunch: Lesson 14 codebase (87 tests passing)](teamlunch/)
- [Commands and Explanations for Lesson 14](../../../COMMANDS_AND_EXPLANATIONS.md#lesson-14-exploring-an-unfamiliar-codebase-and-onboarding-with-chat)

## What this lesson verifies in TeamLunch

- **Structure & storage truth:** 8 package files in `teamlunch/` and 7 test files in `tests/` (**87 passing tests**, proving `README.md`'s "55 tests" note was stale); pure in-memory Python dataclasses + `SAMPLE_MENU` list with **no HTTP API, CLI entry point, or database/file storage layer yet**.
- **End-to-end order trace (composable helpers, no single orchestrator):** `order_entry.build_order()` → `menu.find_item()` → `contracts.OrderLine` / `contracts.Order.total_cents()` → `billing.apply_team_discount()` / `billing.split_with_tip()` (or `settlement.split_by_weights()`) → `formatter.format_price()`.
- **Verified onboarding gotchas:** `orders.Order` (legacy) vs `contracts.Order` (Lesson 9 contract) have incompatible constructors and pricing semantics; `contracts.Order.from_dict()` does not validate against the menu; and `orders.summarize_orders()` silently overwrites duplicate person keys (`{'Ada': 1100}`).

## Quick verification

```bash
cd teamlunch
grep -rn '^def \|^class ' teamlunch/
python -m pytest -q
```
