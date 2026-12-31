# Stage 6 Finale Challenge: Document delivery_schedule.py

Start in `challenge/teamlunch/`. This folder is the recorded Lesson 30 solution for the three modules documented in the lesson: `order_totals.py`, `group_discounts.py`, and `receipt_formatter.py`. The README is already the verified 2027 README. `teamlunch/delivery_schedule.py` still has only short one-line docstrings and no runnable examples.

## Setup

Use Python 3.11 or newer. From `challenge/teamlunch/`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt pytest mypy ruff pdoc
```

## Tasks

1. Read `teamlunch/delivery_schedule.py` line by line before asking Copilot for anything. Note the real parameter types, the local cutoff, the weekend rollover in `_next_business_day`, and the `ValueError` raised when `placed_at_utc` is naive.
2. Ask GitHub Copilot Chat to draft Google-style docstrings for `_next_business_day` and `schedule_delivery_date`, with Args, Returns, Raises where the code raises, and runnable doctest Examples.
3. Review the draft against the code. Reject wrong types, invented behavior, and a missing Raises clause. Keep the delivery rules that the Lesson 28 tests already lock in: before the local 10:30 cutoff on a weekday delivers the same local day; at or after the cutoff delivers the next business day; Friday afternoon and a Friday just before midnight UTC roll to Monday.
4. Type the reviewed docstrings into the file yourself. Do not paste a draft you have not checked.
5. Run the docstring gates:

```bash
ruff check --select D --config 'lint.pydocstyle.convention = "google"' teamlunch/delivery_schedule.py
TZ=UTC pytest --doctest-modules teamlunch/delivery_schedule.py -v
TZ=UTC pytest --doctest-modules teamlunch/ tests/ -q
mypy --disallow-untyped-defs teamlunch/
```

6. Regenerate the local HTML API docs and open the generated file:

```bash
python -m pdoc teamlunch.delivery_schedule teamlunch.order_totals teamlunch.group_discounts teamlunch.receipt_formatter -o docs/api
```

   Open `docs/api/teamlunch/delivery_schedule.html` and confirm the Args, Returns, Raises, and Examples match the source.
7. Compare your file with `solution/teamlunch/teamlunch/delivery_schedule.py`.

Do not change the scheduling behavior. This challenge is about verified documentation.
