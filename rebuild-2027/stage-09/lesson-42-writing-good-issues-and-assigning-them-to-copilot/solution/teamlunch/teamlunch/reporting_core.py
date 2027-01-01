"""Core order-row aggregation and ranking helpers for TeamLunch reports.

Kept in its own lower-level module (importing only teamlunch.billing) so both
weekly_reports.py and legacy_reports.py can share row calculations without
creating circular imports.
"""

from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from typing import NotRequired, TypedDict

from teamlunch.billing import apply_team_discount

HIGH_VALUE_THRESHOLD_CENTS = 2500


class ReportRow(TypedDict):
    d: NotRequired[str]
    p: NotRequired[str]
    n: NotRequired[int]
    it: NotRequired[Sequence[tuple[int, int]]]


@dataclass(frozen=True)
class ReportSummary:
    total_cents: int
    order_count: int
    high_value_count: int
    by_person: dict[str, int]

    def as_tuple(self) -> tuple[int, int, int, dict[str, int]]:
        return (
            self.total_cents,
            self.order_count,
            self.high_value_count,
            self.by_person,
        )


def compute_row_total_cents(row: ReportRow) -> int:
    """Compute one valid order row's post-discount total using apply_team_discount."""
    subtotal = sum(qty * unit_cents for qty, unit_cents in row.get("it", ()))
    headcount = row.get("n", 1)
    if headcount < 1:
        return subtotal
    return apply_team_discount(subtotal, headcount, discount_percent=10, min_people=5)


def iter_valid_row_totals(
    rows: Sequence[ReportRow],
) -> Iterator[tuple[ReportRow, int]]:
    """Yield (row, post_discount_total_cents) for each row with non-empty 'it'."""
    for row in rows:
        if not row.get("it"):
            continue
        yield row, compute_row_total_cents(row)


def highest_total_entry(totals: Mapping[str, int]) -> tuple[str | None, int]:
    """Return (key, max_cents) keeping the first-seen key on ties, or (None, 0)."""
    if not totals:
        return (None, 0)
    best_key = None
    best_val = -1
    for key, val in totals.items():
        if val > best_val:
            best_key = key
            best_val = val
    return (best_key, best_val)


def summarize_report(rows: Sequence[ReportRow]) -> ReportSummary:
    """Aggregate order dicts into a structured report summary."""
    total_cents = 0
    order_count = 0
    high_value_count = 0
    by_person: dict[str, int] = {}
    for row, row_total in iter_valid_row_totals(rows):
        total_cents += row_total
        order_count += 1
        if row_total >= HIGH_VALUE_THRESHOLD_CENTS:
            high_value_count += 1
        person = row.get("p", "").strip()
        by_person[person] = by_person.get(person, 0) + row_total
    return ReportSummary(
        total_cents=total_cents,
        order_count=order_count,
        high_value_count=high_value_count,
        by_person=by_person,
    )


def calculate_report(
    rows: Sequence[ReportRow],
) -> tuple[int, int, int, dict[str, int]]:
    """Aggregate order dicts into (total_cents, order_count, high_value_count, by_person).

    Rows with a missing or empty "it" list are skipped. When "n" >= 5,
    a 10% half-up rounded discount is applied before checking the 2500-cent
    ($25.00) high-value threshold and adding to per-person totals.
    """
    return summarize_report(rows).as_tuple()
