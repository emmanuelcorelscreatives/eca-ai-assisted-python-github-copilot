"""Menu formatting helpers for TeamLunch."""
from teamlunch.menu import MenuItem


def format_price(price: float) -> str:
    """Format a price in dollars as a dollar string like '$12.50'."""
    return f"${price:.2f}"


def format_menu_line(item: MenuItem) -> str:
    """Format a single menu item with price, optional dietary tags, and sold-out status."""
    line = f"{item.name} - {format_price(item.price)}"
    if item.dietary_tags:
        tags = ", ".join(item.dietary_tags)
        line = f"{line} [{tags}]"
    if not item.available:
        line = f"{line} (sold out)"
    return line


def format_menu(items: list[MenuItem]) -> str:
    """Format a list of menu items, one per line."""
    return "\n".join(format_menu_line(item) for item in items)
