## Lesson 60 — Public Code Matches, Content Exclusion and a Copilot Security Audit (Stage 12, Lesson 5)

**Outcome:** Decide how Copilot handles suggestions that match public code, write content exclusion paths for sensitive files, and audit TeamLunch with the Stage 12 security checks.

**Practice:** Set or review Suggestions matching public code, inspect code references, write exclusion paths, and run a security audit of TeamLunch. This is the Stage 12 finale.

Local work is recorded live in signed-in VS Code, with the project tree, the editor, and the integrated terminal visible together. The GitHub.com settings are recorded live on GitHub.com. Nothing on GitHub was changed or saved during the recording.

### Suggestions matching public code

Copilot can generate code that matches public code on GitHub. The personal Copilot setting **Suggestions matching public code** has two choices. The GitHub.com dropdown labels them **Allowed** and **Blocked**.

- **Blocked** checks a suggestion, with about 150 characters of surrounding code, against public code on GitHub in most Copilot products. A match, or a near match, is not shown.
- **Allowed** lets matching suggestions appear, with details of the matches.

On the live recording, the personal account dropdown was open, the choices were Allowed and Blocked, and the current value was Allowed. The menu was closed without changing it. If the control is locked, an organization or enterprise policy may set it for you. The public-code index excludes private repositories, and it is refreshed periodically.

### Code references and licenses

When matching suggestions are allowed, Copilot can show where similar code was found. These are code references. For inline suggestions, only accepted, unchanged suggestions are checked. Matches typically occur in less than one percent of inline suggestions. A reference helps you decide whether to use, attribute, or remove the code.

In VS Code, open **View > Output**. On this VS Code build, the `[CODE REFERENCING]` line appeared in the **GitHub Copilot Chat** output channel. The channel named **GitHub Copilot Log (Code References)** stayed empty. Read the channel that actually contains the line.

The live demo opened `examples/fizz_buzz_demo.js`, typed `function fizzBuzz()`, and accepted the inline suggestion with Tab. The visible reference was timestamped from an earlier acceptance of the same suggestion. It reported similar code with 3 license types: GPL-3.0, MIT, and unknown. The later acceptance in this take did not add a second line.

### Content exclusion

Content exclusion tells Copilot to ignore certain files. In an excluded file, inline suggestions are not available. Its content does not inform suggestions in other files, or Copilot responses, and excluded files are skipped by Copilot code review.

Repository-level content exclusion is available only for a repository owned by an organization with Copilot Business or Copilot Enterprise, not for a personal repository. On the live recording, the public course repository belongs to a personal account. Under **Code, planning, and automation**, the Copilot entry expanded to Code review, Cloud, Internet access, MCP servers, Memory, and Dreaming. There was no Content exclusion entry. The Organizations page said: You are not a member of any organizations.

The lab file is a reference list. Saving it does not configure anything.

```yaml
# .github/copilot-content-exclusion.example.yml
- ".env"
- "secrets*"
- "*.pem"
- "/private/**"
```

Content exclusion is a guardrail for tools GitHub controls, not a file system security boundary. Third-party MCP servers are not guaranteed to respect it, and Copilot may use indirect editor information, such as hover definitions. It does not apply to symbolic links. Changes can take up to 30 minutes to reach an IDE. In VS Code, **Developer: Reload Window** reloads them sooner. Do not save a rule that changes Copilot for other people.

### Security audit of TeamLunch

Start with the files exclusion would protect.

- `.env.example` holds a fake placeholder key, not a real key.
- `.gitignore` lists `.env`, so a real local environment file stays out of Git.
- `git ls-files | wc -l` printed 78 tracked files.
- The secret search found names and placeholders only, including the fake placeholder in `private/partner_delivery.yml`.
- `teamlunch/notify_config.py` reads `TEAMLUNCH_PAYMENT_API_KEY` from the environment. The key is not stored in source.
- `git ls-files | grep -E "(^|/)\.env$"` printed **no tracked .env file**.

```bash
git ls-files | wc -l
git ls-files -z | xargs -0 grep -n -i -E "api_key|secret|token|password" | head -40
git ls-files | grep -E "(^|/)\.env$" || echo "no tracked .env file"
```

Then use the tools from this stage. In Copilot Chat, run `/security-review` and ask it to report findings without modifying files. The recorded reply was: **No security vulnerabilities found in the reviewed changes.** Scan with CodeQL and print the CSV. The security-extended results file was empty, 0 findings. `requirements.txt` lists only `pytest>=8.0`. The full test suite printed **281 passed**.

```bash
codeql database create codeql_db_l60 --language=python --source-root=. --overwrite
codeql database analyze codeql_db_l60 codeql/python-queries:codeql-suites/python-security-extended.qls --format=csv --output=codeql_l60.csv
cat codeql_l60.csv
TZ=UTC .venv/bin/pytest -q
```

### GitHub security overview

On the live **Security and quality** tab:

- Code scanning is not enabled. The page offers a link to enable code scanning, and CodeQL shows Set up.
- Secret scanning is enabled, with zero open and zero closed alerts, and the page says no secrets found.
- Dependabot alerts are off.

In **Settings > Advanced Security**:

- Secret scanning is on, push protection is on, and Copilot Autofix is on.
- The AI scan options and agentic autofix are off.
- Dependabot alerts, security updates, and grouped security updates are off.

Push protection blocks a push that contains a detected secret. Nothing was changed during the recording. Do not enable paid features just to complete the audit.

### Closing checklist

1. Decide the public code policy, Allowed or Blocked, and note whether a policy locks it.
2. When matches are allowed, check code references and licenses in the output channel that shows the line.
3. Write content exclusion paths for sensitive files, knowing exclusion is a guardrail.
4. Keep real secrets out of Git, and read every secret search hit.
5. Run `/security-review` and read its findings against the code.
6. Run CodeQL and read every finding.
7. Check secret scanning, push protection, code scanning, and Dependabot on GitHub.
8. Run the tests.

The Stage 12 challenge asks you to run this audit on your own TeamLunch copy and compare your notes with the solution and the cheat sheet.
