**Copy-pasteable course guide (2027):** [Commands, Code and Explanations](COMMANDS_AND_EXPLANATIONS.md) · [Download the PDF](rebuild-2027/resources/COMMANDS_AND_EXPLANATIONS.pdf)

# GitHub Copilot & AI-Assisted Development (2027)

Emmanuel Corels Academy

Build and test **TeamLunch**, a Python lunch-ordering application, with GitHub Copilot in Visual Studio Code. The course has 65 lessons across 13 stages, plus the Course Introduction. All 65 lesson folders are in this repository.

## How to use this repository

Follow the lessons in order. Lessons 1–4 provide overviews and setup resources. In Lessons 5–10, each hands-on lesson folder contains a `challenge/teamlunch` starter for you to work on and a `solution/teamlunch` reference solution. Lesson 11 contains a single `teamlunch` folder with the code from Lesson 10's solution, for reading and explaining code with Copilot Chat. Each lab is self-contained and has its own `requirements.txt` and `pytest.ini`.

1. Install Python 3. The course demonstration uses **Python 3.13.5**. Check your version with `python3 --version` (on Windows, `python --version`).

2. From the repository root, open the TeamLunch folder for the lab you want:

```bash
cd rebuild-2027/stage-01/lesson-05-stage-1-finale-run-teamlunch-and-make-one-small-reviewed-change/challenge/teamlunch
```

3. Create and activate a virtual environment inside that folder, then install the lab's dependencies.

Linux and macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Windows (Command Prompt):

