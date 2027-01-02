## Lesson 62 — Audit Logs, Usage Metrics, Budgets and Copilot Code Review Insights (Stage 13, Lesson 2)

**Outcome:** Monitor Copilot usage and cost responsibly.

**Practice:** Review usage metrics and audit logs, and set a budget. The monthly TeamLunch review uses a checklist and a sample usage file labeled as sample data.

Personal GitHub.com pages are recorded live on the signed-in personal account. Organization and enterprise pages are taught from the official GitHub Docs, because this account is not in an organization. The local TeamLunch review is recorded live in VS Code, with the project tree, the editor, and the integrated terminal visible together.

### AI credits

Copilot usage is measured in AI credits. One AI credit equals $0.01 USD. Copilot Pro costs $10 a month and includes 1,000 base credits plus 500 flex credits, 1,500 in total. Code completions and next edit suggestions are not billed in AI credits. Included credits do not carry over. The allowance resets at 00:00 UTC on the first day of each month. Since June 1, 2026, AI credits replaced premium request billing, except on older annual plans.

### Live personal usage

On the live recording, **Billing and licensing > AI usage** showed included usage of **580 / 1,500 AI credits** for Copilot Pro, for January 1 to January 2, 2027. The allowance resets on February 1, 2027 UTC. Additional usage was **$0 / $0 budget**, marked **Not enabled**. Each AI credit is $0.01.

The model table listed included credits and included usage:

- Code Review model: 367.36 credits, $3.67
- Claude Sonnet 5.5: 97.00 credits, $0.97
- Fusion (Standard): GPT-6.1 Terra: 72.08 credits, $0.72
- Claude Sonnet 5.6: 21.83 credits, $0.22
- Fusion (Standard): GPT-6 Luna: 11.22 credits, $0.11

**Copilot settings > Usage** confirmed the same included usage, **580 / 1,500 AI credits**, the same reset date, and additional usage of **$0.00 / $0 budget**, **Not enabled**.

### Budgets and alerts

On the live **Budgets and alerts** page, five budgets were already listed: Git LFS, Codespaces, All AI Credit SKUs, Packages, and Actions. Each showed **$0.00 / $0.00**, **100%**, and **Usage blocked**. Those existing $0 budgets are why paid overage stays off. **Included usage alerts** were **On**.

**New budget** offered **AI credits budget**, **Product-level budget**, and **SKU-level budget**. AI credits budget was preselected. **Next** opened **Configure budget**, with scope **Account**. The form notes that usage before budget creation isn't counted in the current billing cycle. The amount entered was $5. **Stop usage when budget limit is reached** was checked by default. **Receive budget threshold alerts** was checked, for emails at 75%, 90%, and 100%. The budget was not saved. The recording cancels without creating it.

A soft budget only sends alerts. A hard budget uses **Stop usage when budget limit is reached**. Because one credit is one cent, a ten dollar budget covers one thousand credits. A new budget counts usage only from its creation date.

### Security log and organization audit log

On the personal account, **Settings > Archives > Security log** lists recent actions. The live filter `action:copilot` showed: **We couldn't find any events matching your search.** An empty result is a real result.

Teams use the organization audit log. Only owners can open it. It keeps 180 days. Search `action:copilot` for Copilot plan events, and `actor:Copilot` for agent activity. This account is not in an organization, so that part is a walkthrough of the official documentation.

### Usage metrics and code review insights

Copilot usage metrics dashboards serve enterprises and organizations, after the **Copilot usage metrics** policy is enabled. Data for a day arrives within two full UTC days. The REST API provides enterprise and organization reports, by user and by repository.

Repository insights is available for organization-owned repositories. Its Copilot code review section appears when the usage metrics and code review policies are enabled. Four cards stand out: overall address rate, high-severity address rate, merged pull requests reviewed by Copilot with no later human change request, and pull requests merged without Copilot review. These signals never replace human review.

### TeamLunch monthly review

```bash
python3 scripts/summarize_usage.py sample-data/sample_copilot_usage.csv
```

The sample file is labeled SAMPLE DATA. The summary printed 20 rows, from 2027-01-04 to 2027-01-28, **Total AI credits: 48.6**, and **Estimated cost: $0.49**, then totals by feature and by model.

Monthly checklist:

1. Record included credits used and any additional usage.
2. Note which models and features used the most.
3. Check the budget, whether it stops usage, and whether alerts are on.
4. Filter the security log, or the organization audit log, for Copilot events.
5. For a team, review usage metrics and code review insights.
6. Choose one improvement and write the result down for next month.
