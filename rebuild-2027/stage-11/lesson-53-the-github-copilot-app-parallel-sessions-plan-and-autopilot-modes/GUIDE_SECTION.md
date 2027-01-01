## Lesson 53 — The GitHub Copilot App: Parallel Sessions, Plan and Autopilot Modes (Stage 11, Lesson 3)

The GitHub Copilot desktop app runs several agent sessions on one repository at the same time. Each session can use its own git worktree, so the sessions do not overwrite each other's files. You still review every diff and run the tests yourself before you keep the changes.

### 1. Start a Session on a New Worktree

In the app, choose **+** next to Sessions, pick the local repository (`teamlunch_l53`), and check the composer bar before you send the prompt:

- Repository: `teamlunch_l53`
- Where to work: **Worktree master** opens a menu with **New worktree** (toggle on) or **Branch**. With New worktree on, the session gets its own directory under `~/.copilot/copilot-worktrees/teamlunch_l53/` and its own branch.
- Where it runs: **Computer** (local) or Cloud.
- Mode: **Interactive**, **Plan**, or **Autopilot**.

### 2. Session 1 — Interactive Mode

Interactive mode is "Step-by-step collaboration". Copilot stops and asks before it runs commands, so you approve each step.

Prompt used in the live session:

```text
Add summarize_order_counts(counts: list[int]) -> dict[str, int] to teamlunch/order_count.py returning total_orders, non_zero_days, and peak_orders (0 for empty list). Add unit tests in tests/test_order_count.py and run .venv/bin/pytest tests/test_order_count.py.
```

- The session renamed its branch to `emmanuelcorelscreatives-summarize-order-counts`.
- Interactive mode showed the proposed implementation and asked **Run these commands**. Choosing **Run these commands** let it write the files and run the tests.
- Result: `summarize_order_counts` added to `teamlunch/order_count.py`, with a parametrized test in `tests/test_order_count.py` covering four cases: an empty list, all-zero days, a single day, and mixed days.

### 3. Session 2 — Plan Mode (Second Worktree, in Parallel)

Plan mode is "Plan first, execute when ready". Copilot writes a plan and waits for your approval before it edits files.

```text
Add format_digest_header(team_name: str, order_count: int) -> str to teamlunch/daily_digest.py returning a header line with singular/plural order label, plus unit tests in tests/test_daily_digest.py. Verify with the main checkout's .venv/bin/pytest tests/test_daily_digest.py.
```

- The plan panel showed **Plan: format_digest_header**: the output format, the `ValueError` cases for a blank team name or a negative count, and the test cases.
- **Review plan** offers **Approve and implement this plan**, **Exit plan mode and I will prompt myself**, or **Suggest changes to the plan**. Choose **Continue** to approve.
- A worktree has no `.venv` of its own, so the tests ran with the main checkout's `.venv/bin/pytest`. Result: the focused tests and the full suite passed in the worktree.

### 4. Session 3 — Autopilot Mode (Third Worktree)

Autopilot mode is "End-to-end execution without interruption". The same Mode menu also holds **Tool permissions** (Default, Assisted, or Approve all).

```text
Add format_receipt_footer(item_count: int, currency: str = 'USD') -> str to teamlunch/receipt_formatter.py returning a formatted footer with singular/plural item count and currency, raising ValueError for negative item_count. Add unit tests in tests/test_receipt_formatter.py and verify with the main checkout's .venv/bin/pytest tests/test_receipt_formatter.py.
```

- Autopilot edited `teamlunch/receipt_formatter.py`, added tests to `tests/test_receipt_formatter.py`, and ran the tests without stopping for approval.
- The sidebar listed all three TeamLunch sessions together: Receipt footer formatter, Digest header formatting, and Summarize order counts function.

### 5. Review the Worktrees in VS Code

Open the TeamLunch folder in VS Code so the project tree, the editor, and the integrated terminal are visible together.

```bash
git worktree list
git status
git -C ~/.copilot/copilot-worktrees/teamlunch_l53/emmanuelcorelscreatives-silver-guide diff teamlunch/order_count.py
git -C ~/.copilot/copilot-worktrees/teamlunch_l53/emmanuelcorelscreatives-cautious-couscous diff teamlunch/daily_digest.py
git -C ~/.copilot/copilot-worktrees/teamlunch_l53/emmanuelcorelscreatives-urban-sniffle diff teamlunch/receipt_formatter.py
```

- `git worktree list` shows the main checkout on `master` plus one worktree per session, each on its own branch.
- `git status` in the main checkout stays clean while the sessions work.
- Read each diff line by line: the empty-list default in `summarize_order_counts`, the singular/plural label and validation in `format_digest_header`, and the `ValueError` for a negative `item_count` in `format_receipt_footer`.

### 6. Bring the Reviewed Changes Together and Run the Full Suite

```bash
for wt in emmanuelcorelscreatives-silver-guide emmanuelcorelscreatives-cautious-couscous emmanuelcorelscreatives-urban-sniffle; do
  git -C ~/.copilot/copilot-worktrees/teamlunch_l53/"$wt" diff | git apply
done
git status --short
.venv/bin/pytest -q
```

- Each session changed a different module, so the three diffs applied with no conflicts.
- `git status --short` lists the six modified files: three modules and three test files.
- Full suite after integration: `290 passed` (276 before this lesson, plus 14 new tests).

Next, Lesson 54 covers Copilot on GitHub.com and mobile, Spaces, and Copilot Memory.
