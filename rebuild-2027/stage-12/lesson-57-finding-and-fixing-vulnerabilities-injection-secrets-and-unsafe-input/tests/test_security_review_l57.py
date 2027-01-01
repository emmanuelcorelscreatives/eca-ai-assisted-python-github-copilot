"""Local checks for the Lesson 57 security fixes."""

import os
import sqlite3

import pytest

from teamlunch.admin_orders import export_all_orders
from teamlunch.menu_search import search_orders_by_person
from teamlunch.notify_config import payment_api_key
from teamlunch.order_store import SQLiteOrderStore
from teamlunch.contracts import Order, OrderLine


def _store(tmp_path):
    store = SQLiteOrderStore(tmp_path / "orders.db")
    line = OrderLine(item_id="jollof", quantity=1, unit_price_cents=1350)
    store.save_order(Order(order_id="o1", person="Ada", lines=(line,)))
    store.save_order(Order(order_id="o2", person="Ben", lines=(line,)))
    return store


def test_search_treats_quote_in_name_as_data(tmp_path):
    store = _store(tmp_path)
    rows = search_orders_by_person(store._conn, "Ada'")
    assert rows == []
    rows = search_orders_by_person(store._conn, "Ada")
    assert rows == [("o1", "Ada")]
    store.close()


def test_admin_export_requires_kitchen_admin(tmp_path):
    store = _store(tmp_path)
    with pytest.raises(PermissionError):
        export_all_orders({"name": "Ada", "role": "guest"}, store)
    exported = export_all_orders({"name": "Kim", "role": "kitchen_admin"}, store)
    assert [order.order_id for order in exported] == ["o1", "o2"]
    store.close()


def test_payment_key_is_not_hardcoded_and_comes_from_environment(monkeypatch):
    source = open("teamlunch/notify_config.py", encoding="utf-8").read()
    assert "fake_demo_key_not_a_real_secret" not in source
    monkeypatch.setenv("TEAMLUNCH_PAYMENT_API_KEY", "fake_env_demo_key_not_real")
    assert payment_api_key() == "fake_env_demo_key_not_real"
