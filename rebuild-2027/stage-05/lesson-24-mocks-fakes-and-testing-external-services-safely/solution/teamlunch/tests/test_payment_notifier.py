"""Tests for external payment notification and resilient checkout."""
from io import BytesIO
import json
import logging
from urllib.error import HTTPError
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
    def __init__(self, responses: list[str | Exception]) -> None:
        self.responses = responses
        self.sent: list[tuple[str, int, str]] = []

    def notify(self, order_id: str, amount_cents: int, person: str) -> str:
        self.sent.append((order_id, amount_cents, person))
        if len(self.sent) > len(self.responses):
            raise AssertionError("Unexpected payment notification")
        response = self.responses[len(self.sent) - 1]
        if isinstance(response, Exception):
            raise response
        return response


def make_order():
    return Order(
        order_id="TL-100",
        person="Ada",
        lines=(OrderLine(item_id="jollof", quantity=2, unit_price_cents=1350),),
    )


def test_http_payment_notifier_notify_success():
    response = BytesIO(json.dumps({"receipt_id": "receipt-123"}).encode("utf-8"))
    notifier = HTTPPaymentNotifier("https://payments.example.test/webhook", timeout_seconds=4)

    with patch("teamlunch.payment_notifier.urlopen", return_value=response) as urlopen_mock:
        receipt_id = notifier.notify("TL-100", 2700, "Ada")

    assert receipt_id == "receipt-123"
    urlopen_mock.assert_called_once_with(ANY, timeout=4)
    request = urlopen_mock.call_args.args[0]
    assert request.full_url == "https://payments.example.test/webhook"
    assert request.get_method() == "POST"
    assert request.get_header("Content-type") == "application/json"
    assert json.loads(request.data.decode("utf-8")) == {
        "order_id": "TL-100",
        "amount_cents": 2700,
        "person": "Ada",
    }


def test_http_payment_notifier_notify_timeout():
    notifier = HTTPPaymentNotifier("https://payments.example.test/webhook")

    with patch(
        "teamlunch.payment_notifier.urlopen",
        side_effect=TimeoutError("request timed out"),
    ) as urlopen_mock:
        with pytest.raises(PaymentNotificationError, match="payment webhook unreachable"):
            notifier.notify("TL-100", 2700, "Ada")

    urlopen_mock.assert_called_once_with(ANY, timeout=3.0)


def test_http_payment_notifier_notify_http_503():
    notifier = HTTPPaymentNotifier("https://payments.example.test/webhook")
    http_error = HTTPError(
        "https://payments.example.test/webhook",
        503,
        "Service Unavailable",
        hdrs=None,
        fp=None,
    )

    with patch(
        "teamlunch.payment_notifier.urlopen", side_effect=http_error
    ) as urlopen_mock:
        with pytest.raises(
            PaymentNotificationError,
            match="payment webhook HTTP 503: Service Unavailable",
        ):
            notifier.notify("TL-100", 2700, "Ada")

    urlopen_mock.assert_called_once_with(ANY, timeout=3.0)


def test_submit_order_with_notification_retries_then_succeeds(order_store):
    order = make_order()
    notifier = FakePaymentNotifier([
        PaymentNotificationError("temporary outage"),
        "receipt-456",
    ])

    result = submit_order_with_notification(order, order_store, notifier, max_retries=2)

    assert result.order_id == "TL-100"
    assert result.total_cents == 2700
    assert result.notified is True
    assert result.attempts == 2
    assert result.receipt_id == "receipt-456"
    assert notifier.sent == [("TL-100", 2700, "Ada")] * 2
    assert order_store.load_order("TL-100") == order


def test_submit_order_persists_order_and_warns_after_persistent_failure(
    order_store, caplog
):
    order = make_order()
    notifier = FakePaymentNotifier([
        PaymentNotificationError("service unavailable") for _ in range(3)
    ])

    with caplog.at_level(logging.WARNING, logger="teamlunch.payment_notifier"):
        result = submit_order_with_notification(order, order_store, notifier, max_retries=2)

    assert result.notified is False
    assert result.attempts == 3
    assert result.receipt_id is None
    assert result.error_message == "service unavailable"
    assert notifier.sent == [("TL-100", 2700, "Ada")] * 3
    assert order_store.load_order("TL-100") == order
    assert [record.getMessage() for record in caplog.records] == [
        f"Payment notification failed for TL-100 (attempt {attempt}/3): service unavailable"
        for attempt in range(1, 4)
    ]
    assert all(record.levelno == logging.WARNING for record in caplog.records)


def test_submit_order_with_notification_succeeds(order_store):
    order = make_order()
    notifier = FakePaymentNotifier(["receipt-789"])

    result = submit_order_with_notification(order, order_store, notifier)

    assert result.notified is True
    assert result.receipt_id == "receipt-789"
    assert result.attempts == 1
    assert notifier.sent == [("TL-100", 2700, "Ada")]
    assert order_store.load_order("TL-100") == order


def test_submit_order_with_notification_zero_retries(order_store, caplog):
    order = make_order()
    notifier = FakePaymentNotifier([PaymentNotificationError("service unavailable")])

    with caplog.at_level(logging.WARNING, logger="teamlunch.payment_notifier"):
        result = submit_order_with_notification(order, order_store, notifier, max_retries=0)

    assert result.notified is False
    assert result.attempts == 1
    assert result.receipt_id is None
    assert result.error_message == "service unavailable"
    assert notifier.sent == [("TL-100", 2700, "Ada")]
    assert order_store.load_order("TL-100") == order
    assert [record.getMessage() for record in caplog.records] == [
        "Payment notification failed for TL-100 (attempt 1/1): service unavailable"
    ]
