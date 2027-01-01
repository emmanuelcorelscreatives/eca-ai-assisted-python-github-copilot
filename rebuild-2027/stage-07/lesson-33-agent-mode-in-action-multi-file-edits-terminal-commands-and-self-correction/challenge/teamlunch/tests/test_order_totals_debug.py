"""Stage 6 Lesson 26 tests for TeamLunch checkout order totals."""

from teamlunch.order_totals import build_checkout_summary


def test_checkout_summary_computes_total_with_promo_tax_and_tip() -> None:
    payload = {
        "order_id": "TL-2601",
        "person": "Ada",
        "promo": " launch10 ",
        "lines": [
            {"item_id": "jollof", "quantity": 2, "unit_price_cents": 1250},
            {"item_id": "suya", "quantity": 1, "unit_price_cents": 1500},
        ],
    }

    summary = build_checkout_summary(payload, headcount=2, tip_pct=10, tax_pct=8)

    assert summary == {
        "order_id": "TL-2601",
        "person": "Ada",
        "subtotal_cents": 4000,
        "discount_cents": 400,
        "tax_cents": 288,
        "tip_cents": 360,
        "total_cents": 4248,
        "shares_cents": [2124, 2124],
    }


def test_checkout_summary_handles_blank_promo_and_single_person() -> None:
    payload = {
        "order_id": "TL-2602",
        "person": "Chidi",
        "promo": "   ",
        "lines": [
            {"item_id": "plantain", "quantity": 3, "unit_price_cents": 600},
        ],
    }

    summary = build_checkout_summary(payload, headcount=1, tip_pct=0, tax_pct=5)

    assert summary["subtotal_cents"] == 1800
    assert summary["discount_cents"] == 0
    assert summary["tax_cents"] == 90
    assert summary["total_cents"] == 1890
    assert summary["shares_cents"] == [1890]


def test_checkout_summary_applies_team_discount_for_five_people() -> None:
    payload = {
        "order_id": "TL-2603",
        "person": "Zara",
        "lines": [
            {"item_id": "jollof", "quantity": 5, "unit_price_cents": 1000},
        ],
    }

    summary = build_checkout_summary(payload, headcount=5, tip_pct=0, tax_pct=0)

    assert summary["subtotal_cents"] == 5000
    assert summary["discount_cents"] == 500
    assert summary["total_cents"] == 4500
    assert summary["shares_cents"] == [900, 900, 900, 900, 900]

