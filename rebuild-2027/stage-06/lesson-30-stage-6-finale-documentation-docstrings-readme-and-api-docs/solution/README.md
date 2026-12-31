# Stage 6 Finale solution

The solution adds Google-style docstrings to `teamlunch/delivery_schedule.py`.

- `_next_business_day` documents the candidate date, the Monday-Friday result, and two doctest examples: Saturday 2027-03-13 becomes Monday 2027-03-15, and Tuesday 2027-03-09 stays the same day.
- `schedule_delivery_date` documents the timezone-aware UTC timestamp, the kitchen offset, the cutoff hour and minute, the returned local delivery date, and `Raises: ValueError` when `placed_at_utc` has no timezone.
- Its doctest examples cover a weekday order before the cutoff (`2027-03-09 08:30` UTC becomes `2027-03-09`) and a Friday afternoon order (`2027-03-12 14:00` UTC becomes Monday `2027-03-15`).

Verified gates on the solution:

```bash
ruff check --select F,D --config 'lint.pydocstyle.convention = "google"' teamlunch/delivery_schedule.py teamlunch/order_totals.py teamlunch/group_discounts.py teamlunch/receipt_formatter.py
TZ=UTC pytest --doctest-modules teamlunch/ tests/ -q
mypy --disallow-untyped-defs teamlunch/
python -m pdoc teamlunch.delivery_schedule teamlunch.order_totals teamlunch.group_discounts teamlunch.receipt_formatter -o docs/api
```

The full suite plus doctests reports **257 passed**. Strict mypy is clean across 19 source files. `docs/api/` is generated locally and is gitignored.
