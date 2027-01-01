"""Search stored TeamLunch orders by person name."""

from __future__ import annotations

import sqlite3


def search_orders_by_person(
    conn: sqlite3.Connection, person: str
) -> list[tuple[str, str]]:
    """Return (order_id, person) rows whose person matches the search text.

    The search text comes from a caller and is joined into the SQL string.
    """
    query = "SELECT order_id, person FROM orders WHERE person = ?"
    return list(conn.execute(query, (person,)).fetchall())
