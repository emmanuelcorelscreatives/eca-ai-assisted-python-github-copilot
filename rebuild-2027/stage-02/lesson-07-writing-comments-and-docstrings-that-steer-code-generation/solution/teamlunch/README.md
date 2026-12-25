# TeamLunch — Stage 2, Lesson 7 Solution

Reference solution for Stage 2, Lesson 7: Writing Comments and Docstrings That Steer Code Generation.

`teamlunch/settlement.py` adds `split_by_weights(total_cents, weights)`, written from a precise prompt
comment and documented with a docstring that states the inputs, the returned list and the ValueError
cases. `tests/test_settlement.py` adds 5 tests, for 18 passing pytest tests in total.

```bash
uv run --with pytest python -m pytest -q
```
