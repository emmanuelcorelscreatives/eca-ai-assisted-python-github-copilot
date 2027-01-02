---
applyTo: "tests/**/*.py"
excludeAgent: "code-review"
---

# TeamLunch Pytest File Conventions
- Start every test file with a module docstring beginning with `"""Unit tests for `.
- Use `@pytest.fixture` for reusable sample `Order` or `OrderLine` fixtures instead of repeating raw constructors inline.
- Use `@pytest.mark.parametrize(..., ids=[...])` with explicit human-readable `ids` for input-normalization tables.
- Name every test function using `test_<target>_<scenario>_<expected>`.
- Add a short descriptive failure message string to every `assert` statement.
