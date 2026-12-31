# Lesson 25 challenge: Raise Coverage Meaningfully and Review AI-Generated Tests

Start in `teamlunch/`, which is an exact copy of the Lesson 24 solution. All 224 existing tests pass, but some application code is never executed and other tests execute code without checking its full result.

## Setup

Use Python 3.11 or newer. From `challenge/teamlunch/`:

```bash
python -m pip install -r requirements.txt "coverage>=7" mypy
python -m pytest -q
python -m coverage run --branch --source=teamlunch -m pytest -q
python -m coverage report --show-missing --precision=1
```

`coverage run --branch` records statements and the directions taken by conditionals and loops. `--source=teamlunch` limits measurement to application code. `--show-missing` prints missing line numbers and partial branches.

## Tasks

1. Run the baseline and record the combined coverage percentage.
2. Read each missing line. Explain which input would execute it and what the public behavior should be.
3. Add tests in `tests/test_stage5_coverage_review.py` for those gaps.
4. Ask GitHub Copilot for additional tests, then review every assertion. Consider this instructor-written example of a weak test (it is not a recording of Copilot output):

```python
def test_webhook_is_called(monkeypatch):
    ...
    notifier.notify("TL-25", 2500, "Ada")
    urlopen.assert_called_once()
```

   This would pass even if the webhook sent the wrong amount. What should the test compare instead?
5. In disposable copies, change one piece of application code at a time. Useful examples are sending `0` as the webhook amount, changing the default timeout from 3 to 30 seconds, and removing the negative retry guard. If all tests still pass, add an assertion that detects the change.
6. Explain why the order-listing branch that skips a missing order is worth testing. A second process could delete an order between listing its ID and loading it.
7. Run the full suite, coverage, and `python -m mypy --disallow-untyped-defs teamlunch/`.

Do not change application code just to increase the coverage percentage. Keep network calls mocked and databases in `tmp_path`.
