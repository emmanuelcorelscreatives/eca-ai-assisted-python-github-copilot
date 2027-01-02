# Lesson 55 — Stage 11 Finale: Copilot Automations for Recurring Repository Tasks

**Stage 11, Lesson 5 of 5** — GitHub Copilot & AI-Assisted Python Development (2027)

## What You Learn
- Recapping Stage 11: Copilot CLI, the GitHub Copilot app, and Copilot on GitHub.com, Spaces and Memory.
- What a Copilot automation is, and how Personal and Shared automations differ.
- How schedule triggers work, and how a cron trigger differs from a GitHub Actions schedule.
- Creating a weekly Personal automation that checks TeamLunch for missing tests and proposes additions, running it once by hand, reviewing its draft pull request, and disabling it afterwards.

## Included Files
- `teamlunch/` — the TeamLunch lab used for the local missing-tests check (same baseline as the private practice repository).
- `challenge/README.md` — the Stage 11 challenge: create a weekly automation that checks for missing tests and proposes additions.
- `solution/README.md` — the automation that was created and run in the live recording, with its result.
- `resources/stage-11-automations-cheat-sheet.pdf` — the one-page Stage 11 cheat sheet.
- `GUIDE_SECTION.md` — the Lesson 55 section of the commands guide.
- [Commands and explanations](../../../COMMANDS_AND_EXPLANATIONS.md) — Lesson 55 section.
- [PDF guide](../../resources/COMMANDS_AND_EXPLANATIONS.pdf).

## Why a Private Practice Repository
Copilot automations are available in private and internal repositories only. The course repository is public, so the live GitHub.com practice was recorded in a private practice repository that holds this TeamLunch lab. Do not change the public course repository to private just to run the demo.

## Local Check
Open `teamlunch/` in VS Code so the project tree, the code, and the integrated terminal are visible together, then list modules and test files:

```bash
python3 - <<'PY'
from pathlib import Path
mods = sorted(p.name for p in Path("teamlunch").glob("*.py") if p.name != "__init__.py")
tests = " ".join(p.name for p in Path("tests").glob("test_*.py"))
for m in mods:
    stem = m[:-3]
    print(("HAS TEST " if stem in tests else "NO TEST ") + m)
PY
```

The recorded check printed `NO TEST weekly_reports.py`.

To run the test suite:

```bash
cd teamlunch
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt pytest
.venv/bin/pytest -q
```

## The Automation from the Live Recording
- Name: Weekly missing tests check
- Type: Personal
- Trigger: Schedule, Weekly, Monday at 9:00 AM GMT+1 (no cron trigger was offered on the form)
- Tools: Get file, Create PR, Commit and push changes
- Per-run limit: 30 AI credits

The automation was run with the schedule trigger and **Run now**. The Copilot cloud agent session opened draft pull request #1, "Add tests for uncovered TeamLunch modules", adding `tests/test_weekly_reports.py` and `tests/test_format_hook_demo.py`. The session reported 11 focused tests and all 287 suite tests passed, and used 1.3 AI credits. The pull request was not merged, and the automation was then disabled.

## Checklist
- Recap the CLI, the Copilot app, and GitHub.com before you automate.
- Use a private or internal repository. Do not change a public repository's visibility.
- Write a narrow prompt and choose a weekly schedule.
- Limit the tools. Run it once by hand.
- Review any proposed tests before merge.
- Disable the automation when the practice is done.

Next, Stage 12 reviews security and code quality with Copilot.
