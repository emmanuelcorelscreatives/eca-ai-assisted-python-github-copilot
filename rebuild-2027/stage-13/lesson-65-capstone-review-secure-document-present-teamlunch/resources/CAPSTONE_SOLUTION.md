# Lesson 65 Capstone Solution
## Stage 13 Capstone: Review, Secure, Document and Present TeamLunch

This is the recorded solution from pre-production on 2027-01-02.

## Branches

| Branch | Commit | Role |
|---|---|---|
| `main` | `6a0486d` | Release plan, before the feature merges |
| `feature/l64-dashboard-summary-admin` | `63ddda1` | Pull request #12, dashboard |
| `copilot/write-daily-order-summaries` | `2ec19e6` | Pull request #13, CSV export |
| `feature/l65-csv-safety-and-docs` | `67f1a88` | Issue #9 fix and issue #5 documentation |

`feature/l65-csv-safety-and-docs` starts from the CSV branch and merges the dashboard branch in merge commit `4cd970f`. It was pushed. No pull request was opened during pre-production.

## Local results

- Dashboard branch suite: **268 passed**.
- CSV branch suite: **267 passed**.
- After the issue #9 fix, on the combined branch: **277 passed**.

The local command used the course virtual environment because this machine's `python3` did not have pytest installed:

```bash
TZ=UTC /workspace/repos/eca-ai-assisted-python-github-copilot/.venv/bin/python -m pytest -q
```

The documented learner command remains:

```bash
TZ=UTC python3 -m pytest -q
```

## Security review

In Copilot Chat, Agent mode, the review request was:

```text
/review Review the changes on this branch compared with main for security issue 4. Check administrator access in the dashboard if it is present, CSV formula handling, and regressions. Do not change files.
```

Copilot reported one **Medium** finding, confidence 8/10: CSV report values were written without neutralizing formula-like text. Spreadsheet software may interpret values beginning with `=`, `+`, `-`, or `@` as formulas, and CSV quoting does not prevent this. The finding pointed at `report_export.py`, line 85. Copilot said no files were changed and nothing was committed.

The review was on the CSV branch, before the dashboard branch was merged into the safety branch. It did not report an administrator-access finding.

Issue #4 also asks to run secret scanning and code scanning and record the results. Those scans were not recorded in the local demo.

## Issue #9 fix

Copilot added `_sanitize_csv_text`. Text that starts with `=`, `+`, `-`, or `@` is prefixed with a single quote. `total_cents` is still written as a number from `compute_row_total_cents`.

The existing test that expected `=Example` unchanged now expects `'=Example`.

A parameterized test covers:

- `=Example`
- `+Example`
- `-Example`
- `@Example`
- a comma
- a quote
- a line break

## Issue #5 documentation

`README.md` now explains setup, testing, the administrator dashboard, and CSV export, including the single-quote prefix.

`docs/RELEASE_NOTES.md` lists:

- Administrator dashboard, pull request 12
- CSV report export, pull request 13
- CSV formula-safety fix, issue 9

Both files say order confirmation notifications from issues 3, 10 and 11 are **not delivered**.

## Commit

```text
67f1a88 Harden CSV export and document TeamLunch 1.0
```

## GitHub presentation

The GitHub.com steps are in `lesson65/LIVE_GITHUB_SCRIPT.md`. They are recorded live later. Until that recording, pull requests #12 and #13 were still open, #13 was still a draft, and there was no v1.0.0 release.

Open the docs pull request after #12 and #13 are merged. Compared with the old `main`, the safety branch still contains the dashboard and CSV feature files.

Do not move notification cards to Done unless that work is actually delivered.
