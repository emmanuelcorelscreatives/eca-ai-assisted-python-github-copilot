# Lesson 46 — Repository Custom Instructions with `.github/copilot-instructions.md`

**Stage 10 — Customizing Copilot: Instructions, Prompts, Agents, Skills and MCP (Lesson 1 of 5)**

## What You Build & Compare
Author a concise, 4-pillar `.github/copilot-instructions.md` file for TeamLunch and compare GitHub Copilot Agent output in VS Code **before and after** using the exact same one-sentence prompt.

## Folder Contents
- `resources/copilot-instructions-starter-template.pdf` — 1-page printable starter template & anti-pattern checklist
- `templates/copilot-instructions.md` — copy-ready repository instructions template
- `challenge/README.md` — hands-on Before/After lab instructions
- `solution/.github/copilot-instructions.md` — verified 23-line TeamLunch instructions file
- `solution/teamlunch/tip_split.py` — verified AFTER implementation (`from __future__ import annotations`, `@dataclass(frozen=True, slots=True)`, integer cents, explicit `ValueError` guards, single-line pipe-delimited `format_price()` summary)
- `solution/tests/test_tip_split.py` — verified AFTER function-based `pytest` suite (11 tests, Arrange/Act/Assert, `FrozenInstanceError`)

## Verification Commands
```bash
.venv/bin/pytest tests/test_tip_split.py -v
TZ=UTC .venv/bin/pytest -q
.venv/bin/mypy --disallow-untyped-defs teamlunch/tip_split.py
```
