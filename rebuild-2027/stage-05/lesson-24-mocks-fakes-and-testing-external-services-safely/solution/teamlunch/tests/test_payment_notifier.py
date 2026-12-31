import logging
from urllib.error import HTTPError
from urllib.request import Request
from unittest.mock import ANY, patch

import pytest

from teamlunch.contracts import Order, OrderLine
from teamlunch.payment_notifier import (
    HTTPPaymentNotifier,
    PaymentNotificationError,
    PaymentNotifier,
    submit_order_with_notification,
)


class FakePaymentNotifier(PaymentNotifier):
    """In-memory notifier with scripted responses and recorded notifications."""

    def __init__(self, responses=(), *additional_responses) -> None:
        if additional_responses:
            scripted_responses = (
                list(responses) if isinstance(responses, (list, tuple)) else [responses]
            ) + list(additional_responses)
        elif isinstance(responses, (list, tuple)):
            scripted_responses = list(responses)
        else:
            scripted_responses = [responses]
        self.responses = scripted_responses
        self.sent: list[tuple[str, int, str]] = []

    def notify(self, order_id: str, amount_cents: int, person: str) -> str:
        self.sent.append((order_id, amount_cents, person))
        if not self.responses:
            raise AssertionError("No scripted payment notification response")

        response = self.responses.pop(0)
        if isinstance(response, BaseException):
            raise response
        if isinstance(response, type) and issubclass(response, BaseException):
            raise response()
        return response


def make_order():
    return Order(
        order_id="TL-PAY-001",
        person="Ada",
        lines=(OrderLine("jollof", 2, 1250),),
    )


def test_http_payment_notifier_success():
    notifier = HTTPPaymentNotifier("https://payments.example/notify", timeout_seconds=1.5)

    with patch("teamlunch.payment_notifier.urlopen") as mock_urlopen:
        mock_urlopen.return_value.__enter__.return_value.read.return_value = (
            b'{"receipt_id": "receipt-123"}'
        )

        receipt_id = notifier.notify("TL-001", 2500, "Ada")

    assert receipt_id == "receipt-123"
    mock_urlopen.assert_called_once_with(ANY, timeout=1.5)
    request = mock_urlopen.call_args.args[0]
    assert isinstance(request, Request)
    assert request.method == "POST"
    assert request.get_header("Content-type") == "application/json"
    assert request.data == b'{"order_id": "TL-001", "amount_cents": 2500, "person": "Ada"}'


def test_http_payment_notifier_translates_timeout():
    notifier = HTTPPaymentNotifier("https://payments.example/notify")

    with patch(
        "teamlunch.payment_notifier.urlopen",
        side_effect=TimeoutError("request timed out"),
    ) as mock_urlopen:
        with pytest.raises(
            PaymentNotificationError,
            match="payment webhook unreachable: request timed out",
        ):
            notifier.notify("TL-001", 2500, "Ada")

    mock_urlopen.assert_called_once_with(ANY, timeout=3.0)


def test_http_payment_notifier_translates_http_503():
    notifier = HTTPPaymentNotifier("https://payments.example/notify")
    error = HTTPError(
        "https://payments.example/notify",
        503,
        "Service Unavailable",
        hdrs=None,
        fp=None,
    )

    with patch(
        "teamlunch.payment_notifier.urlopen",
        side_effect=error,
    ) as mock_urlopen:
        with pytest.raises(
            PaymentNotificationError,
            match="payment webhook HTTP 503: Service Unavailable",
        ):
            notifier.notify("TL-001", 2500, "Ada")

    mock_urlopen.assert_called_once_with(ANY, timeout=3.0)


def test_submit_order_retries_then_succeeds(order_store):
    order = make_order()
    notifier = FakePaymentNotifier(
        [
            PaymentNotificationError("temporary outage"),
            "receipt-456",
        ]
    )

    result = submit_order_with_notification(order, order_store, notifier, max_retries=2)

    assert result.order_id == order.order_id
    assert result.total_cents == 2500
    assert result.notified is True
    assert result.attempts == 2
    assert result.receipt_id == "receipt-456"
    assert order_store.load_order(order.order_id) == order
    assert notifier.sent == [(order.order_id, 2500, order.person)] * 2


def test_submit_order_persists_after_persistent_notification_failure(
    order_store, caplog
):
    order = make_order()
    notifier = FakePaymentNotifier(
        [
            PaymentNotificationError("gateway unavailable"),
            PaymentNotificationError("gateway unavailable"),
            PaymentNotificationError("gateway unavailable"),
        ]
    )

    with caplog.at_level(logging.WARNING, logger="teamlunch.payment_notifier"):
        result = submit_order_with_notification(order, order_store, notifier, max_retries=2)

    assert result.order_id == order.order_id
    assert result.notified is False
    assert result.attempts == 3
    assert result.receipt_id is None
    assert result.error_message == "gateway unavailable"
    assert order_store.load_order(order.order_id) == order
    assert notifier.sent == [(order.order_id, 2500, order.person)] * 3
    assert "Payment notification failed for TL-PAY-001" in caplog.text
    assert "gateway unavailable" in caplog.text


def test_submit_order_with_notification_persists_and_notifies(order_store):
    order = make_order()
    notifier = FakePaymentNotifier(["receipt-789"])

    result = submit_order_with_notification(order, order_store, notifier)

    assert result.notified is True
    assert result.attempts == 1
    assert result.receipt_id == "receipt-789"
    assert order_store.load_order(order.order_id) == order
    assert notifier.sent == [(order.order_id, 2500, order.person)]


def test_submit_order_with_no_retries_persists_after_failure(order_store, caplog):
    order = make_order()
    notifier = FakePaymentNotifier(
        [PaymentNotificationError("gateway unavailable")]
    )

    with caplog.at_level(logging.WARNING, logger="teamlunch.payment_notifier"):
        result = submit_order_with_notification(order, order_store, notifier, max_retries=0)

    assert result.notified is False
    assert result.attempts == 1
    assert result.receipt_id is None
    assert result.error_message == "gateway unavailable"
    assert order_store.load_order(order.order_id) == order
    assert notifier.sent == [(order.order_id, 2500, order.person)]
    assert "attempt 1/1" in caplog.text
