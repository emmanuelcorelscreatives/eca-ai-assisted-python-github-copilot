# Lesson 44 — Continuing Cloud Sessions Across VS Code, the Copilot App and Mobile

**Stage 9: Copilot in the Cloud — Delegating Issues to Pull Requests**

This lesson demonstrates how GitHub Copilot **cloud sandbox sessions** decouple execution from any single device or window so you can start work in one client and continue or steer the exact same session across **Visual Studio Code**, the **GitHub Copilot app**, **GitHub Mobile**, **GitHub.com**, and **Copilot CLI** without repeating repository context.

## What You Will Learn

1. **The Four-Client Handoff Flow:** Start in the GitHub Copilot app or VS Code (`Environment -> Cloud`), close your laptop and steer from GitHub Mobile, review session logs on `github.com/copilot`, and finish in VS Code or Copilot CLI (`/sessions`, `/resume`, `copilot --connect=<session-or-task-id>`).
2. **Copilot App Controls:** Repository-grouped sidebar, Environment (`This computer` vs. `Cloud`), Workspace (`New worktree` vs. `Current checkout`), and Session Modes (`Interactive`, `Plan`, `Autopilot`).
3. **GitHub Mobile & Session Visibility Rules:** Launching and filtering Agent sessions on Mobile; why you must choose **Cloud** upfront (environments cannot be switched mid-session); Cloud sessions (shared by default on the repo Agents tab, archivable, not deletable) vs. Local sessions (private by default, deletable); and Cloud Session vs. GitHub Environments vs. SSH/Dev Tunnels.
4. **Live VS Code Continuity Walkthrough:** Verifying `chat.remoteAgentHostsEnabled`, starting a live read-only Cloud exploration session on TeamLunch in the Agents window (7 steps in 28s), resuming that exact same cloud session in a second VS Code window, steering improvement #2 into a concrete implementation plan with pytest cases in 8s with zero repeated file paths, confirming bidirectional sync, auditing a cloud PR session log directly inside VS Code, and verifying local workspace cleanliness (`pytest -q`: 260 passed in 0.47s).

## Included Files

- `resources/cross-client-cloud-sessions-guide.pdf` — 1-page printable Cross-Client Cloud Sessions Quick Reference.
- `challenge/README.md` — Hands-on cross-client exploration and no-repeat steering challenge on TeamLunch.
- `solution/README.md` — Verified reference walkthrough, expected session outputs, and local verification commands.
