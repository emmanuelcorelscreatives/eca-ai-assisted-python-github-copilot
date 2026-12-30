# Lesson 19 Challenge — Modernizing Code: Type Hints, Dataclasses and Current Library APIs

Starting from `challenge/teamlunch/` (111 passing tests, 4 `DeprecationWarning`s from `datetime.utcnow()`, 4 `mypy --disallow-untyped-defs` errors), modernize TeamLunch without changing behavior or modifying any test file.

## Goals

1. **Baseline check:** Run `pytest -q` (**111 passed, 4 warnings**) and `mypy --disallow-untyped-defs teamlunch/` (**4 errors in 2 files**).
2. **Read-only Copilot Chat audit:** Ask Copilot Chat (`#codebase`) to list missing or legacy type annotations, tuple records worth turning into frozen dataclasses, and deprecated standard-library APIs in `teamlunch/report_export.py`. Tell it not to edit any files yet.
3. **Commit 1 — type hints and `ReportSummary`:**
   - Add accurate Python 3.12+ annotations (`collections.abc` `Sequence`, `Mapping`, `Iterator`; built-in generics; `X | None`) to the untyped functions in `reporting_core.py`, `weekly_reports.py` and `legacy_reports.py`, and describe order rows with a `ReportRow` `TypedDict`.
   - Add `@dataclass(frozen=True) ReportSummary` (`total_cents`, `order_count`, `high_value_count`, `by_person`) with `as_tuple()`, and `summarize_report(rows) -> ReportSummary`. Keep `calculate_report` returning the same 4-tuple by delegating to `summarize_report(rows).as_tuple()`.
   - Check with `mypy --disallow-untyped-defs` and `pytest -q`, review the diff, then commit.
4. **Commit 2 — current library APIs in `report_export.py`:**
   - Replace `typing.Dict/List/Optional/Tuple` with built-in generics, `str | None` and `Sequence`.
   - Replace `os.path` and `open()` with `pathlib.Path` (`mkdir(parents=True, exist_ok=True)`, `/`, `write_text`).
   - Replace `datetime.utcnow()` with `datetime.now(timezone.utc)`, keeping the `Z`-suffixed ISO timestamp that callers expect.
   - Add `@dataclass(frozen=True) ExportReceipt` and `export_text_report_receipt(...)`, and keep `export_text_report` returning the same 4-tuple.
5. **Verify and commit:**
   - `mypy --disallow-untyped-defs teamlunch/` -> **Success: no issues found in 12 source files**.
   - `pytest -W error::DeprecationWarning -q` -> **111 passed**, 0 warnings.
   - `git diff --name-only HEAD~2 -- tests/` -> empty (0 test files modified).
   - Compare your result with `solution/teamlunch/`.
