"""Count persisted TeamLunch orders."""

from teamlunch.order_store import SQLiteOrderStore


def order_count(store: SQLiteOrderStore) -> int:
    """Return how many orders are stored."""
    return len(store.list_orders())
