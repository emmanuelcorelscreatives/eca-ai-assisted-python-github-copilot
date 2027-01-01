# TeamLunch Agent Operating Guardrails

## Scope & Safety
- When a request asks only for unit tests, do NOT modify production modules under `teamlunch/`.
- Keep diffs minimal and focused strictly on the requested test file.

## Mandatory Local Verification
- Focused test file: `.venv/bin/pytest tests/test_<module>.py -v`
- Full regression suite: `TZ=UTC .venv/bin/pytest -q`
