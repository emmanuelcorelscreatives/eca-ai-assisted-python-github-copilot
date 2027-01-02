# Master Course Cheat Sheet

GitHub Copilot and AI-Assisted Development

All 13 stages. Highlights follow the lesson titles in COMMANDS_AND_EXPLANATIONS.md.

## Stage 1 - Foundations and the first reviewed change

- Lesson 1. How AI-assisted development works: keep control when Copilot suggests, and review when an agent is given a scoped task.
- Lesson 2. Copilot plans and AI credits. Allowances change, so check the official plans page.
- Lesson 3. Install VS Code, Python and Git from official sources, create the TeamLunch environment, and sign in to Copilot.
- Lesson 4. Choose the Copilot surface closest to the work.
- Lesson 5. Run the tests, make one small change, review the suggestion, add tests, inspect the diff, and commit.

## Stage 2 - Suggestions

- Lesson 6. Inline suggestions: accept, cycle, accept word by word, or dismiss.
- Lesson 7. Precise comments and docstrings steer generation better than a vague comment.
- Lesson 8. Next Edit Suggestions follow a multi-step change.
- Lesson 9. Generate functions, classes and data models from a specification, then test the draft.
- Lesson 10. Stage finale: build menu listing and order entry with suggestions, then review.

## Stage 3 - Chat and context

- Lesson 11. Copilot Chat: Ask, Explain, and Inline Chat. Verify claims in the terminal.
- Lesson 12. Give Copilot the right context with files, selections, and #codebase.
- Lesson 13. Prompt with goal, context, constraints, and expected output.
- Lesson 14. Explore an unfamiliar codebase and onboard with Chat.
- Lesson 15. Stage finale: understand and extend a legacy module using Chat.

## Stage 4 - Refactoring

- Lesson 16. Keep a refactor separate from a feature change.
- Lesson 17. Extract functions and remove duplication.
- Lesson 18. Rename, move, and restructure code across files.
- Lesson 19. Modernize with type hints, dataclasses, and current library APIs.
- Lesson 20. Stage finale: refactor the pricing engine and review the diff.

## Stage 5 - Testing

- Lesson 21. Generate unit tests and review them critically.
- Lesson 22. Boundary cases, parameterized tests, and expected exceptions.
- Lesson 23. Fixtures, temporary databases, and integration tests.
- Lesson 24. Mocks and fakes for external services. Tests make no network calls.
- Lesson 25. Stage finale: raise coverage meaningfully and review AI-generated tests.

## Stage 6 - Debugging and documentation

- Lesson 26. Read tracebacks and ask Copilot for hypotheses.
- Lesson 27. Debug with breakpoints, the debugger, and Copilot Chat.
- Lesson 28. Write a regression test before the fix.
- Lesson 29. Fix failing tests and CI errors with Copilot.
- Lesson 30. Stage finale: docstrings, README, and API docs.

## Stage 7 - Agent mode

- Lesson 31. Ask, Plan, and Agent in VS Code.
- Lesson 32. Plan a feature before the agent edits files.
- Lesson 33. Agent mode can edit multiple files, run terminal commands, and correct itself.
- Lesson 34. Stay in control with tool approvals, permissions, checkpoints, and undo.
- Lesson 35. Stage finale: build a feature end to end with Plan and Agent mode.

## Stage 8 - Code review

- Lesson 36. Review local changes before you commit.
- Lesson 37. Request Copilot code review on a pull request.
- Lesson 38. Review effort levels: Lite, Adaptive, and Max, plus severity filters.
- Lesson 39. Automatic reviews, re-reviews, and Copilot pull request summaries.
- Lesson 40. Stage finale: human plus Copilot review, and what AI review misses.

## Stage 9 - Copilot in the cloud

- Lesson 41. Copilot cloud agent, formerly the Copilot coding agent.
- Lesson 42. Write a good issue and assign it to Copilot.
- Lesson 43. Steer a cloud session and review the pull request it opens.
- Lesson 44. Continue a cloud session across VS Code, the Copilot app, and mobile.
- Lesson 45. Stage finale: Agent Merge helps get a pull request ready to merge. It does not replace human review.

## Stage 10 - Instructions and MCP

- Lesson 46. Repository custom instructions in .github/copilot-instructions.md.
- Lesson 47. Path-specific instructions and AGENTS.md.
- Lesson 48. Reusable prompt files for tests, reviews, and docs.
- Lesson 49. Custom agents, agent skills, and hooks.
- Lesson 50. Stage finale: MCP servers, including GitHub MCP and Playwright MCP.

## Stage 11 - CLI, app, and automations

- Lesson 51. Install GitHub Copilot CLI and start a terminal session.
- Lesson 52. Allow and deny tools, scripting, and Git tasks in Copilot CLI.
- Lesson 53. The GitHub Copilot app: parallel sessions, Plan, and Autopilot.
- Lesson 54. Copilot on GitHub.com and mobile, Spaces, and Copilot Memory.
- Lesson 55. Stage finale: Copilot automations for recurring repository tasks.

## Stage 12 - Security

- Lesson 56. AI-generated code needs security review.
- Lesson 57. Find and fix injection, secrets, and unsafe input.
- Lesson 58. On-demand security reviews and secret scanning.
- Lesson 59. Code scanning, Copilot Autofix, and agentic Autofix.
- Lesson 60. Public code matches, content exclusion, and a Copilot security audit.

## Stage 13 - Teams and the TeamLunch capstone

- Lesson 61. Business and enterprise policies, seats, and MCP controls.
- Lesson 62. Audit logs, usage metrics, budgets, and code review insights.
- Lesson 63. Plan the TeamLunch 1.0 release with a milestone, issues, a board, and PLAN.md.
- Lesson 64. Build the dashboard locally with Agent mode and delegate the CSV writer to Copilot in the cloud.
- Lesson 65. Review, secure, document, and present TeamLunch. Fix CSV formula injection, write the release notes, and do not claim undelivered notifications.

## Commands used in the capstone finale

- TZ=UTC python3 -m pytest -q
- git fetch origin
- git switch -c feature/l65-csv-safety-and-docs
- git merge --no-edit origin/feature/l64-dashboard-summary-admin
- /review in Copilot Chat, with Agent selected
- On a pull request: Reviewers, next to Copilot, click Request
- Draft pull request: Ready for review, in the merge box
- Copilot workflow waiting for approval: inspect the diff, then Approve and run workflows
- Releases: Draft a new release, Choose a tag, target main, Publish release

CSV safety: prefix text cells that begin with =, +, -, or @ with a single quote. Keep numeric totals as numbers.

A default Copilot code review is a Comment review. It is not a human approval.
