# TeamLunch Monthly Copilot Cost and Usage Review

Scenario: the TeamLunch team reviews Copilot usage and cost once a month, at the start of the new monthly allowance.
Copilot usage is measured in AI credits. 1 AI credit = $0.01 USD.

## Personal account (Copilot Pro)

- [ ] Open Billing and licensing, then AI usage. Record the included credits used and any additional usage.
- [ ] Note which models used the most credits and their cost.
- [ ] Open Copilot settings, then Usage, and confirm the credits used this cycle.
- [ ] Open Budgets and alerts. Check the budget amount, whether it stops usage at the limit, and whether threshold alerts (75%, 90%, 100%) are on.
- [ ] Open Settings, then Security log. Filter with `action:copilot` and note any Copilot events. An empty result is a valid result.

## Team (organization or enterprise)

- [ ] Organization audit log: search `action:copilot` for plan, seat, policy and settings changes, and `actor:Copilot` for agent activity.
- [ ] Copilot usage metrics dashboard: active users, agent adoption, acceptance rate, language and model usage.
- [ ] Usage metrics API or NDJSON export, if the team keeps its own reports.
- [ ] Repository insights: Copilot code review address rates and pull requests merged without Copilot review.

## Decide and record

- [ ] Choose one improvement for next month, for example matching the model to the task or setting a session limit for long agent tasks.
- [ ] Write the date, the numbers and the decision in the review log so next month has a comparison.

## Sample data summary

The file `sample-data/sample_copilot_usage.csv` is SAMPLE DATA for practice. It is not a real bill.
Run `python3 scripts/summarize_usage.py sample-data/sample_copilot_usage.csv` to print totals by feature and by model.
