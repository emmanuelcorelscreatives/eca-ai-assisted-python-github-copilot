## Lesson 61 — Copilot for Teams: Business and Enterprise Policies, Seats and MCP Controls (Stage 13, Lesson 1)

**Outcome:** Understand the organization policies that govern Copilot features, including plans, seats, feature toggles, MCP controls, and agent and model policies.

**Practice:** Walk through org policy settings, seats and feature toggles. This account is a personal Copilot Pro account and is not a member of any organization, so the organization and enterprise pages are taught from the official GitHub Docs. The personal Copilot settings on GitHub.com are recorded live. Nothing on GitHub was changed or saved.

Local work is recorded live in VS Code, with the project tree, the editor, and the integrated terminal visible together.

### Copilot Business and Copilot Enterprise

GitHub offers individual plans, such as Copilot Pro, and plans for teams.

- **Copilot Business** is made for organizations and enterprises. It offers centralized management and Copilot policy control, at 19 USD per granted seat per month, with 1,900 AI credits per user per month.
- **Copilot Enterprise** is designed for enterprises using GitHub Enterprise Cloud. It includes everything in Copilot Business, at 39 USD per granted seat per month, with 3,900 AI credits per user per month, and priority access to premium models.

Both plans include organization-wide policy management, content exclusion, audit logs, and MCP.

On the live Copilot plans page, the individual plans showed Free at 0 USD, Pro at 10 USD, Pro+ at 39 USD, and Max at 100 USD per user per month. The **For businesses** tab showed Business at 19 USD and Enterprise at 39 USD per user per month.

### How policies work

Policies control which Copilot features, agents and models your users can access, and how they can use them.

- In an enterprise, policies are set at the enterprise level first.
- For most policies, enterprise administrators can enable or disable a policy, or let organizations decide.
- If the enterprise owner has selected a specific policy, the organization cannot override it.
- A user is governed by the policies of the enterprise or organization where they receive their Copilot license.
- If a user gets a license from several organizations in the same enterprise, the least restrictive policy usually applies.
- Across different enterprises, the most restrictive policy almost always applies.

### Organization policies and feature toggles

An organization owner reaches the policies like this:

1. Click your profile picture, then **Organizations**, and select the organization.
2. Under the organization name, click **Settings**.
3. In the sidebar, under **Code, planning, and automation**, click **Copilot**.
4. Click **Policies** to edit the policies that control privacy and availability of features.
5. Click **Models** to edit the availability of models beyond the basic models.
6. For each policy, click the dropdown menu and select an enforcement option.

With Copilot Business or Copilot Enterprise, enabling Copilot in GitHub.com also shows options to opt in to user feedback collection and to preview features.

### Live personal Copilot settings

The live recording opens **Settings**, then **Copilot**, on the personal account.

- The Features page says **GitHub Copilot Pro is active for your account**.
- **Copilot can search the web** is **Disabled**.
- Under **Privacy**, **Suggestions matching public code** is **Allowed**. The dropdown shows Allowed and Blocked, and it was closed without changing the value.
- **Allow GitHub to use my data for AI model training** is **Enabled** on this personal Pro account. GitHub does not use Copilot Business or Copilot Enterprise customer data to train AI models, so that setting is not shown for those plans.
- In the sidebar, the Copilot pages are Features, Code review, **Cloud**, Agent secrets, and Memory. **Cloud** opens **Copilot in the cloud**.
- Under **Your repositories**, **Repository access** is **All repositories**.
- Under **Partner Agents**, **Allow Claude coding agent** is **Off**, and **Allow Codex coding agent** is **Off**.

The **Organizations** page says **You are not a member of any organizations.** There is no organization Policies page or seat list on this personal account.

### Seats

After setting up Copilot Business, an organization owner grants Copilot access to members.

- Seat billing starts when you grant access, no matter when the member first uses Copilot.
- A seat granted mid-cycle is prorated.
- In the organization settings, open **Copilot**, then **Access**, and click **Start adding seats**.
- Choose **Purchase for all members**, or **Purchase for selected members**, to pick teams or users, or upload a CSV file.
- Be careful with a CSV: users who are not members or outside collaborators are invited to join the organization, unless you use Enterprise Managed Users.
- To remove a seat, select the member under Access management and click **Cancel seat**.
- With organization-level revocation, the user keeps access until the end of the billing cycle.

### MCP controls

The Model Context Protocol, or MCP, connects AI models to data sources and tools.

- The **MCP servers in Copilot** policy defines whether MCP servers can run at all across Copilot clients.
- GitHub recommends keeping this policy enabled and, if necessary, restricting servers to an approved list.
- The recommended allowlist is the enterprise managed settings file, which is generally available and applies settings users cannot override. It allows or denies servers by name, server URL, or command.
- The alternative is a custom MCP registry, with **Restrict MCP access to registry servers** set to **Registry only**. That method is in public preview, with less secure matching, because users can bypass it by editing configuration files.

Example team configuration, which does not enforce anything by itself:

```json
{
  "servers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    }
  }
}
```

Example enterprise allowlist:

```json
{
  "allowedMcpServers": [
    { "serverUrl": "https://api.githubcopilot.com/*" }
  ],
  "deniedMcpServers": [
    { "serverCommand": ["npx", "-y", "@modelcontextprotocol/server-filesystem", "/"] }
  ]
}
```

### Agent and model policies

- The **Copilot in the cloud** policy replaced the separate policies for chatting on GitHub.com, chatting on GitHub Mobile, and assigning work to Copilot.
- **Copilot in GitHub Mobile** is a child policy, and people can use it only when both policies allow it.
- For models, an enterprise owner can enable or disable a model for everyone, or delegate the decision.
- In the organization model settings, a lock icon means the enterprise enforced the setting. A dropdown means the organization can choose Enabled or Disabled. **Delegate to Default Policy** means the model follows the **Default availability for released models** policy.

### TeamLunch governance files

```bash
ls docs/copilot-governance-checklist.md .vscode/mcp.example.json .github/managed-settings.mcp.example.json
ls .vscode .github | grep -i mcp
```

- `docs/copilot-governance-checklist.md` has six sections: plan and ownership, policies before seats, seats, MCP servers, agents and models, and review and drift. The decision log records each decision, the reason, the owner and the date.
- `.vscode/mcp.example.json` configures the GitHub MCP server. It is an example for the team, and it does not enforce anything.
- `.github/managed-settings.mcp.example.json` is an enterprise allowlist example. It allows the GitHub MCP server and denies a filesystem server pointed at the root.

### Policy checklist for a 10-person team

1. Configure policies before granting seats, and write down the reason for each choice.
2. Grant seats to selected members or a team.
3. Decide on suggestions matching public code.
4. Keep MCP servers in Copilot enabled, agree on an approved list of servers, and record it in the repository.
5. Decide whether Copilot in the cloud and preview features fit the team.
6. Limit who can change policies, and use the audit log to watch for policy drift.

Next lesson: monitor Copilot with audit logs, usage metrics, budgets and code review insights.
