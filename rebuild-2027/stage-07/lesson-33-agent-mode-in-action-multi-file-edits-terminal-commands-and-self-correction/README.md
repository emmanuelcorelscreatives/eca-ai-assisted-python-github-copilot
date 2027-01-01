# Lesson 33. Agent Mode in Action: Multi-File Edits, Terminal Commands and Self-Correction

**Stage 7: Agent Mode, Plan and Checkpoints in the IDE** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Review a multi-file Agent change against the refined plan.
- Read `split_group_order` line by line and confirm it reuses `split_bill_even`.
- Read the focused tests, then rerun them yourself in the VS Code integrated terminal.
- Treat self-correction as a review loop: read a real failure, let Agent correct it, and rerun the same command. Do not invent a failure.
- Keep the change only when the diff, the helper reuse, and your own test run agree.

## Practice
Continue from the Lesson 32 Implement Plan handoff. Agent edited `teamlunch/billing.py` and `tests/test_billing.py` and reported focused billing tests: 16 passed, 2 files changed (+34, −1).

```python
def split_group_order(total_cents: int, people: list[str]) -> list[tuple[str, int]]:
    """Split a total evenly and pair each person with their share in input order."""
    shares = split_bill_even(total_cents, len(people))
    return list(zip(people, shares))
```

1. Open the TeamLunch project in Visual Studio Code so the project tree, the editor, and the integrated terminal are visible together.
2. In Source Control, confirm the changed files are `billing.py` and `test_billing.py`.
3. Read `split_group_order` line by line. It calls `split_bill_even` and returns `list(zip(people, shares))`. `split_bill_even` and `split_with_tip` stay unchanged.
4. Read the focused tests: remainder 1000 cents across Ada, Ben, and Cleo expecting 334, 333, and 333; exact and zero totals; duplicate names; empty list and negative total raising `ValueError`.
5. In the integrated terminal, run:

```bash
pytest -q tests/test_billing.py
```

6. Compare the result with the Agent report. The recorded run reports **16 passed**.
7. If a real failure appears, read it, let Agent correct it, and rerun the same command. If the tests already pass, do not stage a failure.
8. Keep the edits only if the diff matches the plan, the helper reuse is correct, and your own test run agrees.

## Folders
- `challenge/teamlunch/` — the Agent result after the Lesson 32 handoff, ready for review. Focused billing tests report 16 passed.
- `solution/` — the same reviewed implementation: `split_group_order` in `teamlunch/billing.py` and the focused tests in `tests/test_billing.py`.

## Quick Verification
```bash
cd challenge/teamlunch
TZ=UTC pytest -q tests/test_billing.py

cd ../../solution
TZ=UTC pytest -q tests/test_billing.py
```
