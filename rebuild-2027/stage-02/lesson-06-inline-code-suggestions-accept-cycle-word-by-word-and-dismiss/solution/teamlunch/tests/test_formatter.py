"""Tests for TeamLunch menu formatting."""
from teamlunch.menu import MenuItem
from teamlunch.formatter import format_price, format_menu_line, format_menu


def test_format_price():
    assert format_price(1350) == "$13.50"
    assert format_price(900) == "$9.00"


def test_format_menu_line_basic():
    item = MenuItem("wrap", "Veggie Wrap", 1100)
    assert format_menu_line(item) == "Veggie Wrap - $11.00"


def test_format_menu_line_with_dietary_tags():
    item = MenuItem("suya", "Suya Beef Bowl", 1450, ("spicy", "gf"), True)
    assert format_menu_line(item) == "Suya Beef Bowl - $14.50 [spicy, gf]"


def test_format_menu_line_sold_out():
    item = MenuItem("salad", "Lentil & Avocado Salad", 1200, ("vegan", "gf"), False)
    assert format_menu_line(item) == "Lentil & Avocado Salad - $12.00 [vegan, gf] (sold out)"


def test_format_menu_multiple_items():
    items = [
        MenuItem("a", "Soup", 800),
        MenuItem("b", "Bread", 350),
    ]
    assert format_menu(items) == "Soup - $8.00\nBread - $3.50"
