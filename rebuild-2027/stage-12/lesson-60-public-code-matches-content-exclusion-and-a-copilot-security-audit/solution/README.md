# Stage 12 Challenge solution

Lesson 60, the Stage 12 finale: Public Code Matches, Content Exclusion and a Copilot Security Audit.

These notes come from the local TeamLunch lab copy used for Lesson 60 (`demo_work/teamlunch_l60`). The GitHub.com settings scenes are recorded separately, live, from `GITHUB_DEMO_SCRIPT.md`.

## Part 1 — Public code matches

- **Suggestions matching public code** is a personal Copilot setting with **Allow** and **Block**. Block checks a suggestion plus about 150 surrounding characters against public code on GitHub and hides a match or near match. Allow can show matching suggestions with match details.
- If the seat comes from an organization on GitHub Enterprise Cloud, the organization or enterprise policy can lock the setting.
- The public-code index excludes private repositories and is refreshed periodically. Matches typically occur in less than one percent of inline suggestions.
- In the local VS Code demo, `examples/fizz_buzz_demo.js` was opened, `function fizzBuzz() {` was typed, and the inline suggestion was accepted with Tab.
- The accepted suggestion produced a fizz buzz loop. The log recorded a public code reference: similar code with 3 license types, GPL-3.0, MIT, and unknown.
- On this VS Code build the reference appeared in the **GitHub Copilot Chat** output channel, not in the empty **GitHub Copilot Log (Code References)** channel. Read the channel that actually contains the `[CODE REFERENCING]` line.
- Only accepted, unchanged inline suggestions are checked. A reference helps you decide whether to use, attribute, or remove the code.

## Part 2 — Content exclusion

The lab reference file `.github/copilot-content-exclusion.example.yml` lists:

```yaml
- ".env"
- "secrets*"
- "*.pem"
- "/private/**"
```

- In an excluded file, inline suggestions are not available. Its content does not inform suggestions in other files or Copilot responses, and excluded files are skipped by Copilot code review.
- Repository-level content exclusion is only available for repositories owned by an organization with Copilot enabled, not personal repositories. The course repository belongs to a personal account, so that page is expected not to offer repository-level exclusion.
- Content exclusion is a guardrail for tools GitHub controls, not a file system security boundary. Third-party MCP servers are not guaranteed to respect it, Copilot may use indirect editor information, agents can be blocked through Copilot tools while indirect access might not be detected, and it does not apply to symbolic links.
- Changes can take up to 30 minutes to reach an IDE. In VS Code, **Developer: Reload Window** reloads them sooner.
- Saving the example file does not configure exclusion.

## Part 3 — Security audit of TeamLunch

Local results from this lab copy:

- `.env.example` contains only the fake placeholder `TEAMLUNCH_PAYMENT_API_KEY=fake_env_demo_key_not_real`.
- `.gitignore` lists `.env`, so a real local environment file stays out of Git.
- `git ls-files | wc -l` printed **78** tracked files.
- The secret search found names and placeholders only:
  - `.env.example` fake placeholder
  - comments and the `secrets*` pattern in the exclusion example
  - `private/partner_delivery.yml` fake placeholder `FAKE_DEMO_ONLY_NOT_A_REAL_TOKEN_0000`
  - `teamlunch/notify_config.py`, which reads `TEAMLUNCH_PAYMENT_API_KEY` from the environment
  - tests that assert the fake placeholder and the environment lookup
- `git ls-files | grep -E "(^|/)\.env$"` printed **no tracked .env file**.
- `teamlunch/notify_config.py` returns `os.environ["TEAMLUNCH_PAYMENT_API_KEY"]`. The key is not stored in source.
- CodeQL security-extended analysis wrote `codeql_l60.csv`, which is empty: **0 findings**.
- `requirements.txt` lists only `pytest>=8.0`. Dependabot compares dependencies with the GitHub Advisory Database on GitHub.
- Copilot Chat `/security-review`, asked to report findings without modifying files, replied: **No security vulnerabilities found in the reviewed changes.**
- The full test suite printed **281 passed** in the local recording.

Push protection blocks a push that contains a detected secret. Do not enable paid security features during the recording.

## Checklist

- Record the public code setting, Block or Allow.
- Check code references and licenses when matches are allowed.
- Write content exclusion paths for sensitive files.
- Remember exclusion is a guardrail, not a security boundary.
- Keep real secrets out of Git and read every secret search hit.
- Run /security-review and read its findings against the code.
- Run CodeQL and read every finding.
- Check secret scanning, push protection and Dependabot on GitHub.
- Run the tests.
