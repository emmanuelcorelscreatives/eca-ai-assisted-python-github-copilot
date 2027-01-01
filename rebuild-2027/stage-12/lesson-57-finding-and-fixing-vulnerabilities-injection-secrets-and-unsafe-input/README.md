# Lesson 57 — Finding and Fixing Vulnerabilities: Injection, Secrets and Unsafe Input

**Stage 12, Lesson 2** — GitHub Copilot & AI-Assisted Python Development (2027)

## What You Learn
- Reviewing TeamLunch for SQL injection, a missing authorization check, and a leaked secret, with Copilot as an assistant, not an authority.
- Fixing injection by passing caller input as a bound SQL parameter so quotes and other input stay data.
- Adding an explicit kitchen-admin role check before an admin export lists orders.
- Removing an obviously fake credential from source and reading it from an environment variable.
- Verifying the fixes with local pytest checks. Every credential in this lab is obviously fake, and every check stays local.

## Review Notes
Copilot Chat flagged the concatenated search query and the missing role check. It did not treat the labeled fake demo key in notify_config.py as a leaked secret. The hardcoded fake value was still removed from source, because a credential stored in source is the finding even when the value is a demo placeholder.

## Fixed Files
- teamlunch/menu_search.py — WHERE person = ? with the person name passed as (person,).
- teamlunch/admin_orders.py — rejects any caller whose role is not kitchen_admin.
- teamlunch/notify_config.py — reads TEAMLUNCH_PAYMENT_API_KEY from the environment.
- tests/test_security_review_l57.py — local checks for the three fixes.
- .gitignore — keeps local `.env` files out of Git.
- .env.example — shows `TEAMLUNCH_PAYMENT_API_KEY` with an obviously fake placeholder.

## Local Verification
```bash
TZ=UTC .venv/bin/pytest -q tests/test_security_review_l57.py
TZ=UTC .venv/bin/pytest -q
```
- Focused security tests: 3 passed
- Full TeamLunch suite: 279 passed

## Practice Prompt (Continues in the Stage Finale)
Repeat the review on one more helper and write down why you accepted or rejected each Copilot suggestion.

## Closing Checklist
1. Read the vulnerable lines yourself.
2. Ask Copilot to name the risk, the file, and a safe fix, without editing yet.
3. Compare the suggestion with the code. Copilot is an assistant, not an authority.
4. For injection, pass caller input as a bound parameter.
5. For authorization, require the expected role before returning protected data.
6. For secrets, remove the value from source, load it from the environment, and keep `.env` out of Git.
7. Run the focused test and the full suite.
8. If a real secret was committed, rotate it. History scrubbing is a separate coordinated cleanup.
