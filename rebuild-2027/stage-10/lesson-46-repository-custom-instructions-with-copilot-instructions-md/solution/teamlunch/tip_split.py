from __future__ import annotations

"""Calculate and format a group lunch tip and split."""

from dataclasses import dataclass

from teamlunch.billing import percent_of_cents, split_bill_even
from teamlunch.formatter import format_price


@dataclass(frozen=True, slots=True)
class TipSplit:
    """Tip, total, individual shares, and their formatted summary."""

    tip_cents: int
    total_cents: int
    shares_cents: tuple[int, ...]
    summary: str


def calculate_tip_split(
    subtotal_cents: int, tip_percent: int, num_people: int
) -> TipSplit:
    """Calculate a half-up rounded tip and split the total in input order.

    Remainder cents are assigned to the first people. All inputs must be
    integers; the subtotal and tip percentage must be non-negative, and the
    number of people must be positive.

    Raises:
        ValueError: If any input is not an integer or is outside its range.
    """
    if isinstance(subtotal_cents, bool) or not isinstance(subtotal_cents, int) or subtotal_cents < 0:
        raise ValueError("subtotal_cents must be a non-negative integer")
    if isinstance(tip_percent, bool) or not isinstance(tip_percent, int) or tip_percent < 0:
        raise ValueError("tip_percent must be a non-negative integer")
    if isinstance(num_people, bool) or not isinstance(num_people, int) or num_people <= 0:
        raise ValueError("num_people must be a positive integer")

    tip_cents = percent_of_cents(subtotal_cents, tip_percent)
    total_cents = subtotal_cents + tip_cents
    shares_cents = tuple(split_bill_even(total_cents, num_people))
    shares = ", ".join(format_price(share) for share in shares_cents)
    summary = (
        f"Tip: {format_price(tip_cents)} | Total: {format_price(total_cents)}"
        f" | Per person: {shares}"
    )
    return TipSplit(tip_cents, total_cents, shares_cents, summary)
