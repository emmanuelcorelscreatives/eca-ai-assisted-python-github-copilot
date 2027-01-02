# Make CSV export safe for spreadsheet users

Type: Feature

Milestone: TeamLunch 1.0

Parent: Export TeamLunch orders as CSV

## Task
Prevent spreadsheet applications from interpreting exported text as formulas.

## Acceptance criteria
- Prefix text cells beginning with =, +, -, or @ with a single quote.
- Keep numeric totals as numbers.
- Add parameterized tests for each unsafe prefix, commas, quotes, and line breaks.
