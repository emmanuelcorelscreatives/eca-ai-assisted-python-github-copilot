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


# SPEC: TeamLunch menu listing
# list_menu(category=None, menu=None) -> list[MenuItem]
#   category is a dietary tag such as "vegan" or "gf", matched without regard to case
#   category None returns every item in menu order, including sold-out items
#   an unknown tag returns an empty list; always return a new list, never SAMPLE_MENU itself
#   menu None means use SAMPLE_MENU
# find_item(item_id, menu=None) -> MenuItem | None
#   returns the item with this id, or None if no item has it; menu None means SAMPLE_MENU
