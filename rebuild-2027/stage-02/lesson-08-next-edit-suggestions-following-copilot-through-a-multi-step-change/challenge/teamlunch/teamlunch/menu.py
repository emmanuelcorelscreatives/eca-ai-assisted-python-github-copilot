"""Menu data models and sample lunch menu for TeamLunch."""
from dataclasses import dataclass


@dataclass(frozen=True)
class MenuItem:
    id: str
    name: str
    price: float
    dietary_tags: tuple[str, ...] = ()
    available: bool = True


SAMPLE_MENU: list[MenuItem] = [
    MenuItem("jollof", "Jollof Rice & Grilled Chicken", 13.50, ("gf",), True),
    MenuItem("shawarma", "Veggie Shawarma Wrap", 11.00, ("vegan",), True),
    MenuItem("suya", "Suya Beef Bowl", 14.50, ("spicy", "gf"), True),
    MenuItem("salad", "Lentil & Avocado Salad", 12.00, ("vegan", "gf"), False),
    MenuItem("flatbread", "Margherita Flatbread", 10.50, ("vegetarian",), True),
]


def get_item_by_id(item_id: str, menu: list[MenuItem] | None = None) -> MenuItem | None:
    items = menu if menu is not None else SAMPLE_MENU
    for item in items:
        if item.id == item_id:
            return item
    return None
