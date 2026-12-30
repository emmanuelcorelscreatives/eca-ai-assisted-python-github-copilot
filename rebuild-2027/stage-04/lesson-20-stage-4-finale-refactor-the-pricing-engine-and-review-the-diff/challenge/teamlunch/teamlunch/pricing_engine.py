"""Legacy TeamLunch pricing engine (Stage 4 Finale starter — ready to refactor & review)."""

from datetime import datetime
from typing import Dict, List, Optional, Tuple

from teamlunch.formatter import format_price

PROMO_RATES = {
    "TEAM5": 5,
    "LAUNCH10": 10,
    "VIP15": 15,
}


def calc_order_prc(
    items: List[Tuple[int, int]],
    headcount: int,
    promo: Optional[str] = None,
    tip_pct: int = 0,
    tax_pct: int = 0,
) -> Dict:
    """Calculate subtotal, discounts, tax, tip, total, and even per-person shares."""
    if headcount <= 0:
        raise ValueError("headcount must be at least 1")
    if tip_pct < 0:
        raise ValueError("tip_pct must be non-negative")
    if tax_pct < 0:
        raise ValueError("tax_pct must be non-negative")
    s = 0
    for q, u in items:
        if q < 0 or u < 0:
            raise ValueError("item quantity and unit_cents must be non-negative")
        s += q * u

    # Duplicated team discount calculation (10% off when headcount >= 5)
    td = 0
    if headcount >= 5:
        td = (s * 10 + 50) // 100
    after_td = s - td

    # Optional promo code applied after team discount
    pd = 0
    if promo is not None:
        code = promo.strip().upper()
        if code:
            if code not in PROMO_RATES:
                raise ValueError(f"unknown promo code: {promo}")
            pd = (after_td * PROMO_RATES[code] + 50) // 100
    d = td + pd
    net = s - d

    # Duplicated half-up percentage math for tax and tip
    tx = (net * tax_pct + 50) // 100
    t = (net * tip_pct + 50) // 100
    fn = net + tx + t

    # Duplicated even-split logic
    b, r = divmod(fn, headcount)
    sh = [b + (1 if i < r else 0) for i in range(headcount)]

    ts = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    return {
        "sub": s,
        "disc": d,
        "tax": tx,
        "tip": t,
        "total": fn,
        "shares": sh,
        "ts": ts,
    }


def fmt_prc_quote(q):
    """Format a pricing quote dict into a concise multi-line summary."""
    lines = [
        f"Subtotal: {format_price(q['sub'])}",
        f"Discount: -{format_price(q['disc'])}",
        f"Tax: {format_price(q['tax'])}",
        f"Tip: {format_price(q['tip'])}",
        f"Total: {format_price(q['total'])}",
        f"Per person ({len(q['shares'])}): {', '.join(format_price(x) for x in q['shares'])}",
    ]
    return "\n".join(lines)
