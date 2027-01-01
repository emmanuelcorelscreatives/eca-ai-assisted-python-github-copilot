# Lesson 47 — Path-Specific Instructions and `AGENTS.md`

**Stage 10 — Customizing Copilot: Instructions, Prompts, Agents, Skills and MCP (Lesson 2 of 5)**

## What You Build & Compare
Build directly on Lesson 46's repository-wide `.github/copilot-instructions.md` by adding:
1. **Path-specific instructions** in `.github/instructions/tests.instructions.md` (`applyTo: "tests/**/*.py"`, `excludeAgent: "code-review"`)
2. **Cross-agent operating guardrails** in root `AGENTS.md`

Then compare GitHub Copilot Agent output in VS Code **before and after** using the exact same one-sentence prompt.

## Folder Contents
- `templates/tests.instructions.md` — copy-ready path-specific pytest instructions file
- `templates/AGENTS.md` — copy-ready cross-agent operating guardrails template
- `challenge/README.md` — hands-on Stage 10 Lesson 2 challenge (practice continues in the Stage 10 finale)
- `solution/.github/instructions/tests.instructions.md` — verified path-specific rules
- `solution/AGENTS.md` — verified root agent guardrails
- `solution/tests/test_order_totals_scoped.py` — verified AFTER test suite (`@pytest.fixture`, `@pytest.mark.parametrize(..., ids=[...])`, descriptive `assert` messages, zero edits to `teamlunch/`)

## Verification Commands
```bash
.venv/bin/pytest tests/test_order_totals_scoped.py -v
TZ=UTC .venv/bin/pytest -q
git status -s
```
