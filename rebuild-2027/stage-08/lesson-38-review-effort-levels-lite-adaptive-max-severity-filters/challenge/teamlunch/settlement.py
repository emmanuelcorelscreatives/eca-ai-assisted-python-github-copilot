"""Settlement helpers for TeamLunch group orders."""


# Split total_cents across people in proportion to their positive integer weights.
# Inputs: total_cents (int, >= 0) and weights (non-empty list of positive ints).
# Output: list[int] of integer-cent shares, same length as weights, summing exactly to total_cents.
# Rules: raise ValueError if total_cents < 0, if weights is empty, or if any weight <= 0.
# Give each leftover cent to the largest fractional remainder; break ties by the earlier index.
def split_by_weights(total_cents: int, weights: list[int]) -> list[int]:
    """Split an integer-cent total across people in proportion to their weights.

    Args:
        total_cents: The amount to split, in integer cents (must be >= 0).
        weights: One positive integer weight per person (must be non-empty).

    Returns:
        A list of integer-cent shares, one per weight, that sums exactly to total_cents.
        Leftover cents go to the largest fractional remainders; ties go to the earlier index.

    Raises:
        ValueError: If total_cents is negative, weights is empty, or any weight is not positive.
    """
    if total_cents < 0:
        raise ValueError("total_cents must be non-negative")
    if not weights:
        raise ValueError("weights must not be empty")
    if any(w <= 0 for w in weights):
        raise ValueError("weights must be positive integers")
    weight_sum = sum(weights)
    raw = [total_cents * w for w in weights]
    shares = [x // weight_sum for x in raw]
    remainders = [x % weight_sum for x in raw]
    leftover = total_cents - sum(shares)
    order = sorted(range(len(weights)), key=lambda i: (-remainders[i], i))
    if leftover > 1:
        for i in order[: leftover - 1]:
            shares[i] += 1
    return shares
