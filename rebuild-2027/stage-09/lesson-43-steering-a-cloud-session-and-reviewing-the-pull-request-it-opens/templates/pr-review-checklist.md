# Copilot Pull Request Review Checklist

Use this after Copilot in the cloud opens or updates a draft pull request.

## Session
- [ ] Open the Cloud Session beside the pull request and read the steps, test results, and CodeQL result.
- [ ] If the change is incomplete, send a scoped follow-up in the session prompt box instead of starting over.
- [ ] Confirm the follow-up names the files it may touch and the behavior it must preserve.

## Pull request
- [ ] Confirm new commits are marked Verified and authored with Copilot as co-author.
- [ ] Leave workflows awaiting approval untouched until you have inspected the diff, especially anything under `.github/workflows/`.
- [ ] Request a focused change with an `@copilot` comment, or push a commit to the `copilot/` branch yourself.
- [ ] If the repository requires approvals, remember the requester's own approval of a Copilot pull request does not count. Another reviewer must approve.

## Local verification
- [ ] Check out the `copilot/` branch.
- [ ] `git log -n 4 --oneline`
- [ ] `git diff --stat origin/main...HEAD`
- [ ] Run the focused tests, the full suite, and strict mypy.
- [ ] Merge only after the diff, tests, and types match the request.
