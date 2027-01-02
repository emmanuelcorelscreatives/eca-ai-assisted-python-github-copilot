# Send one confirmation for each accepted order

Type: Feature

Milestone: TeamLunch 1.0

Parent: Notify customers when a TeamLunch order is confirmed

## Task
Send an order confirmation through the existing PaymentNotifier protocol after an order is accepted.

## Acceptance criteria
- Each accepted order produces exactly one notification.
- Invalid orders produce no notification.
