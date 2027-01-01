# Lesson 49 Challenge — Extend Your Read-Only Agent & Add a Second Skill

1. Copy `templates/read-only-reviewer.agent.md` to `.github/agents/read-only-reviewer.agent.md` and add a fourth review bullet checking for hardcoded secrets or untrusted shell calls.
2. Copy `templates/release-notes/` to `.github/skills/release-notes/` and run it in VS Code Copilot Chat to summarize your recent Stage 10 commits.
3. Wire `.github/hooks/format-after-edit.json` and `.github/hooks/format_python.py`, add `.github/hooks/format-hook.log` to `.gitignore`, and confirm `postToolUse` automatically formats a newly edited Python file with `ruff`.
4. Verify locally with `.venv/bin/ruff format --check` and `TZ=UTC .venv/bin/pytest -q`.
