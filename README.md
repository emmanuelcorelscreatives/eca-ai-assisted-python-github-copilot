**Copy-pasteable course guide (2027):** [Commands, Code and Explanations](COMMANDS_AND_EXPLANATIONS.md) · [Download the PDF](rebuild-2027/resources/COMMANDS_AND_EXPLANATIONS.pdf)

# AI-Assisted Python: Build and Test Apps with GitHub Copilot

> **Copy-Pasteable Commands, Python Patterns & Line-by-Line Walkthrough Guide:** Read [COMMANDS_AND_CODE_GUIDE.md](./COMMANDS_AND_CODE_GUIDE.md) for every exact setup command, TeamLunch & Expense Tracker code pattern, `pytest` workflow, and CI quality gate.


Emmanuel Corels Academy

Learn a practical workflow for building Python software with AI assistance and independent judgment. You’ll develop a single-user expense tracker in small, reviewable steps: define its behavior, validate input, store records safely, test important cases and investigate a real defect. By the end, you’ll have a repository containing the application, tests, a CI workflow, setup guidance and a record of the AI suggestions you accepted, changed or rejected. Basic Python familiarity is recommended. The course includes 12 hours of planned video and suggests an additional 12 hours 45 minutes of independent practice. You’ll need Python, VS Code, Git and internet access; direct Copilot experience requires access supported by your editor and account.

[Runnable practice example and setup](practice/README.md)

[Runnable capstone demonstration for lessons 71–72](examples/capstone/README.md)
includes the authored three-expense walkthrough, filtering, exact summaries,
deletion and restart persistence. Its separate Capstone tests workflow verifies
that example; it does not replace the smaller root practice application.

## 2027 rebuilt curriculum

Materials for the 2027 rebuilt lessons are indexed in [rebuild-2027/README.md](rebuild-2027/README.md).

## Course materials

### Choose the right workspace

- The runnable practice application lives at the checkout root. Run its setup,
  `python -m expense_tracker` commands and tests there, not inside `practice/`.
  It intentionally supports only add/list and selected testing exercises.
- The independent final reference lives in `examples/capstone`. Change into
  that folder before running its commands; see its README for the full CLI.
- Lesson resources containing `File:` sections or numbered Python downloads
  are exercises to assemble, not patches to install over the root application.
  Use a new empty folder outside this checkout for each standalone exercise;
  create the named subfolders and copy only the code into the stated filenames,
  omitting resource numbering and prose. Use the selected course environment.
  Never overwrite existing application modules or tests to follow another
  example. Later implementation checklists may describe your own developing
  application, rather than capabilities already supplied by the root practice.


