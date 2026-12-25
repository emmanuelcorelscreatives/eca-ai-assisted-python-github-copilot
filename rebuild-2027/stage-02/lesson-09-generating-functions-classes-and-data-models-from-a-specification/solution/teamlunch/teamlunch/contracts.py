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

from dataclasses import dataclass


def _check_name(value: object, field: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string")


def _check_int(value: object, field: str) -> None:
    # bool is a subclass of int in Python, so reject it explicitly.
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field} must be an integer")


@dataclass(frozen=True)
class OrderLine:
    """One line of a TeamLunch order, priced in integer cents."""

    item_id: str
    quantity: int
    unit_price_cents: int

    def __post_init__(self) -> None:
        _check_name(self.item_id, "item_id")
        _check_int(self.quantity, "quantity")
        if self.quantity < 1:
            raise ValueError("quantity must be an integer >= 1")
        _check_int(self.unit_price_cents, "unit_price_cents")
        if self.unit_price_cents < 0:
            raise ValueError("unit_price_cents must be >= 0")

    @classmethod
    def from_dict(cls, data: dict) -> "OrderLine":
        """Build an OrderLine from a dict, raising ValueError for invalid data."""
        if not isinstance(data, dict):
            raise ValueError("OrderLine data must be a dict")
        try:
            return cls(
                item_id=data["item_id"],
                quantity=data["quantity"],
                unit_price_cents=data["unit_price_cents"],
            )
        except KeyError as exc:
            raise ValueError(f"missing field: {exc.args[0]}") from exc


@dataclass(frozen=True)
class Order:
    """A TeamLunch order made of one or more OrderLine values."""

    order_id: str
    person: str
    lines: tuple[OrderLine, ...]

    def __post_init__(self) -> None:
        _check_name(self.order_id, "order_id")
        _check_name(self.person, "person")
        object.__setattr__(self, "lines", tuple(self.lines))
        if not self.lines:
            raise ValueError("lines must contain at least one line")
        if not all(isinstance(line, OrderLine) for line in self.lines):
            raise ValueError("lines must contain OrderLine values")

    def total_cents(self) -> int:
        """Return the order total in integer cents."""
        return sum(line.quantity * line.unit_price_cents for line in self.lines)

    @classmethod
    def from_dict(cls, data: dict) -> "Order":
        """Build an Order from a dict whose lines are dicts or OrderLine values."""
        if not isinstance(data, dict):
            raise ValueError("Order data must be a dict")
        try:
            raw_lines = data["lines"]
            order_id = data["order_id"]
            person = data["person"]
        except KeyError as exc:
            raise ValueError(f"missing field: {exc.args[0]}") from exc
        if not isinstance(raw_lines, (list, tuple)) or not raw_lines:
            raise ValueError("lines must contain at least one line")
        lines = tuple(
            line if isinstance(line, OrderLine) else OrderLine.from_dict(line)
            for line in raw_lines
        )
        return cls(order_id=order_id, person=person, lines=lines)
