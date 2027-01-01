# PR Review & Local Deterministic Gate Checklist (Lesson 41 Solution)

Follow this checklist for every Draft PR opened by **Copilot in the Cloud** (demonstrated live on PR #9):

## 1. Inspect the Draft PR Timeline First
- Confirm the branch uses the `copilot/` prefix (`copilot/feat-teamlunch-add-format-weekly-csv-row-helper`).
- Confirm the PR links the originating issue (`Fixes #8`).
- Verify commit signatures (`1c40f2a Initial plan [Verified]`, `4f1de93 Add weekly CSV row formatter and tests [Verified]`).
- Note that GitHub pauses Actions workflows (`2 workflows awaiting approval`) until a maintainer explicitly approves them.

## 2. Review the Diff & Iterate with `@copilot`
- Inspect every changed file in VS Code's **Pull Request** diff view (`teamlunch/receipt_formatter.py`, `tests/test_receipt_formatter.py`).
- If anything is missing (e.g., docstring clarity or an edge-case test), leave a focused `@copilot` comment on the PR timeline:
  > `@copilot Please add a docstring note confirming integer-cent arithmetic with no float rounding, and add a unit test for zero cents (0 -> 0.00).`

## 3. Check Out Locally & Run Deterministic Quality Gates
Click **Checkout** on the PR in VS Code (or run `gh pr checkout 9`), then run:

```bash
git status -sb && git log -3 --oneline
pytest -v tests/test_receipt_formatter.py
pytest -q
ruff check teamlunch/receipt_formatter.py tests/test_receipt_formatter.py
mypy teamlunch/receipt_formatter.py
```

Only approve CI workflows and mark the PR **Ready for Review** once every deterministic gate matches your team's standards.
