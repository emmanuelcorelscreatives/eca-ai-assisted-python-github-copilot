"""Bill-splitting helpers for TeamLunch."""
# Lab (Lesson 6): Use GitHub Copilot inline suggestions to implement:
# 1. split_bill_even(total_cents: int, num_people: int) -> list[int]
#    - Raise ValueError if total_cents < 0 or num_people <= 0.
#    - Split evenly in integer cents and distribute remainder cents (+1) to the first people.
# 2. split_with_tip(total_cents: int, num_people: int, tip_percent: int = 0) -> list[int]
#    - Raise ValueError if tip_percent < 0.
#    - Add rounded integer-cent tip and split via split_bill_even.
