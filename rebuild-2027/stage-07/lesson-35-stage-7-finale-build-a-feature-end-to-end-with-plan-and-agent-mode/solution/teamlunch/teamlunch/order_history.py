"""Order history and receipt formatting for TeamLunch."""

from teamlunch.contracts import Order
from teamlunch.order_store import SQLiteOrderStore
from teamlunch.receipt_formatter import format_receipt_summary


def order_history(store: SQLiteOrderStore) -> list[Order]:
    """Return stored orders sorted by order_id."""
    return sorted(store.list_orders(), key=lambda order: order.order_id)


def average_order_cents(store: SQLiteOrderStore) -> int:
    """Return the integer average order total in cents, or 0 when there are no orders."""
    orders = order_history(store)
    if not orders:
        return 0
    return sum(order.total_cents() for order in orders) // len(orders)


def format_order_receipt(order: Order) -> str:
    """Format an order as a multi-line text receipt."""
    lines = [
        f"Order ID: {order.order_id}",
        f"Person: {order.person}",
    ]
    lines.extend(
        f"{line.item_id}: {line.quantity} × unit price ${line.unit_price_cents / 100:.2f}"
        for line in order.lines
    )
    lines.append(
        format_receipt_summary(order.order_id, order.total_cents() / 100)
    )
    return "\n".join(lines)
