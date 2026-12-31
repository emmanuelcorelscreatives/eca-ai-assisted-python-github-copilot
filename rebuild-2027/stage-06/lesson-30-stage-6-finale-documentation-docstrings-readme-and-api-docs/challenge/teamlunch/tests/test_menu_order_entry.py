"""Stage 2 finale tests: TeamLunch menu listing and order entry."""
import pytest

from teamlunch.contracts import Order, OrderLine
from teamlunch.menu import SAMPLE_MENU, MenuItem

MENU = [
    MenuItem("jollof", "Jollof Rice & Grilled Chicken", 1350, ("gf",), True),
    MenuItem("shawarma", "Veggie Shawarma Wrap", 1100, ("vegan",), True),
    MenuItem("suya", "Suya Beef Bowl", 1450, ("spicy", "gf"), True),
    MenuItem("salad", "Lentil & Avocado Salad", 1200, ("vegan", "gf"), False),
    MenuItem("flatbread", "Margherita Flatbread", 1050, ("vegetarian",), True),
]


# ---------- list_menu ----------

def test_list_menu_returns_every_item_in_menu_order():
    from teamlunch.menu import list_menu
    assert [i.id for i in list_menu(menu=MENU)] == ["jollof", "shawarma", "suya", "salad", "flatbread"]


def test_list_menu_defaults_to_sample_menu():
    from teamlunch.menu import list_menu
    assert list_menu() == SAMPLE_MENU


def test_list_menu_returns_a_new_list():
    from teamlunch.menu import list_menu
    result = list_menu()
    assert result is not SAMPLE_MENU
    result.clear()
    assert len(SAMPLE_MENU) == 5


def test_list_menu_filters_by_dietary_tag():
    from teamlunch.menu import list_menu
    assert [i.id for i in list_menu("vegan", menu=MENU)] == ["shawarma", "salad"]
    assert [i.id for i in list_menu("gf", menu=MENU)] == ["jollof", "suya", "salad"]


def test_list_menu_tag_match_ignores_case():
    from teamlunch.menu import list_menu
    assert [i.id for i in list_menu("VEGAN", menu=MENU)] == ["shawarma", "salad"]


def test_list_menu_unknown_tag_returns_empty_list():
    from teamlunch.menu import list_menu
    assert list_menu("dessert", menu=MENU) == []


def test_list_menu_keeps_sold_out_items_visible():
    from teamlunch.menu import list_menu
    assert "salad" in [i.id for i in list_menu(menu=MENU)]


# ---------- find_item ----------

def test_find_item_returns_matching_item():
    from teamlunch.menu import find_item
    item = find_item("suya", menu=MENU)
    assert item is not None and item.name == "Suya Beef Bowl" and item.price_cents == 1450


def test_find_item_defaults_to_sample_menu():
    from teamlunch.menu import find_item
    assert find_item("jollof").id == "jollof"


def test_find_item_unknown_id_returns_none():
    from teamlunch.menu import find_item
    assert find_item("pizza", menu=MENU) is None


# ---------- build_order ----------

def test_build_order_returns_lesson9_order():
    from teamlunch.order_entry import build_order
    order = build_order("TL-101", "Ada", [("jollof", 2), ("suya", 1)], menu=MENU)
    assert isinstance(order, Order)
    assert order.order_id == "TL-101" and order.person == "Ada"
    assert all(isinstance(line, OrderLine) for line in order.lines)


def test_build_order_copies_menu_price_in_integer_cents():
    from teamlunch.order_entry import build_order
    order = build_order("TL-101", "Ada", [("jollof", 2), ("suya", 1)], menu=MENU)
    assert [(l.item_id, l.quantity, l.unit_price_cents) for l in order.lines] == [
        ("jollof", 2, 1350),
        ("suya", 1, 1450),
    ]
    assert all(type(l.unit_price_cents) is int for l in order.lines)


def test_build_order_total_uses_quantity_times_price():
    from teamlunch.order_entry import build_order
    order = build_order("TL-102", "Bola", [("jollof", 2), ("suya", 1)], menu=MENU)
    assert order.total_cents() == 2 * 1350 + 1450
    assert type(order.total_cents()) is int


def test_build_order_keeps_request_order():
    from teamlunch.order_entry import build_order
    order = build_order("TL-103", "Chidi", [("flatbread", 1), ("shawarma", 3)], menu=MENU)
    assert [l.item_id for l in order.lines] == ["flatbread", "shawarma"]


def test_build_order_defaults_to_sample_menu():
    from teamlunch.order_entry import build_order
    order = build_order("TL-104", "Dami", [("shawarma", 1)])
    assert order.lines[0].unit_price_cents == 1100


def test_build_order_rejects_unknown_item():
    from teamlunch.order_entry import build_order
    with pytest.raises(ValueError):
        build_order("TL-105", "Efe", [("pizza", 1)], menu=MENU)


def test_build_order_rejects_sold_out_item():
    from teamlunch.order_entry import build_order
    with pytest.raises(ValueError):
        build_order("TL-106", "Femi", [("salad", 1)], menu=MENU)


@pytest.mark.parametrize("bad_qty", [0, -2, 1.5, "2", True])
def test_build_order_rejects_invalid_quantity(bad_qty):
    from teamlunch.order_entry import build_order
    with pytest.raises(ValueError):
        build_order("TL-107", "Gbenga", [("jollof", bad_qty)], menu=MENU)


def test_build_order_rejects_empty_request():
    from teamlunch.order_entry import build_order
    with pytest.raises(ValueError):
        build_order("TL-108", "Halima", [], menu=MENU)


@pytest.mark.parametrize("order_id,person", [("", "Ada"), ("TL-109", "  ")])
def test_build_order_rejects_blank_ids(order_id, person):
    from teamlunch.order_entry import build_order
    with pytest.raises(ValueError):
        build_order(order_id, person, [("jollof", 1)], menu=MENU)
