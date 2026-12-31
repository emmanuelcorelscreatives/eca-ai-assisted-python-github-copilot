# Lesson 25 solution

The recorded solution adds tests/test_stage5_coverage_review.py (144 lines, 10 tests). The full suite has 234 passing tests. Combined line and branch coverage is 100.0% (479 statements, 120 branches). Strict mypy is clean across 15 source files.

The starting suite stayed green when amount_cents in teamlunch/payment_notifier.py was changed to 0. After the assertions were strengthened, that same mutation fails test_http_payment_notifier_sends_payment_payload.
