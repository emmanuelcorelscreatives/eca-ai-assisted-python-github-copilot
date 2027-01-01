"""Lesson 8 challenge: these tests describe the price_cents migration.

They fail while MenuItem still stores 'price' as float dollars. After you rename and
convert the field to 'price_cents' (int) across the model, formatter, orders and tests,
every test in this folder should pass.
"""
import pytest
from teamlunch.menu import SAMPLE_MENU, MenuItem, get_item_by_id
from teamlunch.formatter import format_menu_line, format_price
from teamlunch.orders import Order, calculate_order_total


def test_menu_item_stores_integer_cents():
    item = MenuItem("wrap", "Veggie Wrap", price_cents=1100)
    assert item.price_cents == 1100
    assert isinstance(item.price_cents, int)


def test_sample_menu_prices_are_integer_cents():
    prices = {item.id: item.price_cents for item in SAMPLE_MENU}
    assert prices == {"jollof": 1350, "shawarma": 1100, "suya": 1450, "salad": 1200, "flatbread": 1050}
    assert all(isinstance(p, int) for p in prices.values())


def test_format_price_takes_cents():
    assert format_price(1350) == "$13.50"
    assert format_price(900) == "$9.00"


def test_format_menu_line_uses_price_cents():
    item = MenuItem("suya", "Suya Beef Bowl", price_cents=1450, dietary_tags=("spicy", "gf"))
    assert format_menu_line(item) == "Suya Beef Bowl - $14.50 [spicy, gf]"


def test_order_total_is_integer_cents():
    order = Order(person="Kemi", item_ids=("shawarma", "flatbread"))
    total = calculate_order_total(order, SAMPLE_MENU)
    assert total == 2150
    assert isinstance(total, int)


def test_lookup_keeps_price_cents():
    item = get_item_by_id("jollof")
    assert item is not None
    assert item.price_cents == 1350
