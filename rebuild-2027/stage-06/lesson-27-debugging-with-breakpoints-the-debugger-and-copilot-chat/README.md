# Lesson 27. Debugging with Breakpoints, the Debugger and Copilot Chat

**Stage 6: Debugging, Fixing and Documenting Code** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Reproduce a silent logic bug: `pytest` fails with a wrong result and no crash inside `teamlunch/group_discounts.py`.
- Create and explain `.vscode/launch.json` for a Python `debugpy` pytest configuration, and debug a test from the Testing panel.
- Use a logpoint, a conditional breakpoint (`idx == 2`), Step Over (F10), Step Into (F11), and Step Out (Shift+F11).
- Inspect Variables, Watch expressions, the Call Stack, and the Debug Console to find the exact loop iteration where state goes wrong.
- Paste the observed variable values into Copilot Chat, critically verify the proposed minimal fix, apply it, rerun the tests, and commit.

## Folders & Resource
- `challenge/teamlunch/` — starter repo with the seeded tiered-discount bug in `teamlunch/group_discounts.py` (2 failed, 238 passed; strict `mypy` clean across 17 source files) and `.vscode/launch.json`.
- `solution/teamlunch/` — recorded solution that moves `running_subtotal += line_subtotal` above the discount call (commit `43b713b`; 240 passing tests; strict `mypy` clean across 17 source files).
- `resources/vscode-debugger-quick-reference.pdf` — 1-page printable **VS Code Debugger Quick Reference**.

## Quick Verification
```bash
cd solution/teamlunch
pytest -v tests/test_group_discounts_debug.py
pytest -q
mypy --disallow-untyped-defs teamlunch/
```
