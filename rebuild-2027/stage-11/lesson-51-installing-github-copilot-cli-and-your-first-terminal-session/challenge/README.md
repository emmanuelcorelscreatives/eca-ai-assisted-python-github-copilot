# Lesson 51 Challenge — First Terminal Session on TeamLunch

1. Install the standalone GitHub Copilot CLI (`curl -fsSL https://gh.io/copilot-install | PREFIX="$HOME/.local" bash` or `npm install -g @github/copilot`) and confirm `copilot --version`.
2. Authenticate with `copilot login` (or configure BYOK via `COPILOT_PROVIDER_BASE_URL`).
3. Run a read-only orientation prompt: `copilot -p "Explain teamlunch/delivery_schedule.py and its tests in 4 concise bullets." --allow-all-paths`.
4. Ask Copilot CLI to add one small edge-case pytest test, then inspect `git diff` and run `TZ=UTC .venv/bin/pytest -q` locally before keeping any change.
