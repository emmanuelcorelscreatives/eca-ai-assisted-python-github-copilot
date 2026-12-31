# Lesson 31. Agent Mode Explained: Ask, Plan and Agent in VS Code

**Stage 7: Agent Mode, Plan and Checkpoints in the IDE** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Choose Ask, Plan, or Agent before you send a Copilot request.
- Use Ask when you want an explanation and no project edit.
- Use Plan when you want the steps written down and reviewed before any file changes.
- Use Agent when you are ready for edits, commands, and a checkpoint you can restore.
- On the Copilot harness in VS Code, find Ask and Agent in the mode picker, and find Plan in the Agent mode menu next to Interactive.

## Practice
Compare Ask, Plan, and Agent on the same TeamLunch task: add `format_kitchen_note(order_id, delivery_date)` to `teamlunch/receipt_formatter.py`. The function should return `Kitchen: ORD-104 | Delivery: 2027-03-10`.

1. In `challenge/teamlunch/`, switch Copilot Chat to **Ask** and ask it to explain the change. Confirm `git status` stays clean.
2. Keep Agent selected, open the Agent mode menu under the chat input, and choose **Plan**. Send the same task. Review the plan. Do not implement it yet. Confirm `git status` is still clean.
3. On the review panel, open the dropdown beside **Approve Plan Only** and choose **Implement Plan**. Review the new function and its test.
4. Run the focused tests, then either keep the edits or restore the last checkpoint.

## Folders & Resource
- `challenge/teamlunch/` — starter copied from the Lesson 30 solution. `format_kitchen_note` is not present yet.
- `solution/teamlunch/` — the Agent implementation recorded in Lesson 31: `format_kitchen_note` in `teamlunch/receipt_formatter.py` and `test_format_kitchen_note` in `tests/test_receipt_formatter.py`. The focused file plus the receipt formatter doctests reports 7 passed.
- `resources/ask-vs-plan-vs-agent-card.pdf` — 1-page **Ask vs Plan vs Agent** card.

## Quick Verification
```bash
cd solution/teamlunch
TZ=UTC pytest tests/test_receipt_formatter.py --doctest-modules teamlunch/receipt_formatter.py -q
```
