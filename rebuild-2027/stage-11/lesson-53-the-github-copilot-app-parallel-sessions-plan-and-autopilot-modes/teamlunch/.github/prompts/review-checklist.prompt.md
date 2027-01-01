---
name: review-checklist
description: Run a read-only TeamLunch code review checklist on a Python module
agent: agent
argument-hint: "[module path, e.g. teamlunch/group_discounts.py]"
---
Perform a **read-only** code review of `${input:targetFile:teamlunch/group_discounts.py}` against [TeamLunch repository instructions](../copilot-instructions.md).

Do **not** edit, create, or delete any files. Read the file and check:
1. Integer-cent currency math and rounding/truncation behavior
2. Explicit `ValueError` guards for negative or invalid inputs
3. Return-type conventions (`@dataclass(frozen=True, slots=True)` vs untyped `dict`)
4. Strict typing readiness (`from __future__ import annotations`, full annotations)

Return a concise Markdown table with columns: **Priority (High/Medium/Low)** | **Line** | **Finding** | **Recommended Fix**. Cite real line numbers from the file.
