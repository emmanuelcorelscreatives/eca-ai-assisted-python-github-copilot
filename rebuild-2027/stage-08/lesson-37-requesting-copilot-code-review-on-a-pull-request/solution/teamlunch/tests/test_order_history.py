"""Tests for TeamLunch order history and receipt formatting."""

import pytest

from teamlunch.contracts import Order, OrderLine
from teamlunch.order_history import (
    average_order_cents,
    format_order_receipt,
    order_history,
)
from teamlunch.order_store import SQLiteOrderStore


@pytest.fixture
def sqlite_store(tmp_path):
    """Provide a temporary SQLite order store."""
    with SQLiteOrderStore(tmp_path / "order_history.db") as store:
        yield store


def test_order_history_is_empty_for_new_database(sqlite_store) -> None:
    assert order_history(sqlite_store) == []


def test_order_history_returns_orders_sorted_by_order_id(sqlite_store) -> None:
    second = Order(
        order_id="ORD-002",
        person="Bola",
        lines=(OrderLine("shawarma", 1, 1500),),
    )
    first = Order(
        order_id="ORD-001",
        person="Ada",
        lines=(OrderLine("jollof", 2, 1250),),
    )

    sqlite_store.save_order(second)
    sqlite_store.save_order(first)

    assert order_history(sqlite_store) == [first, second]


def test_average_order_cents_returns_integer_average(sqlite_store) -> None:
    sqlite_store.save_order(
        Order(order_id="ORD-001", person="Ada", lines=(OrderLine("jollof", 2, 1250),))
    )
    sqlite_store.save_order(
        Order(order_id="ORD-002", person="Bola", lines=(OrderLine("shawarma", 1, 1500),))
    )

    assert average_order_cents(sqlite_store) == 2000


def test_format_order_receipt_includes_headers_lines_and_total() -> None:
    order = Order(
        order_id="ORD-104",
        person="Ada",
        lines=(
            OrderLine("jollof", 2, 1250),
            OrderLine("suya", 1, 1450),
        ),
    )

    assert format_order_receipt(order) == (
        "Order ID: ORD-104\n"
        "Person: Ada\n"
        "jollof: 2 × unit price $12.50\n"
        "suya: 1 × unit price $14.50\n"
        "Order ORD-104 | Total (USD): $39.50"
    )


def test_average_order_cents_returns_zero_when_store_is_empty(tmp_path) -> None:
    store = SQLiteOrderStore(tmp_path / "orders.db")
    assert average_order_cents(store) == 0
