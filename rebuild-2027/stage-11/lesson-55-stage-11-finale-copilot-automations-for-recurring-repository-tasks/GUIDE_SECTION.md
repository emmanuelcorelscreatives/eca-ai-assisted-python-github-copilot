## Lesson 55 — Stage 11 Finale: Copilot Automations for Recurring Repository Tasks (Stage 11, Lesson 5)

**Outcome:** Automate a recurring repository task on a schedule or event.

**Practice:** Create a weekly automation that checks for missing tests and proposes additions.

**Deliverable:** Stage 11 challenge and solution, plus a one-page cheat sheet.

### Stage 11 recap

Lesson 51 installed GitHub Copilot CLI and opened a first terminal session. Lesson 52 controlled what the CLI may run: allow and deny tools, draft a commit message, and write a small maintenance script. Lesson 53 used the GitHub Copilot app for parallel sessions, with Interactive and Plan modes. Lesson 54 used Copilot on GitHub.com and mobile, built a TeamLunch Space, and looked at Copilot Memory. Those surfaces start work when you ask. An automation saves the task once, then starts Copilot cloud agent when a schedule, a repository event, or the API fires.

### What Copilot automations are

GitHub documents Copilot automations as a way to run Copilot cloud agent automatically. You define a name, a type, a prompt, one or more triggers, and the tools Copilot may use.

- A personal automation is visible only to you, bills AI credits to you, and acts with your identity.
- A shared automation is visible to people with access to the repository, bills the repository owner, and acts as Copilot.
- You cannot change the type after you create it.
- Automations are stored separately from the repository contents. They are not committed to Git.

A schedule trigger runs hourly, daily, or weekly. A cron trigger names a time with cron syntax. GitHub's December 2026 changelog describes the cron trigger for automations in Copilot for JetBrains. GitHub Actions also uses cron syntax for a workflow schedule, but that is a different mechanism. Each automation run uses GitHub AI credits and GitHub Actions minutes.

Automations are available in private and internal repositories only. The course repository is public, so the live practice used a private practice repository created for this lesson. It holds the same TeamLunch lab. The course repository stays public.

### Local check in VS Code

Before creating the automation, the local TeamLunch copy was opened in VS Code. The project tree, the code, and the integrated terminal stayed visible. The inventory compared modules under `teamlunch/` with test files under `tests/`. It printed `NO TEST weekly_reports.py`.

`weekly_summary` in `teamlunch/weekly_reports.py` summarizes orders by day, skips incomplete rows, and returns the order count, the total in cents, and the busiest day.

### Live GitHub.com practice

The live recording opened the private practice repository, showed the Private label, then opened Agents and Automations.

The automation was created manually:

- Name: Weekly missing tests check
- Type: Personal
- Trigger: Schedule, Weekly, Monday at 9:00 AM GMT+1
- Tools: Get file, Create PR, Commit and push changes
- Per-run limit: 30 AI credits

The prompt asked Copilot to check the TeamLunch Python modules for missing tests, compare files under `teamlunch/` with files under `tests/`, name any source module that has no test, especially `teamlunch/weekly_reports.py` if it has none, propose test additions in a pull request, not merge, and not change unrelated files.

The automation was run with the schedule trigger and Run now. The cloud agent session opened draft pull request #1, "Add tests for uncovered TeamLunch modules", which added `tests/test_weekly_reports.py` and `tests/test_format_hook_demo.py`. The session reported 11 focused tests and all 287 suite tests passed, and it used 1.3 AI credits. The pull request was not merged. The automation was then disabled.

### Review and safety

- Grant only the tools the task needs.
- Do not put secrets in the prompt.
- By default, GitHub Actions workflows do not run on a pull request opened by Copilot until a user with write access approves them.
- Review proposed tests before merge.
- Disable a demo automation when the practice is done.

### Stage 11 challenge

Create a weekly automation that checks for missing tests and proposes additions, compare it with the solution, and keep the one-page cheat sheet. Use a private or internal repository. Do not change a public repository's visibility just to force the demo.

Next, Stage 12 reviews security and code quality with Copilot.
