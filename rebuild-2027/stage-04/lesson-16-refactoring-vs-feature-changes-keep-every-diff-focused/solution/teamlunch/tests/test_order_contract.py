"""Lesson 9 spec tests: the TeamLunch order data contract.

These tests describe teamlunch/contracts.py:
- OrderLine(item_id, quantity, unit_price_cents) and Order(order_id, person, lines)
- money is integer cents (a float such as 13.50 is rejected)
- quantity >= 1, unit_price_cents >= 0, names are non-empty strings
- an order needs at least one line
- Order.total_cents() == sum(quantity * unit_price_cents)
- OrderLine.from_dict(data) and Order.from_dict(data) build the models
- invalid data raises ValueError
"""
import dataclasses

import pytest

from teamlunch.contracts import Order, OrderLine


def line(item_id="jollof", quantity=2, unit_price_cents=1350):
    return OrderLine(item_id=item_id, quantity=quantity, unit_price_cents=unit_price_cents)


def test_order_line_stores_fields():
    ol = line()
    assert (ol.item_id, ol.quantity, ol.unit_price_cents) == ("jollof", 2, 1350)


def test_models_are_dataclasses():
    assert dataclasses.is_dataclass(OrderLine)
    assert dataclasses.is_dataclass(Order)


@pytest.mark.parametrize("bad", ["", "   ", None, 7])
def test_order_line_rejects_bad_item_id(bad):
    with pytest.raises(ValueError):
        line(item_id=bad)


@pytest.mark.parametrize("bad", [0, -1, 1.5, True, "2"])
def test_order_line_rejects_bad_quantity(bad):
    with pytest.raises(ValueError):
        line(quantity=bad)


@pytest.mark.parametrize("bad", [-1, 13.5, True, "1350"])
def test_order_line_rejects_non_integer_cents(bad):
    with pytest.raises(ValueError):
        line(unit_price_cents=bad)


def test_order_line_allows_zero_price():
    assert line(unit_price_cents=0).unit_price_cents == 0


def test_order_line_from_dict():
    ol = OrderLine.from_dict({"item_id": "suya", "quantity": 1, "unit_price_cents": 1450})
    assert ol == line("suya", 1, 1450)


@pytest.mark.parametrize(
    "bad",
    [
        "not a dict",
        {"item_id": "suya", "quantity": 1},
        {"item_id": "suya", "quantity": 0, "unit_price_cents": 1450},
        {"item_id": "suya", "quantity": 1, "unit_price_cents": 14.50},
    ],
)
def test_order_line_from_dict_rejects_invalid(bad):
    with pytest.raises(ValueError):
        OrderLine.from_dict(bad)


def test_order_total_cents():
    order = Order(order_id="TL-001", person="Ada", lines=[line(), line("shawarma", 1, 1100)])
    assert order.total_cents() == 2 * 1350 + 1100
    assert isinstance(order.total_cents(), int)


@pytest.mark.parametrize("bad", ["", "  ", None])
def test_order_rejects_bad_names(bad):
    with pytest.raises(ValueError):
        Order(order_id=bad, person="Ada", lines=[line()])
    with pytest.raises(ValueError):
        Order(order_id="TL-002", person=bad, lines=[line()])


def test_order_requires_at_least_one_line():
    with pytest.raises(ValueError):
        Order(order_id="TL-003", person="Kemi", lines=[])


def test_order_from_dict():
    order = Order.from_dict(
        {
            "order_id": "TL-004",
            "person": "Tunde",
            "lines": [
                {"item_id": "flatbread", "quantity": 3, "unit_price_cents": 1050},
                {"item_id": "suya", "quantity": 1, "unit_price_cents": 1450},
            ],
        }
    )
    assert order.person == "Tunde"
    assert len(order.lines) == 2
    assert order.total_cents() == 3 * 1050 + 1450


@pytest.mark.parametrize(
    "bad",
    [
        [],
        {"order_id": "TL-005", "person": "Kemi", "lines": []},
        {"order_id": "", "person": "Kemi", "lines": [{"item_id": "suya", "quantity": 1, "unit_price_cents": 1450}]},
        {"order_id": "TL-006", "person": "Kemi", "lines": [{"item_id": "suya", "quantity": 1, "unit_price_cents": 14.5}]},
    ],
)
def test_order_from_dict_rejects_invalid(bad):
    with pytest.raises(ValueError):
        Order.from_dict(bad)
