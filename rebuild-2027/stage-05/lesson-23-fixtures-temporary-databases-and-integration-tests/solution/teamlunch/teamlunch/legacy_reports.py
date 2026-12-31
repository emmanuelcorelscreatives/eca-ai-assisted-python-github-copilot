"""Legacy TeamLunch order reporting facade (renamed & restructured in Stage 4).

Core row aggregation now lives in teamlunch.reporting_core, and modern weekly
and ranked-spender reports live in teamlunch.weekly_reports. This module keeps
cleanly renamed functions (calculate_report, top_spender, format_report) plus
backwards-compatible aliases (calc_rpt, top_sp, fmt_r) and re-exports so all
existing callers and tests continue to work with zero breaking changes.
"""

from collections.abc import Sequence

from teamlunch.formatter import format_price
from teamlunch.reporting_core import (
    HIGH_VALUE_THRESHOLD_CENTS,
    ReportRow,
    calculate_report,
    compute_row_total_cents,
    highest_total_entry,
    iter_valid_row_totals,
)
from teamlunch.weekly_reports import (
    format_weekly_summary,
    top_spenders,
    weekly_summary,
)


def top_spender(rows: Sequence[ReportRow]) -> tuple[str | None, int]:
    """Return (person, total_cents) for the highest spender, or (None, 0).

    Reuses calculate_report and highest_total_entry for consistent discount calculation.
    Ties keep the first person encountered in insertion order (strict >).
    """
    _, _, _, by_person = calculate_report(rows)
    return highest_total_entry(by_person)


def format_report(rows: Sequence[ReportRow]) -> str:
    """Format order dicts as a 4-line text summary, or 'No orders.'."""
    total_cents, order_count, high_value_count, _ = calculate_report(rows)
    if order_count == 0:
        return "No orders."
    best_person, best_total = top_spender(rows)
    lines = [
        f"Orders: {order_count}",
        f"Total: {format_price(total_cents)}",
        f"High-value (>= $25.00): {high_value_count}",
        f"Top spender: {best_person} ({format_price(best_total)})",
    ]
    return "\n".join(lines)


# Backwards-compatible legacy aliases for existing callers and tests
calc_rpt = calculate_report
top_sp = top_spender
fmt_r = format_report

__all__ = [
    "HIGH_VALUE_THRESHOLD_CENTS",
    "compute_row_total_cents",
    "iter_valid_row_totals",
    "highest_total_entry",
    "calculate_report",
    "top_spender",
    "format_report",
    "calc_rpt",
    "top_sp",
    "fmt_r",
    "weekly_summary",
    "format_weekly_summary",
    "top_spenders",
]
