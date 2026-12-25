"""Order calculation helpers for TeamLunch."""
from dataclasses import dataclass
from teamlunch.menu import MenuItem, get_item_by_id


@dataclass(frozen=True)
class Order:
    person: str
    item_ids: tuple[str, ...]


def calculate_order_total(order: Order, menu: list[MenuItem]) -> float:
    """Return total order price in dollars for all valid items in the order."""
    total = 0.0
    for item_id in order.item_ids:
        item = get_item_by_id(item_id, menu)
        if item is None:
            raise ValueError(f"Unknown menu item: {item_id}")
        if not item.available:
            raise ValueError(f"Menu item is sold out: {item.name}")
        total += item.price
    return round(total, 2)


def summarize_orders(orders: list[Order], menu: list[MenuItem]) -> dict[str, float]:
    """Return a mapping of person name to their order total in dollars."""
    return {order.person: calculate_order_total(order, menu) for order in orders}
