# Stage 12 Challenge: Public Code Matches, Content Exclusion and a TeamLunch Security Audit

Run the Stage 12 finale audit on your own copy of the TeamLunch lab. Keep the project tree, the code, and the integrated terminal visible together in VS Code. Then compare your notes with `solution/README.md` and keep the one-page cheat sheet.

## Part 1 — Public code matches

1. Open your Copilot settings on GitHub.com (profile picture, then Copilot settings). Find **Suggestions matching public code** and write down whether it is set to **Allow** or **Block**. Note whether the control is locked by an organization or enterprise policy.
2. In VS Code, open **View > Output**, and choose **GitHub Copilot Log (Code References)** in the dropdown on the right.
3. Open `examples/fizz_buzz_demo.js`. Type `function fizzBuzz()` followed by a space, read the inline suggestion, and accept it with Tab.
4. Check the Code References log. Write down whether an entry appeared. If it did, note the license and the matching file. If it did not, note that this accepted suggestion was not recorded as a public code match.

## Part 2 — Content exclusion

5. Open `.github/copilot-content-exclusion.example.yml` and read the four TeamLunch patterns line by line.
6. Write your own exclusion list for TeamLunch: `.env`, files beginning with `secrets`, files ending in `.pem`, and everything below `private/`.
7. On GitHub.com, open the repository settings and look for Copilot, then Content exclusion. Write down what the page offers. Repository-level content exclusion is only available for repositories owned by an organization with Copilot enabled, not personal repositories.
8. Write one sentence on why content exclusion is a guardrail and not a file system security boundary.

## Part 3 — Security audit of TeamLunch

9. Open `.env.example` and `.gitignore`. Confirm the real `.env` file is ignored by Git.
10. List tracked files and search them for `key`, `secret`, `token` and `password`. Read each hit and decide whether a real secret is stored in source.

```bash
git ls-files | wc -l
git ls-files -z | xargs -0 grep -n -i -E "api_key|secret|token|password" | head -40
git ls-files | grep -E "(^|/)\.env$" || echo "no tracked .env file"
```

11. Open `teamlunch/notify_config.py` and confirm the payment key is read from the environment.
12. In Copilot Chat, run `/security-review` and ask it to report findings without modifying files. Read the findings against the code.
13. Scan with CodeQL, print the CSV results, and read each finding with its file and line.

```bash
codeql database create codeql_db_l60 --language=python --source-root=. --overwrite
codeql database analyze codeql_db_l60 codeql/python-queries:codeql-suites/python-security-extended.qls --format=csv --output=codeql_l60.csv
cat codeql_l60.csv
```

14. Read `requirements.txt`. On GitHub, Dependabot compares dependencies with the GitHub Advisory Database.
15. On GitHub.com, open the **Security and quality** tab and the **Advanced Security** settings. Write down whether secret scanning, push protection, code scanning and Dependabot alerts are enabled. Do not enable paid features.
16. Run the full test suite and confirm the earlier fixes still hold.

```bash
TZ=UTC .venv/bin/pytest -q
```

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
