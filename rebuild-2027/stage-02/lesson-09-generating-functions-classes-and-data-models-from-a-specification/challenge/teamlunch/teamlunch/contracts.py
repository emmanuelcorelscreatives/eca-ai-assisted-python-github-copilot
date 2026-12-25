"""TeamLunch order data contract.

SPEC: TeamLunch order data contract
OrderLine:
  item_id: str, the menu item id, must be a non-empty string
  quantity: int, number of portions, must be an integer >= 1
  unit_price_cents: int, price of one portion in integer cents, must be >= 0
Order:
  order_id: str, must be a non-empty string
  person: str, the person who placed the order, must be a non-empty string
  lines: list of OrderLine, must contain at least one line
Rules:
  money is always stored as integer cents, never as float dollars
  Order.total_cents() returns the sum of quantity * unit_price_cents over all lines
  OrderLine.from_dict(data) and Order.from_dict(data) build the models from a dict
  invalid data raises ValueError
"""

# TODO: Ask GitHub Copilot to generate OrderLine, Order, from_dict() and total_cents()
# from the specification above, then review and fix what it suggests.

class OrderLine:
    """Placeholder until the spec is implemented."""


class Order:
    """Placeholder until the spec is implemented."""
