# Lesson 29 Challenge: Fixing Failing Tests and CI Errors with Copilot

Start in `teamlunch/` on a feature branch whose name starts with `feat/`. The receipt tests pass on a machine set to UTC+1. The GitHub Actions workflow in `.github/workflows/ci.yml` runs on `ubuntu-latest`, where the clock is UTC.

## Tasks
1. Run `pytest -v tests/test_receipt_formatter.py` and confirm the three receipt tests pass locally.
2. Inspect `teamlunch/receipt_formatter.py`. Find the call to `astimezone()` that uses the host timezone.
3. Push the feature branch and open the failing TeamLunch CI run on GitHub. Read the first real assertion error. The public run summary lists the pytest failures as annotations, including `ubuntu-latest UTC+0000`.
4. Reproduce the same failure locally: `TZ=UTC pytest -v tests/test_receipt_formatter.py`. Expect 2 failed, 1 passed.
5. Paste the CI failure into Copilot Chat and ask for root-cause hypotheses and a minimal fix that does not skip tests. Verify the hypothesis on the line that calls `astimezone()`.
6. Fix the root cause by converting with an explicit UTC+1 timezone. Do not add `pytest.mark.skip`.
7. Read `RECEIPT_SPEC_CHANGE.md`. Operations intentionally changed the summary label from `Total:` to `Total (USD):`. Update the production string, watch the currency-label test fail, then update that test because the written spec changed.
8. Run `TZ=UTC pytest -q`, `mypy --disallow-untyped-defs teamlunch/`, and `ruff check --select F teamlunch/`, then push and confirm CI is green.
