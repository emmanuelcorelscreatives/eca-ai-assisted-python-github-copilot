# Lesson 27 Challenge: Debugging with Breakpoints, the Debugger and Copilot Chat

Start in `teamlunch/`. Two tests in `tests/test_group_discounts_debug.py` fail with a wrong discount and no exception inside `teamlunch/group_discounts.py`.

## Tasks
1. Run `pytest -v tests/test_group_discounts_debug.py` and confirm 2 failed, 1 passed: `assert 200 == 300` and `assert 0 == 200`.
2. Open `.vscode/launch.json` and read the `debugpy` pytest configuration (`module`: `pytest`, `console`: `integratedTerminal`, `justMyCode`: true). From the Testing panel, use **Debug Test**.
3. In `apply_tiered_item_discounts`, add a logpoint on the line after `line_subtotal = quantity * unit_cents` and a conditional breakpoint with `idx == 2` on the discount calculation line.
4. Launch the debug configuration. Compare Variables (`running_subtotal` is 4500 at plantain) with the Watch expression `running_subtotal + line_subtotal` (5500). Step Into `compute_line_discount_cents` with F11, inspect the Call Stack, Step Out with Shift+F11, and Step Over with F10.
5. In the Debug Console, evaluate `compute_line_discount_cents(line_subtotal, running_subtotal + line_subtotal)` and confirm it returns 100.
6. Paste those observed values into Copilot Chat with `#file:teamlunch/group_discounts.py`, ask for an explanation and the minimal fix, verify the suggestion, move `running_subtotal += line_subtotal` one line earlier, and rerun the targeted tests, the full suite (240 passed), and `mypy --disallow-untyped-defs teamlunch/`.
