# Add an admin dashboard for daily TeamLunch orders

Type: Feature

Milestone: TeamLunch 1.0

## Problem
The lunch organizer cannot see the daily order count, revenue, and popular menu items in one place.

## Proposed change
Add an admin-only dashboard summary built from the existing reporting data in teamlunch/reporting_core.py and teamlunch/weekly_reports.py.

## Acceptance criteria
- The dashboard shows the order count, total revenue in integer cents, and the number of times each menu item was ordered for a selected day.
- An empty day shows zero orders, zero revenue, and no menu items.
- Only an administrator can access the dashboard.
- Tests cover a normal day, an empty day, and a non-admin user.
