# Calculate the daily admin dashboard summary

Type: Feature

Milestone: TeamLunch 1.0

Parent: Add an admin dashboard for daily TeamLunch orders

## Task
Calculate the daily order count, revenue in integer cents, and menu item counts from existing TeamLunch report data.

## Acceptance criteria
- Reuse teamlunch/reporting_core.py where applicable.
- Return zero values for an empty day.
- Add unit tests for normal and empty input.
