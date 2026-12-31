# Spec Change — Receipt Currency Label (PR #43)

- **Requested by:** Operations & Accounting
- **Intentional behavior change (2027):**
  - Old format: `Order ORD-104 | Total: $18.50`
  - New format: `Order ORD-104 | Total (USD): $18.50`
- **Reason:** Multi-currency exports require an explicit currency code on every receipt summary line.
- **Test impact:** `test_format_receipt_summary_currency_label` must be updated to assert the new `Total (USD):` contract.
