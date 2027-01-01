# Lesson 49 — Custom Agents, Agent Skills and Hooks (Stage 10, Lesson 4)

Build specialist read-only agents, portable Agent Skill folders, and deterministic `postToolUse` hooks in VS Code and GitHub Copilot (2027 Copilot harness).

## Included Files
- `templates/read-only-reviewer.agent.md` — Custom Agent with `tools: ['read', 'search']`
- `templates/release-notes/SKILL.md` + `templates/release-notes/template.md` — Open Agent Skills folder
- `templates/format-after-edit.json` + `templates/format_python.py` — Deterministic `postToolUse` auto-formatter hook
- `resources/customization-cheat-sheet.pdf` — 1-page Stage 10 Customization Cheat Sheet PDF
- `challenge/README.md` — Hands-on practice exercise
- `solution/` — Complete verified TeamLunch customization artifacts

## Local Verification
```bash
.venv/bin/ruff format --check teamlunch/format_hook_demo.py .github/hooks/format_python.py
TZ=UTC .venv/bin/pytest -q
cat .github/hooks/format-hook.log
git status -s
```
