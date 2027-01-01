# TeamLunch Repository Instructions

## Stack & Project Layout
- Python 3.13 application in `teamlunch/` with pytest unit tests in `tests/`.
- Keep new modules focused, pure, and under `teamlunch/`; mirror each module with `tests/test_<module>.py`.

## Domain & Coding Conventions
- Start every new Python module with `from __future__ import annotations`.
- Store and calculate all money strictly in integer cents (`*_cents: int`). Never use `float` for currency math.
- Reuse existing helpers (`teamlunch.formatter.format_price`, `teamlunch.billing.percent_of_cents`, `teamlunch.billing.split_bill_even`).
- Represent structured return values with immutable `@dataclass(frozen=True, slots=True)` classes — never return untyped `dict` or `TypedDict`.
- Format multi-part summary strings as a single pipe-delimited line: `Tip: <tip> | Total: <total> | Per person: <shares>`.
- Validate all public function inputs explicitly and raise `ValueError` with clear messages (including `subtotal_cents < 0`, `tip_percent < 0`, and `num_people <= 0`).
- Annotate every function parameter and return type strictly for `mypy --disallow-untyped-defs`.

## Testing Style
- Write function-based `pytest` tests (never `unittest.TestCase`).
- Structure tests with clear Arrange / Act / Assert sections and include boundary tests for zero tip, uneven remainder splits, and invalid inputs.

## Verification Commands
- Focused tests: `.venv/bin/pytest tests/test_<module>.py -v`
- Full suite: `TZ=UTC .venv/bin/pytest -q`
- Strict type check: `.venv/bin/mypy --disallow-untyped-defs teamlunch/`
