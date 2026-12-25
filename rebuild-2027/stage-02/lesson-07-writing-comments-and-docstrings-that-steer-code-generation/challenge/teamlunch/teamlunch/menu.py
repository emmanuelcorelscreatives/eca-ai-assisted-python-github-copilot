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
