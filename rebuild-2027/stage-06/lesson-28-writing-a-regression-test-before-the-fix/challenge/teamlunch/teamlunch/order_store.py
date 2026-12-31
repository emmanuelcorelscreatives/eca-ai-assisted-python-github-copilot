"""SQLite persistence store for TeamLunch orders."""

from pathlib import Path
import sqlite3
from types import TracebackType

from teamlunch.contracts import Order, OrderLine

DEFAULT_DB_PATH = Path("teamlunch_orders.db")


class SQLiteOrderStore:
    """Persist and load TeamLunch Order records in a SQLite database."""

    def __init__(self, db_path: Path | str = DEFAULT_DB_PATH) -> None:
        self.db_path = Path(db_path)
        self._conn = sqlite3.connect(self.db_path)
        self._conn.execute("PRAGMA foreign_keys = ON")
        self.init_schema()

    def init_schema(self) -> None:
        """Create the orders and order_lines tables if they do not exist."""
        with self._conn:
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS orders (
                    order_id TEXT PRIMARY KEY,
                    person TEXT NOT NULL
                )
                """
            )
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS order_lines (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id TEXT NOT NULL,
                    item_id TEXT NOT NULL,
                    quantity INTEGER NOT NULL,
                    unit_price_cents INTEGER NOT NULL,
                    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE
                )
                """
            )

    def save_order(self, order: Order) -> None:
        """Insert or replace an Order and all of its OrderLine rows."""
        with self._conn:
            self._conn.execute(
                "INSERT OR REPLACE INTO orders (order_id, person) VALUES (?, ?)",
                (order.order_id, order.person),
            )
            self._conn.execute(
                "DELETE FROM order_lines WHERE order_id = ?",
                (order.order_id,),
            )
            self._conn.executemany(
                """
                INSERT INTO order_lines (order_id, item_id, quantity, unit_price_cents)
                VALUES (?, ?, ?, ?)
                """,
                [
                    (order.order_id, line.item_id, line.quantity, line.unit_price_cents)
                    for line in order.lines
                ],
            )

    def load_order(self, order_id: str) -> Order | None:
        """Load one Order by order_id, or return None if it does not exist."""
        row = self._conn.execute(
            "SELECT order_id, person FROM orders WHERE order_id = ?",
            (order_id,),
        ).fetchone()
        if row is None:
            return None
        line_rows = self._conn.execute(
            """
            SELECT item_id, quantity, unit_price_cents
            FROM order_lines
            WHERE order_id = ?
            ORDER BY id ASC
            """,
            (order_id,),
        ).fetchall()
        lines = tuple(
            OrderLine(item_id=item_id, quantity=qty, unit_price_cents=unit_cents)
            for item_id, qty, unit_cents in line_rows
        )
        return Order(order_id=row[0], person=row[1], lines=lines)

    def list_orders(self) -> list[Order]:
        """Return all stored orders sorted by order_id."""
        ids = [
            row[0]
            for row in self._conn.execute(
                "SELECT order_id FROM orders ORDER BY order_id ASC"
            ).fetchall()
        ]
        orders: list[Order] = []
        for oid in ids:
            loaded = self.load_order(oid)
            if loaded is not None:
                orders.append(loaded)
        return orders

    def delete_order(self, order_id: str) -> bool:
        """Delete an order and its lines. Return True if a row was deleted."""
        with self._conn:
            cur = self._conn.execute(
                "DELETE FROM orders WHERE order_id = ?",
                (order_id,),
            )
            return cur.rowcount > 0

    def close(self) -> None:
        """Close the underlying SQLite connection."""
        self._conn.close()

    def __enter__(self) -> "SQLiteOrderStore":
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()
