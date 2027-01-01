# Lesson 47 Challenge — Path-Specific Instructions & `AGENTS.md`

1. Start from a TeamLunch workspace that already has Lesson 46's `.github/copilot-instructions.md`.
2. In VS Code Copilot Chat (Agent mode), send this exact prompt:
   > Create tests/test_order_totals_scoped.py with unit tests for normalize_promo_code and extract_pricing_items covering whitespace normalization, blank strings, None, and multi-line orders.
3. Note what Copilot generates before path-specific rules exist.
4. Delete `tests/test_order_totals_scoped.py`, then add `.github/instructions/tests.instructions.md` (with `applyTo: "tests/**/*.py"`) and root `AGENTS.md` using the files in `templates/`.
5. Open a **brand-new** Copilot Chat and send the **exact same one-sentence prompt**.
6. Verify locally with `.venv/bin/pytest tests/test_order_totals_scoped.py -v`, `TZ=UTC .venv/bin/pytest -q`, and `git status -s`.
7. **Stretch:** Add a second `.github/instructions/<area>.instructions.md` file scoped to another TeamLunch folder and carry your customization stack into the Stage 10 finale.
