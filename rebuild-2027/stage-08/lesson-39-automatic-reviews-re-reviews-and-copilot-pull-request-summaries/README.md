# Lesson 39 — Automatic Reviews, Re-Reviews and Copilot Pull Request Summaries

**Stage 8 — Code Review with GitHub Copilot**

## What You Will Practice
1. Configuring **Automatic Copilot code review** via personal settings (Profile → Copilot settings → Code review) and repository branch rulesets (Settings → Rulesets → New branch ruleset → Active → **Automatically request Copilot code review**, with optional **Review new pushes** and **Review draft pull requests**).
2. Generating a structured **Copilot Pull Request Summary** using the **Generate with Copilot** button in the VS Code GitHub Pull Requests extension (or the Copilot icon → Summary on GitHub.com, starting from a blank description).
3. Requesting a live **Copilot Code Review** on Pull Request #5, typing the fixes (`distance_km < 0` guard and half-up cent rounding) and regression test live in VS Code, pushing the follow-up commit, and triggering a **Copilot Re-Review** via the Reviewers re-request button.

## Folder Structure
- `challenge/` — Initial PR #5 state (`feaeff5`): `delivery_fee_cents(order_count, distance_km)` with 7 passing tests but missing negative-distance validation and using ties-to-even `round()`.
- `solution/` — Follow-up fix commit (`e48d9b3`): live-edited `delivery_schedule.py` with `distance_km < 0` guard and half-up rounding, plus `test_delivery_fee_cents_rejects_negative_distance` (8 passing tests).
- `resources/automatic-review-and-pr-summary-guide.pdf` — Quick-reference PDF guide covering official GitHub automatic review settings, re-review caveats, and PR summary best practices.

## Quick Verification
```bash
python -m pytest -q tests/test_delivery_schedule.py
```
