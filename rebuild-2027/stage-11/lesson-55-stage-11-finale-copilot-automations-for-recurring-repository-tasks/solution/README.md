# Stage 11 Challenge solution

The live GitHub.com recording created and ran this automation in the private practice repository `teamlunch-automations-lab`, which holds the TeamLunch lab. The public course repository stayed public.

## Local check

The VS Code recording opened `teamlunch/weekly_reports.py` and ran the module inventory in the integrated terminal. The inventory printed `NO TEST weekly_reports.py`. Most other modules printed `HAS TEST`.

## Automation that was created

- Name: Weekly missing tests check
- Type: Personal
- Trigger: Schedule, Weekly, Monday at 9:00 AM GMT+1
- Model shown: Copilot Fusion - Standard
- Tools: Get file, Create PR, Commit and push changes
- Per-run limit: 30 AI credits
- Prompt: Check the TeamLunch Python modules in this repository for missing tests. Compare files under teamlunch/ with files under tests/. Name any source module that has no test, especially teamlunch/weekly_reports.py if it has none. Propose test additions in a pull request. Do not merge. Do not change unrelated files.

No cron trigger was offered on the GitHub.com form. The schedule used the built-in weekly option.

## Run and result

The automation was run by hand with the schedule trigger and Run now. The Copilot cloud agent session compared source modules with test filenames and proposed tests.

Draft pull request #1, "Add tests for uncovered TeamLunch modules", added:

- `tests/test_weekly_reports.py` (+97)
- `tests/test_format_hook_demo.py` (+21)

The session summary reported 11 focused tests and all 287 suite tests passed, and the run used 1.3 AI credits. The pull request was not merged.

## After the run

The automation was disabled. The confirmation said it would no longer run. The status changed to Disabled. The draft pull request stayed unmerged.

## Review notes

- Personal means only you can see the automation, AI credits are charged to you, and actions use your identity.
- Grant only the tools the task needs.
- Do not put secrets in the prompt.
- A proposal is not finished work until you review it.
