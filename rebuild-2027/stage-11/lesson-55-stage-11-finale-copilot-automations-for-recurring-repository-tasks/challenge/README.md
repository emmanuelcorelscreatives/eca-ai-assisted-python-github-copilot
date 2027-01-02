# Stage 11 Challenge: Weekly Missing-Tests Automation

Create a weekly Copilot automation that checks TeamLunch for missing tests and proposes additions. Then compare your plan with the solution and keep the one-page cheat sheet.

## Why a private practice repository

Copilot automations are available in private and internal repositories only. The public course repository cannot host this practice. Use a private practice repository that contains the TeamLunch lab. Do not change the public course repository from public to private just to run the demo.

## Start here

Work from a copy of the TeamLunch lab. In VS Code, keep the project tree, the code, and the integrated terminal visible together.

List the Python modules and the test files:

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

The recorded local check printed `NO TEST weekly_reports.py`. Read `teamlunch/weekly_reports.py` before you write the automation prompt. `weekly_summary` summarizes orders by day, skips incomplete rows, and returns the order count, the total in cents, and the busiest day.

## Tasks

1. Recap Stage 11: Copilot CLI, the Copilot app, and Copilot on GitHub.com, Spaces and Memory.
2. On GitHub.com, open the private practice repository. Confirm the Private label. Open Agents, then Automations.
3. Create one automation manually.
   - Name: Weekly missing tests check
   - Type: Personal
   - Trigger: Schedule, Weekly, Monday at 9:00 AM
   - Prompt: check the TeamLunch Python modules for missing tests, compare `teamlunch/` with `tests/`, name any source module that has no test, especially `teamlunch/weekly_reports.py` if it has none, propose test additions in a pull request, do not merge, and do not change unrelated files.
   - Tools: Get file, Create PR, and Commit and push changes
   - Per-run limit: 30 AI credits
4. Run it once by hand. Choose the schedule trigger, then Run now.
5. Open the Copilot cloud agent session. When it finishes, review any draft pull request. Do not merge it.
6. Review the prompt, the weekly trigger, and the selected tools.
7. Disable the automation when the practice is done.
8. Compare your notes with `solution/README.md`.

## Checklist

- Recap the CLI, the Copilot app, and GitHub.com before you automate.
- Use a private or internal repository. Do not change a public repository's visibility.
- Write a narrow prompt.
- Choose a weekly schedule.
- Limit the tools.
- Run it once by hand.
- Review any proposed tests before merge.
- Disable the automation when the practice is done.
