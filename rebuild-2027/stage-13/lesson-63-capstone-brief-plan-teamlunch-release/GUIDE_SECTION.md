## Lesson 63 — Capstone Brief: Plan the TeamLunch Release with Issues and a Plan (Stage 13, Lesson 3)

**Outcome:** Turn the TeamLunch 1.0 release brief into a milestone, issues, sub-issues, a Projects board, and a reviewed implementation plan.

**Practice:** Plan the release before implementing features. Lesson 64 builds one feature locally with Agent mode and delegates another to Copilot cloud agent. Lesson 65 reviews, secures, documents, and presents the release.

### Release scope

TeamLunch already supports the menu, order entry, pricing in integer cents, SQLite order storage, and text reports. TeamLunch 1.0 adds an admin dashboard, CSV export, and order confirmation notifications, followed by security and regression checks and release documentation. New payment providers and a mobile app are out of scope. The separate public capstone repository is `emmanuelcorelscreatives/teamlunch-capstone`.

### Issues, sub-issues and issue types

An issue describes the problem, the proposed change, and acceptance criteria that can be tested. A sub-issue is an issue linked to a parent. GitHub allows up to 100 sub-issues per parent and eight levels of nesting. Use **Create sub-issue** to create one, or **Add existing issue** to link an existing issue. The default issue types are Task, Bug, and Feature. Labels can add further classification.

### Milestone and Copilot

Open **Issues > Milestones > New Milestone**, enter the title and description, optionally set a due date, and click **Create milestone**. The milestone for this release is **TeamLunch 1.0**, with no due date.

At GitHub Copilot Chat, name the target as owner and repository. Copilot can draft one issue, several issues, or a parent with sub-issues; the documented feature is in public preview. In the recorded session, Copilot created the admin dashboard and CSV export issues directly without showing editable drafts. Both were Feature issues and neither was assigned. Their descriptions were reviewed and edited afterwards, and both issues were then attached to TeamLunch 1.0. Always check newly created issues against the release brief.

The notifications, security, and documentation issues were created manually with **New issue**. Each issue and sub-issue belongs to the same milestone.

For each remaining main issue, use the same form to enter a title and description, then choose the type and the **TeamLunch 1.0** milestone. Issue #3 is a Feature and remains unassigned; issues #4 and #5 are Tasks. To add a child issue, open the parent and choose **Create sub-issue**, enter its title and description, and set its type and milestone. In the recording, this form was opened on issue #1 and cancelled because its two sub-issues already existed. Issue #9 was then removed from issue #2 with **Remove sub-issue**. It remained open and was linked back to #2 through **Add existing issue**. The milestone ends with 11 open issues and 0 closed issues.

- The release contains five main issues and six sub-issues, eleven issues in total.
- Add an admin dashboard for daily TeamLunch orders (Feature)
- Sub-issue under "Add an admin dashboard for daily TeamLunch orders": Calculate the daily admin dashboard summary (Feature)
- Sub-issue under "Add an admin dashboard for daily TeamLunch orders": Restrict the TeamLunch dashboard to administrators (Feature)
- Export TeamLunch orders as CSV (Feature)
- Sub-issue under "Export TeamLunch orders as CSV": Write daily order summaries to a CSV file (Feature)
- Sub-issue under "Export TeamLunch orders as CSV": Make CSV export safe for spreadsheet users (Feature)
- Notify customers when a TeamLunch order is confirmed (Feature)
- Sub-issue under "Notify customers when a TeamLunch order is confirmed": Send one confirmation for each accepted order (Feature)
- Sub-issue under "Notify customers when a TeamLunch order is confirmed": Handle order notification failures safely (Task)
- Run security and regression checks for TeamLunch 1.0 (Task)
- Write TeamLunch 1.0 documentation and release notes (Task)

### Projects board

Open the profile picture menu, choose **Profile**, then **Projects**, and create a project. The recorded project is **TeamLunch 1.0 Capstone**. Select the issues in the repository's Issues list and use the **Projects** menu to add them in bulk. Change the view to **Board**. All eleven cards start in **Todo**. A milestone answers which work belongs to a release; a project shows where each piece of work is now.

### Delegating to Copilot cloud agent

The **Assignees** menu of an issue can assign it to Copilot cloud agent, formerly called the Copilot coding agent. Assigning Copilot starts work and creates a pull request. An optional prompt can specify files and tests. Copilot receives the issue title, description, and comments existing at assignment time; put later information on the pull request. During this planning lesson, every issue remained unassigned.

### Plan the release in VS Code

```bash
TZ=UTC python3 -m pytest -q
git status --short
```

The baseline test run passed 265 tests. In Copilot Chat, select **Plan** mode or use `/plan`, and describe the desired outcome, constraints, and verification. A suitable prompt is:

```text
/plan Plan the TeamLunch 1.0 release from docs/release-brief.md and docs/issues. Name the files, order of work, risks, and tests. Do not change application code.
```

Open the full plan and check its scope, fit with existing code, assumptions, and verification steps. Use **Approve Plan Only** to approve it without implementing it. Save a separate copy as `PLAN.md` in the project root. In the recording, the reviewed session plan was copied into the project, and `git status --short` showed only the new `PLAN.md`.

### Order of work

1. Build the admin dashboard summary and restrict dashboard access to administrators.
2. Add CSV export while preserving the existing text export.
3. Add order notifications and test them with a fake sender.
4. Run security and regression checks across all three features.
5. Update the documentation and release notes to match the delivered behavior.

Link each pull request to its issue. If implementation changes a decision, update both the issue and `PLAN.md`.
