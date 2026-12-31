from unittest.mock import ANY, MagicMock, patch
from urllib.error import HTTPError

import pytest

from teamlunch.contracts import Order, OrderLine
from teamlunch.payment_notifier import (
    HTTPPaymentNotifier,
    PaymentNotificationError,
    PaymentNotifier,
    submit_order_with_notification,
)


def make_order(order_id: str = "TL-001", person: str = "Ada") -> Order:
    return Order(
        order_id=order_id,
        person=person,
        lines=(OrderLine(item_id="jollof", quantity=2, unit_price_cents=1250),),
    )


class FakePaymentNotifier(PaymentNotifier):
    def __init__(self, *responses: str | BaseException) -> None:
        self.responses = list(responses)
        self.sent: list[tuple[str, int, str]] = []

    def notify(self, order_id: str, amount_cents: int, person: str) -> str:
        self.sent.append((order_id, amount_cents, person))
        if not self.responses:
            raise AssertionError("FakePaymentNotifier has no scripted response")
        response = self.responses.pop(0)
        if isinstance(response, BaseException):
            raise response
        return response


@patch("teamlunch.payment_notifier.urlopen")
def test_http_payment_notifier_success(mock_urlopen):
    mock_response = MagicMock()
    mock_response.read.return_value = b'{"receipt_id": "RCPT-001"}'
    mock_urlopen.return_value.__enter__.return_value = mock_response
    notifier = HTTPPaymentNotifier("https://payments.example.test/notify", timeout_seconds=3.0)

    receipt_id = notifier.notify("TL-001", 2500, "Ada")

    assert receipt_id == "RCPT-001"
    mock_urlopen.assert_called_once_with(ANY, timeout=3.0)
    request = mock_urlopen.call_args.args[0]
    assert request.full_url == "https://payments.example.test/notify"
    assert request.method == "POST"


@patch("teamlunch.payment_notifier.urlopen")
def test_http_payment_notifier_timeout(mock_urlopen):
    mock_urlopen.side_effect = TimeoutError("timed out")
    notifier = HTTPPaymentNotifier("https://payments.example.test/notify", timeout_seconds=3.0)

    with pytest.raises(PaymentNotificationError, match="payment webhook unreachable"):
        notifier.notify("TL-001", 2500, "Ada")

    mock_urlopen.assert_called_once_with(ANY, timeout=3.0)


@patch("teamlunch.payment_notifier.urlopen")
def test_http_payment_notifier_http_503(mock_urlopen):
    mock_urlopen.side_effect = HTTPError(
        "https://payments.example.test/notify",
        503,
        "Service Unavailable",
        {},
        None,
    )
    notifier = HTTPPaymentNotifier("https://payments.example.test/notify", timeout_seconds=3.0)

    with pytest.raises(PaymentNotificationError, match="payment webhook HTTP 503"):
        notifier.notify("TL-001", 2500, "Ada")

    mock_urlopen.assert_called_once_with(ANY, timeout=3.0)


def test_submit_order_with_notification_retries_then_succeeds(order_store):
    order = make_order("TL-RETRY")
    notifier = FakePaymentNotifier(
        PaymentNotificationError("payment webhook unavailable"),
        TimeoutError("timed out"),
        "RCPT-RETRY",
    )

    result = submit_order_with_notification(order, order_store, notifier, max_retries=2)

    assert result.notified is True
    assert result.attempts == 3
    assert result.receipt_id == "RCPT-RETRY"
    assert result.error_message is None
    assert notifier.sent == [
        ("TL-RETRY", 2500, "Ada"),
        ("TL-RETRY", 2500, "Ada"),
        ("TL-RETRY", 2500, "Ada"),
    ]
    assert order_store.load_order(order.order_id) == order


def test_submit_order_with_notification_persistent_failure_saves_order_and_logs_warning(
    order_store, caplog
):
    order = make_order("TL-FAIL")
    notifier = FakePaymentNotifier(
        TimeoutError("timed out"),
        TimeoutError("timed out"),
        TimeoutError("timed out"),
    )

    with caplog.at_level("WARNING", logger="teamlunch.payment_notifier"):
        result = submit_order_with_notification(order, order_store, notifier, max_retries=2)

    assert result.notified is False
    assert result.attempts == 3
    assert result.receipt_id is None
    assert "timed out" in (result.error_message or "")
    assert notifier.sent == [
        ("TL-FAIL", 2500, "Ada"),
        ("TL-FAIL", 2500, "Ada"),
        ("TL-FAIL", 2500, "Ada"),
    ]
    assert order_store.load_order(order.order_id) == order
    assert sum(
        "Payment notification failed" in record.getMessage()
        for record in caplog.records
    ) == 3


def test_submit_order_with_notification_max_retries_zero(order_store, caplog):
    order = make_order("TL-NORETRY")
    notifier = FakePaymentNotifier(TimeoutError("timed out"))

    with caplog.at_level("WARNING", logger="teamlunch.payment_notifier"):
        result = submit_order_with_notification(order, order_store, notifier, max_retries=0)

    assert result.notified is False
    assert result.attempts == 1
    assert result.receipt_id is None
    assert result.error_message == "timed out"
    assert notifier.sent == [("TL-NORETRY", 2500, "Ada")]
    assert order_store.load_order(order.order_id) == order
    assert sum(
        "Payment notification failed" in record.getMessage()
        for record in caplog.records
    ) == 1


def test_submit_order_with_notification_persists_before_fake_notification(order_store):
    order = make_order("TL-MOCK")
    notifier = FakePaymentNotifier("RCPT-MOCK")

    result = submit_order_with_notification(order, order_store, notifier, max_retries=1)

    assert result.notified is True
    assert result.receipt_id == "RCPT-MOCK"
    assert result.attempts == 1
    assert notifier.sent == [("TL-MOCK", 2500, "Ada")]
    assert order_store.load_order(order.order_id) == order
