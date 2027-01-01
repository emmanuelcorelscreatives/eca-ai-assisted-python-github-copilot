---
name: Copilot Cloud Agent Task
about: Well-scoped task ready to assign to GitHub Copilot in the cloud
title: "feat(teamlunch): "
labels: ["copilot-task"]
---

## Problem / Goal
Describe the exact behavior to add or fix in plain language.

## Target Files
- Create or edit: `<exact/path/to/module.py>`
- Reuse existing helpers: `<module.helper_name>`
- Add unit tests: `<exact/path/to/test_module.py>`

## Acceptance Criteria
- [ ] Exact function signature, types, and return format
- [ ] Edge cases and validation errors explicitly specified
- [ ] Unit tests cover happy path and edge cases

## Non-Goals & Verification
- Do NOT modify unrelated modules or existing tests.
- Run: `python -m pytest -q && mypy --disallow-untyped-defs teamlunch/`
