# Lesson 50 — Stage 10 Finale: MCP Servers — GitHub MCP, Playwright MCP and the MCP Registry

**Stage 10 — Customizing Copilot: Instructions, Prompts, Agents, Skills and MCP (Lesson 5 of Stage 10 — Stage 10 Finale)**

Tie all five Stage 10 customization layers together and connect GitHub Copilot in Visual Studio Code to live external tools with Model Context Protocol (MCP) servers.

## What This Finale Covers
1. **MCP Registry in 2027 VS Code:** Open `Chat: Open Customizations` -> **Browse** -> filter with `@type:mcp`, and inspect **MCP Servers** (Built-in `github-mcp-server`, User, and Workspace servers).
2. **Workspace MCP configuration (`.vscode/mcp.json`):**
   - **GitHub MCP** (`type: "http"`, `url: "https://api.githubcopilot.com/mcp/"`) — signed-in GitHub OAuth with zero PATs stored in files.
   - **Playwright MCP** (`type: "stdio"`, `npx -y @playwright/mcp@latest --headless --isolated`) — isolated local headless Chrome for live UI checks.
3. **Live end-to-end verification on TeamLunch:**
   - Querying real open issues and recent pull requests directly inside Copilot Chat via GitHub MCP (0 file edits).
   - Serving `python -m teamlunch.web_ui` on `http://127.0.0.1:8765`, approving Playwright MCP tool calls with **Allow Once**, confirming the **Sold Out** badge on *Lentil & Avocado Salad*, selecting *Jollof Rice & Grilled Chicken* (qty 4), clicking **Calculate Total**, and verifying `$54.00` subtotal -> `-$5.40` (10% group discount) -> `$48.60` final total.
4. **Stage 10 Decision Map:** When to use repository instructions (L46), path-specific instructions & `AGENTS.md` (L47), reusable prompt files (L48), custom agents / skills / hooks (L49), and MCP servers (L50).

## Folder Contents
- `templates/mcp.json` — team-shareable `.vscode/mcp.json` template (GitHub MCP + Playwright MCP, zero hardcoded tokens)
- `challenge/README.md` — hands-on Stage 10 Finale challenge
- `solution/` — verified `.vscode/mcp.json`, `teamlunch/web_ui.py`, and `tests/test_web_ui.py`
- `resources/stage-10-mcp-cheat-sheet.pdf` — 1-page printable Stage 10 MCP Servers Cheat Sheet PDF
