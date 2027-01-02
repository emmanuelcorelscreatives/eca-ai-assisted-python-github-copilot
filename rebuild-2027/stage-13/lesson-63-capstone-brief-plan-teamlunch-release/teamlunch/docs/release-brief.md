# TeamLunch 1.0 — Capstone Release Brief

Milestone: **TeamLunch 1.0**

## Starting point
This starter is the TeamLunch solution from Lesson 35. It already includes
the menu, order entry, pricing in integer cents, SQLite order storage,
weekly reports, text report export, and payment notifications.

## Goal
Give the lunch organizer one reliable way to manage the team's daily orders.

## In scope
1. Admin dashboard: daily order count, revenue, and popular menu items.
2. CSV export: export order summaries for a spreadsheet.
3. Order notifications: confirm accepted orders, using a fake sender in tests.
4. Security and regression checks.
5. Release documentation.

## Out of scope
- New payment providers.
- A mobile app.

## Constraints
- Keep money in integer cents.
- Preserve existing public functions and existing tests.
- Use sample data only. Never commit secrets.
- Each sub-issue should fit in one pull request.

## Delivery
- Lesson 63: plan only. Create issues, a Projects board, and PLAN.md.
- Lesson 64: build one feature locally with Agent mode and delegate another to Copilot cloud agent.
- Lesson 65: review, secure, document, and present the release.
