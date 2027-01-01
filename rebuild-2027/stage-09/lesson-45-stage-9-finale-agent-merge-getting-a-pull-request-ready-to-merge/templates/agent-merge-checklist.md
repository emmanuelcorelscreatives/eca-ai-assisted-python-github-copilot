# Stage 9 Finale — Agent Merge & Pre-Merge Verification Checklist

Use this copy-pasteable checklist whenever you enable **Agent Merge** (**Watch and fix**) or delegate a PR fix to Copilot in the cloud.

## 1. Prerequisites & Governance
- [ ] Paid GitHub Copilot plan active (AI credits bill to the **PR author**, even if another teammate enables Agent Merge).
- [ ] Repository **Enable automations** policy enabled.
- [ ] PR is on a branch in the same repository (not a fork PR and not a stacked PR).
- [ ] Optional auto-enroll: Personal (`Settings → Copilot → Cloud`) or repo/org policy (`Settings → Pull requests → Policies`).

## 2. Select Only the Watch-and-Fix Actions You Need
- [ ] **Fix failed Actions workflows**
- [ ] **Resolve merge conflicts**
- [ ] **Address review feedback** (users with write access)
- [ ] **Address Copilot code review feedback**
- [ ] **Address code scanning alerts** (GitHub Advanced Security)

## 3. Scoped `@copilot` Fix Prompt Template
```text
@copilot Please fix the failing Python tests in daily_digest.py on this PR.
Update format_daily_digest so the header includes "(N days)" or "(1 day)"
based on len(summary["by_day"]), and omit the TOTAL line when rows is empty.
Keep scope strictly to daily_digest.py and test_daily_digest.py, and run
pytest and mypy to verify.
```

## 4. Human Review & Local Verification Gate (Before Approving Workflows or Merging)
- [ ] Inspect the **Cloud Session** summary and PR timeline events.
- [ ] Confirm Copilot's commit is **Verified** and co-authored, and review the diff file by file.
- [ ] Remember: **Agent Merge is NOT Auto-merge** and never replaces human review.
- [ ] Run local verification on the pulled branch:
```bash
git log -n 3 --oneline
git diff --stat origin/main...HEAD
python -m pytest -q tests/test_daily_digest.py
python -m pytest -q
python -m mypy --disallow-untyped-defs teamlunch/daily_digest.py
```
- [ ] Approve pending GitHub Actions workflows only after inspecting the diff.
- [ ] To stop Agent Merge at any time, choose **Unassign Copilot** on the PR.
