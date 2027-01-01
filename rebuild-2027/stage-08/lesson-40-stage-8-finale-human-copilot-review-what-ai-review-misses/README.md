# Lesson 40. Stage 8 Finale: Human + Copilot Review — What AI Review Misses

**Stage 8: Code Review with GitHub Copilot** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Run the full Stage 8 review loop on one real pull request: local `/review`, a Copilot pull request summary, a Copilot pull request review, live fixes, a re-review request, and a green test suite.
- Separate what Copilot reviews well (local consistency, such as ties-to-even `round()` versus the half-up rule in `teamlunch/billing.py`) from what a human still owns (tier thresholds, dollar caps, input validation, and whether the tests prove the business rule).
- Request a Copilot re-review from the Reviewers panel after pushing the fix commit, and keep the human merge decision.

## Folders & Resource
- `challenge/teamlunch/` — the live pull request #7 starting state, commit `012c888`. `loyalty_tier_discount_cents` has three happy-path tests, and those tests pass even though the helper still has the review bugs.
- `solution/teamlunch/` — the live fix commit `5715afb`: input validation, the 10-person boundary, half-up rounding, the 2,500-cent cap, and four regression tests.
- `resources/stage-8-code-review-cheat-sheet.pdf` — 1-page **Stage 8 Cheat Sheet** covering Lessons 36–40.

## Live pull request
- Pull request #7: https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot/pull/7
- Title: Add loyalty tier discount calculation and tests #7
- Branch: `feature/pr-40-stage-8-finale-review`

## Recorded result
Copilot's first review on pull request #7 was **Changes recommended**, with one inline comment on the ties-to-even rounding. The same six lines still used `team_size > 10`, had no 2,500-cent (25 dollar) cap, and did not reject a negative subtotal or a non-positive team size. After the live fixes, the focused file is **7 passed** and the full TeamLunch suite is **267 passed**.
