# Lesson 16. Refactoring vs Feature Changes: Keep Every Diff Focused

Emmanuel Corels Academy

Stage 4: Refactoring, Editing and Maintaining Code Quality

Open Stage 4 by separating a behaviour-preserving refactor from new behaviour in `teamlunch/legacy_reports.py`. Starting from the Lesson 15 solution (**103 passing tests**), review a realistic mixed change in VS Code Source Control and `git diff`, then split that single file with `git add -p`. The refactor-only commit passes the same **103 tests** without changing any test file. The separate feature commit adds `top_spenders` and five new tests (**108 passed**).

[Course repository](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot)

- [Focused Diff Checklist (1-page PDF)](resources/focused-diff-checklist.pdf)
- [Mixed change used in the lesson](resources/legacy_reports_mixed.py)
- [Challenge instructions](challenge/CHALLENGE.md)
- [Challenge: TeamLunch from Lesson 15 (103 tests passing)](challenge/teamlunch/)
- [Solution: Refactored legacy_reports.py + top_spenders with 5 new tests (108 tests passing)](solution/teamlunch/)
- [Step-by-step commands and explanations](../../../COMMANDS_AND_EXPLANATIONS.md#lesson-16--refactoring-vs-feature-changes-keep-every-diff-focused)