- [1. Course Introduction and Landing-Page Video](lessons/01-course-introduction-and-landing-page-video/README.md)
- [2. How AI-Assisted Development Works](lessons/02-how-ai-assisted-development-works/README.md)
- [3. Set Up Python and the Editor](lessons/03-set-up-python-and-the-editor/README.md)
- [4. Connect GitHub Copilot](lessons/04-connect-github-copilot/README.md)
- [5. Run the Starter Project and Tests](lessons/05-run-the-starter-project-and-tests/README.md)
- [6. Make One Small Reviewed Change](lessons/06-make-one-small-reviewed-change/README.md)
- [7. Follow Values Through Python Code](lessons/07-follow-values-through-python-code/README.md)
- [8. Functions, Arguments and Return Values](lessons/08-functions-arguments-and-return-values/README.md)
- [9. Conditions, Loops and Comprehensions](lessons/09-conditions-loops-and-comprehensions/README.md)
- [10. Exceptions and Useful Error Messages](lessons/10-exceptions-and-useful-error-messages/README.md)
- [11. Modules, Dataclasses and Type Hints](lessons/11-modules-dataclasses-and-type-hints/README.md)
- [12. Money and Dates Without Surprises](lessons/12-money-and-dates-without-surprises/README.md)
- [13. Initialize a Clean Repository](lessons/13-initialize-a-clean-repository/README.md)
- [14. Read Status and Diffs Before Committing](lessons/14-read-status-and-diffs-before-committing/README.md)
- [15. Branches and Focused Commits](lessons/15-branches-and-focused-commits/README.md)
- [16. Push and Open a Pull Request](lessons/16-push-and-open-a-pull-request/README.md)
- [17. Resolve a Small Merge Conflict](lessons/17-resolve-a-small-merge-conflict/README.md)
- [18. Undo a Mistake Safely](lessons/18-undo-a-mistake-safely/README.md)
- [19. Write User Stories and Acceptance Criteria](lessons/19-write-user-stories-and-acceptance-criteria/README.md)
- [20. Define the Expense Data Contract](lessons/20-define-the-expense-data-contract/README.md)
- [21. Choose a Small Application Architecture](lessons/21-choose-a-small-application-architecture/README.md)
- [22. Break a Feature into Vertical Slices](lessons/22-break-a-feature-into-vertical-slices/README.md)
- [23. Prompt with Context and Constraints](lessons/23-prompt-with-context-and-constraints/README.md)
- [24. Create the Task and Review Log](lessons/24-create-the-task-and-review-log/README.md)
- [25. Implement Validated Expense Creation](lessons/25-implement-validated-expense-creation/README.md)
- [26. Store Expenses with SQLite](lessons/26-store-expenses-with-sqlite/README.md)
- [27. List, Filter and Summarize Expenses](lessons/27-list-filter-and-summarize-expenses/README.md)
- [28. Delete by Identifier with Clear Feedback](lessons/28-delete-by-identifier-with-clear-feedback/README.md)
- [29. Review Generated Code for Correctness and Security](lessons/29-review-generated-code-for-correctness-and-security/README.md)
- [30. Milestone 1: Review the Working Vertical Slice](lessons/30-milestone-1-review-the-working-vertical-slice/README.md)
- [31. Understand Test Discovery and Assertions](lessons/31-understand-test-discovery-and-assertions/README.md)
- [32. Test Pure Functions First](lessons/32-test-pure-functions-first/README.md)
- [33. Parameterize Boundary Cases](lessons/33-parameterize-boundary-cases/README.md)
- [34. Assert Expected Exceptions](lessons/34-assert-expected-exceptions/README.md)
- [35. Test CLI Output and Exit Codes](lessons/35-test-cli-output-and-exit-codes/README.md)
- [36. Review AI-Generated Tests Critically](lessons/36-review-ai-generated-tests-critically/README.md)
- [37. Create Reusable Fixtures](lessons/37-create-reusable-fixtures/README.md)
- [38. Understand Fixture Scope and Cleanup](lessons/38-understand-fixture-scope-and-cleanup/README.md)
- [39. Use Temporary Paths for Test Data](lessons/39-use-temporary-paths-for-test-data/README.md)
- [40. Test Real SQLite Persistence](lessons/40-test-real-sqlite-persistence/README.md)
- [41. Organize Shared Fixtures](lessons/41-organize-shared-fixtures/README.md)
- [42. Milestone 2: Validate the Persistence Layer](lessons/42-milestone-2-validate-the-persistence-layer/README.md)
- [43. Choose a Fake, Mock or Real Dependency](lessons/43-choose-a-fake-mock-or-real-dependency/README.md)
- [44. Patch Where the Code Looks Up a Name](lessons/44-patch-where-the-code-looks-up-a-name/README.md)
- [45. Use Specs and Focused Assertions](lessons/45-use-specs-and-focused-assertions/README.md)
- [46. Control Environment and Time](lessons/46-control-environment-and-time/README.md)
- [47. Simulate Storage and Permission Failures](lessons/47-simulate-storage-and-permission-failures/README.md)
- [48. Avoid Over-Mocking](lessons/48-avoid-over-mocking/README.md)
- [49. Read a Traceback from the Failure Backward](lessons/49-read-a-traceback-from-the-failure-backward/README.md)
- [50. Reproduce with the Smallest Useful Example](lessons/50-reproduce-with-the-smallest-useful-example/README.md)
- [51. Use Breakpoints and Variable Inspection](lessons/51-use-breakpoints-and-variable-inspection/README.md)
- [52. Ask Copilot for Hypotheses, Then Test Them](lessons/52-ask-copilot-for-hypotheses-then-test-them/README.md)
- [53. Write a Regression Test Before the Fix](lessons/53-write-a-regression-test-before-the-fix/README.md)
- [54. Milestone 3: Fix and Explain a Defect](lessons/54-milestone-3-fix-and-explain-a-defect/README.md)
- [55. Separate Refactoring from Feature Changes](lessons/55-separate-refactoring-from-feature-changes/README.md)
- [56. Extract Pure Logic from I/O](lessons/56-extract-pure-logic-from-i-o/README.md)
- [57. Reduce Duplication Without Overengineering](lessons/57-reduce-duplication-without-overengineering/README.md)
- [58. Use Formatting and Static Checks](lessons/58-use-formatting-and-static-checks/README.md)
- [59. Use Coverage to Find Questions](lessons/59-use-coverage-to-find-questions/README.md)
- [60. Review a Copilot Refactor as a Diff](lessons/60-review-a-copilot-refactor-as-a-diff/README.md)
- [61. Define One Reliable Local Test Command](lessons/61-define-one-reliable-local-test-command/README.md)
- [62. Create a Minimal CI Workflow](lessons/62-create-a-minimal-ci-workflow/README.md)
- [63. Keep Dependencies and Permissions Deliberate](lessons/63-keep-dependencies-and-permissions-deliberate/README.md)
- [64. Make Test Failures Visible](lessons/64-make-test-failures-visible/README.md)
- [65. Diagnose Local-versus-CI Differences](lessons/65-diagnose-local-versus-ci-differences/README.md)
- [66. Milestone 4: Prove the Quality Gate](lessons/66-milestone-4-prove-the-quality-gate/README.md)
- [67. Audit the Final Acceptance Criteria](lessons/67-audit-the-final-acceptance-criteria/README.md)
- [68. Complete Unit, Integration and CLI Tests](lessons/68-complete-unit-integration-and-cli-tests/README.md)
- [69. Perform the Final Code and Security Review](lessons/69-perform-the-final-code-and-security-review/README.md)
- [70. Document Setup and Code-Review Decisions](lessons/70-document-setup-and-code-review-decisions/README.md)
- [71. Demonstrate the App and Automated Checks](lessons/71-demonstrate-the-app-and-automated-checks/README.md)
- [72. Present the Project and Plan the Next Iteration](lessons/72-present-the-project-and-plan-the-next-iteration/README.md)

Each lesson keeps its own source examples and resources. Follow the lesson instructions before running an example. Workflow results and commit identifiers are evidence only after their actual execution.
