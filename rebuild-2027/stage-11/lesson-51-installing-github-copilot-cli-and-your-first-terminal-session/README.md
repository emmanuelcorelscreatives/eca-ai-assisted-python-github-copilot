# Lesson 51 — Installing GitHub Copilot CLI and Your First Terminal Session (Stage 11, Lesson 1)

Install the standalone GitHub Copilot CLI from scratch, orient read-only on the TeamLunch Python repository, and make one small diff-reviewed, test-verified change from VS Code's integrated terminal.

## Included Files
- `resources/cli-command-card.pdf` — 1-page Stage 11 CLI Command Card PDF
- `challenge/README.md` — Hands-on practice exercise
- `solution/teamlunch/formatter.py` — Verified `format_item_count(count: int) -> str` helper
- `solution/tests/test_formatter_cli.py` — Verified 5-case parametrized pytest suite

## Commands Run Live
```bash
curl -fsSL https://gh.io/copilot-install | PREFIX="$HOME/.local" bash
export PATH="$HOME/.local/bin:$PATH"
which copilot && copilot --version
copilot -p "Explain the architecture of this TeamLunch repository in 5 concise bullets, citing main modules in teamlunch/ and how tests are run." --allow-all-paths --no-auto-update
git diff teamlunch/formatter.py
.venv/bin/pytest tests/test_formatter_cli.py -v
TZ=UTC .venv/bin/pytest -q
git status -s
```
