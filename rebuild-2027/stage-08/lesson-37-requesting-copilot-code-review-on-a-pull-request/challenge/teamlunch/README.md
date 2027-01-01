# TeamLunch — Python Lunch-Ordering App (2027)

[![TeamLunch CI](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot/actions/workflows/ci.yml/badge.svg)](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot/actions/workflows/ci.yml)

## Setup
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt pytest mypy ruff pdoc

## Testing, Typing & Docstrings
TZ=UTC pytest --doctest-modules teamlunch/ tests/ -q
mypy --disallow-untyped-defs teamlunch/
ruff check --select F,D --config 'lint.pydocstyle.convention = "google"' teamlunch/order_totals.py teamlunch/group_discounts.py teamlunch/receipt_formatter.py

## Local HTML API Docs
python -m pdoc teamlunch.order_totals teamlunch.group_discounts teamlunch.receipt_formatter -o docs/api