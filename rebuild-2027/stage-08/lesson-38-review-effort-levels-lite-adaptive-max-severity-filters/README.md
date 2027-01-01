# Lesson 38 — Review Effort Levels: Lite, Adaptive and Max, Plus Severity Filters

**Stage 8: Code Review with GitHub Copilot (2027)**  
**Goal:** Pick review effort for the risk of the change and filter by severity.

## Included Files
- `challenge/`: TeamLunch PR diff snapshot containing all three seeded severities:
  - **High** (`teamlunch/settlement.py`): off-by-one leftover cent loop drops 1 cent on uneven splits.
  - **Medium** (`teamlunch/billing.py`): missing `discount_percent > 100` upper-bound validation.
  - **Low** (`teamlunch/receipt_formatter.py`): unused local variable `currency_label` (Ruff `F841`).
- `solution/`: Clean fixed versions of all three files passing all 255 pytest tests, Ruff, and Mypy.
- `resources/effort-level-and-severity-guide.pdf`: Downloadable 2-page Effort-Level & Severity Filter Guide.

## Quick Verification Commands
```bash
python -m pytest -q --tb=short
ruff check teamlunch/settlement.py teamlunch/billing.py teamlunch/receipt_formatter.py
mypy teamlunch/
```
