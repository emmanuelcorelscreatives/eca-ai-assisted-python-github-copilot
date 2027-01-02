# Lesson 64 — Capstone Build: Deliver with Agent Mode and Copilot in the Cloud

Stage 13, Lesson 4 of the 2027 GitHub Copilot and AI-Assisted Python Development course.

Objective: deliver the dashboard summary and administrator-only access locally with Agent mode, open that work as a pull request, and delegate the CSV writer to Copilot cloud agent.

## What the lesson shows

- A live VS Code Agent mode session that implements issues #6 and #7 on `feature/l64-dashboard-summary-admin`, with tests. The suite passed: 268 passed. The branch was pushed, and the pull request was not opened from VS Code.
- Live GitHub pull request #12, titled Add admin dashboard summary and admin-only access, with `Closes #6, Closes #7`. It stays open. TeamLunch CI is still in progress, and it is not merged.
- Issue #8 assigned to Copilot through Assign to Agent, with an optional prompt. GitHub also assigns emmanuelcorelscreatives, and the issue status becomes In Progress. Copilot opens draft pull request #13.
- Review of draft pull request #13: two verified commits, the CSV writer docstring, an `@copilot` change request submitted with Start new session, an eyes reaction, and one workflow left awaiting approval.
- The TeamLunch project board showing eight cards in Todo, three in In Progress, and none in Done. There is no In Review column, and no cards are moved in the recording.

## Lab

`teamlunch/` contains the recorded branch `feature/l64-dashboard-summary-admin`.

```bash
TZ=UTC python3 -m pytest -q
git status --short
```

## Deliverables

- `lesson64_master_4k.mp4`
- `lesson64_master_4k.srt` and `lesson64_master_4k.vtt`
- `lesson64_short_9x16.mp4`
- `publish_copy.md`
- Thumbnails in `resources/thumbnails/`, outfit honey-amber
