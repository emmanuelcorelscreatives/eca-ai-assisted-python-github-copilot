# Lesson 39 — Automatic Reviews, Re-Reviews and Copilot Pull Request Summaries

**Stage 8: Code Review with GitHub Copilot (2027)**  
**Goal:** Configure automatic review on PRs and generate PR summaries.

## Included Files
- `challenge/`: Initial TeamLunch PR commit (`delivery_fee_cents` missing negative `distance_km` validation + `.github/ruleset-copilot-auto-review.json` reference template).
- `solution/`: Follow-up fix commit adding the `distance_km < 0` `ValueError` guard and `test_delivery_fee_rejects_negative_distance` regression test (8 passed in `test_delivery_schedule.py`, 258 total).
- `resources/automatic-review-and-pr-summary-guide.pdf`: Downloadable 2-page Automatic Review & PR Summary Guide.
