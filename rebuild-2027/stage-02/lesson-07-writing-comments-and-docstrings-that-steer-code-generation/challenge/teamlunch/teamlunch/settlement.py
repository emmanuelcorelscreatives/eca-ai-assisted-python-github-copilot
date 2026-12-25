"""Settlement helpers for TeamLunch group orders."""

# Lab (Lesson 7): Writing Comments and Docstrings That Steer Code Generation
#
# Start from the Lesson 6 solution. Add one new helper, split_by_weights, to this file.
#
# Step 1. Replace the vague comment below with a precise prompt comment that states:
#         - Inputs:  total_cents (int) and weights (list of positive ints, one per person)
#         - Output:  list[int] of integer-cent shares, same length as weights,
#                    summing exactly to total_cents
#         - Rules:   raise ValueError if total_cents < 0, if weights is empty,
#                    or if any weight is not a positive integer;
#                    give each leftover cent to the largest fractional remainders,
#                    and break ties by giving the earlier person the cent.
# Step 2. Write the function signature with type hints:
#         def split_by_weights(total_cents: int, weights: list[int]) -> list[int]:
# Step 3. Let GitHub Copilot suggest the body from your comment, review every line,
#         and accept only what matches your rules (Tab, Ctrl+RightArrow, Esc).
# Step 4. Add a docstring that states the inputs, the returned list, and the ValueError cases.
# Step 5. Write pytest cases in tests/test_settlement.py and run:
#         uv run --with pytest python -m pytest -q
#
# Compare: try the vague comment once, note what Copilot guesses, then rewrite it.

# split the bill
