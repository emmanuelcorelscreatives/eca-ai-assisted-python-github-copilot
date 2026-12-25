# TeamLunch — Stage 2, Lesson 9 Challenge

Challenge for Stage 2, Lesson 9: Generating Functions, Classes and Data Models from a Specification.

This project continues from the Lesson 8 solution, where `MenuItem.price` became `price_cents` (int cents).

Open `teamlunch/contracts.py`. It holds the TeamLunch order data contract as a SPEC block: the `OrderLine` and `Order` fields, their types, money in integer cents, the validation rules, and `total_cents()`. The models are not implemented yet.

Your task:
1. Read the SPEC block.
2. Use GitHub Copilot inline suggestions to draft `OrderLine`, `Order`, `from_dict()` and `total_cents()`.
3. Review the draft against the spec. Watch for a float where the spec says integer cents, missing validation, and broken syntax.
4. Fix what is wrong, then run the tests.

The 24 earlier TeamLunch tests pass. The 31 new spec tests in `tests/test_order_contract.py` fail until the contract is implemented.

```bash
uv run --with pytest python -m pytest -q
```
