# Stage 4 Challenge — Keep Every Diff Focused

## Starting state
- `challenge/teamlunch/` is the Lesson 15 solution (**103 passing tests**).
- `legacy_reports.py` still contains duplicated discount and formatting logic in `calc_rpt`, `top_sp`, and `fmt_r`.

## Your mission
1. Copy the challenge folder outside this course repository, initialize a Git repository, and commit the baseline.
2. Ask GitHub Copilot Chat in **Ask** mode about refactoring `calc_rpt`, `top_sp`, and `fmt_r` and adding `top_spenders(rows, limit=3)`. Review the mixed change and classify each hunk. You can reproduce the lesson's mixed change by copying `../resources/legacy_reports_mixed.py` over `teamlunch/legacy_reports.py`.
3. Use `git add -p teamlunch/legacy_reports.py` to stage only the refactor hunks. Also available: stage individual hunks from the VS Code Source Control diff.
4. Set aside the unstaged feature with `git stash push --keep-index`, run the unchanged tests (**103 passed**), and commit the refactor.
5. Restore the feature with `git stash pop` and write five tests for `top_spenders`: ranked results, the limit, first-seen tie-breaking, empty and skipped rows, and rejection of a non-positive limit. Run all tests (**108 passed**) and commit the feature separately.
6. Review your history with `git --no-pager log --oneline --stat -n 2` and explain what `git revert HEAD` would undo.
