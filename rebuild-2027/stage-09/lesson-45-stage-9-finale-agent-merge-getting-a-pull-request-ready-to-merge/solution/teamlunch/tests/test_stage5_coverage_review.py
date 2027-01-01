import json
from unittest.mock import ANY
from unittest.mock import MagicMock, patch

import pytest

from teamlunch.contracts import Order, OrderLine
from teamlunch.payment_notifier import (
    HTTPPaymentNotifier,
    PaymentNotificationError,
    submit_order_with_notification,
)
from teamlunch.reporting_core import compute_row_total_cents


def make_order(order_id: str, person: str = "Ada") -> Order:
    return Order(
        order_id=order_id,
        person=person,
        lines=(OrderLine("jollof", 2, 1250),),
    )


def test_order_rejects_non_order_line_item():
    with pytest.raises(ValueError):
        Order(
            order_id="TL-COVERAGE-LINES",
            person="Ada",
            lines=("not an OrderLine",),
        )

    with pytest.raises(ValueError, match="dict"):
        Order.from_dict(
            {
                "order_id": "TL-COVERAGE-DICT",
                "person": "Ada",
                "lines": ["not a dict"],
            }
        )


@pytest.mark.parametrize(
    ("missing", "data"),
    [
        ("lines", {"order_id": "TL-MISSING-LINES", "person": "Ada"}),
        ("order_id", {"person": "Ada", "lines": []}),
        ("person", {"order_id": "TL-MISSING-PERSON", "lines": []}),
    ],
)
def test_order_from_dict_rejects_missing_keys(missing, data):
    with pytest.raises(
        ValueError,
        match=f"^missing field: {missing}$",
    ) as exc_info:
        Order.from_dict(data)

    assert isinstance(exc_info.value.__cause__, KeyError)


def test_submit_order_rejects_negative_max_retries(order_store):
    order = Order(
        order_id="TL-NEGATIVE-RETRIES",
        person="Ada",
        lines=(OrderLine("jollof", 1, 1250),),
    )
    notifier = MagicMock()

    with pytest.raises(ValueError, match="max_retries"):
        submit_order_with_notification(
            order,
            order_store,
            notifier,
            max_retries=-1,
        )

    assert order_store.load_order(order.order_id) is None
    notifier.notify.assert_not_called()


@pytest.mark.parametrize("headcount", [0, -1])
def test_compute_row_total_cents_returns_subtotal_for_headcount_below_one(headcount):
    row = {"it": [(2, 1250)], "n": headcount}

    subtotal = compute_row_total_cents(row)

    assert subtotal == 2500
    assert isinstance(subtotal, int)


def test_list_orders_skips_order_deleted_mid_iteration(order_store):
    first = make_order("TL-LIST-FIRST")
    deleted_during_iteration = make_order("TL-LIST-SECOND")
    order_store.save_order(deleted_during_iteration)
    order_store.save_order(first)

    original_load_order = order_store.load_order

    def deleting_load_order(order_id):
        if order_id == first.order_id:
            order_store.delete_order(deleted_during_iteration.order_id)
        return original_load_order(order_id)

    order_store.load_order = deleting_load_order

    orders = order_store.list_orders()

    assert orders == [first]


@patch("teamlunch.payment_notifier.urlopen")
def test_http_payment_notifier_sends_payment_payload(mock_urlopen):
    mock_response = MagicMock()
    mock_response.read.return_value = b'{"receipt_id": "RCPT-SMOKE"}'
    mock_urlopen.return_value.__enter__.return_value = mock_response

    notifier = HTTPPaymentNotifier("https://payments.example.test/notify")
    receipt_id = notifier.notify("TL-SMOKE", 2500, "Ada")

    assert receipt_id == "RCPT-SMOKE"
    mock_urlopen.assert_called_once_with(ANY, timeout=3.0)

    request = mock_urlopen.call_args.args[0]
    assert json.loads(request.data) == {
        "order_id": "TL-SMOKE",
        "amount_cents": 2500,
        "person": "Ada",
    }
    assert request.get_header("Content-type") == "application/json"
    assert notifier.timeout_seconds == 3.0


@patch("teamlunch.payment_notifier.urlopen")
def test_http_payment_notifier_preserves_timeout_error_as_cause(mock_urlopen):
    timeout_error = TimeoutError("timed out")
    mock_urlopen.side_effect = timeout_error
    notifier = HTTPPaymentNotifier("https://payments.example.test/notify")

    with pytest.raises(
        PaymentNotificationError,
        match=r"^payment webhook unreachable:",
    ) as exc_info:
        notifier.notify("TL-TIMEOUT", 2500, "Ada")

    assert exc_info.value.__cause__ is timeout_error
