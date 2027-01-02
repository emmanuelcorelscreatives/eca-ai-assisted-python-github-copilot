"""Local checks for the Lesson 59 order filter."""

from teamlunch.contracts import Order, OrderLine
from teamlunch.order_filter import find_orders_for_person
from teamlunch.order_store import SQLiteOrderStore


def _store(tmp_path):
    store = SQLiteOrderStore(tmp_path / "orders.db")
    line = OrderLine(item_id="jollof", quantity=1, unit_price_cents=1350)
    store.save_order(Order(order_id="o1", person="Ada", lines=(line,)))
    store.save_order(Order(order_id="o2", person="Ben", lines=(line,)))
    return store


def test_find_orders_for_person_returns_matching_rows(tmp_path):
    store = _store(tmp_path)
    rows = find_orders_for_person(store._conn, "Ada")
    assert rows == [("o1", "Ada")]
    store.close()


def test_quote_in_person_name_stays_data(tmp_path):
    store = _store(tmp_path)
    rows = find_orders_for_person(store._conn, "Ada'")
    assert rows == []
    store.close()
