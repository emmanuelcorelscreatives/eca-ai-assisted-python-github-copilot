# TeamLunch Copilot Governance Checklist (2027)

A working checklist for a small team, for example a 10-person TeamLunch team on Copilot Business.
It records decisions. It does not change any GitHub setting by itself.

Sources: official GitHub Docs on Copilot plans, organization and enterprise policies,
seat assignment, MCP server management, Copilot in the cloud, and model availability.

## 1. Plan and ownership

- [ ] Confirm the plan: Copilot Business (19 USD per granted seat per month, 1,900 AI credits per user per month) or Copilot Enterprise (39 USD, 3,900 credits, priority access to premium models).
- [ ] Name the organization owner who manages Copilot, and a backup.
- [ ] If the organization belongs to an enterprise, ask which policies the enterprise enforces and which it delegates.

## 2. Policies before seats

- [ ] Open the organization Settings, then Copilot, then Policies, and configure every policy before granting seats.
- [ ] Record each choice and the reason in the decision log below.
- [ ] Decide on Suggestions matching public code (Allowed or Blocked). For this privacy policy, the most restrictive organization wins.
- [ ] Decide whether to opt in to preview features. Previews may have flaws and may change or be discontinued.

## 3. Seats

- [ ] Grant seats to selected members or a team, so the list of people with access is explicit.
- [ ] Remember: billing starts when a seat is granted, and a seat granted mid-cycle is prorated.
- [ ] Check a CSV before uploading: users who are not members or outside collaborators are invited to join the organization (unless you use Enterprise Managed Users).
- [ ] When removing a seat at the organization level, the user keeps access until the end of the billing cycle.
- [ ] Review the seat list monthly and cancel seats nobody uses.

## 4. MCP servers

- [ ] Keep the "MCP servers in Copilot" policy enabled, and restrict servers to an approved list if needed.
- [ ] Prefer an enterprise managed settings allowlist (managed-settings.json, allowedMcpServers and deniedMcpServers). It is generally available.
- [ ] Treat a custom MCP registry with "Registry only" as public preview and weaker enforcement.
- [ ] Record the approved servers for TeamLunch in the decision log. The file .vscode/mcp.example.json shows an example configuration only; it does not enforce anything.

## 5. Agents and models

- [ ] Decide on the "Copilot in the cloud" policy, and on its child policy "Copilot in GitHub Mobile".
- [ ] Review the Models page: a lock icon means the enterprise enforced the model; a dropdown means the organization can choose; "Delegate to Default Policy" follows the default availability policy.

## 6. Review and drift

- [ ] Limit who can change Copilot policies, and review that list regularly.
- [ ] Use the audit log to monitor changes to policy settings.
- [ ] Review this checklist every quarter, and whenever GitHub announces a policy change.

## Decision log

| Area | Decision | Reason | Owner | Date |
| --- | --- | --- | --- | --- |
| Plan | Copilot Business | Central policy control for the team | Team lead | |
| Seats | Selected members | Know exactly who has access | Team lead | |
| Public code | Blocked | Avoid suggestions that match public code | Team lead | |
| MCP | Enabled, approved list only | Allow the GitHub MCP server, review others | Team lead | |
| Copilot in the cloud | Enabled | Delegate issues and review pull requests | Team lead | |
| Preview features | Off | Keep the team on generally available features | Team lead | |
