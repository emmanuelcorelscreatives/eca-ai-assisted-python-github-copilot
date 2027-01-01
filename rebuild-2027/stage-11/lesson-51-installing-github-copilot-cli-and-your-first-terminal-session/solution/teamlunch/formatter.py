"""Menu formatting helpers for TeamLunch."""
from teamlunch.menu import MenuItem


def format_price(price_cents: int) -> str:
    """Format an integer cent amount as a dollar string like '$12.50'."""
    dollars = price_cents / 100
    return f"${dollars:.2f}"


def format_menu_line(item: MenuItem) -> str:
    """Format a single menu item with price, optional dietary tags, and sold-out status."""
    line = f"{item.name} - {format_price(item.price_cents)}"
    if item.dietary_tags:
        tags = ", ".join(item.dietary_tags)
        line = f"{line} [{tags}]"
    if not item.available:
        line = f"{line} (sold out)"
    return line


def format_menu(items: list[MenuItem]) -> str:
    """Format a list of menu items, one per line."""
    return "\n".join(format_menu_line(item) for item in items)


def format_item_count(count: int) -> str:
    """Format a count of items: '1 item' for one, otherwise '{count} items'."""
    if count < 0:
        raise ValueError(f"count must be >= 0, got {count}")
    if count == 1:
        return "1 item"
    return f"{count} items"
