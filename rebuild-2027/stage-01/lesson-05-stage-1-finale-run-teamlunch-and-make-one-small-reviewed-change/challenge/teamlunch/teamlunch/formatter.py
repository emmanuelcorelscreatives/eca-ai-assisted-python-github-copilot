"""Menu formatting helpers for TeamLunch."""
from teamlunch.menu import MenuItem


def format_price(price_cents: int) -> str:
    """Format an integer cent amount as a dollar string like '$12.50'."""
    dollars = price_cents / 100
    return f"${dollars:.2f}"


def format_menu_line(item: MenuItem) -> str:
    """Format a single menu item as a human-readable line."""
    return f"{item.name} - {format_price(item.price_cents)}"


def format_menu(items: list[MenuItem]) -> str:
    """Format a list of menu items, one per line."""
    return "\n".join(format_menu_line(item) for item in items)
