# AI-Assisted Python: Build & Test Apps with GitHub Copilot (2027) — Commands, Code & Line-by-Line Guide

> **How to use this guide:** Every CLI command, Python module, spec-driven Copilot pattern, `pytest` workflow, and CI quality gate below comes directly from this course repository (both the **2027 Rebuilt TeamLunch Stages 1–2** and the **Expense Tracker Practice & Capstone App**) and is **100% copy-pasteable**. Each code block includes a **Line-by-Line "How It Actually Works"** breakdown explaining *why* every validation and design decision prevents subtle AI-generated bugs.

**Course Repository:** https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot  
**Udemy Course ID:** `7410927`

---

## Stage 1 (2027 Rebuild) — Environment Setup, Copilot Surfaces & First Reviewed Change (Lessons 1–5)

### Copy-Pasteable Setup & Verification Commands
```bash
# 1. Verify Python 3.12+, Git, and VS Code CLI
python3 --version && git --version && code --version

# 2. Clone the course repo and create an isolated virtual environment
git clone https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot.git
cd eca-ai-assisted-python-github-copilot
python3 -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt

# 3. Run the root Expense Tracker test suite & TeamLunch Stage 1 tests
python -m pytest -v
cd rebuild-2027/stage-01/lesson-05-stage-1-finale-run-teamlunch-and-make-one-small-reviewed-change/solution/teamlunch
python -m pytest -v
```

### Copilot Review Discipline (Lessons 1–5)
| Rule | Why It Matters |
|---|---|
| **Assistive vs Agentic** | Use **Inline Suggestions / NES** for fast, small, line-level edits you can verify visually in 5 seconds; reserve **Agent Mode** for scoped tasks with automated `pytest` verification. |
| **Small, Reviewable Diffs** | Always run `git diff` + `python -m pytest` after every AI suggestion before staging — never accept multi-file AI changes blindly without tests. |

---

## Stage 2 (2027 Rebuild) — Spec-Driven Generation, Integer-Cent Money & Dataclasses (Lessons 6–9)

### Copy-Pasteable TeamLunch Billing Helpers (`billing.py` — Lesson 8)
```python
# Split total_cents evenly across num_people in integer cents.
# Raise ValueError if total_cents < 0 or num_people <= 0.
# Distribute remainder cents (+1 each) to the first people so the sum equals total_cents.
def split_bill_even(total_cents: int, num_people: int) -> list[int]:
    """Split an integer cent total evenly across num_people."""
    if total_cents < 0:
        raise ValueError("total_cents must be non-negative")
    if num_people <= 0:
        raise ValueError("num_people must be at least 1")
    base, remainder = divmod(total_cents, num_people)
    return [base + (1 if i < remainder else 0) for i in range(num_people)]


def split_with_tip(total_cents: int, num_people: int, tip_percent: int = 0) -> list[int]:
    """Add an integer-cent tip percentage and split evenly across num_people."""
    if tip_percent < 0:
        raise ValueError("tip_percent must be non-negative")
    tip_cents = (total_cents * tip_percent + 50) // 100
    return split_bill_even(total_cents + tip_cents, num_people)
```

### Copy-Pasteable Immutable Order Model (`orders.py` — Lesson 9)
```python
from dataclasses import dataclass
from teamlunch.menu import MenuItem, get_item_by_id


@dataclass(frozen=True)
class Order:
    person: str
    item_ids: tuple[str, ...]


def calculate_order_total(order: Order, menu: list[MenuItem]) -> int:
    """Return total order price in cents for all valid items in the order."""
    total = 0
    for item_id in order.item_ids:
        item = get_item_by_id(item_id, menu)
        if item is None:
            raise ValueError(f"Unknown menu item: {item_id}")
        if not item.available:
            raise ValueError(f"Menu item is sold out: {item.name}")
        total += item.price_cents
    return total
```

### Line-by-Line: Why These Python Patterns Beat Naive AI Drafts
| Line / Pattern | Why It Works & What Bug It Prevents |
|---|---|
| Integer cents (`total_cents: int`) instead of `float` | Binary floats produce `0.1 + 0.2 == 0.30000000000000004` and lose pennies when splitting bills. Integer cents guarantee exact arithmetic. |
| `base, remainder = divmod(total_cents, num_people)` | Splits $10.00 (`1000`) across 3 people into `[334, 333, 333]` — preserving the invariant `sum(shares) == total_cents` so pennies never vanish. |
| `(total_cents * tip_percent + 50) // 100` | Exact half-up integer rounding to the nearest cent without introducing floating-point drift. |
| `@dataclass(frozen=True)` + `tuple[str, ...]` | Prevents accidental in-place mutation of submitted orders after validation; Copilot frequently suggests mutable `list[str]` unless your spec explicitly requests immutability. |
| Guarding `item is None` and `not item.available` | Fails fast with explicit `ValueError` instead of crashing later with `AttributeError: 'NoneType' object has no attribute 'price_cents'`. |

---

## Expense Tracker Practice App & Capstone CLI + Automated Quality Gate (Lessons 54–72)

### Copy-Pasteable Capstone CLI & Test Commands (`examples/capstone/`)
```bash
cd examples/capstone
python3 -m venv .venv && source .venv/bin/activate
python -m pip install -r requirements-dev.txt

# Run the complete unit, integration, and CLI test suite
python -m pytest -v

# Run the SQLite-backed Expense Tracker CLI (pass --database before subcommand)
python -m expense_tracker --database demo.db add --amount 12.30 --category food --description "Team lunch"
python -m expense_tracker --database demo.db list
python -m expense_tracker --database demo.db summary
```

### Copy-Pasteable Minimal GitHub Actions CI Workflow (Lesson 62)
```yaml
name: Python tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: python -m pip install -r requirements-dev.txt
      - run: python -m pytest -v
```

### Line-by-Line: Engineering Quality Gate Rules
| Practice | Why It Matters |
|---|---|
| `permissions: contents: read` | Least-privilege GitHub Actions token — prevents a compromised dependency from pushing commits or modifying releases. |
| Separate pure domain logic (`domain.py`) from I/O (`sqlite_repository.py`) | Makes unit tests fast, deterministic, and easy to verify without spinning up temporary databases for every calculation check. |
| Fail loudly on unusable `--database PATH` | Never silently fall back to another file path; explicit storage errors prevent writing records into an unexpected location. |