```text
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

4. Run that lab's tests from the same TeamLunch folder, where its `pytest.ini` is located:

```bash
python -m pytest -v
```

All solution tests should pass. The challenge starters in Lessons 5–7 pass their existing tests, and you add tests for the new behavior. The challenge starters in Lessons 8–10 have failing tests that describe the behavior you still need to implement. The Lesson 11 code passes all 80 tests.

Repeat these steps for another lesson or for its solution folder, always inside that lab's own `teamlunch` directory rather than at the repository root. To make practice commits in a separate Git repository, copy the lab outside this checkout as described in the [commands guide](COMMANDS_AND_EXPLANATIONS.md). Run `deactivate` when you finish using a virtual environment.

## Course lessons

Course Introduction materials: [rebuild-2027/course-intro](rebuild-2027/course-intro/README.md). Master course cheat sheet: [MASTER_COURSE_CHEAT_SHEET.pdf](rebuild-2027/stage-13/lesson-65-capstone-review-secure-document-present-teamlunch/resources/MASTER_COURSE_CHEAT_SHEET.pdf).

### Stage 1 — Welcome, Setup and Your First Reviewed Change

- [Lesson 1. How AI-Assisted Development Works in 2027: Assistive vs Agentic](rebuild-2027/stage-01/lesson-01-how-ai-assisted-development-works-in-2027-assistive-vs-agentic/README.md)
- [Lesson 2. Copilot Plans, AI Credits and Choosing the Right Plan for This Course in 2027](rebuild-2027/stage-01/lesson-02-copilot-plans-ai-credits-and-choosing-the-right-plan-in-2027/README.md)
- [Lesson 3. Install VS Code, Python and GitHub Copilot from Scratch in 2027](rebuild-2027/stage-01/lesson-03-install-vs-code-python-and-github-copilot-from-scratch-in-2027/README.md)
- [Lesson 4. Tour the Copilot Surfaces: IDE, GitHub.com, Mobile, CLI and the Copilot App](rebuild-2027/stage-01/lesson-04-tour-the-copilot-surfaces-ide-github-com-mobile-cli-and-the-copilot-app/README.md)
- [Lesson 5. Stage 1 Finale: Run TeamLunch and Make One Small Reviewed Change](rebuild-2027/stage-01/lesson-05-stage-1-finale-run-teamlunch-and-make-one-small-reviewed-change/README.md)

### Stage 2 — Code Generation with Inline Suggestions and Next Edit Suggestions

- [Lesson 6. Inline Code Suggestions: Accept, Cycle, Word by Word & Dismiss](rebuild-2027/stage-02/lesson-06-inline-code-suggestions-accept-cycle-word-by-word-and-dismiss/README.md)
- [Lesson 7. Writing Comments and Docstrings That Steer Code Generation](rebuild-2027/stage-02/lesson-07-writing-comments-and-docstrings-that-steer-code-generation/README.md)
- [Lesson 8. Next Edit Suggestions: Following Copilot Through a Multi-Step Change](rebuild-2027/stage-02/lesson-08-next-edit-suggestions-following-copilot-through-a-multi-step-change/README.md)
- [Lesson 9. Generating Functions, Classes and Data Models from a Specification](rebuild-2027/stage-02/lesson-09-generating-functions-classes-and-data-models-from-a-specification/README.md)
- [Lesson 10. Stage 2 Finale: Build the Menu and Order Entry Module with Suggestions](rebuild-2027/stage-02/lesson-10-stage-2-finale-build-the-menu-and-order-entry-module-with-suggestions/README.md)

### Stage 3 — Copilot Chat: Context, Prompting and Understanding Code

- [Lesson 11. Copilot Chat Basics: Ask, Explain and Inline Chat](rebuild-2027/stage-03/lesson-11-copilot-chat-basics-ask-explain-and-inline-chat/README.md)
- [Lesson 12. Giving Copilot the Right Context: Files, Selections, #codebase and Mentions](rebuild-2027/stage-03/lesson-12-giving-copilot-the-right-context-files-selections-codebase-and-mentions/README.md)
- [Lesson 13. Prompting with Goal, Context, Constraints and Expected Output](rebuild-2027/stage-03/lesson-13-prompting-with-goal-context-constraints-and-expected-output/README.md)
- [Lesson 14. Exploring an Unfamiliar Codebase and Onboarding with Chat](rebuild-2027/stage-03/lesson-14-exploring-an-unfamiliar-codebase-and-onboarding-with-chat/README.md)
- [Lesson 15. Stage 3 Finale: Understand and Extend a Legacy Module Using Chat](rebuild-2027/stage-03/lesson-15-stage-3-finale-understand-and-extend-a-legacy-module-using-chat/README.md)

### Stage 4 — Refactoring, Editing and Maintaining Code Quality

- [Lesson 16. Refactoring vs Feature Changes: Keep Every Diff Focused](rebuild-2027/stage-04/lesson-16-refactoring-vs-feature-changes-keep-every-diff-focused/README.md)
- [Lesson 17. Extracting Functions and Removing Duplication with Copilot](rebuild-2027/stage-04/lesson-17-extracting-functions-and-removing-duplication-with-copilot/README.md)
- [Lesson 18. Renaming, Moving and Restructuring Code Across Files](rebuild-2027/stage-04/lesson-18-renaming-moving-and-restructuring-code-across-files/README.md)
- [Lesson 19. Modernizing Code: Type Hints, Dataclasses and Current Library APIs](rebuild-2027/stage-04/lesson-19-modernizing-code-type-hints-dataclasses-and-current-library-apis/README.md)
- [Lesson 20. Stage 4 Finale: Refactor the Pricing Engine and Review the Diff](rebuild-2027/stage-04/lesson-20-stage-4-finale-refactor-the-pricing-engine-and-review-the-diff/README.md)

### Stage 5 — Testing with GitHub Copilot

- [Lesson 21. Generating Unit Tests with Copilot and Reviewing Them Critically](rebuild-2027/stage-05/lesson-21-generating-unit-tests-with-copilot-and-reviewing-them-critically/README.md)
- [Lesson 22. Boundary Cases, Parameterized Tests and Expected Exceptions](rebuild-2027/stage-05/lesson-22-boundary-cases-parameterized-tests-and-expected-exceptions/README.md)
- [Lesson 23. Fixtures, Temporary Databases and Integration Tests](rebuild-2027/stage-05/lesson-23-fixtures-temporary-databases-and-integration-tests/README.md)
- [Lesson 24. Mocks, Fakes and Testing External Services Safely](rebuild-2027/stage-05/lesson-24-mocks-fakes-and-testing-external-services-safely/README.md)
- [Lesson 25. Stage 5 Finale: Raise Coverage Meaningfully and Review AI-Generated Tests](rebuild-2027/stage-05/lesson-25-raise-coverage-meaningfully-and-review-ai-generated-tests/README.md)

### Stage 6 — Debugging, Fixing and Documenting Code

- [Lesson 26. Reading Tracebacks and Asking Copilot for Hypotheses](rebuild-2027/stage-06/lesson-26-reading-tracebacks-and-asking-copilot-for-hypotheses/README.md)
- [Lesson 27. Debugging with Breakpoints, the Debugger and Copilot Chat](rebuild-2027/stage-06/lesson-27-debugging-with-breakpoints-the-debugger-and-copilot-chat/README.md)
- [Lesson 28. Writing a Regression Test Before the Fix](rebuild-2027/stage-06/lesson-28-writing-a-regression-test-before-the-fix/README.md)
- [Lesson 29. Fixing Failing Tests and CI Errors with Copilot](rebuild-2027/stage-06/lesson-29-fixing-failing-tests-and-ci-errors-with-copilot/README.md)
- [Lesson 30. Stage 6 Finale: Documentation, Docstrings, README and API Docs](rebuild-2027/stage-06/lesson-30-stage-6-finale-documentation-docstrings-readme-and-api-docs/README.md)

### Stage 7 — Agent Mode, Plan and Checkpoints in the IDE

- [Lesson 31. Agent Mode Explained: Ask, Plan and Agent in VS Code](rebuild-2027/stage-07/lesson-31-agent-mode-explained-ask-plan-and-agent-in-vs-code/README.md)
- [Lesson 32. Plan First: Designing a Feature with the Plan Agent](rebuild-2027/stage-07/lesson-32-plan-first-designing-a-feature-with-the-plan-agent/README.md)
- [Lesson 33. Agent Mode in Action: Multi-File Edits, Terminal Commands and Self-Correction](rebuild-2027/stage-07/lesson-33-agent-mode-in-action-multi-file-edits-terminal-commands-and-self-correction/README.md)
- [Lesson 34. Staying in Control: Tool Approvals, Permissions, Checkpoints and Undo](rebuild-2027/stage-07/lesson-34-staying-in-control-tool-approvals-permissions-checkpoints-and-undo/README.md)
- [Lesson 35. Stage 7 Finale: Build a Feature End to End with Plan and Agent Mode](rebuild-2027/stage-07/lesson-35-stage-7-finale-build-a-feature-end-to-end-with-plan-and-agent-mode/README.md)

### Stage 8 — Code Review with GitHub Copilot

- [Lesson 36. Reviewing Local Changes Before You Commit](rebuild-2027/stage-08/lesson-36-reviewing-local-changes-before-you-commit/README.md)
- [Lesson 37. Requesting Copilot Code Review on a Pull Request](rebuild-2027/stage-08/lesson-37-requesting-copilot-code-review-on-a-pull-request/README.md)
- [Lesson 38. Review Effort Levels: Lite, Adaptive and Max, Plus Severity Filters](rebuild-2027/stage-08/lesson-38-review-effort-levels-lite-adaptive-max-severity-filters/README.md)
- [Lesson 39. Automatic Reviews, Re-Reviews and Copilot Pull Request Summaries](rebuild-2027/stage-08/lesson-39-automatic-reviews-re-reviews-and-copilot-pull-request-summaries/README.md)
- [Lesson 40. Stage 8 Finale: Human + Copilot Review — What AI Review Misses](rebuild-2027/stage-08/lesson-40-stage-8-finale-human-copilot-review-what-ai-review-misses/README.md)

### Stage 9 — Copilot in the Cloud: Delegating Issues to Pull Requests

- [Lesson 41. Copilot in the Cloud Explained (Formerly the Copilot Coding Agent)](rebuild-2027/stage-09/lesson-41-copilot-in-the-cloud-explained/README.md)
- [Lesson 42. Writing Good Issues and Assigning Them to Copilot](rebuild-2027/stage-09/lesson-42-writing-good-issues-and-assigning-them-to-copilot/README.md)
- [Lesson 43. Steering a Cloud Session and Reviewing the Pull Request It Opens](rebuild-2027/stage-09/lesson-43-steering-a-cloud-session-and-reviewing-the-pull-request-it-opens/README.md)
- [Lesson 44. Continuing Cloud Sessions Across VS Code, the Copilot App and Mobile](rebuild-2027/stage-09/lesson-44-continuing-cloud-sessions-across-vs-code-the-copilot-app-and-mobile/README.md)
- [Lesson 45. Stage 9 Finale: Agent Merge — Getting a Pull Request Ready to Merge](rebuild-2027/stage-09/lesson-45-stage-9-finale-agent-merge-getting-a-pull-request-ready-to-merge/README.md)

### Stage 10 — Customizing Copilot: Instructions, Prompts, Agents, Skills and MCP

- [Lesson 46. Repository Custom Instructions with `.github/copilot-instructions.md`](rebuild-2027/stage-10/lesson-46-repository-custom-instructions-with-copilot-instructions-md/README.md)
- [Lesson 47. Path-Specific Instructions and `AGENTS.md`](rebuild-2027/stage-10/lesson-47-path-specific-instructions-and-agents-md/README.md)
- [Lesson 48. Reusable Prompt Files for Tests, Reviews and Docs](rebuild-2027/stage-10/lesson-48-reusable-prompt-files-for-tests-reviews-and-docs/README.md)
- [Lesson 49. Custom Agents, Agent Skills and Hooks](rebuild-2027/stage-10/lesson-49-custom-agents-agent-skills-and-hooks/README.md)
- [Lesson 50. Stage 10 Finale: MCP Servers — GitHub MCP, Playwright MCP and the MCP Registry](rebuild-2027/stage-10/lesson-50-stage-10-finale-mcp-servers-github-mcp-playwright-mcp-and-the-mcp-registry/README.md)

### Stage 11 — Copilot CLI, the Copilot App and GitHub.com

- [Lesson 51. Installing GitHub Copilot CLI and Your First Terminal Session](rebuild-2027/stage-11/lesson-51-installing-github-copilot-cli-and-your-first-terminal-session/README.md)
- [Lesson 52. Copilot CLI Workflows: Allowing and Denying Tools, Scripting and Git Tasks](rebuild-2027/stage-11/lesson-52-copilot-cli-workflows-allowing-and-denying-tools-scripting-and-git-tasks/README.md)
- [Lesson 53. The GitHub Copilot App: Parallel Sessions, Plan and Autopilot Modes](rebuild-2027/stage-11/lesson-53-the-github-copilot-app-parallel-sessions-plan-and-autopilot-modes/README.md)
- [Lesson 54. Copilot on GitHub.com and Mobile, Spaces and Copilot Memory](rebuild-2027/stage-11/lesson-54-copilot-on-github-com-and-mobile-spaces-and-copilot-memory/README.md)
- [Lesson 55. Stage 11 Finale: Copilot Automations for Recurring Repository Tasks](rebuild-2027/stage-11/lesson-55-stage-11-finale-copilot-automations-for-recurring-repository-tasks/README.md)

### Stage 12 — Security and Code Quality with Copilot

- [Lesson 56. Why AI-Generated Code Needs Security Review: Common Vulnerability Patterns](rebuild-2027/stage-12/lesson-56-why-ai-generated-code-needs-security-review-common-vulnerability-patterns/README.md)
- [Lesson 57. Finding and Fixing Vulnerabilities: Injection, Secrets and Unsafe Input](rebuild-2027/stage-12/lesson-57-finding-and-fixing-vulnerabilities-injection-secrets-and-unsafe-input/README.md)
- [Lesson 58. On-Demand Security Reviews and Secret Scanning in Copilot](rebuild-2027/stage-12/lesson-58-on-demand-security-reviews-and-secret-scanning-in-copilot/README.md)
- [Lesson 59. Code Scanning, Copilot Autofix and Agentic Autofix](rebuild-2027/stage-12/lesson-59-code-scanning-copilot-autofix-and-agentic-autofix/README.md)
- [Lesson 60. Public Code Matches, Content Exclusion and a Copilot Security Audit](rebuild-2027/stage-12/lesson-60-public-code-matches-content-exclusion-and-a-copilot-security-audit/README.md)

### Stage 13 — Teams, Governance, Capstone and Next Steps

- [Lesson 61. Copilot for Teams: Business and Enterprise Policies, Seats and MCP Controls](rebuild-2027/stage-13/lesson-61-copilot-for-teams-business-and-enterprise-policies-seats-and-mcp-controls/README.md)
- [Lesson 62. Audit Logs, Usage Metrics, Budgets and Copilot Code Review Insights](rebuild-2027/stage-13/lesson-62-audit-logs-usage-metrics-budgets-and-copilot-code-review-insights/README.md)
- [Lesson 63. Capstone Brief: Plan the TeamLunch Release with Issues and a Plan](rebuild-2027/stage-13/lesson-63-capstone-brief-plan-teamlunch-release/README.md)
- [Lesson 64. Capstone Build: Deliver with Agent Mode and Copilot in the Cloud](rebuild-2027/stage-13/lesson-64-capstone-build-deliver-agent-mode-copilot-cloud/README.md)
- [Lesson 65. Stage 13 Capstone: Review, Secure, Document and Present TeamLunch](rebuild-2027/stage-13/lesson-65-capstone-review-secure-document-present-teamlunch/README.md)

See the [2027 lesson materials index](rebuild-2027/README.md) for the lesson materials folder.
