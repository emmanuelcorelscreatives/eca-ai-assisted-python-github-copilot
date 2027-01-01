# Lesson 46 Challenge — Before & After with `.github/copilot-instructions.md`

1. Open a clean TeamLunch workspace **without** `.github/copilot-instructions.md`.
2. In VS Code Copilot Chat (Agent mode), send this exact prompt:
   > Create teamlunch/tip_split.py with a calculate_tip_split function that calculates the tip, total, per-person share, and a formatted summary string for a group lunch order, plus unit tests in tests/test_tip_split.py.
3. Inspect the generated code and note where Copilot drifted from TeamLunch conventions.
4. Delete the generated `tip_split.py` and `test_tip_split.py` files, then create `.github/copilot-instructions.md` using `templates/copilot-instructions.md`.
5. Open a **fresh** Copilot Chat and send the **exact same one-sentence prompt**.
6. Verify locally with `pytest tests/test_tip_split.py -v`, `TZ=UTC pytest -q`, and `mypy --disallow-untyped-defs teamlunch/tip_split.py`.
