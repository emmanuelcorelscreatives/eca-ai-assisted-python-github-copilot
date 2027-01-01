# Lesson 38 — Review Effort Levels: Lite, Adaptive and Max, Plus Severity Filters

**Stage 8: Code Review with GitHub Copilot (2027)**  
**Goal:** Pick review effort for the risk of the change and filter by severity.

## Live Pull Request Reference (PR #6)
- **PR:** https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot/pull/6
- **Branch:** `feature/pr-38-settlement-discount-and-receipts`
- **Seeded Commit:** `fe259e4` (3 files changed: `billing.py`, `receipt_formatter.py`, `settlement.py`)
- **Live Copilot Code Review Output:** `Changes recommended`, `Review effort: Balanced`, **2 open issues** both badged **High** (`billing.py:58` missing `discount_percent > 100` upper-bound guard; `settlement.py:37` dropped remainder cent in `split_by_weights`). Copilot's `What changed in this PR` table noted `receipt_formatter.py: Adds an unused currency label` without posting a Low-severity inline open issue.
- **Live Fix Commit:** `f210fb0` (all 3 issues fixed live in VS Code; `pytest -q` -> `260 passed`, scoped `ruff check` -> `All checks passed!`, `mypy teamlunch/` -> `Success: no issues found in 21 source files`).

## Included Files
- `challenge/`: TeamLunch PR diff snapshot containing all three seeded findings:
  - **High** (`teamlunch/settlement.py`): off-by-one leftover cent loop drops 1 cent on uneven splits.
  - **High / Medium** (`teamlunch/billing.py`): missing `discount_percent > 100` upper-bound validation (flagged **High** by live Copilot PR review).
  - **Low** (`teamlunch/receipt_formatter.py`): unused local variable `currency_label` (caught by Ruff `F841`, omitted from Copilot open issues).
- `solution/`: Clean fixed versions of all three files passing all 260 pytest tests, Ruff, and Mypy (21 source files).
- `resources/effort-level-and-severity-guide.pdf`: Downloadable 2-page Effort-Level & Severity Filter Guide.

## Quick Verification Commands
```bash
pytest -q --tb=no
ruff check teamlunch/settlement.py teamlunch/billing.py teamlunch/receipt_formatter.py
mypy teamlunch/
```
