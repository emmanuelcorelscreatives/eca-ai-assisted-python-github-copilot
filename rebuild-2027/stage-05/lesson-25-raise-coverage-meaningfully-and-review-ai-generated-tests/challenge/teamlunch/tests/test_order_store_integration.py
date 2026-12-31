import pytest

from teamlunch.order_entry import build_order
from teamlunch.order_store import DEFAULT_DB_PATH


@pytest.fixture
def order_builder():
    def build(order_id, person="Ada", requests=None):
        if requests is None:
            requests = [("jollof", 2)]
        return build_order(order_id, person, requests)

    return build


@pytest.fixture(scope="module")
def isolation_db_paths():
    return set()


@pytest.fixture
def temporary_working_directory(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    assert not (tmp_path / DEFAULT_DB_PATH).exists()
    yield
    assert not (tmp_path / DEFAULT_DB_PATH).exists()


def test_first_order_store_starts_empty(order_store, tmp_path, isolation_db_paths, order_builder):
    assert order_store.db_path == tmp_path / "teamlunch_test.db"
    assert order_store.db_path not in isolation_db_paths
    isolation_db_paths.add(order_store.db_path)
    assert order_store.list_orders() == []
    order_store.save_order(order_builder("TL-ISOLATION"))


def test_second_order_store_starts_empty(order_store, tmp_path, isolation_db_paths, order_builder):
    assert order_store.db_path == tmp_path / "teamlunch_test.db"
    assert order_store.db_path not in isolation_db_paths
    isolation_db_paths.add(order_store.db_path)
    assert order_store.list_orders() == []
    order_store.save_order(order_builder("TL-ISOLATION"))


def test_default_database_is_not_created(temporary_working_directory, order_store, tmp_path, order_builder):
    assert str(DEFAULT_DB_PATH) == "teamlunch_orders.db"
    assert not (tmp_path / DEFAULT_DB_PATH).exists()
    order = order_builder("TL-DEFAULT")
    order_store.save_order(order)
    assert order_store.load_order(order.order_id) == order
    assert not (tmp_path / DEFAULT_DB_PATH).exists()


def test_save_and_load_order(order_store, order_builder):
    order = order_builder("TL-SAVE-001", "Ada", [("jollof", 2), ("suya", 1)])

    order_store.save_order(order)

    assert order_store.load_order(order.order_id) == order


def test_load_missing_order_returns_none(order_store):
    assert order_store.load_order("TL-MISSING") is None


def test_list_orders_sorted_by_order_id(order_store, order_builder):
    first = order_builder("TL-LIST-001", "Ada")
    second = order_builder("TL-LIST-002", "Bola", [("shawarma", 3)])

    order_store.save_order(second)
    order_store.save_order(first)

    assert order_store.list_orders() == [first, second]


def test_update_existing_order_replaces_person_and_lines(order_store, order_builder):
    original = order_builder("TL-UPDATE-001", "Ada", [("jollof", 1)])
    updated = order_builder("TL-UPDATE-001", "Bola", [("shawarma", 3), ("suya", 1)])

    order_store.save_order(original)
    order_store.save_order(updated)

    assert order_store.load_order(updated.order_id) == updated


def test_delete_order_removes_order_and_lines(order_store, order_builder):
    order = order_builder("TL-DELETE-001", "Ada", [("jollof", 2), ("flatbread", 1)])
    order_store.save_order(order)

    assert order_store.delete_order(order.order_id) is True
    assert order_store.load_order(order.order_id) is None
    assert order_store.list_orders() == []
    assert order_store.delete_order(order.order_id) is False
