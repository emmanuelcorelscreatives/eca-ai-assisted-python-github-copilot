# Lesson 41 — Copilot in the Cloud Explained (Formerly the Copilot Coding Agent)

**Stage 9: Copilot in the Cloud — Delegating Issues to Pull Requests**

This lesson introduces **Copilot in the Cloud** (formerly the **Copilot coding agent**) and demonstrates an end-to-end live cloud delegation workflow against this repository.

## What You Will Learn

1. How **Copilot in the Cloud** differs from local VS Code Agent mode — asynchronous execution in an isolated GitHub-hosted cloud sandbox while your local IDE stays free.
2. When to choose **Cloud Sandbox** (zero-setup default, cross-client handoff) vs. **GitHub Actions** (`copilot-setup-steps.yml`, self-hosted or Windows runners) vs. **Local Agent mode** (interactive pairing).
3. GitHub's four built-in security guardrails: isolated branch restrictions (`copilot/` prefix), draft pull requests by default, **no automatic CI workflow execution without maintainer approval**, and explicit human review before merge.
4. How to delegate a scoped GitHub issue to Copilot directly from VS Code, monitor the Draft PR and `Verified` commits, iterate asynchronously with `@copilot` PR comments, check out the PR branch locally, and verify it with `pytest`, `ruff`, and `mypy`.

## Live Demo Trace (Recorded Against This Repository)

- **GitHub Issue:** [#8 — `feat(teamlunch): add format_weekly_csv_row helper with unit tests (Lesson 41)`](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot/issues/8)
- **Copilot Draft Pull Request:** [#9 — `Add weekly CSV row formatter`](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot/pull/9)
- **Copilot Branch:** `copilot/feat-teamlunch-add-format-weekly-csv-row-helper`
- **Verified Commits:**
  - `1c40f2a` — `Initial plan` (`Verified`)
  - `4f1de93` — `Add weekly CSV row formatter and tests` (`Verified`)
- **Security Guardrail Observed Live:** `2 workflows awaiting approval — A maintainer must approve them before they run.`
- **Live `@copilot` Iteration Comment:** Requested a docstring note confirming integer-cent arithmetic with no floating-point rounding plus a zero-cents unit test directly on PR #9.
- **Local Deterministic Verification (After Checkout in VS Code):**
  - `pytest -v tests/test_receipt_formatter.py` → **11 passed in 0.04s**
  - `pytest -q` → **268 passed in 0.71s** (zero regressions)
  - `ruff check teamlunch/receipt_formatter.py tests/test_receipt_formatter.py` → Copilot's new code in `receipt_formatter.py` has 0 lint issues; flagged 2 pre-existing `UP017` (`datetime.UTC`) lines in older tests
  - `mypy teamlunch/receipt_formatter.py` → **Success: no issues found in 1 source file**

## Lesson Files

- `resources/copilot-in-the-cloud-architecture-guide.pdf` — 2-page architecture reference covering the Cloud Sandbox lifecycle, runtime comparison table, security guardrails, and delegation checklist.
- `challenge/issue_spec_template.md` — Copy-pasteable GitHub issue template for delegating a well-scoped feature to Copilot in the Cloud.
- `solution/pr_review_and_gate_checklist.md` — Step-by-step checklist for reviewing a Copilot Draft PR, iterating with `@copilot`, and verifying locally before approving CI workflows or merging.
