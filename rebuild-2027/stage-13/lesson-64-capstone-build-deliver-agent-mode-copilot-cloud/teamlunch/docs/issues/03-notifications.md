# Notify customers when a TeamLunch order is confirmed

Type: Feature

Milestone: TeamLunch 1.0

## Problem
Customers do not receive a confirmation message when TeamLunch accepts an order.

## Proposed change
Add order confirmation notifications that reuse the notifier protocol in teamlunch/payment_notifier.py.

## Acceptance criteria
- A confirmed order sends one notification with the order ID, amount in cents, and person.
- An invalid order sends no notification.
- A notification failure is reported without saving a duplicate order.
- Tests use a fake notifier and make no network calls.
