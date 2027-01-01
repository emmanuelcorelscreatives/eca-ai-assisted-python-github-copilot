# Lesson 44 Challenge — Cross-Client Cloud Session Exploration & Steering

## Goal
Prove cloud session continuity across two clients (or two separate VS Code windows, or VS Code + GitHub Mobile / GitHub.com) on the TeamLunch package without editing files or repeating repository context.

## Steps
1. Open VS Code Settings (`Ctrl+,`) and confirm `chat.remoteAgentHostsEnabled` is enabled.
2. Open the **Agents** window, select **Environment → Cloud**, target your repository, and send a scoped read-only exploration prompt for `rebuild-2027/stage-07/lesson-35-stage-7-finale-build-a-feature-end-to-end-with-plan-and-agent-mode/solution/teamlunch` asking Copilot to:
   - Summarize its main modules.
   - Trace how an order is validated and formatted.
   - Suggest 3 small improvements with exact file paths (do not edit files or open a PR).
3. Approve any read-only sandbox command if Manual permissions are active, and wait for the cloud session to complete.
4. Switch completely away from the Agents window to a second client (another VS Code workspace window's **Chat → Sessions** panel, the GitHub Copilot app, GitHub Mobile, or `github.com/copilot`), locate the exact same cloud session, and open it.
5. Without repeating any file paths or repository context, send a follow-up steering prompt:
   > `Turn improvement #2 into a short implementation plan: list the exact affected files, 3 acceptance criteria, and 3 focused pytest test cases. Do not edit files or open a pull request.`
6. Confirm that the follow-up turn syncs bidirectionally back to the first client and verify locally inside `solution/teamlunch` that `git status --short` is empty and `pytest -q` passes.
