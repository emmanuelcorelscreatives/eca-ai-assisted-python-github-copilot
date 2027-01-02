# Lesson 60 — Public Code Matches, Content Exclusion and a Copilot Security Audit

Stage 12 finale.

This lab is a fresh TeamLunch copy. The content exclusion example is a reference list. Saving it does not configure GitHub.

```yaml
- ".env"
- "secrets*"
- "*.pem"
- "/private/**"
```

Repository-level content exclusion is available only for a repository owned by an organization with Copilot Business or Copilot Enterprise, not for a personal repository.

## Local verification

```bash
git ls-files | wc -l
git ls-files -z | xargs -0 grep -n -i -E "api_key|secret|token|password" | head -40
git ls-files | grep -E "(^|/)\.env$" || echo "no tracked .env file"
TZ=UTC .venv/bin/pytest -q
```

Recorded local results: 78 tracked files, no tracked .env file, CodeQL security-extended CSV empty, and 281 passed.

On this VS Code build, the code referencing line appeared in the GitHub Copilot Chat output channel. The GitHub Copilot Log (Code References) channel stayed empty.

The GitHub.com practice in the lesson is live footage of the signed-in settings pages. Nothing was changed or saved.
