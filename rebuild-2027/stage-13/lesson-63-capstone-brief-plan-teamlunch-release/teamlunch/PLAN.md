# TeamLunch 1.0 Release Plan

## Approach
Deliver the three feature tracks in small, independently testable changes, then run the release security/regression gate and document only behavior that is actually delivered. Preserve public APIs and existing behavior; keep all amounts in integer cents and use sample data/fake senders only.

## Order of work and likely files
1. **Daily admin dashboard** — Reuse `teamlunch/reporting_core.py` and `teamlunch/weekly_reports.py`; add a small summary/access boundary in `teamlunch/` consistent with existing patterns. Add or update focused tests (likely `tests/test_dashboard.py`) for a normal day, an empty day, authorized access, and denied access with no data returned.
2. **CSV export** — Extend `teamlunch/report_export.py` without changing the existing text-export functions. Use Python's `csv` module and map the report row fields to `day,person,total_cents`; keep totals numeric and neutralize text cells starting with `=`, `+`, `-`, or `@`. Update `tests/test_report_export.py` for populated/empty exports, quoting, line breaks, formula prefixes, and legacy text behavior.
3. **Order confirmation notifications** — Reuse the `PaymentNotifier` protocol and error type in `teamlunch/payment_notifier.py`; implement the notification after successful order acceptance and make saved-order/notification-failure state explicit without resaving on retry. Update order-related tests or add focused notification tests using fake notifiers; cover exactly-once success, invalid orders, failure, and retry.
4. **Security and regression gate** — Review the dashboard authorization, CSV formula handling, and notification failure/retry behavior. Run `TZ=UTC python3 -m pytest -q`, then the repository's available secret-scanning and code-scanning checks; record outcomes and resolve high-severity findings.
5. **Release documentation** — Update `README.md` for setup, testing, dashboard, CSV, and notifications; add release notes with links to merged feature PRs. Use sample data and verify docs against the final behavior.

## Risks
- The current repository may not have an admin identity/authentication abstraction; avoid inventing a broad auth system and make access checks explicit at the narrowest existing boundary.
- Notification failure must not imply order rollback or duplicate persistence; define retry behavior around the existing order ID/result.
- CSV quoting alone does not prevent spreadsheet formula evaluation; sanitize only text fields while preserving integer totals.
- Security scanning tools may be unavailable locally; report that clearly rather than treating an unrun check as passing.

## Assumptions
- The existing Python modules and pytest suite are the source of truth; no new runtime dependency or payment provider is needed.
- Features can be built as separate PRs as stated in the brief, with the security gate and release docs following their merge.
- The requested deliverable here is this plan only; no project files, issues, or board are changed.
