# Lesson 10. Stage 2 Finale: Build the Menu and Order Entry Module with Suggestions

Emmanuel Corels Academy

Stage 2: Code Generation with Inline Suggestions and Next Edit Suggestions

Finish Stage 2 by building TeamLunch's menu listing and order entry with GitHub Copilot in VS Code. Read the SPEC comments for `list_menu(category=None)`, `find_item()` and `build_order()`, accept inline ghost text only after reading it, follow Next Edit Suggestions through the `lines` to `order_lines` rename, and review every generated line: why the `list[OrderLine]` suggestion is the wrong type, why a missing `MenuItem` import fails at import time, and why `True` passes the local quantity check but is rejected later by `OrderLine`. Then run pytest (80 passed), review the diff and commit.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot)

- [Stage 2 Cheat Sheet (1-page PDF)](resources/stage-2-cheat-sheet.pdf)
- [Challenge: TeamLunch before menu and order entry (25 failing, 55 passing)](challenge/teamlunch/)
- [Solution: TeamLunch with menu and order entry (80 tests)](solution/teamlunch/)
