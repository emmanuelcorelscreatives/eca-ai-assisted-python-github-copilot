import pytest

from teamlunch.order_store import SQLiteOrderStore


@pytest.fixture
def order_store(tmp_path):
    """Provide an isolated SQLite store for each test."""
    with SQLiteOrderStore(tmp_path / "teamlunch_test.db") as store:
        yield store
