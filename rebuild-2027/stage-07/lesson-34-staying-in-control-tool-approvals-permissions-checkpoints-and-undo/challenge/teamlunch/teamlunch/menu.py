"""Menu data models and sample lunch menu for TeamLunch."""
from dataclasses import dataclass


@dataclass(frozen=True)
class MenuItem:
    id: str
    name: str
    price_cents: int
    dietary_tags: tuple[str, ...] = ()
    available: bool = True


SAMPLE_MENU: list[MenuItem] = [
    MenuItem("jollof", "Jollof Rice & Grilled Chicken", 1350, ("gf",), True),
    MenuItem("shawarma", "Veggie Shawarma Wrap", 1100, ("vegan",), True),
    MenuItem("suya", "Suya Beef Bowl", 1450, ("spicy", "gf"), True),
    MenuItem("salad", "Lentil & Avocado Salad", 1200, ("vegan", "gf"), False),
    MenuItem("flatbread", "Margherita Flatbread", 1050, ("vegetarian",), True),
]


def get_item_by_id(item_id: str, menu: list[MenuItem] | None = None) -> MenuItem | None:
    items = menu if menu is not None else SAMPLE_MENU
    for item in items:
        if item.id == item_id:
            return item
    return None


def list_menu(category: str | None = None, menu: list[MenuItem] | None = None) -> list[MenuItem]:
    """Return the menu items in menu order, optionally filtered by a dietary tag.

    category is a dietary tag such as "vegan" or "gf" (matched without regard to case).
    When category is None, every item is returned, including sold-out items.
    An unknown tag returns an empty list. The returned list is a new list.
    """
    items = menu if menu is not None else SAMPLE_MENU
    if category is None:
        return list(items)
    wanted = category.lower()
    return [item for item in items if any(tag.lower() == wanted for tag in item.dietary_tags)]


def find_item(item_id: str, menu: list[MenuItem] | None = None) -> MenuItem | None:
    """Return the menu item with this id, or None if no item has it."""
    return get_item_by_id(item_id, menu)


def require_available_item(item_id: str, menu: list[MenuItem] | None = None) -> MenuItem:
    """Look up a menu item by id and raise ValueError if missing or sold out."""
    item = get_item_by_id(item_id, menu)
    if item is None:
        raise ValueError(f"Unknown menu item: {item_id}")
    if not item.available:
        raise ValueError(f"Menu item is sold out: {item.name}")
    return item
