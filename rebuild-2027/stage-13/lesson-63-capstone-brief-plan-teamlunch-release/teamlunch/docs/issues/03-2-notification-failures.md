# Handle order notification failures safely

Type: Task

Milestone: TeamLunch 1.0

Parent: Notify customers when a TeamLunch order is confirmed

## Task
Define and test what happens when the notifier raises PaymentNotificationError.

## Acceptance criteria
- The result records that the order was saved and the notification failed.
- Retrying the notification does not save another order.
- Tests use fake notifiers only.
