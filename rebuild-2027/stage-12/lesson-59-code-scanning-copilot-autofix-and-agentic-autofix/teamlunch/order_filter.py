"""Filter stored TeamLunch orders by person name."""

from __future__ import annotations

import sqlite3

from flask import Flask, request

app = Flask(__name__)


def find_orders_for_person(
    conn: sqlite3.Connection, person: str
) -> list[tuple[str, str]]:
    """Return (order_id, person) rows for one person.

    The person name comes from a caller and is passed as a bound parameter.
    """
    query = "SELECT order_id, person FROM orders WHERE person = ?"
    return list(conn.execute(query, (person,)).fetchall())


@app.get("/orders")
def orders_for_person():
    """Look up orders for the person name in the request."""
    person = request.args.get("person", "")
    conn = sqlite3.connect("teamlunch_orders.db")
    rows = find_orders_for_person(conn, person)
    conn.close()
    return {"orders": rows}
