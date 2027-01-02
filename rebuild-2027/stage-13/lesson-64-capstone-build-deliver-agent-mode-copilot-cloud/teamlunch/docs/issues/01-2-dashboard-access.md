# Restrict the TeamLunch dashboard to administrators

Type: Feature

Milestone: TeamLunch 1.0

Parent: Add an admin dashboard for daily TeamLunch orders

## Task
Deny access to dashboard summaries unless the current user is an administrator.

## Acceptance criteria
- An administrator can read the summary.
- A non-admin user receives an access-denied error and no order data.
- Tests cover both allowed and denied access.
