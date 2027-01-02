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

The GitHub.com alert, the Copilot Autofix suggestion, and draft pull request number 1 are recorded live on the separate public practice repository TeamLunch Security Lab. Code scanning is free on public repositories, so that copy shows the real alert without changing the course repository. Agentic autofix was Off there, and Assign to Copilot was not offered, so it is explained as what it looks like where it is available. This folder is the local lab.
