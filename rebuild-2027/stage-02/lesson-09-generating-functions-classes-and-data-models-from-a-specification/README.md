# Lesson 9. Generating Functions, Classes and Data Models from a Specification

Emmanuel Corels Academy

Stage 2: Code Generation with Inline Suggestions and Next Edit Suggestions

Turn a short written SPEC block into TeamLunch's `OrderLine` and `Order` dataclasses with GitHub Copilot inline suggestions in VS Code. Read the ghost text before you accept it, review the draft against the spec (money in integer cents, validation rules, `total_cents()`), fix what Copilot missed by adding `__post_init__` validation and making `from_dict` a class method, then run pytest, review the diff and commit.

[Course repository](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot)

- [Spec-to-Code Checklist (1-page PDF)](resources/spec-to-code-checklist.pdf)
- [Challenge: TeamLunch before the order data models (24 passing, 31 failing)](challenge/teamlunch/)
- [Solution: TeamLunch with OrderLine and Order (55 tests)](solution/teamlunch/)
