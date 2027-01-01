"""Count persisted TeamLunch orders."""

from teamlunch.order_store import SQLiteOrderStore


def order_count(store: SQLiteOrderStore) -> int:
    """Return how many orders are stored."""
    return len(store.list_orders())


def summarize_order_counts(counts: list[int]) -> dict[str, int]:
    """Summarize daily order counts; an empty list yields all zeros."""
    return {
        "total_orders": sum(counts),
        "non_zero_days": sum(1 for c in counts if c != 0),
        "peak_orders": max(counts, default=0),
    }
