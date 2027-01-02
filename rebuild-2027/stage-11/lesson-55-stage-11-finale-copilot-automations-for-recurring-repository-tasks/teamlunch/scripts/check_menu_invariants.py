from __future__ import annotations

from teamlunch.menu import MenuItem, SAMPLE_MENU
from teamlunch.formatter import format_price


def main() -> None:
    for item in SAMPLE_MENU:
        if not item.name or not isinstance(item.name, str):
            raise ValueError(f"Invalid name for item {item.id}")
        if not isinstance(item.price_cents, int) or item.price_cents <= 0:
            raise ValueError(f"Invalid price_cents for item {item.id}")
        # Use format_price to ensure it works
        _ = format_price(item.price_cents)
    print(f"OK: {len(SAMPLE_MENU)} items")


if __name__ == "__main__":
    main()
