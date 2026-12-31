# Lesson 27 Solution

The recorded fix is commit `43b713b`: `fix: update running_subtotal before computing tiered line discount`.

In `apply_tiered_item_discounts` inside `teamlunch/group_discounts.py`, `running_subtotal += line_subtotal` now runs before `discount = compute_line_discount_cents(line_subtotal, running_subtotal)`. The item that crosses the 5000-cent threshold is therefore evaluated against the subtotal that already includes its own line.

Verification: targeted tests **3 passed**, full suite **240 passed**, `mypy --disallow-untyped-defs teamlunch/` clean across **17 source files**.
