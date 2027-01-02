# Lesson 65 Capstone Challenge
## Stage 13 Capstone: Review, Secure, Document and Present TeamLunch

Repository: `emmanuelcorelscreatives/teamlunch-capstone`

You are finishing the TeamLunch 1.0 release planned in Lesson 63 and started in Lesson 64.

## Starting state

- Pull request #12 adds the admin dashboard from `feature/l64-dashboard-summary-admin`. It is open and not merged. It links issues #6 and #7.
- Pull request #13 is Copilot's draft, "Add CSV report export", from `copilot/write-daily-order-summaries`. It links issue #8. One TeamLunch CI workflow is waiting for approval.
- Issue #4 asks for security and regression checks.
- Issue #9 asks to make CSV export safe for spreadsheet users.
- Issue #5 asks for TeamLunch 1.0 documentation and release notes.
- Issues #3, #10 and #11 ask for order confirmation notifications. They are not implemented.
- The milestone is **TeamLunch 1.0**.
- The project board is https://github.com/users/emmanuelcorelscreatives/projects/2

## Challenge

1. Fetch the repository and check out both pull request branches. Run the full suite on each branch:

```bash
git fetch origin
git switch feature/l64-dashboard-summary-admin
TZ=UTC python3 -m pytest -q
git switch copilot/write-daily-order-summaries
TZ=UTC python3 -m pytest -q
```

2. In VS Code, with Agent selected in Copilot Chat, use `/review` to review the changes for issue #4. Ask it to check administrator access, CSV formula handling, and regressions, and not to change files.

3. Create `feature/l65-csv-safety-and-docs`. Base it on the CSV branch, and include the dashboard branch if you want the documentation to describe both features.

4. With Copilot's help, fix issue #9:
   - Prefix text cells beginning with `=`, `+`, `-`, or `@` with a single quote.
   - Keep numeric totals as numbers.
   - Add parameterized tests for each unsafe prefix, commas, quotes, and line breaks.

5. Run the full suite again. Review the diff before you keep the changes.

6. With Copilot's help, complete issue #5:
   - Update `README.md` with setup, testing, the admin dashboard, and CSV export.
   - Add release notes that list each delivered feature and link its pull request.
   - Use sample data only.
   - Do not claim that notifications were delivered.

7. Commit and push `feature/l65-csv-safety-and-docs`. Do not open the pull request until #12 and #13 are merged.

8. On GitHub:
   - Request a Copilot code review on pull request #12 and read the comments.
   - Review the diff on pull request #13, including `.github/workflows/`, before you approve a waiting workflow.
   - Mark #13 ready for review, then merge #13 and #12.
   - Open the pull request for `feature/l65-csv-safety-and-docs`.
   - Close the **TeamLunch 1.0** milestone.
   - Publish release **v1.0.0** with the release notes.
   - Update the project board to match the work that was actually delivered.

## Acceptance checks

- The CSV writer prefixes unsafe text and leaves numeric totals unchanged.
- The tests cover `=`, `+`, `-`, `@`, commas, quotes, and line breaks.
- The documentation matches the code.
- Notifications are described as not delivered.
- No secrets are committed.
