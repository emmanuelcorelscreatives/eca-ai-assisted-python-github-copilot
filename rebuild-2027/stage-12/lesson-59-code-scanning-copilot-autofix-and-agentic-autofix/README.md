# Lesson 59 — Code Scanning, Copilot Autofix and Agentic Autofix

Stage 12, Lesson 4.

This lab keeps the fixed TeamLunch order filter. The person name from the Flask request is passed as a bound parameter, not joined into the SQL text.

```python
query = "SELECT order_id, person FROM orders WHERE person = ?"
return list(conn.execute(query, (person,)).fetchall())
```

## Local verification

```bash
TZ=UTC .venv/bin/pytest -q tests/test_order_filter_l59.py
TZ=UTC .venv/bin/pytest -q
```

Recorded result after the fix: focused tests 2 passed, full suite 281 passed. The CodeQL rescan wrote an empty `codeql_after.csv`.

GitHub.com alert pages and autofix pull requests are explained from official documentation. This folder is the local lab only.
