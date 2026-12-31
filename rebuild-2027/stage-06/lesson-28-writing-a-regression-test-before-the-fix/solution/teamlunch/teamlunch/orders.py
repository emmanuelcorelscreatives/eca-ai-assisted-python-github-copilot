"""Order calculation helpers for TeamLunch."""
from dataclasses import dataclass
from teamlunch.menu import MenuItem, require_available_item


@dataclass(frozen=True)
class Order:
    person: str
    item_ids: tuple[str, ...]


def calculate_order_total(order: Order, menu: list[MenuItem]) -> int:
    """Return total order price in cents for all valid items in the order."""
    total = 0
    for item_id in order.item_ids:
        item = require_available_item(item_id, menu)
        total += item.price_cents
    return total


def summarize_orders(orders: list[Order], menu: list[MenuItem]) -> dict[str, int]:
    """Return a mapping of person name to their order total in cents."""
    return {order.person: calculate_order_total(order, menu) for order in orders}
