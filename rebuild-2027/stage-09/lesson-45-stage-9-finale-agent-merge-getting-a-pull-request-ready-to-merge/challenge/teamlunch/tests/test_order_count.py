"""Tests for counting persisted TeamLunch orders."""

import pytest

from teamlunch.contracts import Order, OrderLine
from teamlunch.order_count import order_count
from teamlunch.order_store import SQLiteOrderStore


@pytest.fixture
def sqlite_store(tmp_path):
    with SQLiteOrderStore(tmp_path / "order_count.db") as store:
        yield store


def test_order_count_is_zero_for_new_database(sqlite_store) -> None:
    assert order_count(sqlite_store) == 0


def test_order_count_returns_number_of_saved_orders(sqlite_store) -> None:
    sqlite_store.save_order(Order(order_id="ORD-001", person="Ada", lines=(OrderLine("jollof", 1, 1250),)))
    sqlite_store.save_order(Order(order_id="ORD-002", person="Bola", lines=(OrderLine("suya", 1, 1450),)))
    assert order_count(sqlite_store) == 2
