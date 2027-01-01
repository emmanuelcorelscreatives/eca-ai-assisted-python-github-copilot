## Lesson 59 — Code Scanning, Copilot Autofix and Agentic Autofix (Stage 12, Lesson 4)

**Outcome:** Triage code scanning alerts and review autofix pull requests.

**Practice:** Enable CodeQL, inspect alerts, apply Copilot Autofix, and assign an alert to agentic autofix. Practice continues in the stage finale.

This lesson stays local and defensive. The live work is in signed-in VS Code on a fresh TeamLunch copy: the project tree, the code, and the integrated terminal stay visible together. GitHub.com alert pages, Copilot Autofix suggestions on an alert, and agentic autofix pull requests are shown only from official documentation plates. No attack is run.

### What code scanning does

Code scanning analyzes repository code to find security vulnerabilities and coding errors. GitHub can schedule a scan, or run it when code is pushed. A potential problem becomes a repository alert. After the code that triggered the alert is fixed, GitHub closes the alert. Code scanning can use CodeQL, and it can accept results from other tools that write SARIF.

The official docs recommend starting with default setup. A repository owner, organization owner, security manager, or admin can configure it. Default setup needs GitHub Actions enabled, and the repository must be public or have GitHub Code Security enabled. This lesson does not change repository settings. The live scan is the local CodeQL command line tool.

### CodeQL locally

CodeQL treats code as data. It builds a database from the source, then runs queries for known unsafe patterns. For Python, the security suite includes **SQL query built from user-controlled sources**. That query follows a value from a user-controlled source to the place where a SQL statement is built. If the value is joined into the query text, CodeQL reports it. A local result is a finding to review, not permission to skip reading the code.

In this lab, a function parameter and `sys.argv` were not treated as sources. The finding appeared after the person name was read from Flask `request.args`.

```bash
codeql database create codeql-db --language=python --source-root=.
codeql database analyze codeql-db codeql/python-queries:codeql-suites/python-security-extended.qls --format=csv --output=codeql_results.csv
```

### Read the vulnerable filter line by line

Open `teamlunch/order_filter.py`.

1. The file imports `sqlite3`, and it imports Flask `request` so a person name can arrive from a request.
2. `find_orders_for_person` receives a database connection and a person name.
3. Before the fix, the query joined the person name into the SQL text:

```python
query = "SELECT order_id, person FROM orders WHERE person = '" + person + "'"
return list(conn.execute(query).fetchall())
```

4. The route reads `person` from request arguments and passes it into the function. That request value is the user-controlled source CodeQL can follow.
5. Joining it into SQL is the pattern code scanning flags. Read the lines. Do not run an attack.

The focused test `test_quote_in_person_name_stays_data` failed before the fix with `sqlite3.OperationalError: unrecognized token`, because a quote in the name was treated as SQL.

### Ask Copilot, review, apply, and test

Ask Copilot Chat to review `order_filter`, mention that CodeQL flagged SQL built from user input, and ask for a bound-parameter fix without editing yet. Copilot said the person value is concatenated directly into SQL, and proposed a question-mark placeholder and a parameter tuple. It said no files were edited. Review that proposal before keeping it.

After review, ask Copilot to apply the bound-parameter fix in `order_filter` only, and to keep the Flask route unchanged.

```python
query = "SELECT order_id, person FROM orders WHERE person = ?"
return list(conn.execute(query, (person,)).fetchall())
```

Copilot reported that the focused order filter tests passed, 2 passed, and the full suite passed, 281 passed. The focused tests check that Ada still returns Ada's order, and that a quote in the name stays data.

### Rescan

Rebuild the CodeQL database from the fixed project and run the same Python security extended suite. Write the results to a new CSV. The results file is empty, zero bytes, so the SQL injection finding is gone. Still read the diff yourself. A clean scan does not prove every other risk is gone.

```bash
wc -c codeql_after.csv
TZ=UTC .venv/bin/pytest -q tests/test_order_filter_l59.py
TZ=UTC .venv/bin/pytest -q
```

### Two autofix experiences

GitHub documents two autofix experiences for code scanning alerts.

- **Copilot Autofix** generates one suggested code change for one supported alert. You review that suggestion and decide whether to apply it. It is enabled by default for repositories that use CodeQL, unless an administrator disables it. On GitHub.com, an alert shows the rule, the file, and the location.
- **Agentic autofix** starts when you assign one or more alerts to Copilot. Copilot explores the codebase, generates a fix, and validates the changes. Then it opens a pull request. The pull request description summarizes the fix and the validation steps. To validate its fix, Copilot runs CodeQL against the pull request with the code scanning query suite. A successful validation suggests the fix addresses the alert, but it does not guarantee that the vulnerability is fully resolved, or that the changes are safe to merge. Validation cannot confirm fixes for custom queries, the security extended suite, or third-party tools. Access is narrower than Copilot Autofix, and an organization may need to enable it.

Both use language models, the codebase, and the code scanning analysis. Neither one replaces your review.

### Closing checklist

1. Read the flagged lines yourself.
2. Run CodeQL, or read the alert, and match the rule to the code.
3. Ask Copilot for a proposed fix, and compare that proposal with the finding.
4. Keep a bound parameter when user input would otherwise be joined into SQL.
5. Run the focused tests and the full suite.
6. Rescan and confirm the finding is gone.
7. For Copilot Autofix, review the single suggested change before you open a pull request.
8. For agentic autofix, review the pull request, the validation notes, and the diff before merge.

Practice continues in the stage finale: public code matches, content exclusion, and a security audit of TeamLunch.
