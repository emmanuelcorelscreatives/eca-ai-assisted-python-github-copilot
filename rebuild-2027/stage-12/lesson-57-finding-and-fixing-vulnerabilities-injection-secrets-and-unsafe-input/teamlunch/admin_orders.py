"""Kitchen admin helpers for TeamLunch order review."""

from __future__ import annotations

from teamlunch.contracts import Order
from teamlunch.order_store import SQLiteOrderStore


def export_all_orders(user: dict[str, str], store: SQLiteOrderStore) -> list[Order]:
    """Return every stored order for a kitchen review.

    The caller is accepted, but this function does not check the user's role.
    """
    if user.get("role") != "kitchen_admin":
        raise PermissionError("Kitchen administrator access required")
    return store.list_orders()
