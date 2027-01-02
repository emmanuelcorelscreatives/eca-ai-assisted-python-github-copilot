---
name: generate-tests
description: Generate focused pytest boundary tests for a TeamLunch module
agent: agent
argument-hint: "[module path, e.g. teamlunch/group_discounts.py]"
---
Generate a focused unit test file for `${input:modulePath:teamlunch/group_discounts.py}`.

Follow [TeamLunch repository instructions](../copilot-instructions.md) and [pytest file conventions](../instructions/tests.instructions.md).

Requirements:
- Create a new test file named `tests/test_<module_stem>_prompt.py` without modifying any file inside `teamlunch/`.
- Include a `@pytest.fixture` for sample order items, at least one `@pytest.mark.parametrize(..., ids=[...])` boundary table, and a descriptive failure message on every `assert`.
- Run `.venv/bin/pytest tests/test_<module_stem>_prompt.py -v` to verify all generated tests pass.
