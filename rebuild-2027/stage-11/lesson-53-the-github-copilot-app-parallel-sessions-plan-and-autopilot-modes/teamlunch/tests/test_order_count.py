"""Unit tests for counting persisted TeamLunch orders and summarizing daily counts."""

import pytest

from teamlunch.contracts import Order, OrderLine
from teamlunch.order_count import order_count, summarize_order_counts
from teamlunch.order_store import SQLiteOrderStore


@pytest.fixture
def sqlite_store(tmp_path):
    with SQLiteOrderStore(tmp_path / "order_count.db") as store:
        yield store


def test_order_count_is_zero_for_new_database(sqlite_store) -> None:
    assert order_count(sqlite_store) == 0


def test_order_count_returns_number_of_saved_orders(sqlite_store) -> None:
    sqlite_store.save_order(Order(order_id="ORD-001", person="Ada", lines=(OrderLine("jollof", 1, 1250),)))
    sqlite_store.save_order(Order(order_id="ORD-002", person="Bola", lines=(OrderLine("suya", 1, 1450),)))
    assert order_count(sqlite_store) == 2


@pytest.mark.parametrize(
    ("counts", "expected"),
    [
        ([], {"total_orders": 0, "non_zero_days": 0, "peak_orders": 0}),
        ([0, 0, 0], {"total_orders": 0, "non_zero_days": 0, "peak_orders": 0}),
        ([5], {"total_orders": 5, "non_zero_days": 1, "peak_orders": 5}),
        ([3, 0, 7, 2], {"total_orders": 12, "non_zero_days": 3, "peak_orders": 7}),
    ],
    ids=["empty list", "all zero days", "single day", "mixed days"],
)
def test_summarize_order_counts_given_counts_returns_summary(counts, expected) -> None:
    assert summarize_order_counts(counts) == expected, "summary should match expected totals"
