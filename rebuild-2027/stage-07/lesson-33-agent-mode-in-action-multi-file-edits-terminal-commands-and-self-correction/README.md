# Lesson 33. Agent Mode in Action: Multi-File Edits, Terminal Commands and Self-Correction

**Stage 7: Agent Mode, Plan and Checkpoints in the IDE** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Review a multi-file Agent change against the refined plan.
- Read `split_group_order` line by line and confirm it reuses `split_bill_even`.
- Watch a live Agent follow-up edit more than one file and request a terminal task.
- Approve pytest, strict mypy, and ruff in the integrated terminal, then read the real output.
- Treat self-correction as a review loop: Agent reads a real failure, changes the code, and reruns the checks.
- Keep the change only after the files, the approval, the failure, and the green rerun agree.

## Practice
Continue from the Lesson 32 Implement Plan handoff. Agent edited `teamlunch/billing.py` and `tests/test_billing.py` and reported focused billing tests: 16 passed, 2 files changed (+34, −1).

The handoff implementation is:

```python
def split_group_order(total_cents: int, people: list[str]) -> list[tuple[str, int]]:
    """Split a total evenly and pair each person with their share in input order."""
    shares = split_bill_even(total_cents, len(people))
    return list(zip(people, shares))
```

1. Open the TeamLunch project in Visual Studio Code so the project tree, the editor, and the integrated terminal are visible together.
2. In Source Control, confirm the changed files are `billing.py` and `test_billing.py`.
3. Read `split_group_order` line by line. It calls `split_bill_even` and returns `list(zip(people, shares))`. `split_bill_even` and `split_with_tip` stay unchanged.
4. Read the focused tests: remainder 1000 cents across Ada, Ben, and Cleo expecting 334, 333, and 333; exact and zero totals; duplicate names kept with shares 2 and 1; empty list and negative total raising `ValueError`.
5. In Agent mode, ask for a follow-up: a blank or whitespace-only name raises `ValueError` mentioning name, update the docstring, add focused tests, reject duplicate names with `ValueError`, leave `split_bill_even` and `split_with_tip` unchanged, and run pytest, strict mypy, and ruff in the integrated terminal before finishing.
6. The duplicate-name request is an honest conflict with the earlier test that kept duplicate names. In the recording, Agent replaced that retaining test before the first check, so pytest did not fail.
7. When Agent asks to create and run a terminal task, read the approval prompt and choose **Allow Once**.
8. The first approved run reports 19 passed and mypy success, then ruff fails with I001 because the import block in `tests/test_billing.py` is missing the blank line after `import pytest`. The task exits with code 1.
9. Agent reads that ruff error, adds the blank line in `tests/test_billing.py`, and reruns the same checks. The rerun reports 19 passed, mypy success, and `All checks passed!`.
10. Keep the edits only after you have read the files, the approval, the ruff failure, and the green rerun.

The follow-up implementation is:

```python
def split_group_order(total_cents: int, people: list[str]) -> list[tuple[str, int]]:
    """Split a total in input order; reject blank or duplicate names with ValueError."""
    shares = split_bill_even(total_cents, len(people))
    if any(not name.strip() for name in people):
        raise ValueError("name must not be blank")
    if len(set(people)) != len(people):
        raise ValueError("duplicate names are not allowed")
    return list(zip(people, shares))
```

## Folders
- `challenge/teamlunch/` — the Agent result after the Lesson 32 handoff, ready for review. Focused billing tests report 16 passed.
- `solution/` — the live follow-up result: blank and duplicate names raise `ValueError`, with the corrected import block. Focused billing tests report 19 passed.

## Quick Verification
```bash
cd challenge/teamlunch
TZ=UTC pytest -q tests/test_billing.py

cd ../../solution
TZ=UTC pytest -q tests/test_billing.py
python -m mypy --strict teamlunch/billing.py
python -m ruff check teamlunch/billing.py tests/test_billing.py
```
