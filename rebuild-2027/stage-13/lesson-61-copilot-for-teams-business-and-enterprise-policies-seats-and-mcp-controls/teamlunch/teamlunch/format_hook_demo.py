from __future__ import annotations


def format_currency_label(cents: int) -> str:
    return "$" + f"{cents / 100:.2f}"
