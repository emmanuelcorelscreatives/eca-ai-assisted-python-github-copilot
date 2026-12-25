# TeamLunch — Stage 1 Finale (Challenge)

Welcome to **TeamLunch**, the running Python project for the GitHub Copilot & AI-Assisted Development (2027) course.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Your Challenge

Update `format_menu_line(item)` in `teamlunch/formatter.py` using GitHub Copilot inline suggestions in VS Code so that:

1. If `item.dietary_tags` is non-empty, append ` [tag1, tag2]` after the price.
2. If `not item.available`, append ` (sold out)` at the end.
3. Add pytest tests in `tests/test_formatter.py` for both cases, review `git diff`, and run `pytest` before committing.
