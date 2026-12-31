# Lesson 24. Mocks, Fakes and Testing External Services Safely

**Stage 5: Testing with GitHub Copilot** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Decide cleanly between **real local dependencies** (`tmp_path` SQLite), **hand-written in-memory fakes** (`FakePaymentNotifier`), and **`unittest.mock` boundary patches** (`patch`, `Mock`/`MagicMock`, `side_effect`, `assert_called_once_with`).
- Spot **over-mocking** live — proving inside `pytest` that mocking your own `SQLiteOrderStore` with `MagicMock` leaves a test bright green even when you break real production code (`store.flush_cache()`).
- Test external HTTP failures (`TimeoutError`, `HTTPError 503`) and checkout resilience (retry-then-succeed, persistent outage where the order is still persisted and a `WARNING` is logged via `caplog`).

## Folders & Resource
- `challenge/teamlunch/` — starter repo with `teamlunch/payment_notifier.py` (217 passing tests, 15 mypy-clean modules).
- `solution/teamlunch/` — final repo with `tests/test_payment_notifier.py` (`FakePaymentNotifier`, real `order_store` SQLite, and boundary `patch` on `urlopen`; 224 passing tests, 0 warnings, mypy strict clean).
- `resources/mock-vs-fake-decision-card.pdf` — 1-page printable **Mock vs. Fake Decision Card**.

## Quick Verification
```bash
cd solution/teamlunch
pytest -v tests/test_payment_notifier.py
pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
```
