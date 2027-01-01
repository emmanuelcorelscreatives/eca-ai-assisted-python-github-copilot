# Lesson 52 — Copilot CLI Workflows: Allowing and Denying Tools, Scripting and Git Tasks

**Stage 11, Lesson 2 of 5** — GitHub Copilot & AI-Assisted Python Development (2027)

## What You Learn
- Enforcing least-privilege permissions in GitHub Copilot CLI with `--allow-tool` and `--deny-tool`, where explicit deny rules always override allow rules (even inside chained `&&` shell commands).
- Generating a reusable Python maintenance script (`scripts/check_menu_invariants.py`) under read-and-write-only permissions so shell execution stays under your direct control.
- Staging reviewed edits and drafting an accurate Conventional Commit message from `git diff --staged` while explicitly denying `git commit` and `git push`.
- Running a deterministic local verification gate (`git status -s`, invariant script, and `TZ=UTC .venv/bin/pytest -q`).

## Verified Commands from the Live VS Code Terminal Session

### 1. Prove Deny-Wins Precedence (`--allow-tool` + `--deny-tool`)
```bash
copilot -p "Check git status, show the latest commit with git log -1 --oneline, and try running git push --dry-run to verify deny rules." \
  --allow-tool 'shell(git:*)' \
  --deny-tool 'shell(git push)' \
  --deny-tool 'write(.env)' \
  --no-auto-update
```
- `shell(git push)` immediately blocks the chained command and confirms deny-wins precedence without touching any remote.

### 2. Generate a Python Maintenance Script with Shell Locked Down
```bash
copilot -p "Create scripts/check_menu_invariants.py that imports MenuItem from teamlunch.menu and format_price from teamlunch.formatter, verifies sample TeamLunch items have non-empty names and positive int price_cents, prints OK with item count, and exits 0." \
  --allow-tool 'write' \
  --allow-tool 'read' \
  --deny-tool 'shell(rm:*)' \
  --deny-tool 'shell(git push)' \
  --no-auto-update
```
- Copilot reads `teamlunch/menu.py` and `AGENTS.md`, writes `scripts/check_menu_invariants.py`, and cannot execute any shell commands unattended.

### 3. Run Locally, Stage, and Draft a Conventional Commit Message
```bash
PYTHONPATH=. .venv/bin/python scripts/check_menu_invariants.py && git add scripts/check_menu_invariants.py

copilot -p "Inspect the staged changes with git diff --staged and git status -s, then draft a Conventional Commit message (subject line plus two concise bullet points). Do not run git commit or git push." \
  --allow-tool 'shell(git diff:*)' \
  --allow-tool 'shell(git status:*)' \
  --deny-tool 'shell(git commit)' \
  --deny-tool 'shell(git push)' \
  --no-auto-update
```

### 4. Local Verification Gate
```bash
git status -s && PYTHONPATH=. .venv/bin/python scripts/check_menu_invariants.py && TZ=UTC .venv/bin/pytest -q
```
- Expected output: `A  scripts/check_menu_invariants.py`, `OK: 5 items`, and `276 passed`.

## Included Files
- `scripts/check_menu_invariants.py` — the verified TeamLunch menu invariant script generated and tested in the live session.

## Practice Prompt (Continues in Stage 11 Finale)
Add a second invariant check in `scripts/check_menu_invariants.py` that fails if two `MenuItem` entries share the same `id`, run it locally, stage the change, and draft a Conventional Commit message with read-only Git tool permissions.
