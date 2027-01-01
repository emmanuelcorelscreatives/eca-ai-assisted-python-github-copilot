# Lesson 36. Reviewing Local Changes Before You Commit

**Stage 8: Code Review with GitHub Copilot** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Catch problems before code leaves your machine.
- Confirm a TeamLunch change is local and uncommitted with `git status`, `git diff`, and Source Control.
- Run a local review with `/review` on uncommitted TeamLunch changes in Visual Studio Code.
- Read the review finding, open the line it names, and check the tests yourself.
- Leave the change uncommitted until you have decided.

## Practice
Start from the reviewed Stage 7 state, then keep the local change uncommitted. The working tree changes `if num_people < min_people:` to `if num_people <= min_people:` in `teamlunch/billing.py`, so an order with exactly the minimum headcount skips the team discount.

1. Open the TeamLunch project in Visual Studio Code so the project tree, the editor, and the integrated terminal are visible together. The integrated terminal prompt is `corels@ecacademy-lab`.
2. Run `git status`. The recorded output says changes not staged for commit, and the modified file is `teamlunch/billing.py`.
3. Run `git diff -- teamlunch/billing.py`. The removed line is `if num_people < min_people:`. The added line is `if num_people <= min_people:`.
4. Open Source Control. `billing.py` is marked with an M, and Changes has a count of one. The Commit button is visible. Do not use it.
5. In Copilot Chat, type `/review`. The menu says **Run code review agent to analyze changes**. `/security-review` is a different command. Choose `/review` and submit it.
6. When Copilot asks to run billing tests, read the command and choose **Allow Once**. The recording has three such prompts.
7. Read the finding. The chat title is **Team discount condition error**. The severity is **Medium**. The finding says the team discount is skipped at the minimum threshold in `teamlunch/billing.py`.
8. Open the `teamlunch/billing.py` link. The editor opens line 59, and that line reads `if num_people <= min_people:`.
9. Run the tests yourself:

```bash
python -m pytest -q
```

The recorded summary is **21 failed, 234 passed**.

10. Run `git status --short`. It prints `M teamlunch/billing.py`. Run `git log -1 --oneline`. The latest commit is the reviewed Stage 7 state before this local review. Source Control still shows `billing.py` modified, and Commit is still unused.

## Folders
- `challenge/teamlunch/` — TeamLunch with the uncommitted local change in `teamlunch/billing.py` (`<` changed to `<=`), ready for the local review.
- `solution/teamlunch/` — the same local change after the review. The file is still the less-than-or-equal comparison, because this lesson reviews the change and does not commit or fix it.
- `resources/local-review-checklist.pdf` — a one-page checklist for reviewing local changes before you commit.

## Quick Verification
The challenge and the solution both contain the local `<=` change. The full suite reports failures while that change is present.

```bash
cd challenge/teamlunch
python -m pytest -q
git diff -- teamlunch/billing.py
```
