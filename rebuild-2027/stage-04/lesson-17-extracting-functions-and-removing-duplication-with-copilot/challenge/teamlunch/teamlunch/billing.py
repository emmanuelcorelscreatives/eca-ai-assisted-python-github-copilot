"""Bill-splitting helpers for TeamLunch."""


# Split total_cents evenly across num_people in integer cents.
# Raise ValueError if total_cents < 0 or num_people <= 0.
# Distribute remainder cents (+1 each) to the first people so the sum equals total_cents.
def split_bill_even(total_cents: int, num_people: int) -> list[int]:
    """Split an integer cent total evenly across num_people."""
    if total_cents < 0:
        raise ValueError("total_cents must be non-negative")
    if num_people <= 0:
        raise ValueError("num_people must be at least 1")
    base, remainder = divmod(total_cents, num_people)
    return [base + (1 if i < remainder else 0) for i in range(num_people)]


# Add tip_percent to total_cents (rounded to nearest cent) and split evenly across num_people.
# Raise ValueError if tip_percent < 0.
def split_with_tip(total_cents: int, num_people: int, tip_percent: int = 0) -> list[int]:
    """Add an integer-cent tip percentage and split evenly across num_people."""
    if tip_percent < 0:
        raise ValueError("tip_percent must be non-negative")
    tip_cents = (total_cents * tip_percent + 50) // 100
    return split_bill_even(total_cents + tip_cents, num_people)

# Apply a team discount percentage when num_people >= min_people (rounded half-up to nearest cent).
# Raise ValueError if subtotal_cents < 0, num_people <= 0, min_people <= 0, or discount_percent not in 0..100.
def apply_team_discount(
    subtotal_cents: int,
    num_people: int,
    discount_percent: int = 10,
    min_people: int = 5,
) -> int:
    """Apply a team discount to an integer-cent subtotal."""
    if subtotal_cents < 0:
        raise ValueError("subtotal_cents must be non-negative")
    if num_people <= 0:
        raise ValueError("num_people must be at least 1")
    if min_people <= 0:
        raise ValueError("min_people must be at least 1")
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("discount_percent must be between 0 and 100")
    if num_people < min_people:
        return subtotal_cents
    discount_cents = (subtotal_cents * discount_percent + 50) // 100
    return subtotal_cents - discount_cents
