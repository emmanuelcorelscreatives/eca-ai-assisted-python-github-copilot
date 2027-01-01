# Lesson 48 Challenge — Build & Run Three Reusable Prompt Files

1. Copy the three templates from `../templates/` into `.github/prompts/` inside your TeamLunch workspace.
2. Open VS Code Chat and switch to the **Local** harness.
3. Run `/generate-tests teamlunch/group_discounts.py`, inspect the generated test file, and run:
   ```bash
   .venv/bin/pytest tests/test_group_discounts_prompt.py -v
   ```
4. Run `/review-checklist teamlunch/group_discounts.py` and verify with `git status -s` that zero source files were modified.
5. Run `/document-module teamlunch/group_discounts.py` and confirm `docs/group_discounts.md` was created without editing `teamlunch/` or `tests/`.
6. Finish with the full regression suite:
   ```bash
   TZ=UTC .venv/bin/pytest -q
   ```
