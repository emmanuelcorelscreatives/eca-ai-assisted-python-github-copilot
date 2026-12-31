"""External payment notification client and resilient checkout workflow."""

from dataclasses import dataclass
import json
import logging
from typing import Protocol
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from teamlunch.contracts import Order
from teamlunch.order_store import SQLiteOrderStore

logger = logging.getLogger(__name__)


class PaymentNotificationError(RuntimeError):
    """Raised when the external payment notification service fails."""


class PaymentNotifier(Protocol):
    """Boundary interface for notifying an external payment service."""

    def notify(self, order_id: str, amount_cents: int, person: str) -> str:
        """Send a payment notification and return a remote receipt ID."""
        ...


class HTTPPaymentNotifier:
    """Real HTTP webhook client for TeamLunch's external payment service."""

    def __init__(self, endpoint_url: str, timeout_seconds: float = 3.0) -> None:
        self.endpoint_url = endpoint_url
        self.timeout_seconds = timeout_seconds

    def notify(self, order_id: str, amount_cents: int, person: str) -> str:
        """POST order payment details to the remote webhook and return receipt_id."""
        payload = json.dumps(
            {
                "order_id": order_id,
                "amount_cents": amount_cents,
                "person": person,
            }
        ).encode("utf-8")
        req = Request(
            self.endpoint_url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urlopen(req, timeout=self.timeout_seconds) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                return str(body["receipt_id"])
        except HTTPError as exc:
            raise PaymentNotificationError(
                f"payment webhook HTTP {exc.code}: {exc.reason}"
            ) from exc
        except (TimeoutError, URLError, OSError) as exc:
            raise PaymentNotificationError(f"payment webhook unreachable: {exc}") from exc


@dataclass(frozen=True)
class CheckoutResult:
    """Outcome of persisting an order and attempting external payment notification."""

    order_id: str
    total_cents: int
    notified: bool
    attempts: int
    receipt_id: str | None = None
    error_message: str | None = None


def submit_order_with_notification(
    order: Order,
    store: SQLiteOrderStore,
    notifier: PaymentNotifier,
    max_retries: int = 2,
) -> CheckoutResult:
    """Persist an order first, then notify the external payment service with retries.

    The order is always saved to SQLite before calling the external notifier so a
    downstream timeout or HTTP outage never loses a confirmed TeamLunch order.
    """
    if max_retries < 0:
        raise ValueError("max_retries must be non-negative")

    store.save_order(order)
    total_cents = order.total_cents()
    last_error: str | None = None

    for attempt in range(1, max_retries + 2):
        try:
            receipt_id = notifier.notify(order.order_id, total_cents, order.person)
            return CheckoutResult(
                order_id=order.order_id,
                total_cents=total_cents,
                notified=True,
                attempts=attempt,
                receipt_id=receipt_id,
            )
        except (PaymentNotificationError, TimeoutError, OSError) as exc:
            last_error = str(exc)
            logger.warning(
                "Payment notification failed for %s (attempt %d/%d): %s",
                order.order_id,
                attempt,
                max_retries + 1,
                last_error,
            )

    return CheckoutResult(
        order_id=order.order_id,
        total_cents=total_cents,
        notified=False,
        attempts=max_retries + 1,
        receipt_id=None,
        error_message=last_error,
    )
