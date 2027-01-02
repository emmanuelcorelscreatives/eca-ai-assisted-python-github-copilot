"""TeamLunch pricing calculations and quote formatting."""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

from teamlunch.billing import apply_team_discount, percent_of_cents, split_bill_even
from teamlunch.formatter import format_price

PROMO_RATES: dict[str, int] = {
    "TEAM5": 5,
    "LAUNCH10": 10,
    "VIP15": 15,
}

__all__ = [
    "PROMO_RATES",
    "PricingQuote",
    "validate_pricing_inputs",
    "compute_order_subtotal_cents",
    "compute_promo_discount_cents",
    "calculate_order_pricing",
    "format_pricing_quote",
    "calc_order_prc",
    "fmt_prc_quote",
]


@dataclass(frozen=True)
class PricingQuote:
    subtotal_cents: int
    discount_cents: int
    tax_cents: int
    tip_cents: int
    total_cents: int
    shares_cents: tuple[int, ...]
    timestamp: datetime

    def as_dict(self) -> dict[str, int | list[int] | str]:
        """Return the legacy dictionary representation of this quote."""
        return {
            "sub": self.subtotal_cents,
            "disc": self.discount_cents,
            "tax": self.tax_cents,
            "tip": self.tip_cents,
            "total": self.total_cents,
            "shares": list(self.shares_cents),
            "ts": self.timestamp.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }


def validate_pricing_inputs(
    items: Sequence[tuple[int, int]],
    headcount: int,
    promo: str | None,
    tip_pct: int,
    tax_pct: int,
) -> None:
    """Validate order inputs while preserving legacy error messages."""
    if headcount <= 0:
        raise ValueError("headcount must be at least 1")
    if tip_pct < 0:
        raise ValueError("tip_pct must be non-negative")
    if tax_pct < 0:
        raise ValueError("tax_pct must be non-negative")
    for quantity, unit_cents in items:
        if quantity < 0 or unit_cents < 0:
            raise ValueError("item quantity and unit_cents must be non-negative")
    if promo is not None:
        code = promo.strip().upper()
        if code and code not in PROMO_RATES:
            raise ValueError(f"unknown promo code: {promo}")


def compute_order_subtotal_cents(items: Sequence[tuple[int, int]]) -> int:
    """Calculate an order subtotal from (quantity, unit cents) pairs."""
    return sum(quantity * unit_cents for quantity, unit_cents in items)


def compute_promo_discount_cents(
    discounted_subtotal_cents: int,
    promo: str | None,
) -> int:
    """Calculate a promo discount after the team discount."""
    if promo is None:
        return 0
    code = promo.strip().upper()
    if not code:
        return 0
    return percent_of_cents(discounted_subtotal_cents, PROMO_RATES[code])


def calculate_order_pricing(
    items: Sequence[tuple[int, int]],
    headcount: int,
    promo: str | None = None,
    tip_pct: int = 0,
    tax_pct: int = 0,
) -> PricingQuote:
    """Calculate subtotal, discounts, tax, tip, total, and even per-person shares."""
    validate_pricing_inputs(items, headcount, promo, tip_pct, tax_pct)

    subtotal_cents = compute_order_subtotal_cents(items)
    discounted_subtotal_cents = apply_team_discount(
        subtotal_cents,
        headcount,
        discount_percent=10,
        min_people=5,
    )
    team_discount_cents = subtotal_cents - discounted_subtotal_cents
    promo_discount_cents = compute_promo_discount_cents(discounted_subtotal_cents, promo)
    discount_cents = team_discount_cents + promo_discount_cents
    net_cents = discounted_subtotal_cents - promo_discount_cents

    tax_cents = percent_of_cents(net_cents, tax_pct)
    tip_cents = percent_of_cents(net_cents, tip_pct)
    total_cents = net_cents + tax_cents + tip_cents
    shares_cents = tuple(split_bill_even(total_cents, headcount))

    return PricingQuote(
        subtotal_cents=subtotal_cents,
        discount_cents=discount_cents,
        tax_cents=tax_cents,
        tip_cents=tip_cents,
        total_cents=total_cents,
        shares_cents=shares_cents,
        timestamp=datetime.now(timezone.utc),
    )


def calc_order_prc(
    items: Sequence[tuple[int, int]],
    headcount: int,
    promo: str | None = None,
    tip_pct: int = 0,
    tax_pct: int = 0,
) -> dict[str, int | list[int] | str]:
    """Calculate a quote and return the legacy dictionary representation."""
    return calculate_order_pricing(items, headcount, promo, tip_pct, tax_pct).as_dict()


def format_pricing_quote(quote: PricingQuote | Mapping[str, Any]) -> str:
    """Format a pricing quote or legacy quote mapping into a concise summary."""
    if isinstance(quote, PricingQuote):
        subtotal_cents = quote.subtotal_cents
        discount_cents = quote.discount_cents
        tax_cents = quote.tax_cents
        tip_cents = quote.tip_cents
        total_cents = quote.total_cents
        shares_cents = quote.shares_cents
    else:
        subtotal_cents = quote["sub"]
        discount_cents = quote["disc"]
        tax_cents = quote["tax"]
        tip_cents = quote["tip"]
        total_cents = quote["total"]
        shares_cents = quote["shares"]

    lines = [
        f"Subtotal: {format_price(subtotal_cents)}",
        f"Discount: -{format_price(discount_cents)}",
        f"Tax: {format_price(tax_cents)}",
        f"Tip: {format_price(tip_cents)}",
        f"Total: {format_price(total_cents)}",
        f"Per person ({len(shares_cents)}): {', '.join(format_price(share) for share in shares_cents)}",
    ]
    return "\n".join(lines)


fmt_prc_quote = format_pricing_quote
