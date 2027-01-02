# Lesson 58 — On-Demand Security Reviews and Secret Scanning in Copilot

**Stage 12, Lesson 3** — GitHub Copilot & AI-Assisted Python Development (2027)

## What You Learn
- Starting an on-demand security review with `/security-review` in signed-in VS Code Chat.
- Reviewing a local branch that contains an obviously fake credential and a concatenated SQL lookup.
- Reading the agent's own result and the later findings from the same chat, then comparing each finding with the code.
- Knowing that secret scanning inside security reviews is public preview and opt in until January 29, 2027.
- Distinguishing an editor review from GitHub-side secret scanning and push protection, which this lesson shows from official documentation only.

## Review Notes
Copilot CLI was not authenticated on this machine ("No authentication information found"), so the live review used VS Code Chat. The security-review agent was available. Its own returned result said no security vulnerabilities were found in the reviewed changes. The same chat then verified the branch diff and listed a high SQL injection in `teamlunch/order_lookup.py` and a medium planted fake credential in `teamlunch/payment_client.py`. A later attempt that prohibited terminal commands could not complete and is not a review result. The optional secret detectors were not enabled, so the credential row is the review's own finding, not a detector result.

## Planted Files
- `teamlunch/payment_client.py` — obviously fake demo key `FAKE_DEMO_ONLY_NOT_A_REAL_SECRET_0000`, marked as fake in the comment above it.
- `teamlunch/order_lookup.py` — SELECT that inserts the username into the SQL string with an f-string.

The branch is `security-review-demo`. The committed diff against master adds only these two files. Do not push the branch.

## Practice Prompt
Run `/security-review` on this local branch, write down the agent's own result and any later findings, and compare each finding with the planted lines before you decide whether to keep it.
