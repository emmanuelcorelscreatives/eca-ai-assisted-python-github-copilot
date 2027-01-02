## Lesson 64 — Capstone Build: Deliver with Agent Mode and Copilot in the Cloud (Stage 13, Lesson 4)

**Outcome:** Deliver the dashboard summary and administrator-only access locally with Agent mode, open that work as a pull request, and delegate the CSV writer to Copilot cloud agent.

**Practice:** Build one feature locally and delegate another. Review both. Do not merge yet. Lesson 65 reviews, secures, documents, and presents the release.

### Agent mode in Visual Studio Code

Agent mode runs in the Chat view, beside the project tree, the editor, and the integrated terminal. Give the agent the issue, the acceptance criteria, and the constraints: keep money in integer cents, reuse the existing reporting code, add tests, and do not commit or push from the agent itself.

Manual permissions is the default. You review actions that are not already approved. When a prompt appears, check the tool name, its inputs, and the command. Choose **Allow Once** if that one call should run, or **Skip** if it should not.

The recorded local session opens the sub-issue notes for #6 and #7, creates the branch `feature/l64-dashboard-summary-admin`, and asks Agent mode to implement both issues with tests. The agent adds `teamlunch/dashboard.py` and `tests/test_dashboard.py`. The summary reuses the reporting core. A non-admin receives an access denied error before any order rows are read. The tests cover a normal day, an empty day, and denied access.

```bash
git switch -c feature/l64-dashboard-summary-admin
TZ=UTC python3 -m pytest -q
git status --short
```

The full suite passed: 268 passed. The branch was committed and pushed. The pull request was not opened from VS Code.

### Link the pull request to the issues

Put a closing keyword in the pull request description, and repeat the keyword for each issue. `Closes #6, Closes #7` links both dashboard sub-issues. Those keywords are interpreted when the pull request targets the default branch. Merging into that branch closes the linked issues. This lesson opens the pull request and reviews it. It does not merge it.

### Live pull request for the dashboard

On GitHub, the branch `feature/l64-dashboard-summary-admin` is compared with `main`. The changed files are the dashboard module and its tests. The pull request title is **Add admin dashboard summary and admin-only access**, and the description includes `Closes #6, Closes #7`.

The new pull request is **#12**. It stays open. Some checks have not completed yet, and TeamLunch CI is still in progress. It is not merged.

### Assign the CSV writer to Copilot cloud agent

Open issue **#8**, Write daily order summaries to a CSV file. The **Assignees** menu includes Copilot, but selecting Copilot there does not show the optional prompt. The recorded session clears that selection and uses **Assign to Agent**.

The optional prompt asks Copilot to implement only this CSV writer, use Python's `csv` module, keep the text export working, add tests for populated and empty exports, and leave formula-injection handling for issue #9.

The assignment is confirmed once. This is the only cloud agent task in this lesson. GitHub also assigns `emmanuelcorelscreatives`, and the issue status becomes **In Progress**. Copilot opens draft pull request **#13**. The session log shows Copilot working on the task.

Assigning an issue always creates a pull request. Copilot receives the issue title, description, and comments that already exist at assignment time. Later instructions belong on the pull request.

### Review draft pull request 13

Draft pull request **#13** is titled **Add CSV report export**. The commits view shows two verified commits:

- **Initial plan**, authored by `emmanuelcorelscreatives`.
- **Add CSV report export**, authored by `emmanuelcorelscreatives` and Copilot.

The files changed include the CSV writer, which already includes a docstring. On the conversation, the review mentions `@copilot` and asks for a short docstring that says the writer writes a header and one row per report entry, keeps the existing text export unchanged, and does not add formula-injection handling, because that belongs to issue #9. The button says **Start new session**. After the comment is submitted, it gets an eyes reaction.

One workflow is awaiting approval. It is left unapproved. By default, GitHub Actions workflows do not run automatically when Copilot pushes, so inspect the diff before allowing those workflows to run.

### Project board

The TeamLunch project board shows eight cards in **Todo**, three in **In Progress**, and none in **Done**. There is no **In Review** column, and no cards are moved in this recording. Issues #6, #7, and #8 are already in **In Progress**, and issue #9 stays in **Todo**.

### Local agent and cloud agent

Use the local agent when you want to stay beside the code, approve commands, and commit the branch yourself. Use the cloud agent when the issue is clear enough to delegate, and you are ready to review a pull request it opens. In both cases, the issue and its acceptance criteria are the brief, and you review the result. If you request changes, mention `@copilot` on that pull request, or push commits to its branch.
