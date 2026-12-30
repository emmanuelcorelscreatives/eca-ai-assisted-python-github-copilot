"""Order entry for TeamLunch: turn item ids and quantities into a Lesson 9 Order."""
from teamlunch.contracts import Order, OrderLine
from teamlunch.menu import MenuItem, find_item


def build_order(
    order_id: str,
    person: str,
    requests: list[tuple[str, int]],
    menu: list[MenuItem] | None = None,
) -> Order:
    """Build an Order from (item_id, quantity) requests.

    Each line takes its unit_price_cents from the menu, so money stays in integer cents.
    Raises ValueError for an unknown item, a sold-out item, a quantity that is not an
    integer >= 1, an empty request list, or a blank order_id or person.
    """
    if not requests:
        raise ValueError("requests must contain at least one item")
    lines = []
    for item_id, quantity in requests:
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 1:
            raise ValueError(f"quantity must be an integer >= 1: {item_id}")
        item = find_item(item_id, menu)
        if item is None:
            raise ValueError(f"Unknown menu item: {item_id}")
        if not item.available:
            raise ValueError(f"Menu item is sold out: {item.name}")
        lines.append(OrderLine(item_id=item.id, quantity=quantity, unit_price_cents=item.price_cents))
    return Order(order_id=order_id, person=person, lines=tuple(lines))
