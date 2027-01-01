# Lesson 48 — Reusable Prompt Files for Tests, Reviews and Docs

**Stage 10 — Customizing Copilot: Instructions, Prompts, Agents, Skills and MCP (Lesson 3 of Stage 10)**

Turn repeated GitHub Copilot workflows into version-controlled slash commands stored in `.github/prompts/*.prompt.md`.

## What This Lab Covers
1. **Prompt file anatomy:** YAML frontmatter (`name`, `description`, `argument-hint`, `agent`, `model`, `tools`), `${input:...}` placeholders, and relative Markdown links to `.github/copilot-instructions.md` and `.github/instructions/tests.instructions.md`.
2. **Three live workflows on `teamlunch/group_discounts.py`:**
   - `/generate-tests` — generates `tests/test_group_discounts_prompt.py` using `@pytest.fixture`, `@pytest.mark.parametrize(..., ids=[...])`, and descriptive assertion messages (6/6 passing).
   - `/review-checklist` — strictly read-only code review returning a prioritized High/Medium/Low Markdown table citing exact line numbers with zero file edits.
   - `/document-module` — verifies module behavior and writes `docs/group_discounts.md` without modifying Python source or test files.
3. **2027 VS Code Harness Note:** Slash-invoked `.prompt.md` files run in the **Local** harness in VS Code Chat; long-lived multi-step workflows that also target the Copilot harness graduate to Agent Skills (Lesson 49).

## Folder Contents
- `templates/` — starter `.prompt.md` templates ready to copy into `.github/prompts/`
- `challenge/README.md` — hands-on practice challenge for TeamLunch
- `solution/` — verified `.github/prompts/*.prompt.md`, `tests/test_group_discounts_prompt.py`, and `docs/group_discounts.md`
- `resources/stage-10-prompt-file-pack.pdf` — 1-page printable Prompt File Pack reference card
