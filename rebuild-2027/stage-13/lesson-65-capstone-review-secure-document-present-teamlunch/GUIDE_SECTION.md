## Lesson 65 — Stage 13 Capstone: Review, Secure, Document and Present TeamLunch (Stage 13, Lesson 5)

**Outcome:** Review the TeamLunch changes, secure the CSV export, document the release, and present what actually shipped.

**Practice:** Repeat the finish on your own copy. Keep the notification issues honest: they were not delivered.

### Review before you merge

A release is finished when the change has been reviewed, secured, documented, and presented. Review the diff before you approve a workflow or merge.

In VS Code, check out the pull request branches, run the full suite, and ask Copilot Chat for a security review. The recorded local review found one Medium finding: CSV text that looks like a spreadsheet formula.

```bash
TZ=UTC python3 -m pytest -q
```

### Secure the CSV export

Issue 9 asks you to prefix text cells that begin with `=`, `+`, `-`, or `@` with a single quote, and to keep numeric totals as numbers. Copilot added `_sanitize_csv_text` and parameterized tests. The suite then passed: 277 passed.

The README and `docs/RELEASE_NOTES.md` say that order confirmation notifications from issues 3, 10, and 11 are not delivered.

### Copilot code review on pull request 12

On GitHub, open pull request 12, **Add admin dashboard summary and admin-only access**. In the Reviewers sidebar, next to Copilot, click **Request**. The recorded review used the default Balanced effort and took longer than half a minute.

The result was a Comment review titled **Approval recommended**. It reported no active review issues. There were no High, Medium, or Low comments. A Comment review is not a human approval.

### Approve the workflow and merge

Draft pull request 13, **Add CSV report export**, changed only `teamlunch/report_export.py` and `tests/test_report_export.py`. No workflow file changed. The merge box button was **Approve workflows to run**. TeamLunch CI succeeded in 15 seconds.

Mark the draft ready for review, then merge pull request 13. Pull request 12 had no conflicts and was merged next. Issues 6, 7, and 8 closed.

### Docs pull request, milestone, release, and board

The earlier safety branch compared against main with extra dashboard files because of a criss-cross merge. It was rebuilt as `feature/l65-csv-safety-docs-release` at `beacdb2`, with one commit and four files: `README.md`, `docs/RELEASE_NOTES.md`, `teamlunch/report_export.py`, and `tests/test_report_export.py`.

Pull request 14 was opened with the prepared title and description. Its checks passed, and it was merged, which closed issues 9 and 5.

The **TeamLunch 1.0** milestone was closed. It stayed at 45 percent, with 6 open and 5 closed issues. Issues 3, 10, 11, and 4 remain open issues.

Release **v1.0.0** was published from main with the release notes, which say notifications were not delivered.

On the project board, **Todo** has 3 cards, issues 3, 10, and 11. **Done** has 8 cards, issues 1, 2, and 4 through 9. Issue 4's card is in Done, but issue 4 itself is still open. Do not describe the board as everything Done.

### Capstone challenge

Repeat this finish: review the branches, secure the CSV export, document the release, and present the board accurately. The challenge and solution are in the lesson resources, with the master course cheat sheet.
