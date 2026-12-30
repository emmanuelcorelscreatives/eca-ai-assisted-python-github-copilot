# Lesson 13. Prompting with Goal, Context, Constraints and Expected Output

Emmanuel Corels Academy

Stage 3: Copilot Chat: Context, Prompting and Understanding Code

Structure GitHub Copilot Chat prompts so the output is specific, paste-ready, and testable on the first try: watch a weak one-line prompt stall Copilot Chat on `teamlunch/billing.py`, rewrite it into a 4-part prompt (**Goal**, **Context**, **Constraints**, **Expected Output**) to generate `apply_team_discount()`, reuse the exact same formula to generate targeted `pytest` unit tests and run a constrained edge-case audit, then verify every boundary live in Python and `pytest` (87 passed).

[Course repository](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot)

- [Copilot Chat Prompt Formula Card (1-page PDF)](resources/copilot-prompt-formula-card.pdf)
- [TeamLunch: Lesson 13 finished code (87 tests passing)](teamlunch/)
- [Commands and Explanations for Lesson 13](../../../COMMANDS_AND_EXPLANATIONS.md#lesson-13-prompting-with-goal-context-constraints-and-expected-output)

## What changed in TeamLunch

Continuing directly from Lesson 12's TeamLunch codebase (80 tests passing):

- `teamlunch/billing.py` — added `apply_team_discount(subtotal_cents: int, num_people: int, discount_percent: int = 10, min_people: int = 5) -> int` using pure integer-cent math, half-up rounding `(subtotal_cents * discount_percent + 50) // 100` matching `split_with_tip`, and strict `ValueError` validation before the `num_people < min_people` early return.
- `tests/test_billing.py` — added 7 unit tests (12 billing tests total; **87 TeamLunch tests passing**) covering qualifying orders, below-threshold orders, half-up rounding (`4155 -> 3739`, `5 -> 4`), rounding below half a cent (`4 -> 4`), `0%` and `100%` bounds, custom `min_people`, `0`-cent subtotal, all four `ValueError` guards, and composition with `split_with_tip`.

## Quick verification

```bash
cd teamlunch
python -m pytest -v tests/test_billing.py
python -m pytest -q
```
