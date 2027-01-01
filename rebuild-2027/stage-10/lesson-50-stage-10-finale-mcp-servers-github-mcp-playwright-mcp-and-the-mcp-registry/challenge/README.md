# Stage 10 Finale Challenge — Wire Up GitHub MCP & Playwright MCP on TeamLunch

1. Copy `../templates/mcp.json` into `.vscode/mcp.json` inside your TeamLunch workspace (on macOS/Windows, omit `--executable-path` or point it to your local Chrome/Chromium binary).
2. Open `Chat: Open Customizations` in VS Code -> **Browse** -> search `@type:mcp` to explore the MCP Registry, then switch to **MCP Servers** and confirm both `github` and `playwright` appear.
3. In Copilot Chat (Agent mode), run a read-only GitHub MCP query to list open issues and the 3 most recent pull requests in your repository without editing any files.
4. Start the TeamLunch web UI locally:
   ```bash
   .venv/bin/python -m teamlunch.web_ui
   ```
5. Ask Copilot with Playwright MCP to navigate to `http://127.0.0.1:8765/?diet=vegan`, approve each tool call with **Allow Once**, confirm only vegan menu rows appear in the table, and verify that *Lentil & Avocado Salad* is marked **Sold Out**.
6. Run the local verification commands in the VS Code integrated terminal:
   ```bash
   git status -s
   .venv/bin/pytest tests/test_web_ui.py -v
   TZ=UTC .venv/bin/pytest -q
   ```
