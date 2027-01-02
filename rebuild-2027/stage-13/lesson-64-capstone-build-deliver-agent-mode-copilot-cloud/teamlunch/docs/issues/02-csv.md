# Export TeamLunch orders as CSV

Type: Feature

Milestone: TeamLunch 1.0

## Problem
The lunch organizer needs to open TeamLunch orders in a spreadsheet. teamlunch/report_export.py currently writes text reports only.

## Proposed change
Add a CSV export while keeping the existing text export functions working.

## Acceptance criteria
- The CSV is UTF-8 and has the columns day, person, and total_cents, mapped from the existing ReportRow fields.
- An empty report produces a file containing only the header.
- Values containing commas, quotes, or line breaks are encoded with Python's csv module.
- Text values that begin with =, +, -, or @ are prefixed with a single quote to reduce spreadsheet formula injection risk.
- Existing text export tests continue to pass.
