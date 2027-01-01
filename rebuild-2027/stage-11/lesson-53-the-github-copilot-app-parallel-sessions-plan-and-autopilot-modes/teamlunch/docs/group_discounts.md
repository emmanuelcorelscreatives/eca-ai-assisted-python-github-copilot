# `teamlunch.group_discounts`

## Constants

- `TIER_THRESHOLD_CENTS: int = 5000` - cumulative subtotal in integer cents at which the 10% tier starts.
- `TIER_DISCOUNT_PCT: int = 10` - discount percentage applied once the tier is reached.

## `compute_line_discount_cents`

```python
def compute_line_discount_cents(line_subtotal: int, cumulative_subtotal: int) -> int:
```

Calculates the discount for one line item. It returns 10% of `line_subtotal` in integer cents when `cumulative_subtotal` is at least `5000`; otherwise it returns `0`. The percentage is truncated to an integer cent using floor division.

### Parameters

- `line_subtotal: int` - line item subtotal in integer cents.
- `cumulative_subtotal: int` - running order subtotal in integer cents.

### Returns

- `int` - discount in integer cents.

### Edge cases

- At a cumulative subtotal of exactly `5000`, the discount applies.
- Below `5000`, the discount is `0`.
- The implementation does not explicitly validate negative inputs.
- When discounted, fractional cents are discarded (`(line_subtotal * 10) // 100`).

## `apply_tiered_item_discounts`

```python
def apply_tiered_item_discounts(
    items: list[tuple[str, int, int]],
) -> dict[str, Any]:
```

Processes items in list order and adds each line subtotal to a running total. The item that brings cumulative spending to or above `5000` cents, and every later item, receives a 10% discount. Each line is identified by its original list index.

### Parameters

- `items: list[tuple[str, int, int]]` - ordered items as `(name, quantity, unit_cents)` tuples. Monetary values are represented in integer cents.

### Returns

- `dict[str, Any]` with these keys:
  - `subtotal_cents: int` - sum of all line subtotals before discounts.
  - `total_discount_cents: int` - sum of per-line discounts.
  - `net_total_cents: int` - subtotal minus total discount.
  - `breakdown: list[dict[str, int | str]]` - one entry per item containing `index`, `item`, `line_subtotal_cents`, and `discount_cents`.

### Edge cases

- An empty item list returns a zero subtotal, discount, and net total with an empty breakdown.
- The threshold is checked after adding the current line to the running subtotal.
- The implementation does not explicitly validate item names, quantities, unit prices, or negative values.
- Per-line discounts use integer truncation, so the rounded discount can differ from a half-up rounding policy.

## Usage

```python
from teamlunch.group_discounts import (
    apply_tiered_item_discounts,
    compute_line_discount_cents,
)

line_discount = compute_line_discount_cents(2000, 5000)
result = apply_tiered_item_discounts([
    ("Bowl", 2, 1500),
    ("Wrap", 2, 1500),
])

assert line_discount == 200
assert result["subtotal_cents"] == 6000
assert result["total_discount_cents"] == 300
assert result["net_total_cents"] == 5700
assert result["breakdown"][0]["discount_cents"] == 0
assert result["breakdown"][1]["discount_cents"] == 300
print(result)
```
