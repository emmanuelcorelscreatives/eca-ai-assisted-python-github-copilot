"""Tests for TeamLunch order calculations."""
import pytest
from teamlunch.menu import SAMPLE_MENU
from teamlunch.orders import Order, calculate_order_total, summarize_orders


def test_calculate_order_total_single_item():
    order = Order(person="Ada", item_ids=("jollof",))
    assert calculate_order_total(order, SAMPLE_MENU) == 1350


def test_calculate_order_total_rejects_sold_out():
    order = Order(person="Tunde", item_ids=("salad",))
    with pytest.raises(ValueError, match="sold out"):
        calculate_order_total(order, SAMPLE_MENU)


def test_summarize_orders():
    orders = [
        Order(person="Ada", item_ids=("jollof",)),
        Order(person="Kemi", item_ids=("shawarma", "flatbread")),
    ]
    assert summarize_orders(orders, SAMPLE_MENU) == {"Ada": 1350, "Kemi": 2150}
