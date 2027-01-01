# Lesson 45 — Stage 9 Finale: Agent Merge — Getting a Pull Request Ready to Merge

Stage 9 Finale of **GitHub Copilot & AI-Assisted Python Development (2027)** by Emmanuel Corels Academy.

## What You Build & Practice

In this Stage 9 Finale, we tie together the entire **Copilot in the Cloud** workflow (Issues, Cloud Sessions, cross-client handoffs, and **Agent Merge**) on a fresh real TeamLunch module, `teamlunch/daily_digest.py`:

1. **Challenge starter (`challenge/teamlunch/`):** Matches baseline commit `58bbb3a` on PR #12 (`feat/stage9-finale-daily-digest`), where `format_daily_digest()` omits the day count in the header and emits `TOTAL: $0.00` on empty input (3 failing tests in `tests/test_daily_digest.py`).
2. **Live Cloud / Agent Merge fix loop:** Delegate a tightly scoped `@copilot` fix (or enable **Watch and fix** in the PR merge box) to fix the failing Python tests without touching unrelated modules.
3. **Reference solution (`solution/teamlunch/`):** Matches Copilot's `Verified` co-authored commit `830fa45` (*"Fix daily digest header and empty total"*), adding the singular/plural day-count header, empty-input guard, and 2 extra edge-case tests (**5 focused tests**, **265 total tests**, and strict `mypy` clean).

## Included Files

- `challenge/teamlunch/` — Starter workspace with the 3 failing daily-digest tests.
- `solution/teamlunch/` — Verified reference solution after Copilot's fix.
- `templates/agent-merge-checklist.md` — Copy-pasteable Agent Merge & pre-merge verification checklist.
- `resources/stage-9-cloud-agent-cheat-sheet.pdf` — Printable one-page Stage 9 Finale cheat sheet.

## Run Locally

```bash
cd solution/teamlunch
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q tests/test_daily_digest.py
python -m pytest -q
python -m mypy --disallow-untyped-defs teamlunch/daily_digest.py
```

## Live merge note

The lesson video continues after local verification with a live VS Code segment on Pull Request 12. Workflow approval for this same-repository pull request is not available inside the GitHub Pull Requests extension, and the remote Python tests checks stayed failed because the repository workflow also runs the Lesson 36 solution suite. Pull Request 12 was already open for review. It was squash-merged into main from VS Code as commit 3aefb18, then git pull and pytest -q on main showed 265 passing tests. The solution folder still matches Copilot's fix commit 830fa45.

Workflow approval for this pull request happens on GitHub.com by a maintainer. The Lesson 36 suite is unrelated to Pull Request 12, and local verification confirmed that the pull request's own tests and the full TeamLunch suite pass. On a real team, fix or scope that workflow, or get a maintainer's sign-off, before merging with a red check.
