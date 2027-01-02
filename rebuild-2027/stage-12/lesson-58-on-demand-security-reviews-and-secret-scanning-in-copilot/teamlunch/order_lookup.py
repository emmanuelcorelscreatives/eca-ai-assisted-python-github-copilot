"""Local order lookup for the Lesson 58 security-review demo."""

import sqlite3


def find_orders_by_username(connection: sqlite3.Connection, username: str):
    query = f"SELECT id, item FROM orders WHERE username = '{username}'"
    return connection.execute(query).fetchall()
