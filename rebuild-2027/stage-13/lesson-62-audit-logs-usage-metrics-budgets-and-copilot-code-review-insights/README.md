# Lesson 62 — Audit Logs, Usage Metrics, Budgets and Copilot Code Review Insights

Stage 13, Lesson 2 of the 2027 GitHub Copilot and AI-Assisted Python Development course.

Objective: monitor Copilot usage and cost responsibly.

Practice: review usage metrics and audit logs, and set a budget. The TeamLunch lab is a monthly cost and usage review.

## What the lesson shows

- AI credits, where one AI credit equals $0.01.
- Live personal AI usage: 580 / 1,500 AI credits, with the per-model table.
- Live Copilot settings Usage, confirming 580 / 1,500 AI credits.
- Live Budgets and alerts. Five existing $0 budgets are marked Usage blocked, which is why paid overage stays off. The new budget form was cancelled without creating a budget.
- Live personal security log filtered with action:copilot. No matching events.
- Organization audit logs, usage metrics, and Copilot code review insights from official GitHub Docs, because this personal account is not in an organization.
- Live VS Code demo of the TeamLunch checklist and the sample usage summary. The sample file is labeled SAMPLE DATA. The summary total is 48.6 sample AI credits, estimated $0.49.

## Lab

`rebuild-2027/stage-13/lesson-62-audit-logs-usage-metrics-budgets-and-copilot-code-review-insights/teamlunch/`

- `docs/monthly-copilot-review-checklist.md`
- `sample-data/sample_copilot_usage.csv`
- `scripts/summarize_usage.py`

```bash
python3 scripts/summarize_usage.py sample-data/sample_copilot_usage.csv
```

## Deliverables

- `lesson62_master_4k.mp4`
- `lesson62_master_4k.srt` and `lesson62_master_4k.vtt`
- `lesson62_short_9x16.mp4`
- `publish_copy.md`
- Thumbnails in `thumbnails/`, outfit spruce-green
