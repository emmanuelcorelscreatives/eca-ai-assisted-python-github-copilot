"""Unit tests for the TeamLunch web UI HTML renderer."""
import pytest

from teamlunch.web_ui import format_cents, render_page


@pytest.mark.parametrize(
    ("cents", "expected"),
    [
        (0, "$0.00"),
        (1350, "$13.50"),
        (5400, "$54.00"),
    ],
    ids=["zero", "single-entree", "group-order"],
)
def test_format_cents(cents: int, expected: str) -> None:
    assert format_cents(cents) == expected, f"Expected {cents} cents to format as {expected}"


def test_render_page_shows_sold_out_item_and_tier_discount() -> None:
    page = render_page(selected_id="jollof", qty=4)
    assert "Lentil &amp; Avocado Salad" in page, "Sold-out salad should be listed on the menu"
    assert "Sold Out" in page, "Sold-out badge should be rendered"
    assert "Subtotal: <strong>$54.00</strong>" in page, "4x Jollof ($13.50) should total $54.00 subtotal"
    assert "10% group discount applied (-$5.40)" in page, "Orders >= $50.00 should apply 10% group discount"
    assert "Total: $48.60" in page, "Final discounted total should be $48.60"


def test_render_page_dietary_filter() -> None:
    page = render_page(diet="vegan")
    assert "Veggie Shawarma Wrap" in page, "Vegan wrap should appear under vegan filter"
    assert "data-item-id='jollof'" not in page, "Non-vegan row should be excluded from menu table under vegan filter"
    assert "data-item-id='shawarma'" in page, "Vegan row should be present in menu table"
