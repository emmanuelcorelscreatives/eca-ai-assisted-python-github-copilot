# Lesson 32. Plan First: Designing a Feature with the Plan Agent

**Stage 7: Agent Mode, Plan and Checkpoints in the IDE** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Produce an implementation plan before any code changes.
- Read a plan for the function, the files, the helper to reuse, the tests, and the behavior that must stay the same.
- Refine a vague plan while `git status` is still clean.
- Hand the refined plan to Agent with **Implement Plan**, and leave the multi-file implementation for Lesson 33.

## Practice
Design a TeamLunch group-order split before Agent edits the project. The new helper is `split_group_order(total_cents, people)`. It should reuse `split_bill_even`, return each name with that person's share in cents, keep the input order, and leave `split_bill_even` and `split_with_tip` unchanged.

1. In `challenge/teamlunch/`, keep **Agent** selected. Open the Agent mode menu under the chat input and switch **Interactive** to **Plan**.
2. Ask Plan to design `split_group_order` before editing any files. Include reuse of `split_bill_even`, pairing each name with its share, and focused tests.
3. Open **Open Full Plan** and read the plan line by line. Run `git status` in the integrated terminal and confirm the working tree is still clean.
4. If a step is missing, send feedback that asks Plan to reuse `split_bill_even`, keep the original name order, add a focused test for 1000 cents across three people expecting 334, 333, and 333, leave `split_bill_even` and `split_with_tip` unchanged, and raise `ValueError` for an empty list.
5. Read the updated plan. Confirm the files are still unchanged.
6. Only then choose **Implement Plan**. The dropdown beside it offers **Implement with Autopilot** and **Approve Plan Only**. Lesson 33 follows the implementation.

## Folders & Resource
- `challenge/teamlunch/` — starter copied from the Lesson 31 challenge. `split_group_order` is not present yet. The billing tests report 12 passed.
- `solution/teamlunch/` — the Agent result after **Implement Plan** in the Lesson 32 recording: `split_group_order` in `teamlunch/billing.py` and focused tests in `tests/test_billing.py`. The focused billing tests report 16 passed. The lesson itself stops at the handoff, before treating that result as finished.
- `resources/plan-template.pdf` — 1-page **Plan template**.

## Quick Verification
```bash
cd challenge/teamlunch
TZ=UTC pytest -q tests/test_billing.py

cd ../../solution
TZ=UTC pytest -q tests/test_billing.py
```
