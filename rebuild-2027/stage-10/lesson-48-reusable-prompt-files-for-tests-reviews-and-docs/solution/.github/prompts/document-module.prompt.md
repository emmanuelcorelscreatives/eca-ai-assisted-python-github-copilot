---
name: document-module
description: Generate concise Markdown API documentation for a TeamLunch module
agent: agent
argument-hint: "[module path, e.g. teamlunch/group_discounts.py]"
---
Generate concise Markdown API documentation for `${input:modulePath:teamlunch/group_discounts.py}` and save it to `docs/<module_stem>.md`.

Requirements:
- Do **not** modify any Python file inside `teamlunch/` or `tests/`.
- Document module constants, every public function signature with exact parameter and return types, behavior summary, edge cases, and one copy-pasteable Python usage example verified against the real implementation.
