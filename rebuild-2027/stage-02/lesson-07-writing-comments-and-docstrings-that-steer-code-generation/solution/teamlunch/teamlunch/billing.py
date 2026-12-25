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
