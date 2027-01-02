# GitHub Copilot & AI-Assisted Development (2027): Commands, Code and Explanations

Emmanuel Corels Academy

This companion guide collects the commands, Copilot prompt comments, docstrings and key code from the course. The running project is **TeamLunch**, a Python lunch-ordering application developed in **VS Code** with **GitHub Copilot Pro**. Copy commands from this guide instead of retyping them from the videos, and read the "How it actually works" sections to see why each line behaves as it does.

## Contents

- [Lesson 1. How AI-Assisted Development Works in 2027](#lesson-1-how-ai-assisted-development-works-in-2027)
- [Lesson 2. Copilot Plans, AI Credits and Choosing the Right Plan](#lesson-2-copilot-plans-ai-credits-and-choosing-the-right-plan)
- [Lesson 3. Install VS Code, Python and GitHub Copilot from Scratch](#lesson-3-install-vs-code-python-and-github-copilot-from-scratch)
- [Lesson 4. Tour the Copilot Surfaces](#lesson-4-tour-the-copilot-surfaces)
- [Lesson 5. Run TeamLunch and Make One Small Reviewed Change](#lesson-5-run-teamlunch-and-make-one-small-reviewed-change)
- [Lesson 6. Inline Code Suggestions](#lesson-6-inline-code-suggestions)
- [Lesson 7. Writing Comments and Docstrings That Steer Code Generation](#lesson-7-writing-comments-and-docstrings-that-steer-code-generation)
- [Lesson 8. Next Edit Suggestions](#lesson-8-next-edit-suggestions)
- [Lesson 9. Generating Functions, Classes and Data Models from a Specification](#lesson-9-generating-functions-classes-and-data-models-from-a-specification)
- [Lesson 10. Stage 2 Finale: Build the Menu and Order Entry Module with Suggestions](#lesson-10-stage-2-finale-build-the-menu-and-order-entry-module-with-suggestions)
- [Lesson 11. Copilot Chat Basics: Ask, Explain and Inline Chat](#lesson-11-copilot-chat-basics-ask-explain-and-inline-chat)
- [Lesson 12. Giving Copilot the Right Context: Files, Selections, #codebase and Mentions](#lesson-12-giving-copilot-the-right-context-files-selections-codebase-and-mentions)
- [Lesson 13. Prompting with Goal, Context, Constraints and Expected Output](#lesson-13-prompting-with-goal-context-constraints-and-expected-output)

## How to use this guide

- Copy the contents of a code block as shown. Command blocks contain no terminal prompt characters, so you can paste them directly.
- Unless a block says otherwise, terminal commands are for bash on Linux or macOS. Lesson 3 gives the separate Windows command for activating a virtual environment. On Windows, use Git Bash to run the other bash commands in this guide.
- Python snippets go into the named file in VS Code, unless the text says to enter them at the interactive Python prompt.
- Copilot's suggestions can differ between runs. Save each file, compare your result with the reviewed solution, and run the tests.

### Getting the course repository

In Lesson 5, the demo cloned a prepared TeamLunch starter repository. For your own practice, clone the course repository, which contains the starter and the solution for every hands-on lesson under [rebuild-2027](rebuild-2027/README.md):

```bash
git clone https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot.git
cd eca-ai-assisted-python-github-copilot
git status
```

**How these commands work:**

- **Line 1:** `git clone` downloads the course repository and its history into a new folder named after the repository.
- **Line 2:** `cd` moves the terminal into that folder. This guide calls it the **course repository root**.
- **Line 3:** `git status` shows the current branch and whether you have uncommitted changes.

### Working on a lesson in its own folder

Each hands-on lesson, from Lesson 5 onward, has a `challenge/teamlunch` starter and a `solution/teamlunch` reference. Lessons 5 to 10 begin with two sets of commands: one copies the starter for you to edit, and the other copies the finished solution so you can compare.

The course repository is itself a Git repository. Copying a lab into a separate folder beside it gives that lab its own small Git history, like the standalone project in the videos, and keeps your practice commits out of the course repository.

**How the lab setup commands work:**

1. `cp -R ... ../teamlunch-lesson-05` copies the whole folder, including the hidden `.gitignore` file. `-R` copies directories recursively. `../` refers to the folder that contains the course repository.
2. The `*` in a path such as `rebuild-2027/stage-01/lesson-05-*` is a shell wildcard. Bash expands it to that lesson's full folder name. Each lesson number matches only one folder.
3. `cd ../teamlunch-lesson-05` moves into the copied project. Run the lesson's test and preview commands here, in the folder that contains `pytest.ini`.
4. `git init -b main` creates a new repository whose first branch is `main`.
5. `git add -A` stages all files in the starter, except those excluded by `.gitignore`.
6. `git commit -m "Start Lesson 5"` saves the starting point. Later, `git diff` shows exactly what you changed relative to this commit.
7. `code .` opens the current folder in VS Code.

If a practice folder with the same name already exists, use another destination name or remove your old practice copy before copying again; otherwise `cp -R` puts the new project inside the existing folder. To start another lesson, return to the course repository root:

```bash
cd ../eca-ai-assisted-python-github-copilot
```

If Git asks who you are when you make your first commit, configure your own name and email inside the practice repository, replacing the quoted example values:

```bash
git config user.name "Your Name"
git config user.email "you@example.com"
```

These commands store the identity used for commits in the current repository only.

### Two ways to run the tests

Lessons 5 to 7 show `pytest -v` inside an activated virtual environment. Lessons 7 to 9 also use uv in their labs. Both run the same tests.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

The uv alternative needs only uv and the project folder:

```bash
uv run --with pytest python -m pytest -q
```

**How the uv command works:** `uv run` runs the remaining command in a Python environment managed by uv. `--with pytest` makes pytest available for that run. `python -m pytest` starts pytest through that Python interpreter. `-q` produces quiet output, whereas `pytest -v` produces verbose output that lists each test by name.

Run tests inside the copied TeamLunch folder, not at the course repository root. The root has its own `pytest.ini`, which points at the earlier edition's tests. Each TeamLunch copy has this configuration:

```ini
[pytest]
pythonpath = .
testpaths = tests
```

- `[pytest]` starts the pytest configuration section.
- `pythonpath = .` adds the current project folder to Python's import search path, so tests can use `from teamlunch.menu import MenuItem`.
- `testpaths = tests` tells pytest to collect tests from the `tests` folder.

The included `.gitignore` keeps generated files out of commits:

```text
.venv/
__pycache__/
.pytest_cache/
*.pyc
```

The virtual environment, Python's bytecode cache, pytest's cache and compiled `.pyc` files can all be recreated, so Git does not track them.

## Lesson 1. How AI-Assisted Development Works in 2027

Lesson 1 is a conceptual lesson. It compares assistive Copilot, where you keep control and Copilot suggests code, with agentic Copilot, where you delegate a scoped task. The human-in-the-loop workflow is: Issue, Plan and Agent, Pull Request, Review, Merge.

| Mode | What you give Copilot | What you still own |
| --- | --- | --- |
| Assistive: inline suggestions, Next Edit Suggestions, Ask and inline chat | The current code and a small instruction | Every accepted edit; chat explanations should be checked against the source |
| Plan mode | A goal to research | Approval of the proposed plan before files change |
| Agent mode or Copilot in the cloud | A scoped task with constraints and acceptance criteria | Review of the diff, tests, business rules and the merge decision |

### The group discount example

The lesson shows a TeamLunch pull request in which an agent added a group discount. The code is syntactically clean and a basic test for a five-person order passes, but the business logic is incomplete:

```python
def apply_group_discount(order):
    if len(order.items) >= 5:
        order.total *= 0.80  # 20% off
```

**How it actually works:**

- **Line 1:** defines `apply_group_discount`, which receives an existing order.
- **Line 2:** `len(order.items)` counts the items. The condition is true when there are five or more. It counts entries only; it does not inspect each item's quantity.
- **Line 3:** `*=` multiplies the current total by `0.80` and stores the result back on the same order, taking 20 percent off. Because it changes the stored total, calling the function again on the edited order applies another 20 percent discount.

For example, a starting total of 100 becomes 80 after one call and 64 after a second call. This example is a fragment from the lesson: the lesson does not provide an `order` class or a corrected implementation. Treat it as code to review, not as a file from the TeamLunch solution folders.

### Reviewing the discount before merging

The review found two problems:

1. **No check that quantities are positive.** An order can contain a zero or negative quantity and still receive the discount if it has at least five entries.
2. **The discount can stack.** Nothing records whether the discount was already applied, and nothing recalculates the discount from the original amount.

The lesson leaves these as review findings to fix before merging. Bring the following requirements to that review: every quantity must be positive; the discount must apply at most once to an order; tests should cover an invalid quantity, an order with fewer than five items, and an order that is edited and processed again.

Later lessons put the same ideas into runnable TeamLunch code. Lesson 6 rejects negative totals before splitting a bill. Lesson 9 rejects invalid quantities inside `__post_init__`, so an invalid order line cannot be created through either the constructor or `from_dict()`.

Copilot Code Review posts a Comment by default, not an Approval. A person still checks the logic, edge cases and security before merging. Connect only the MCP servers and grant only the repository permissions that a task needs.

## Lesson 2. Copilot Plans, AI Credits and Choosing the Right Plan

Lesson 2 uses the browser and the VS Code interface rather than terminal commands. The figures below are the ones shown in the lesson; plans and allowances change, so check the official Copilot plans page before choosing.

| Plan | Price shown in the lesson | Monthly AI credits shown in the lesson |
| --- | --- | --- |
| Copilot Free | $0 | An allowance of AI credits; 2,000 completions per month |
| Copilot Student | Free for verified students | An allowance of AI credits; unlimited completions |
| Copilot Pro (this course) | $10 per month | 1,000 base + 500 flex = 1,500 |
| Copilot Pro+ | $39 per month | 3,900 base + 3,100 flex = 7,000 |
| Copilot Max | $100 per month | 10,000 base + 10,000 flex = 20,000 |
| Copilot Business | $19 per granted seat per month | 1,900 per user, pooled across the organization |
| Copilot Enterprise | $39 per granted seat per month | 3,900 per user, pooled across the enterprise |

### How AI credits are calculated

The plans page expresses some allowances in dollars. The lesson converts them at one cent per AI credit. This optional check reproduces that conversion:

```bash
python3 -c 'print([round(dollars / 0.01) for dollars in (15, 70, 200)], 1000 + 500)'
```

Output:

```text
[1500, 7000, 20000] 1500
```

**How it actually works:**

- `python3 -c` runs the single-quoted text as Python code and then exits.
- The list comprehension divides each dollar allowance by 0.01 and rounds to a whole number. At $0.01 per credit, $15, $70 and $200 are 1,500, 7,000 and 20,000 credits.
- `1000 + 500` adds Pro's base credits and its flex allotment. Flex allotments are variable and can change.

Chat, agent mode, code review, Copilot in the cloud, Copilot CLI and Copilot Spaces consume credits. The cost depends on the model and on input, output and cached tokens. Code completions and Next Edit Suggestions are not billed in AI credits and are unlimited on paid plans.

### Check your usage

1. On an individual plan, open the GitHub billing overview and select **AI usage** in the sidebar.
2. Alternatively, open your profile picture, then **Copilot settings**, then **Usage**.
3. In VS Code, click the Copilot icon in the status bar to see usage and the reset date.

If you run out, you can upgrade and pay only the price difference, set a budget for additional usage at $0.01 per credit, or wait for the reset. The allowance resets at 00:00 UTC on the first day of each calendar month, and unused credits do not carry over.

### Choosing a plan and spending credits carefully

Use Copilot Pro to follow the course as recorded. Verified students can use Copilot Student, and Free is enough for the basics. Business and Enterprise users can follow along within their organization's policies.

For a small, one-file edit such as the formatter change in Lesson 5, use an inline suggestion. For a large delegated task, write a narrow issue first. A vague agent task can lead to repeated model requests, wider diffs and more review work. Prefer lighter models for simple tasks and keep agent tasks well scoped.

## Lesson 3. Install VS Code, Python and GitHub Copilot from Scratch

Download tools only from their official sources: the Visual Studio Code download page, python.org for Python, and git-scm.com for Git.

### Install and check VS Code

In the Linux demo, the VS Code Debian package was in the Downloads folder:

```bash
cd Downloads && ls -lh
```

The downloaded package name in the recording was version-specific. Use the name of the package you downloaded:

```bash
sudo apt-get install -y ./code_1.151.1-1797643246_amd64.deb
code --version
```

The lesson's setup checklist also gives the shorter Debian and Ubuntu form:

```bash
sudo apt install ./code_*.deb
```

**How these commands work:**

- `cd Downloads && ls -lh` enters Downloads and, only if that succeeds, lists files in human-readable sizes. The first command is shown as the starting point of the demo.
- `sudo` runs the installer with administrator privileges, which are needed to install software for the system.
- `apt-get install` or `apt install` installs the package and its missing dependencies. `-y` answers yes to the installer's confirmation prompts.
- `./` tells the package manager that the package is a local file in the current directory. The wildcard command assumes the Downloads folder contains only the VS Code package you intend to install.
- `code --version` prints the VS Code version, its commit identifier and the system architecture. The recording showed VS Code 1.151.1.

On Windows, run the User Installer. On macOS, open the universal download and drag Visual Studio Code into Applications.

### Create the TeamLunch folder and virtual environment

Open a terminal in the folder where you keep personal projects, outside any existing course repository:

```bash
python3 --version
mkdir TeamLunch
cd TeamLunch
python3 -m venv .venv
source .venv/bin/activate
python -m pip --version
```

On Windows, check Python and activate the environment separately:

```text
python --version
.venv\Scripts\activate
```

**How these commands work:**

- **Line 1:** prints the installed Python 3 version. The lesson used Python 3.13.5. If Windows cannot find `python`, reinstall or repair Python and make sure it is added to PATH.
- **Line 2:** `mkdir` creates the `TeamLunch` directory.
- **Line 3:** `cd` enters that directory, so the following commands create files inside it.
- **Line 4:** `python3 -m venv .venv` runs Python's built-in virtual-environment module. It creates a private Python environment in `.venv`. The leading dot makes the folder hidden in normal Linux and macOS listings.
- **Line 5:** `source` runs the activation script in your current shell. It must run in the current shell because it changes that shell's PATH. Putting `.venv/bin` first means `python` and `pip` now refer to this environment. Running the script as a separate process would not change your terminal.
- **Line 6:** `python -m pip --version` shows which pip belongs to the active Python. Check that the printed path is inside `TeamLunch/.venv`.

If you install packages into the system Python instead, different projects can end up sharing incompatible package versions. A separate environment keeps TeamLunch's packages isolated.

### Initialize Git

Stay inside `TeamLunch`:

```bash
git --version
git init -b main
git status
ls -a
```

If Git is missing on Debian or Ubuntu, install it first:

```bash
sudo apt install git
```

**How these commands work:**

- `git --version` confirms that Git is installed.
- `git init -b main` creates the hidden `.git` directory, where Git stores the repository history, and names the initial branch `main`.
- If you ran plain `git init`, Git would use its configured default branch name instead. The lesson explicitly requests `main`.
- `git status` reports `On branch main`, `No commits yet` and nothing to commit. Creating a repository does not create a commit.
- `ls -a` lists all entries, including hidden ones. You should see both `.git` and `.venv`.

To open the current folder in VS Code:

```bash
code .
```

### Sign in to GitHub Copilot

1. In VS Code, open **Extensions** (Ctrl+Shift+X on Linux and Windows) and search for `copilot`.
2. Confirm that GitHub Copilot Chat is installed. In the VS Code version used by the lesson, it was built in.
3. Choose **Sign In**, then sign in with GitHub to use GitHub Copilot.
4. Authorize VS Code with the GitHub account that has your Copilot plan, then return to VS Code and open Copilot Chat.

Linux needs a desktop keyring for this sign-in. Authorize VS Code only on computers you trust.

## Lesson 4. Tour the Copilot Surfaces

The same assistant is available in five places. Choose the surface closest to the work you are doing now.

| Surface | Best for | Access requirement |
| --- | --- | --- |
| VS Code | Writing code with inline suggestions, Next Edit Suggestions, chat and agent mode | Sign in from VS Code |
| GitHub.com | Questions about repositories, issues and pull requests; code review; delegating work | Sign in on the website |
| GitHub Mobile | Quick questions and following a cloud session away from your computer | Sign in on the mobile app |
| Copilot CLI | Conversing with an agent in the terminal | Start `copilot` and use `/login` inside it |
| GitHub Copilot app | Coordinating parallel agent sessions and pull requests | Sign in on the app's welcome screen |

### Start Copilot CLI in TeamLunch

Use the `TeamLunch` folder created in Lesson 3. From its parent folder:

```bash
cd TeamLunch
ls -la
git status
copilot
```

**How these commands work:**

- **Line 1:** enters the project folder. The folder you start from determines which project Copilot CLI works with.
- **Line 2:** lists files in long format, including hidden files, so you can confirm you are in the intended project.
- **Line 3:** shows the Git branch and working-tree state. Any later edits by an agent can be inspected against this state.
- **Line 4:** starts the interactive Copilot CLI.

Copilot CLI first asks whether you trust the folder, because it can read files there and, with permission, edit files or run commands. The demo chose **Yes** for the new TeamLunch folder. Only trust folders whose contents you know.

The lesson then typed this question inside Copilot CLI:

```text
what files are in this folder?
```

This is a natural-language question for Copilot, not a shell command. The recording was signed out, so Copilot CLI asked to sign in. Type the following **inside Copilot CLI**, not in the shell:

```text
/login
```

Leave Copilot CLI before running ordinary shell commands again.

### Reading the sign-in boundary

In the recording, opening the Copilot agents page on GitHub.com while signed out redirected to the sign-in page. That redirect is expected: discussions about private repositories, issues and delegated work require an authenticated account. In an organization, an administrator can also disable Copilot CLI or the Copilot app even when the organization's plan includes them.

## Lesson 5. Run TeamLunch and Make One Small Reviewed Change

This lesson establishes the review habit used throughout the course: run the existing tests, describe one small change, review Copilot's suggestion, add tests, inspect the diff, and commit.

### Set up the lesson

**Lesson files:** [lesson-05-stage-1-finale-run-teamlunch-and-make-one-small-reviewed-change](rebuild-2027/stage-01/lesson-05-stage-1-finale-run-teamlunch-and-make-one-small-reviewed-change/README.md)

**Starter.** From the course repository root:

```bash
cp -R rebuild-2027/stage-01/lesson-05-*/challenge/teamlunch ../teamlunch-lesson-05
cd ../teamlunch-lesson-05
git init -b main
git add -A
git commit -m "Start Lesson 5"
code .
```

**Finished solution.** From the course repository root:

```bash
cp -R rebuild-2027/stage-01/lesson-05-*/solution/teamlunch ../teamlunch-lesson-05-solution
cd ../teamlunch-lesson-05-solution
uv run --with pytest python -m pytest -q
```

The video cloned a prepared starter into a folder named `teamlunch`. The commands above copy the course repository's starter into a separate practice folder.

### Install the test dependency in a virtual environment

Run these in your Lesson 5 starter folder:

```bash
ls -la
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
git status
pytest -v
```

**How these commands work:**

- `pip install -r requirements.txt` reads the dependency list from `requirements.txt`. The file contains `pytest>=8.0`, so pip installs pytest version 8.0 or newer into the active environment.
- `git status` should show a clean working tree, because the starter was committed during setup.
- `pytest -v` runs the six baseline tests: three for formatting and three for orders. All six should pass before you change anything. This baseline tells you that a later failure comes from your change or from your environment, rather than from an existing problem.

You can run the same tests without activating an environment:

```bash
uv run --with pytest python -m pytest -v
```

### Preview the menu

```bash
python3 - <<'PY'
from teamlunch.menu import SAMPLE_MENU
from teamlunch.formatter import format_menu
print(format_menu(SAMPLE_MENU))
PY
```

Before the change, the starter prints:

```text
Jollof Rice & Grilled Chicken - $13.50
Veggie Shawarma Wrap - $11.00
Suya Beef Bowl - $14.50
Lentil & Avocado Salad - $12.00
Margherita Flatbread - $10.50
```

In the video, this preview was a single `python3 -c` command. Here the same Python statements are sent to Python by `<<'PY'`, which passes every following line to the interpreter until the closing `PY`. Paste the whole block. The first import loads the sample menu, the second loads the formatter, and `print` displays the formatted result.

### The menu and order data

`teamlunch/menu.py`:

```python
"""Menu data models and sample lunch menu for TeamLunch."""
from dataclasses import dataclass


@dataclass(frozen=True)
class MenuItem:
    id: str
    name: str
    price_cents: int
    dietary_tags: tuple[str, ...] = ()
    available: bool = True


SAMPLE_MENU: list[MenuItem] = [
    MenuItem("jollof", "Jollof Rice & Grilled Chicken", 1350, ("gf",), True),
    MenuItem("shawarma", "Veggie Shawarma Wrap", 1100, ("vegan",), True),
    MenuItem("suya", "Suya Beef Bowl", 1450, ("spicy", "gf"), True),
    MenuItem("salad", "Lentil & Avocado Salad", 1200, ("vegan", "gf"), False),
    MenuItem("flatbread", "Margherita Flatbread", 1050, ("vegetarian",), True),
]


def get_item_by_id(item_id: str, menu: list[MenuItem] | None = None) -> MenuItem | None:
    items = menu if menu is not None else SAMPLE_MENU
    for item in items:
        if item.id == item_id:
            return item
    return None
```

**How it actually works:**

- **Lines 1–2:** the module docstring describes the file. `dataclass` is imported from the standard library.
- **Line 5:** `@dataclass(frozen=True)` asks Python to generate methods such as the constructor, equality comparison and readable representation. `frozen=True` prevents normal reassignment of an instance's fields after creation.
- **Lines 6–11:** define `MenuItem`. The first three fields are required. `dietary_tags` defaults to an empty tuple, and `available` defaults to `True`. A tuple is immutable, so one default tuple can safely serve every item without items changing each other's tags.
- **Line 9:** `price_cents: int` stores money as whole cents. Jollof rice at $13.50 is `1350`.
- **Lines 14–20:** create five sample items. The salad has `False` as its last argument, meaning it is sold out.
- **Lines 23–27:** `get_item_by_id` searches the supplied menu and returns the first item whose `id` matches. If no menu was supplied (`None`), it uses `SAMPLE_MENU`. The check is `menu is not None`, not a truthiness check, so an explicitly empty menu stays empty.
- **Line 28:** returns `None` when no item matches, letting the caller decide how to handle an unknown item.

Next, `teamlunch/orders.py`:

```python
"""Order calculation helpers for TeamLunch."""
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


def summarize_orders(orders: list[Order], menu: list[MenuItem]) -> dict[str, int]:
    """Return a mapping of person name to their order total in cents."""
    return {order.person: calculate_order_total(order, menu) for order in orders}
```

**How it actually works:**

- **Lines 1–3:** import the dataclass decorator and the menu types and lookup function.
- **Lines 6–9:** define a frozen `Order` containing a person's name and a tuple of menu item identifiers.
- **Lines 12–13:** declare a function that returns an integer total in cents, and document it.
- **Line 14:** starts the running total at zero.
- **Lines 15–16:** look up each requested item.
- **Lines 17–20:** stop with `ValueError` if the item is unknown or sold out. Silently skipping such an item would produce a total that does not match the order.
- **Line 21:** adds the item's price in cents.
- **Line 22:** returns the completed total after the loop.
- **Lines 25–27:** build a dictionary mapping each person to that person's total. If the same person appeared twice, the later dictionary value would replace the earlier one.

### The original formatter

`teamlunch/formatter.py` in the starter:

```python
"""Menu formatting helpers for TeamLunch."""
from teamlunch.menu import MenuItem


def format_price(price_cents: int) -> str:
    """Format an integer cent amount as a dollar string like '$12.50'."""
    dollars = price_cents / 100
    return f"${dollars:.2f}"


def format_menu_line(item: MenuItem) -> str:
    """Format a single menu item as a human-readable line."""
    return f"{item.name} - {format_price(item.price_cents)}"


def format_menu(items: list[MenuItem]) -> str:
    """Format a list of menu items, one per line."""
    return "\n".join(format_menu_line(item) for item in items)
```

The original `format_menu_line` returns only the name and price. It ignores `dietary_tags` and `available`, even though both are stored on the item. Someone who needs dietary information cannot see it, and the sold-out salad looks available.

### Prompt Copilot with a comment

Open the formatter in the Lesson 5 starter:

```bash
code -g teamlunch/formatter.py:13
```

`-g` opens the file and places the cursor at line 13. In the demo, the original return statement was replaced with this comment, written inside the function body:

```python
    # Include dietary_tags in brackets and (sold out) if not available
```

The demo then accepted Copilot's suggestions with Tab after reading them, continued with `if item.dietary_tags:`, saved with Ctrl+S, and finished with the function below. The published solution stores the same intent in its docstring and does not retain the temporary comment.

### Reviewed formatter

```python
"""Menu formatting helpers for TeamLunch."""
from teamlunch.menu import MenuItem


def format_price(price_cents: int) -> str:
    """Format an integer cent amount as a dollar string like '$12.50'."""
    dollars = price_cents / 100
    return f"${dollars:.2f}"


def format_menu_line(item: MenuItem) -> str:
    """Format a single menu item with price, optional dietary tags, and sold-out status."""
    line = f"{item.name} - {format_price(item.price_cents)}"
    if item.dietary_tags:
        tags = ", ".join(item.dietary_tags)
        line = f"{line} [{tags}]"
    if not item.available:
        line = f"{line} (sold out)"
    return line


def format_menu(items: list[MenuItem]) -> str:
    """Format a list of menu items, one per line."""
    return "\n".join(format_menu_line(item) for item in items)
```

**How it actually works:**

- **Lines 1–2:** describe the module and import `MenuItem` for the type annotations.
- **Lines 5–8:** `format_price` converts integer cents to dollars only for display. The f-string format `.2f` always writes two digits after the decimal point, so `900` becomes `$9.00`. The stored price remains an integer.
- **Line 11:** defines `format_menu_line`, taking one menu item and returning text.
- **Line 12:** the docstring states the expanded behavior.
- **Line 13:** builds the same basic name-and-price text as before and stores it in `line`.
- **Line 14:** an empty tuple is false in a condition, and a non-empty tuple is true. An item without tags therefore skips the next two lines.
- **Line 15:** `", ".join(...)` joins the tags with a comma and a space, turning `("spicy", "gf")` into `spicy, gf`.
- **Line 16:** appends the tags in square brackets, with one leading space.
- **Line 17:** checks availability independently. Two separate `if` statements allow both suffixes to appear; an `elif` would skip the sold-out check whenever tags existed.
- **Line 18:** appends ` (sold out)` after any dietary tags.
- **Line 19:** returns the finished line.
- **Lines 22–24:** `format_menu` applies `format_menu_line` to every item and joins the results with newlines. Because it reuses the changed function, the whole menu picks up the new formatting.

After saving, run the preview command again. The solution prints:

```text
Jollof Rice & Grilled Chicken - $13.50 [gf]
Veggie Shawarma Wrap - $11.00 [vegan]
Suya Beef Bowl - $14.50 [spicy, gf]
Lentil & Avocado Salad - $12.00 [vegan, gf] (sold out)
Margherita Flatbread - $10.50 [vegetarian]
```

### Add tests for the new behavior

In the demo, Copilot offered assertions after `assert ` was typed. Those suggestions were dismissed with Esc, and the exact expected strings were written instead. A suggested test is only useful if its expected value comes from the requirement.

Add these tests to `tests/test_formatter.py`, after `test_format_menu_line_basic`:

```python
def test_format_menu_line_with_dietary_tags():
    item = MenuItem("suya", "Suya Beef Bowl", 1450, ("spicy", "gf"), True)
    assert format_menu_line(item) == "Suya Beef Bowl - $14.50 [spicy, gf]"


def test_format_menu_line_sold_out():
    item = MenuItem("salad", "Lentil & Avocado Salad", 1200, ("vegan", "gf"), False)
    assert format_menu_line(item) == "Lentil & Avocado Salad - $12.00 [vegan, gf] (sold out)"
```

**How it actually works, numbering from this snippet:**

- **Lines 1–3:** define a test whose name starts with `test_`, so pytest collects it. The item has two dietary tags and is available. The assertion requires both tags in brackets and no sold-out suffix.
- **Lines 6–8:** create an unavailable item that also has tags. This checks that both optional parts appear together and in the correct order.

The existing `test_format_menu_line_basic` still checks an available item with no tags, confirming that the original simple output has not changed.

### Review, test and commit

Inside your starter practice folder:

```bash
git status
git diff
uv run --with pytest python -m pytest -v
git add teamlunch/formatter.py tests/test_formatter.py
git commit -m 'Show dietary tags and sold-out status in menu formatter'
git log -n 2 --oneline
```

**How these commands work:**

- **Line 1:** shows which files changed.
- **Line 2:** shows unstaged changes to tracked files. Lines beginning with `-` were removed; lines beginning with `+` were added. Check that only the intended behavior changed.
- **Line 3:** reruns all tests. Expect **8 passed**.
- **Line 4:** stages only the two files that belong to this change. Review `git diff` before staging, because plain `git diff` does not show changes that are already staged.
- **Line 5:** records the staged changes as a commit with a message describing the result.
- **Line 6:** `-n 2` limits the history to the two most recent commits, and `--oneline` prints one abbreviated line per commit.

## Lesson 6. Inline Code Suggestions

### Set up the lesson

**Lesson files:** [lesson-06-inline-code-suggestions-accept-cycle-word-by-word-and-dismiss](rebuild-2027/stage-02/lesson-06-inline-code-suggestions-accept-cycle-word-by-word-and-dismiss/README.md)

**Starter.** From the course repository root:

```bash
cp -R rebuild-2027/stage-02/lesson-06-*/challenge/teamlunch ../teamlunch-lesson-06
cd ../teamlunch-lesson-06
git init -b main
git add -A
git commit -m "Start Lesson 6"
code .
```

**Finished solution.** From the course repository root:

```bash
cp -R rebuild-2027/stage-02/lesson-06-*/solution/teamlunch ../teamlunch-lesson-06-solution
cd ../teamlunch-lesson-06-solution
uv run --with pytest python -m pytest -q
```

### Keyboard controls

| Action | Linux and Windows | macOS |
| --- | --- | --- |
| Accept the full suggestion | Tab | Tab |
| Dismiss the suggestion | Esc | Esc |
| Next alternative | Alt + ] | Option + ] |
| Previous alternative | Alt + [ | Option + [ |
| Accept the next word | Ctrl + Right Arrow | Cmd + Right Arrow |
| Accept the next line | Ctrl+Shift+P, then Accept Next Line of Inline Suggestion | Cmd+Shift+P, then Accept Next Line of Inline Suggestion |
| Trigger an inline suggestion | Alt + \ or the Command Palette | Option + \ or the Command Palette |

### Even bill splitting

Money cannot always be divided evenly. Splitting 1,000 cents among three people and dropping the remainder loses money: three shares of 333 cents add up to only 999. The function must preserve every cent.

Open the project and the billing module together:

```bash
code . teamlunch/billing.py
```

The starter already contains lab notes in `teamlunch/billing.py`. In the demo, these comment prompts were typed before the function:

```python
# Split total_cents evenly across num_people in integer cents.
# Raise ValueError if total_cents < 0 or num_people <= 0.
# Distribute remainder cents (+1 each) to the first people.
def split_bill_even(total_cents: int, num_people: int) -> list[int]:
```

The demo then cycled through alternatives and accepted the validation. On the next line, typing `base, remainder =` led to the `divmod` suggestion.

For the second function, the demo used:

```python
# Add tip_percent to total_cents (rounded to nearest cent) and split evenly.
# Raise ValueError if tip_percent < 0.
def split_with_tip(total_cents: int, num_people: int, tip_percent: int = 0) -> list[int]:
```

Copilot can suggest floating-point arithmetic or a call to `round` for the tip. The demo accepted only the beginning of the suggestion word by word, then wrote the integer formula itself. When an extra helper starting from `def format_split` appeared afterward, the demo dismissed it with Esc because the task did not require it.

### Reviewed billing module

Replace the contents of `teamlunch/billing.py` with the reviewed version, or compare it with your own:

```python
"""Bill-splitting helpers for TeamLunch."""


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


# Add tip_percent to total_cents (rounded to nearest cent) and split evenly across num_people.
# Raise ValueError if tip_percent < 0.
def split_with_tip(total_cents: int, num_people: int, tip_percent: int = 0) -> list[int]:
    """Add an integer-cent tip percentage and split evenly across num_people."""
    if tip_percent < 0:
        raise ValueError("tip_percent must be non-negative")
    tip_cents = (total_cents * tip_percent + 50) // 100
    return split_bill_even(total_cents + tip_cents, num_people)
```

**How it actually works:**

- **Line 1:** documents the module.
- **Lines 4–6:** the saved prompt comments state the inputs, the failure conditions, the remainder rule and the required total. They are slightly more explicit than the third comment typed during the recording.
- **Lines 7–8:** define `split_bill_even` with integer inputs and a list of integers as output, followed by its docstring.
- **Lines 9–10:** reject a negative total. Raising an exception stops the function before any result is produced.
- **Lines 11–12:** reject zero or a negative number of people. Checking this before division prevents a division-by-zero error and prevents meaningless negative divisions.
- **Line 13:** `divmod(total_cents, num_people)` returns the integer quotient and the remainder together. For 1,000 cents and 3 people, `base` is 333 and `remainder` is 1.
- **Line 14:** builds one share for each index from 0 to `num_people - 1`. The first `remainder` people receive one extra cent. The result for this example is `[334, 333, 333]`.
- **Lines 17–20:** introduce `split_with_tip`. The default `tip_percent=0` means that omitting the tip splits the original bill.
- **Lines 21–22:** reject a negative tip before calculating anything.
- **Line 23:** calculates the tip with integer arithmetic only. Multiplying by the percentage gives a value in hundredths of a cent. Adding 50 and then using floor division by 100 rounds to the nearest cent, with an exact half rounding upward, for non-negative totals.
- **Line 24:** adds the tip and reuses `split_bill_even`. Reuse means the total and people count are validated again, and the remainder is distributed by the same rule.

For example, with `total_cents=5` and `tip_percent=10`, the exact tip is half a cent. `(5 * 10 + 50) // 100` is `1`. The formula is intended for non-negative inputs; `split_with_tip` reaches the negative-total check only after calculating the tip, when it calls `split_bill_even`, and that call still raises `ValueError`.

### Tests

Create `tests/test_billing.py`:

```python
"""Tests for TeamLunch bill-splitting helpers."""
import pytest
from teamlunch.billing import split_bill_even, split_with_tip


def test_split_bill_even_exact():
    assert split_bill_even(3000, 3) == [1000, 1000, 1000]


def test_split_bill_even_with_remainder():
    shares = split_bill_even(1000, 3)
    assert shares == [334, 333, 333]
    assert sum(shares) == 1000


def test_split_bill_even_rejects_invalid_inputs():
    with pytest.raises(ValueError, match="num_people"):
        split_bill_even(1000, 0)
    with pytest.raises(ValueError, match="total_cents"):
        split_bill_even(-50, 2)


def test_split_with_tip():
    assert split_with_tip(2000, 2, tip_percent=15) == [1150, 1150]
    shares = split_with_tip(2500, 3, tip_percent=10)
    assert shares == [917, 917, 916]
    assert sum(shares) == 2750


def test_split_with_tip_rejects_negative_tip():
    with pytest.raises(ValueError, match="tip_percent"):
        split_with_tip(2000, 2, tip_percent=-5)
```

**How it actually works:**

- **Lines 1–3:** document the test file and import pytest and the two functions.
- **Lines 6–7:** check an exact split of 3,000 cents among three people.
- **Lines 10–13:** check both the individual shares and their sum for an uneven split. Checking only the sum would also accept an unfair split such as `[1000, 0, 0]`.
- **Lines 16–20:** `pytest.raises(ValueError, match=...)` passes only if the enclosed call raises `ValueError` and the message matches the given text. The two blocks check zero people and a negative total separately.
- **Lines 23–26:** check a 15 percent tip on 2,000 cents, then a 10 percent tip on 2,500 cents split three ways. The second total is 2,750 cents, giving `[917, 917, 916]`.
- **Lines 29–31:** check that a negative tip is rejected.

### Preview, review and commit

```bash
git status -s
git diff teamlunch/billing.py
uv run --with pytest python -m pytest -v
python3 - <<'PY'
from teamlunch.billing import split_bill_even, split_with_tip
print(split_bill_even(1000, 3))
print(split_with_tip(2500, 3, 10))
PY
git add teamlunch/billing.py tests/test_billing.py
git commit -m 'Add integer-cent bill-splitting helpers and tests'
git log -n 2 --oneline
```

Expect **13 passed**: the eight earlier tests plus five billing tests. The Python preview prints:

```text
[334, 333, 333]
[917, 917, 916]
```

**How these commands work:**

- `git status -s` prints a short status. The modified billing file and the new untracked test file appear on separate lines.
- `git diff teamlunch/billing.py` limits the diff to that file. A new, untracked file does not appear in a normal diff until it is marked for Git; open the new test file in the editor to review it as well.
- The remaining commands run the tests, print two example splits, stage the two relevant files, commit them and show the latest commits, as in Lesson 5.

## Lesson 7. Writing Comments and Docstrings That Steer Code Generation

### Set up the lesson

**Lesson files:** [lesson-07-writing-comments-and-docstrings-that-steer-code-generation](rebuild-2027/stage-02/lesson-07-writing-comments-and-docstrings-that-steer-code-generation/README.md)

**Starter.** From the course repository root:

```bash
cp -R rebuild-2027/stage-02/lesson-07-*/challenge/teamlunch ../teamlunch-lesson-07
cd ../teamlunch-lesson-07
git init -b main
git add -A
git commit -m "Start Lesson 7"
code .
```

**Finished solution.** From the course repository root:

```bash
cp -R rebuild-2027/stage-02/lesson-07-*/solution/teamlunch ../teamlunch-lesson-07-solution
cd ../teamlunch-lesson-07-solution
uv run --with pytest python -m pytest -q
```

### Step 1: try the vague comment

Open the settlement module:

```bash
code . teamlunch/settlement.py
```

The starter's `teamlunch/settlement.py` contains the lab instructions and the vague comment below. Copying the precise version later replaces those instructions.

```python
# split the bill
def split_by_weights(total_cents: int, weights: list[int]) -> list[int]:
```

With this comment, Copilot suggested the following in the recorded demo:

```python
# split the bill
def split_by_weights(total_cents: int, weights: list[int]) -> list[int]:
    total_weight = sum(weights)
    result = [total_cents * weight // total_weight for weight in weights]
    remainder = total_cents - sum(result)
    for i in range(remainder):
        result[i] += 1
    return result
```

The recording accepted the first body line and showed the remaining lines as the suggestion.

**How the vague version actually works:**

- **Line 1:** gives only a general goal. It does not say what the weights mean, which inputs are invalid, or who should receive leftover cents.
- **Line 2:** declares the function and its types.
- **Line 3:** adds the weights. An empty list gives zero.
- **Line 4:** calculates each proportional share and discards its fractional part. Dividing by zero fails if the list is empty.
- **Line 5:** counts the cents lost by discarding fractions.
- **Lines 6–7:** give leftover cents to people starting at index 0, regardless of whose fractional remainder was largest.
- **Line 8:** returns the result.

This suggestion uses integer arithmetic, but it has no checks for a negative total, empty weights or non-positive weights, and it distributes leftovers by position. In the demo, the file was closed without saving so the next attempt started clean.

### Step 2: write a precise prompt comment

The lesson's template has three main parts: **Inputs**, **Output** and **Rules**. The demo wrote a purpose line, those three parts, and one more rule about integer arithmetic and ties:

```python
# Split total_cents across people in proportion to their positive integer weights.
# Inputs: total_cents (int, >= 0) and weights (non-empty list of positive ints).
# Output: list[int] of integer-cent shares, same length as weights, summing exactly to total_cents.
# Rules: raise ValueError if total_cents < 0, if weights is empty, or if any weight <= 0.
# Use integer arithmetic only (no floats). Give leftover cents to the largest remainders; ties go to the earlier index.
def split_by_weights(total_cents: int, weights: list[int]) -> list[int]:
```

The signature is identical to the one used with the vague comment. Only the surrounding instructions changed. Copilot then suggested the validation checks and largest-remainder distribution.

### Step 3: add and review the docstring

Place the cursor directly below the function signature and type three double quotes. The demo accepted a summary line and then the `Args`, `Returns` and `Raises` sections. The reviewed solution is:

```python
"""Settlement helpers for TeamLunch group orders."""


# Split total_cents across people in proportion to their positive integer weights.
# Inputs: total_cents (int, >= 0) and weights (non-empty list of positive ints).
# Output: list[int] of integer-cent shares, same length as weights, summing exactly to total_cents.
# Rules: raise ValueError if total_cents < 0, if weights is empty, or if any weight <= 0.
# Give each leftover cent to the largest fractional remainder; break ties by the earlier index.
def split_by_weights(total_cents: int, weights: list[int]) -> list[int]:
    """Split an integer-cent total across people in proportion to their weights.

    Args:
        total_cents: The amount to split, in integer cents (must be >= 0).
        weights: One positive integer weight per person (must be non-empty).

    Returns:
        A list of integer-cent shares, one per weight, that sums exactly to total_cents.
        Leftover cents go to the largest fractional remainders; ties go to the earlier index.

    Raises:
        ValueError: If total_cents is negative, weights is empty, or any weight is not positive.
    """
    if total_cents < 0:
        raise ValueError("total_cents must be non-negative")
    if not weights:
        raise ValueError("weights must not be empty")
    if any(w <= 0 for w in weights):
        raise ValueError("weights must be positive integers")
    weight_sum = sum(weights)
    raw = [total_cents * w for w in weights]
    shares = [x // weight_sum for x in raw]
    remainders = [x % weight_sum for x in raw]
    leftover = total_cents - sum(shares)
    order = sorted(range(len(weights)), key=lambda i: (-remainders[i], i))
    for i in order[:leftover]:
        shares[i] += 1
    return shares
```

**How it actually works:**

- **Line 1:** describes the module.
- **Lines 4–8:** the saved prompt states the purpose, inputs, output and rules. The solution's last comment is a rewording of the fifth line typed in the demo.
- **Line 9:** defines the weighted split with typed inputs and output.
- **Lines 10–22:** the docstring repeats the contract inside the function. Unlike a comment, a docstring is stored on the function as `split_by_weights.__doc__`, so editor hover information and help tools can show it to callers. `Args` describes inputs, `Returns` describes the result, and `Raises` lists failure cases.
- **Lines 23–24:** reject a negative total. Zero is allowed.
- **Lines 25–26:** reject an empty list before the code divides by the sum of weights.
- **Lines 27–28:** reject any weight that is zero or negative.
- **Line 29:** computes the total weight once.
- **Line 30:** multiplies the total cents by each weight. Each product is the numerator of that person's exact share; the denominator is `weight_sum`.
- **Line 31:** floor division gives each person a whole number of cents.
- **Line 32:** the modulo operator keeps the remainder of each division. Every share has the same denominator, so comparing these integer remainders is the same as comparing the fractional parts.
- **Line 33:** calculates how many cents still need to be distributed.
- **Line 34:** sorts the people's indexes by descending remainder, because remainders are negated, and then by ascending index. For two equal remainders, the earlier index comes first.
- **Lines 35–36:** take the first `leftover` indexes and give each one an extra cent.
- **Line 37:** returns the shares in their original order. Only the separate list of indexes was sorted.

Consider `split_by_weights(10, [1, 2])`. The raw products are 10 and 20, and the weight sum is 3. Floor division gives 3 and 6, leaving 1 cent. The remainders are 1 and 2, so the second person receives the leftover cent and the result is `[3, 7]`. The vague version instead starts at the first person and returns `[4, 6]`.

The lab notes describe weights as positive integers. The runtime checks enforce that weights are positive by comparing each weight with zero; they do not separately test that every weight is an `int`. Type annotations alone do not enforce types at runtime.

### Tests

Create `tests/test_settlement.py`:

```python
"""Tests for TeamLunch weighted bill splitting."""
import pytest
from teamlunch.settlement import split_by_weights


def test_split_by_weights_proportional():
    assert split_by_weights(1000, [1, 1, 2]) == [250, 250, 500]


def test_split_by_weights_largest_remainder():
    shares = split_by_weights(10, [1, 2])
    assert shares == [3, 7]
    assert sum(shares) == 10


def test_split_by_weights_tie_goes_to_earlier_person():
    shares = split_by_weights(100, [1, 1, 1])
    assert shares == [34, 33, 33]
    assert sum(shares) == 100


def test_split_by_weights_zero_total():
    assert split_by_weights(0, [2, 3]) == [0, 0]


def test_split_by_weights_rejects_invalid_inputs():
    with pytest.raises(ValueError, match="total_cents"):
        split_by_weights(-1, [1, 2])
    with pytest.raises(ValueError, match="empty"):
        split_by_weights(100, [])
    with pytest.raises(ValueError, match="positive"):
        split_by_weights(100, [1, 0])
```

**How it actually works:**

- **Lines 6–7:** check an exact proportional split.
- **Lines 10–13:** check that the largest remainder receives the leftover cent and that no cent is lost.
- **Lines 16–19:** check a three-way tie. The single leftover cent goes to the first person.
- **Lines 22–23:** check the boundary case of a zero total.
- **Lines 26–32:** check each invalid-input rule and the corresponding error message.

### Verify, review and commit

In the course starter, `teamlunch/settlement.py` already exists and is tracked after the initial commit. The new test file is untracked. Use this to show its contents in the diff before staging:

```bash
git add -N tests/test_settlement.py
git status -s
git --no-pager diff -- teamlunch/settlement.py tests/test_settlement.py
uv run --with pytest python -m pytest -q
python3 - <<'PY'
from teamlunch.settlement import split_by_weights
print(split_by_weights(1000, [1, 1, 2]))
print(split_by_weights(10, [1, 2]))
print(split_by_weights(100, [1, 1, 1]))
PY
git add teamlunch/settlement.py tests/test_settlement.py
git commit -m 'Add weighted bill split steered by prompt comment'
git log -n 2 --oneline
```

Expect **18 passed**. The preview prints:

```text
[250, 250, 500]
[3, 7]
[34, 33, 33]
```

**How these commands work:**

- **Line 1:** `git add -N` records the intent to add a new file, so `git diff` displays it without staging its contents. In the video demo, both settlement files were new, so the demo applied the same preparation to both.
- **Line 2:** lists changed and new files in short form.
- **Line 3:** `--no-pager` prints the diff directly in the terminal. `--` separates Git options from file paths.
- **Line 4:** runs the full test suite with uv.
- **Lines 5–10:** print an exact split, a largest-remainder split and a tie, using the same statements as the video's one-line preview.
- **Lines 11–13:** stage both files, commit and display the latest history.

A precise comment improves the chance of a suitable suggestion, but it does not replace reading the diff. Avoid comments that merely restate code or contradict it. Update comments and code in the same commit, and never put secrets, tokens or customer data in comments or docstrings.

## Lesson 8. Next Edit Suggestions

### Set up the lesson

**Lesson files:** [lesson-08-next-edit-suggestions-following-copilot-through-a-multi-step-change](rebuild-2027/stage-02/lesson-08-next-edit-suggestions-following-copilot-through-a-multi-step-change/README.md)

**Starter.** From the course repository root:

```bash
cp -R rebuild-2027/stage-02/lesson-08-*/challenge/teamlunch ../teamlunch-lesson-08
cd ../teamlunch-lesson-08
git init -b main
git add -A
git commit -m "Start Lesson 8"
code .
```

**Finished solution.** From the course repository root:

```bash
cp -R rebuild-2027/stage-02/lesson-08-*/solution/teamlunch ../teamlunch-lesson-08-solution
cd ../teamlunch-lesson-08-solution
uv run --with pytest python -m pytest -q
```

Use this lesson's own starter. Unlike the Lesson 7 solution, this starter deliberately stores menu prices as floating-point dollars so that you can practice migrating them.

### Enable Next Edit Suggestions

In VS Code, open **Settings** and search for:

```text
github.copilot.nextEditSuggestions.enabled
```

Confirm that **Next Edit Suggestions Enabled** is checked. It is on by default.

The workflow is: make the first edit yourself, look for the gutter arrow, read the preview, press Tab to jump to and accept a correct edit, or press Esc to dismiss a wrong one. Then run the tests and review the Git diff.

### See the starting test results

```bash
uv run --with pytest python -m pytest -q
code . teamlunch/menu.py
```

In the Lesson 8 starter, expect **13 failed, 11 passed**. The tests already describe the target representation in integer cents, while the starter code still uses floating-point dollars. The failures locate behavior that the migration must change.

### The starting code

In the starter, the relevant parts are:

`teamlunch/menu.py`:

```python
    price: float
```

`SAMPLE_MENU` contains values such as:

```python
    MenuItem("jollof", "Jollof Rice & Grilled Chicken", 13.50, ("gf",), True),
```

`teamlunch/formatter.py`:

```python
def format_price(price: float) -> str:
    """Format a price in dollars as a dollar string like '$12.50'."""
    return f"${price:.2f}"


def format_menu_line(item: MenuItem) -> str:
    """Format a single menu item with price, optional dietary tags, and sold-out status."""
    line = f"{item.name} - {format_price(item.price)}"
```

`teamlunch/orders.py`:

```python
def calculate_order_total(order: Order, menu: list[MenuItem]) -> float:
    """Return total order price in dollars for all valid items in the order."""
    total = 0.0
    for item_id in order.item_ids:
        item = get_item_by_id(item_id, menu)
        if item is None:
            raise ValueError(f"Unknown menu item: {item_id}")
        if not item.available:
            raise ValueError(f"Menu item is sold out: {item.name}")
        total += item.price
    return round(total, 2)


def summarize_orders(orders: list[Order], menu: list[MenuItem]) -> dict[str, float]:
    """Return a mapping of person name to their order total in dollars."""
    return {order.person: calculate_order_total(order, menu) for order in orders}
```

Many decimal fractions cannot be represented exactly as binary floating-point numbers. Adding floating-point prices can therefore introduce tiny errors, which is why the starting order calculation rounds its result to two decimal places. Storing whole cents lets the application add exact integers.

### Follow the edits

1. In `teamlunch/menu.py`, replace `price: float` with `price_cents: int`.
2. Change the Jollof Rice price from `13.50` to `1350` yourself. In the demo, Copilot then suggested each of the remaining conversions: `1100`, `1450`, `1200` and `1050`. Read each preview before pressing Tab, and save.
3. In `teamlunch/formatter.py`, change the signature and body of `format_price`, then change `item.price` to `item.price_cents`.
4. In `teamlunch/orders.py`, update the addition, the return statement, the return types, the initial total and the docstrings.

In the recording, the rewritten formatter body was indented too far. Copilot previewed a correction, and the indentation was then fixed by hand. Next, typing the suffix in the wrong place produced an invalid line:

```python
    line = f"{item.name} - {format_price(item.price)_cents}"
```

The demo dismissed the suggestion with Esc and rewrote the line:

```python
    line = f"{item.name} - {format_price(item.price_cents)}"
```

In the mistaken line, the call to `format_price` ends before `_cents`, and the call still passes the old attribute `item.price`. In the corrected line, the whole new attribute name is inside the parentheses.

When the demo reached `orders.py`, no Next Edit Suggestion appeared for the return line. The remaining edits were typed by hand. Next Edit Suggestions are a guide; the tests and the diff determine whether the whole migration is complete.

### Reviewed menu and orders

`teamlunch/menu.py`:

```python
@dataclass(frozen=True)
class MenuItem:
    id: str
    name: str
    price_cents: int
    dietary_tags: tuple[str, ...] = ()
    available: bool = True
```

```python
SAMPLE_MENU: list[MenuItem] = [
    MenuItem("jollof", "Jollof Rice & Grilled Chicken", 1350, ("gf",), True),
    MenuItem("shawarma", "Veggie Shawarma Wrap", 1100, ("vegan",), True),
    MenuItem("suya", "Suya Beef Bowl", 1450, ("spicy", "gf"), True),
    MenuItem("salad", "Lentil & Avocado Salad", 1200, ("vegan", "gf"), False),
    MenuItem("flatbread", "Margherita Flatbread", 1050, ("vegetarian",), True),
]
```

**How it actually works:** the renamed field tells readers that the stored value is an integer count of cents. Every sample price is multiplied by 100: $13.50 becomes 1350. Renaming the field without converting the values would store incorrect amounts under a new name.

`teamlunch/formatter.py`:

```python
def format_price(price_cents: int) -> str:
    """Format an integer cent amount as a dollar string like '$12.50'."""
    dollars = price_cents / 100
    return f"${dollars:.2f}"


def format_menu_line(item: MenuItem) -> str:
    """Format a single menu item with price, optional dietary tags, and sold-out status."""
    line = f"{item.name} - {format_price(item.price_cents)}"
```

**How it actually works:** `format_price` receives `price_cents` as an integer, divides by 100 only when producing display text, and formats that display value with two decimal places. `format_menu_line` now reads `item.price_cents`.

`teamlunch/orders.py`:

```python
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


def summarize_orders(orders: list[Order], menu: list[MenuItem]) -> dict[str, int]:
    """Return a mapping of person name to their order total in cents."""
    return {order.person: calculate_order_total(order, menu) for order in orders}
```

**How it actually works, numbering from this snippet:**

- **Lines 1–2:** declare that the order total is an integer and document that it is in cents.
- **Line 3:** initialize the accumulator to the integer `0`, replacing `0.0`.
- **Lines 4–10:** look up each item and retain the existing checks for unknown and sold-out items.
- **Line 11:** add the item's integer cents.
- **Line 12:** return the exact integer total. Rounding is no longer needed, replacing `return round(total, 2)`.
- **Lines 15–17:** return a dictionary of integer totals per person. The dictionary comprehension itself is unchanged, but its type and docstring now describe cents.

### Migration tests

The starter already includes `tests/test_menu_prices.py`. These tests use the new keyword argument `price_cents=1100` and check the type as well as the value:

```python
def test_menu_item_stores_integer_cents():
    item = MenuItem("wrap", "Veggie Wrap", price_cents=1100)
    assert item.price_cents == 1100
    assert isinstance(item.price_cents, int)
```

```python
def test_order_total_is_integer_cents():
    order = Order(person="Kemi", item_ids=("shawarma", "flatbread"))
    total = calculate_order_total(order, SAMPLE_MENU)
    assert total == 2150
    assert isinstance(total, int)
```

**How they actually work:** the first test constructs a menu item using the new field name. Passing `price_cents` by keyword fails while the dataclass still declares `price`. The second test orders two meals worth 1,100 and 1,050 cents. It requires the total to equal 2,150 and to be an integer, because a floating-point `2150.0` would compare equal to 2,150 while still violating the new unit rule.

Run only the migration tests, then the whole suite:

```bash
uv run --with pytest python -m pytest -q tests/test_menu_prices.py
uv run --with pytest python -m pytest -q
```

An extra path after the test command restricts pytest to that file. The full solution suite should report **24 passed**.

### Review and commit

```bash
git status -s
git --no-pager diff
git add -A && git commit -m 'Migrate MenuItem.price to price_cents'
git log -n 2 --oneline
```

**How these commands work:**

- **Lines 1–2:** inspect all changed files before staging. The migration touches the menu, formatter and orders, so check that none of those files still reads the old field.
- **Line 3:** stages all changes in this practice repository and commits only if staging succeeds, because `&&` runs the second command after a successful first command.
- **Line 4:** shows the two latest commits.

## Lesson 9. Generating Functions, Classes and Data Models from a Specification

### Set up the lesson

**Lesson files:** [lesson-09-generating-functions-classes-and-data-models-from-a-specification](rebuild-2027/stage-02/lesson-09-generating-functions-classes-and-data-models-from-a-specification/README.md)

**Starter.** From the course repository root:

```bash
cp -R rebuild-2027/stage-02/lesson-09-*/challenge/teamlunch ../teamlunch-lesson-09
cd ../teamlunch-lesson-09
git init -b main
git add -A
git commit -m "Start Lesson 9"
code .
```

**Finished solution.** From the course repository root:

```bash
cp -R rebuild-2027/stage-02/lesson-09-*/solution/teamlunch ../teamlunch-lesson-09-solution
cd ../teamlunch-lesson-09-solution
uv run --with pytest python -m pytest -q
```

### The specification

Open the contract module:

```bash
code . teamlunch/contracts.py
```

The module begins with a specification written as its module docstring:

```python
"""TeamLunch order data contract.

SPEC: TeamLunch order data contract
OrderLine:
  item_id: str, the menu item id, must be a non-empty string
  quantity: int, number of portions, must be an integer >= 1
  unit_price_cents: int, price of one portion in integer cents, must be >= 0
Order:
  order_id: str, must be a non-empty string
  person: str, the person who placed the order, must be a non-empty string
  lines: list of OrderLine, must contain at least one line
Rules:
  money is always stored as integer cents, never as float dollars
  Order.total_cents() returns the sum of quantity * unit_price_cents over all lines
  OrderLine.from_dict(data) and Order.from_dict(data) build the models from a dict
  invalid data raises ValueError
"""
```

The specification names each field, its type and its constraints. Stating **integer cents, never as float dollars** tells Copilot which unit and type to use. The starter follows this docstring with a TODO comment and two placeholder classes, which the implementation replaces.

In the starter, expect **31 failed, 24 passed**:

```bash
uv run --with pytest python -m pytest -q
```

The six review steps from the lesson are: read the specification; start with a small hint; accept a suggestion only after reading it; compare the generated code with the specification; fix what is wrong; then test, inspect the diff and commit.

Start the implementation with:

```python
from dataclasses import dataclass
```

In the demo, typing `@` on the next line brought up the `dataclass` decorator. Copilot then drafted `OrderLine` and `Order`.

### Copilot's initial draft

The draft saved during the lesson was:

```python
from dataclasses import dataclass

@dataclass
class OrderLine:
    item_id: str
    quantity: int
    unit_price_cents: int

    @staticmethod
    def from_dict(data):
        if not isinstance(data, dict):
            raise ValueError("Invalid data")
        item_id = data.get("item_id")
        quantity = data.get("quantity")
        unit_price_cents = data.get("unit_price_cents")
        if not item_id or not isinstance(item_id, str):
            raise ValueError("Invalid item_id")
        if not isinstance(quantity, int) or quantity < 1:
            raise ValueError("Invalid quantity")
        if not isinstance(unit_price_cents, int) or unit_price_cents < 0:
            raise ValueError("Invalid unit_price_cents")
        return OrderLine(item_id=item_id, quantity=quantity, unit_price_cents=unit_price_cents)

@dataclass
class Order:
    order_id: str
    person: str
    lines: list[OrderLine]

    def total_cents(self):
        return sum(line.quantity * line.unit_price_cents for line in self.lines)

    @staticmethod
    def from_dict(data):
        if not isinstance(data, dict):
            raise ValueError("Invalid data")
        order_id = data.get("order_id")
        person = data.get("person")
        lines_data = data.get("lines")
        if not order_id or not isinstance(order_id, str):
            raise ValueError("Invalid order_id")
        if not person or not isinstance(person, str):
            raise ValueError("Invalid person")
        if not isinstance(lines_data, list) or not lines_data:
            raise ValueError("Invalid lines")
        lines = [OrderLine.from_dict(line) for line in lines_data]
        return Order(order_id=order_id, person=person, lines=lines)
```

**How the draft actually works:**

- **Line 1:** imports the dataclass decorator.
- **Lines 3–7:** define a mutable `OrderLine` dataclass. The fields have the correct names, and `unit_price_cents` is annotated as an integer.
- **Lines 9–12:** define `from_dict` as a static method and reject input that is not a dictionary.
- **Lines 13–15:** read fields with `data.get()`. A missing field becomes `None`.
- **Lines 16–21:** reject invalid dictionary values and raise `ValueError`.
- **Line 22:** explicitly constructs `OrderLine`.
- **Lines 24–31:** define `Order` with a list of lines and calculate its total.
- **Lines 33–47:** validate an order dictionary, convert each line and explicitly construct `Order`.

The draft looks largely correct, but validation exists only inside `from_dict()`. Calling `OrderLine(...)` directly bypasses it. Python does not enforce ordinary type annotations when an object is constructed. The draft also accepts whitespace-only names, because a string containing spaces is truthy, and it accepts booleans as integers, because `bool` is a subclass of `int`. Finally, a static method always names the original class, so calling it on a subclass would still create the original class.

### Check whether the draft compiles, then test its behavior

```bash
python3 -m py_compile teamlunch/contracts.py && echo contracts.py compiles
python3
```

`py_compile` checks Python syntax and writes compiled bytecode. `&&` prints the confirmation only if compilation succeeds. It does not check business rules. If you see a syntax error while moving code between methods, fix the indentation and compile again.

At the interactive Python prompt, enter:

```python
from teamlunch.contracts import OrderLine
OrderLine("jollof", 0, 1350)
OrderLine("jollof", 2, 13.5)
OrderLine.from_dict({"item_id": "jollof", "quantity": 0, "unit_price_cents": 1350})
exit()
```

With the initial draft, the two direct constructor calls create objects even though the values are invalid. Only the call through `from_dict()` raises `ValueError`. Exit Python before editing and retesting, because a running interpreter keeps the module it already imported.

### Reviewed solution

Replace the contents of `teamlunch/contracts.py` with the reviewed implementation below, or compare it with your corrected draft.

Validation helpers:

```python
from dataclasses import dataclass


def _check_name(value: object, field: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string")


def _check_int(value: object, field: str) -> None:
    # bool is a subclass of int in Python, so reject it explicitly.
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field} must be an integer")
```

**How it actually works, numbering from this snippet:**

- **Line 1:** imports `dataclass`.
- **Lines 4–6:** `_check_name` rejects a value unless it is a string and still contains characters after surrounding whitespace is removed. The `or` short-circuits: if the value is not a string, Python does not try to call `value.strip()` on it. The leading underscore marks this helper as internal to the module.
- **Lines 9–12:** `_check_int` rejects booleans explicitly and rejects anything that is not an integer, such as `13.5` or `"1350"`. It raises `ValueError` for all of these cases because the specification requires invalid data to raise `ValueError`.

Order line:

```python
@dataclass(frozen=True)
class OrderLine:
    """One line of a TeamLunch order, priced in integer cents."""

    item_id: str
    quantity: int
    unit_price_cents: int

    def __post_init__(self) -> None:
        _check_name(self.item_id, "item_id")
        _check_int(self.quantity, "quantity")
        if self.quantity < 1:
            raise ValueError("quantity must be an integer >= 1")
        _check_int(self.unit_price_cents, "unit_price_cents")
        if self.unit_price_cents < 0:
            raise ValueError("unit_price_cents must be >= 0")

    @classmethod
    def from_dict(cls, data: dict) -> "OrderLine":
        """Build an OrderLine from a dict, raising ValueError for invalid data."""
        if not isinstance(data, dict):
            raise ValueError("OrderLine data must be a dict")
        try:
            return cls(
                item_id=data["item_id"],
                quantity=data["quantity"],
                unit_price_cents=data["unit_price_cents"],
            )
        except KeyError as exc:
            raise ValueError(f"missing field: {exc.args[0]}") from exc
```

**How it actually works, numbering from this snippet:**

- **Lines 1–7:** define `OrderLine` as a frozen dataclass with three fields. Freezing prevents callers from replacing valid field values with invalid ones after construction.
- **Line 9:** the constructor generated by `@dataclass` calls `__post_init__` after assigning the fields. Direct construction and construction through `from_dict()` both use this path.
- **Line 10:** validates the item identifier.
- **Lines 11–13:** first check that quantity is an integer, then check that it is at least 1. Checking the type first means the comparison receives a suitable value.
- **Lines 14–16:** check that the unit price is an integer greater than or equal to zero. A free item with a price of zero is valid.
- **Lines 18–19:** make `from_dict` a class method. Python passes the class on which it was called as `cls`. The quoted return type refers to the class while it is being defined.
- **Lines 21–22:** reject data that is not a dictionary before trying to read keys.
- **Lines 23–28:** construct `cls(...)` from the three required keys. This invokes the constructor and therefore `__post_init__`.
- **Lines 29–30:** convert a missing key's `KeyError` into the `ValueError` required by the specification. The error names the missing field, and `from exc` preserves the original exception as its cause.

Order:

```python
@dataclass(frozen=True)
class Order:
    """A TeamLunch order made of one or more OrderLine values."""

    order_id: str
    person: str
    lines: tuple[OrderLine, ...]

    def __post_init__(self) -> None:
        _check_name(self.order_id, "order_id")
        _check_name(self.person, "person")
        object.__setattr__(self, "lines", tuple(self.lines))
        if not self.lines:
            raise ValueError("lines must contain at least one line")
        if not all(isinstance(line, OrderLine) for line in self.lines):
            raise ValueError("lines must contain OrderLine values")

    def total_cents(self) -> int:
        """Return the order total in integer cents."""
        return sum(line.quantity * line.unit_price_cents for line in self.lines)

    @classmethod
    def from_dict(cls, data: dict) -> "Order":
        """Build an Order from a dict whose lines are dicts or OrderLine values."""
        if not isinstance(data, dict):
            raise ValueError("Order data must be a dict")
        try:
            raw_lines = data["lines"]
            order_id = data["order_id"]
            person = data["person"]
        except KeyError as exc:
            raise ValueError(f"missing field: {exc.args[0]}") from exc
        if not isinstance(raw_lines, (list, tuple)) or not raw_lines:
            raise ValueError("lines must contain at least one line")
        lines = tuple(
            line if isinstance(line, OrderLine) else OrderLine.from_dict(line)
            for line in raw_lines
        )
        return cls(order_id=order_id, person=person, lines=lines)
```

**How it actually works, numbering from this snippet:**

- **Lines 1–7:** define a frozen `Order`. Callers can supply a list, as described in the specification; the object stores the lines as a tuple.
- **Lines 9–11:** validate the order identifier and the person's name for every constructed order.
- **Line 12:** copy the supplied lines into a tuple. A frozen dataclass blocks normal assignment, so initialization uses `object.__setattr__` for this conversion. Copying means later changes to the caller's original list do not change the order.
- **Lines 13–16:** reject an empty order and reject any element that is not an `OrderLine`. Each `OrderLine` has already validated itself.
- **Lines 18–20:** calculate the total by multiplying each line's quantity by its unit price and adding the results. All of these values are integers.
- **Lines 22–32:** define the class method for building an order from a dictionary, check the input type, and read the required keys inside one `try` block so that any missing key becomes a `ValueError`.
- **Lines 33–34:** require the lines to be a non-empty list or tuple. This prevents a string or another unexpected value from being iterated as if it were a collection of order lines.
- **Lines 35–38:** keep existing `OrderLine` objects and convert other entries, normally dictionaries, with `OrderLine.from_dict()`.
- **Line 39:** construct and return `cls`, which runs `Order.__post_init__` once more.

### Draft compared with the reviewed solution

| Situation | Copilot's initial draft | Reviewed solution |
| --- | --- | --- |
| Direct `OrderLine("jollof", 0, 1350)` | Creates an invalid object | Raises `ValueError: quantity must be an integer >= 1` |
| Direct `OrderLine("jollof", 2, 13.5)` | Creates an object with a float price | Raises `ValueError: unit_price_cents must be an integer` |
| Invalid data passed to `from_dict()` | Raises `ValueError` | Raises `ValueError` |
| Building from a subclass | Static method hard-codes the original class | Class method constructs `cls` |
| Changing stored fields after creation | Mutable dataclass | Frozen dataclass; order lines stored as a tuple |

Run the compile command again on the reviewed file:

```bash
python3 -m py_compile teamlunch/contracts.py && echo contracts.py compiles
python3
```

Then repeat the two direct calls in a fresh Python prompt:

```python
from teamlunch.contracts import OrderLine
OrderLine("jollof", 0, 1350)
OrderLine("jollof", 2, 13.5)
exit()
```

Both constructor calls now raise `ValueError`. Those errors are the expected result.

### Tests

The starter already includes `tests/test_order_contract.py`. A representative part is:

```python
def line(item_id="jollof", quantity=2, unit_price_cents=1350):
    return OrderLine(item_id=item_id, quantity=quantity, unit_price_cents=unit_price_cents)


def test_order_line_stores_fields():
    ol = line()
    assert (ol.item_id, ol.quantity, ol.unit_price_cents) == ("jollof", 2, 1350)


def test_models_are_dataclasses():
    assert dataclasses.is_dataclass(OrderLine)
    assert dataclasses.is_dataclass(Order)


@pytest.mark.parametrize("bad", ["", "   ", None, 7])
def test_order_line_rejects_bad_item_id(bad):
    with pytest.raises(ValueError):
        line(item_id=bad)


@pytest.mark.parametrize("bad", [0, -1, 1.5, True, "2"])
def test_order_line_rejects_bad_quantity(bad):
    with pytest.raises(ValueError):
        line(quantity=bad)
```

**How it actually works, numbering from this snippet:**

- **Lines 1–2:** a helper creates a valid order line and lets each test override only the field it wants to examine.
- **Lines 5–7:** check that a valid line stores all three fields.
- **Lines 10–12:** check that both models are dataclasses.
- **Lines 15–30:** `@pytest.mark.parametrize` runs the same test once for each invalid value. The item identifier is tested with an empty string, whitespace, `None` and a number. The quantity is tested with zero, a negative number, a float, a boolean and a string. Each case must raise `ValueError`.

### Run tests, review and commit

```bash
uv run --with pytest python -m pytest -q tests/test_order_contract.py
uv run --with pytest python -m pytest -q
git --no-pager diff
git add -A && git commit -m 'Add OrderLine and Order from the data contract'
git log -n 2 --oneline
```

The first command runs the 31 specification tests. The second runs the complete suite, which should report **55 passed**: 31 specification tests and 24 earlier tests. The remaining commands show the changes, stage and commit them, and display the latest commits.

Lesson 9's new file, `teamlunch/contracts.py`, is separate from the earlier `teamlunch/orders.py`. Both remain in the project: `orders.py` calculates totals from menu identifiers, while `contracts.py` defines the validated order data contract.

## Lesson 10. Stage 2 Finale: Build the Menu and Order Entry Module with Suggestions

This lesson finishes Stage 2. You will add two menu functions, `list_menu(category=None)` and `find_item()`, and an order entry function, `build_order()`, that turns requested items into the `Order` model from Lesson 9. Think of the menu as the board at a lunch counter: a customer can read the whole board or ask for vegan dishes. The order is the slip the cashier writes, copying each price from the menu board.

### Set up the lesson

**Lesson files:** [lesson-10-stage-2-finale-build-the-menu-and-order-entry-module-with-suggestions](rebuild-2027/stage-02/lesson-10-stage-2-finale-build-the-menu-and-order-entry-module-with-suggestions/README.md)

**Starter.** From the course repository root:

```bash
cp -R rebuild-2027/stage-02/lesson-10-*/challenge/teamlunch ../teamlunch-lesson-10
cd ../teamlunch-lesson-10
git init -b main
git add -A
git commit -m "Start Lesson 10"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
code . teamlunch/menu.py teamlunch/order_entry.py
```

**How these commands work:**

- **Lines 1–2:** copy the Lesson 10 challenge into a separate folder beside the course repository and move into it. Work here so that your practice history stays separate from the course repository.
- **Lines 3–5:** create a Git repository and commit the unchanged starter. This gives you a starting point against which `git diff` can show your work.
- **Line 6:** creates a virtual environment in `.venv`. Packages installed there belong to this practice project. The included `.gitignore` excludes this folder.
- **Line 7:** activates that environment in the current terminal, so `python` and `pip` now refer to it. If you open a new terminal, go back to this folder and run this line again. Lesson 3 gives the Windows activation command, `.venv\Scripts\activate`.
- **Line 8:** installs the contents of `requirements.txt`, which is `pytest>=8.0`.
- **Line 9:** runs all tests through the active Python interpreter. The starter should report **25 failed, 55 passed**. These failures are expected: all 25 tests in `tests/test_menu_order_entry.py` need functions that have not been written yet. The other 55 tests cover behavior that already exists, so check that the result really is 55 passed before you continue.
- **Line 10:** opens the project in VS Code together with the two files you will edit.

**Finished solution.** From the course repository root:

```bash
cp -R rebuild-2027/stage-02/lesson-10-*/solution/teamlunch ../teamlunch-lesson-10-solution
cd ../teamlunch-lesson-10-solution
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
```

These commands prepare a separate copy of the finished solution in the same way. Here pytest should report **80 passed**. Use this copy to compare your work, then return to your starter folder and activate its environment:

```bash
deactivate
cd ../teamlunch-lesson-10
source .venv/bin/activate
```

`deactivate` leaves the solution's virtual environment, and the next two lines return to the starter and activate its own environment.

The video uses uv to run the tests. Run this in the challenge or solution folder to get the same result as that folder's virtual environment:

```bash
uv run --with pytest python -m pytest -q
```

### The specification

In the starter, the menu specification is a block of comments at the bottom of `teamlunch/menu.py`:

```python
def get_item_by_id(item_id: str, menu: list[MenuItem] | None = None) -> MenuItem | None:
    items = menu if menu is not None else SAMPLE_MENU
    for item in items:
        if item.id == item_id:
            return item
    return None


# SPEC: TeamLunch menu listing
# list_menu(category=None, menu=None) -> list[MenuItem]
#   category is a dietary tag such as "vegan" or "gf", matched without regard to case
#   category None returns every item in menu order, including sold-out items
#   an unknown tag returns an empty list; always return a new list, never SAMPLE_MENU itself
#   menu None means use SAMPLE_MENU
# find_item(item_id, menu=None) -> MenuItem | None
#   returns the item with this id, or None if no item has it; menu None means SAMPLE_MENU
```

**How it actually works, numbering from this snippet:**

- **Lines 1–6:** `get_item_by_id` already exists. It chooses the supplied menu or `SAMPLE_MENU`, loops through the items, and returns the first item whose `id` equals `item_id`. If the loop ends without a match, it returns `None`. Read this function before writing anything new, because `find_item` will reuse it.
- **Lines 9–14:** describe `list_menu`. Here, `category` means a dietary tag, such as `vegan` or `gf`, not a group such as drinks or desserts. The function must ignore case, keep menu order, include sold-out items, return an empty list for an unknown tag, and always return a new list.
- **Lines 15–16:** describe `find_item`, which looks up one item by its identifier.

The five records in `SAMPLE_MENU` are frozen `MenuItem` values. Each has an `id`, a `name`, `price_cents`, a tuple of `dietary_tags` and an `available` flag. The Lentil & Avocado Salad is marked `available=False`, which means it is sold out.

Open the order entry specification in `teamlunch/order_entry.py`. The whole starter file is this docstring:

```python
"""Order entry for TeamLunch: turn item ids and quantities into a Lesson 9 Order.

SPEC: build_order(order_id, person, requests, menu=None) -> Order
  requests is a list of (item_id, quantity) pairs, kept in the given order
  each OrderLine copies item_id, quantity and the menu price as unit_price_cents (integer cents)
  the result is a teamlunch.contracts.Order built from OrderLine values
  menu None means use SAMPLE_MENU
  raise ValueError for an unknown item id, a sold-out item, an empty requests list,
  a quantity that is not an integer >= 1 (reject bool, float and str), or a blank order_id or person
"""
```

**How it actually works, numbering from this snippet:**

- **Line 1:** opens the module docstring and introduces the purpose of the module: turn item identifiers and quantities into a Lesson 9 `Order`.
- **Line 2:** separates that introduction from the specification.
- **Line 3:** names the function, its four parameters and its return type. `order_id`, `person` and `requests` are required; `menu` is optional.
- **Line 4:** defines each request as an `(item_id, quantity)` pair. The finished order must keep the order in which the caller supplied these pairs.
- **Lines 5–6:** say where the price comes from. The caller supplies no price: `build_order` copies the menu's integer-cent price into an `OrderLine`.
- **Line 7:** lets the caller omit `menu` to use `SAMPLE_MENU`.
- **Lines 8–9:** list the invalid inputs that must raise `ValueError`, including boolean, float and string quantities.
- **Line 10:** closes the docstring.

The six review steps are the same as in the rest of Stage 2: write a precise specification; start with a small hint and read the grey ghost text; accept with Tab only if it matches, otherwise cycle to another suggestion or dismiss it with Escape; follow Next Edit Suggestions when an edit causes further changes; review every generated line; then test, inspect the diff and commit.

### Listing the menu

Place the cursor below the specification comments in `teamlunch/menu.py` and type:

```python
def list_menu
```

In the video, Copilot first completed the signature. After accepting it with Tab, Copilot offered the whole body. Read a multi-line suggestion and accept it with Tab before pressing Enter, because Enter moves to the next line and the suggestion can disappear. Later, `find_item` starts the same way, by typing `def find_item`.

These are the two functions in the downloadable solution. It replaces the specification comments with these functions and puts the requirements in their docstrings:

```python
def list_menu(category: str | None = None, menu: list[MenuItem] | None = None) -> list[MenuItem]:
    """Return the menu items in menu order, optionally filtered by a dietary tag.

    category is a dietary tag such as "vegan" or "gf" (matched without regard to case).
    When category is None, every item is returned, including sold-out items.
    An unknown tag returns an empty list. The returned list is a new list.
    """
    items = menu if menu is not None else SAMPLE_MENU
    if category is None:
        return list(items)
    wanted = category.lower()
    return [item for item in items if any(tag.lower() == wanted for tag in item.dietary_tags)]


def find_item(item_id: str, menu: list[MenuItem] | None = None) -> MenuItem | None:
    """Return the menu item with this id, or None if no item has it."""
    return get_item_by_id(item_id, menu)
```

**How it actually works, numbering from this snippet:**

- **Line 1:** defines `list_menu`. The annotation `category: str | None` means that a category should be a string or `None`. `menu: list[MenuItem] | None` means that the menu should be a list of menu items or `None`. The result is annotated as `list[MenuItem]`. The video and the short description call this `list_menu(category=None)` because `category` is the first argument, but the full signature also has the optional second parameter `menu`.
- **Lines 2–7:** the docstring records what the function promises: return items in menu order, match dietary tags without regard to case, include sold-out items, and return a new list.
- **Line 8:** chooses which menu to read. If `menu` is anything other than `None`, including an empty list, `items` refers to the supplied menu. Only when `menu` is `None` does it use `SAMPLE_MENU`.
- **Lines 9–10:** handle the unfiltered case. `None` is the absence of a filter, so the function returns a new list containing every item. It does not check `available`, so sold-out dishes still appear on the menu board. This branch returns immediately, before line 11, which means line 11 never calls `.lower()` on `None`.
- **Line 11:** converts the requested category to lowercase once and stores it in `wanted`. `lower()` returns a new string; it does not change the caller's string.
- **Line 12:** builds a new list from the items that match. For each `item` in `items`, the inner generator converts that item's dietary tags to lowercase and compares each whole tag with `wanted`. `any(...)` is true as soon as one tag matches. If none matches, or the item has no tags, it is false and the item is left out. The comprehension visits the items from first to last, so it preserves menu order.

**Why both defaults are `None`.** Callers usually want the whole sample menu, so `list_menu()` should work without arguments. Python evaluates default argument values once, when it defines the function, and reuses those same objects on every call that omits the argument. For that reason, a mutable object such as a list should not normally be used as a default. `None` is an immutable value that simply means "the caller did not choose". The function then decides which menu to use at the time of the call. For `category`, `None` also means "no filter". An empty string is different: `list_menu("")` looks for a tag equal to an empty string and returns `[]` for the sample menu. Callers can also pass their own menu, which lets tests use a menu of their choosing without changing the sample data.

**Why an empty menu is preserved.** A shorter version of line 8 would be `items = menu or SAMPLE_MENU`. The `or` operator returns the right-hand value whenever the left-hand value is falsy, and an empty list is falsy. A shop could supply `menu=[]` to say that nothing is on today's menu. With `or`, the function would silently show the five dishes in `SAMPLE_MENU` instead. `menu is not None` distinguishes "no menu was supplied" from "an empty menu was supplied", so `list_menu(menu=[])` correctly returns `[]`.

**Why the function returns a new list.** `SAMPLE_MENU` is shared by every part of the application that imports `teamlunch.menu`. If `return items` returned that same list, a caller that appended to or cleared the result would change the shared menu for everyone else. `list(items)` creates a shallow copy: the list itself is new, and it contains the same `MenuItem` records. Those records are frozen dataclasses, so callers cannot replace their field values through normal assignment. The filtered branch also creates a new list because a list comprehension always builds a fresh list. The new list equals `SAMPLE_MENU` when it contains the same items, but `list_menu() is SAMPLE_MENU` is `False`.

**How the dietary filtering behaves.** Suppose the caller writes `list_menu("VEGAN")`. Line 11 sets `wanted` to `"vegan"`. Jollof Rice has only `"gf"`, so it is skipped. Veggie Shawarma Wrap has `"vegan"`, so it is kept. Suya Beef Bowl does not match. Lentil & Avocado Salad has `"vegan"` and `"gf"`; one matching tag is enough, and the salad is kept even though it is sold out. Margherita Flatbread has `"vegetarian"`, not `"vegan"`, so it is skipped. Because both the requested category and each stored tag are lowercased, the comparison ignores the capitalization of either one. The comparison uses `==`, so it matches a complete tag: `"veg"` does not match `"vegan"`. If no item matches, the comprehension produces `[]` without needing a separate error case.

The video shows the same logic with slightly different wording in `list_menu`:

```python
def list_menu(category: str | None = None, menu: list[MenuItem] | None = None) -> list[MenuItem]:
    items = menu if menu is not None else SAMPLE_MENU
    if category is None:
        return list(items)
    category_lower = category.lower()
    filtered_items = [item for item in items if category_lower in (tag.lower() for tag in item.dietary_tags)]
    return filtered_items

def find_item(item_id: str, menu: list[MenuItem] | None = None) -> MenuItem | None:
    return get_item_by_id(item_id, menu)
```

**How it actually works, numbering from this snippet:**

- **Lines 1–4:** select the menu and return a new list for an unfiltered request, exactly as in the downloadable solution.
- **Line 5:** stores the lowercased category in `category_lower`, the same value that the solution calls `wanted`.
- **Line 6:** `in` checks whether the requested category equals any value produced by the generator. This gives the same result as the solution's `any(...)` expression.
- **Line 7:** returns the newly created filtered list.
- **Lines 9–10:** define `find_item`, explained next.

### Finding an item by identifier

**Lines 15–17 of the downloadable menu snippet above** define `find_item`, its docstring, and its single statement: `return get_item_by_id(item_id, menu)`.

`get_item_by_id` already chooses the menu, searches for the identifier and returns `None` when nothing matches. Writing a second loop in `find_item` would duplicate those rules. If the lookup rules later changed and only one copy were updated, the two functions would disagree. Passing both arguments straight through keeps one source of truth, and `return` gives the caller exactly what the existing function returned.

Forwarding `menu` unchanged is important. `get_item_by_id` uses the same `is not None` check, so an omitted menu still becomes `SAMPLE_MENU`, while an empty menu stays empty. `find_item` reports what it finds and leaves the decision to its caller: an unknown identifier gives `None`, and a sold-out item such as `"salad"` is still returned. `build_order` is the function that decides whether that result can become an order. Unlike dietary tags, identifiers are compared exactly, so `"JOLLOF"` does not find `"jollof"`.

Try the menu functions from the starter folder:

```bash
python - <<'PY'
from teamlunch.menu import SAMPLE_MENU, find_item, list_menu

print([item.id for item in list_menu()])
print([item.id for item in list_menu("VEGAN")])
print(list_menu("dessert"))
print(list_menu(menu=[]))
result = list_menu()
print(result == SAMPLE_MENU, result is SAMPLE_MENU)
result.clear()
print(len(SAMPLE_MENU))
print(find_item("salad").available, find_item("pizza"))
PY
```

Once both menu functions are written, this prints:

```text
['jollof', 'shawarma', 'suya', 'salad', 'flatbread']
['shawarma', 'salad']
[]
[]
True False
5
False None
```

**How it actually works, numbering from the terminal command:**

- **Line 1:** starts Python and sends it the following lines until the closing `PY`. Each run is a fresh interpreter, so it loads the files as they are currently saved.
- **Line 2:** imports the sample menu and the two new functions.
- **Lines 4–7:** show the whole menu, a case-insensitive filter, an unknown tag and an empty menu.
- **Lines 8–11:** show that the returned list has the same contents as `SAMPLE_MENU` but is a different object. Clearing that copy leaves all five sample items intact.
- **Line 12:** shows that the sold-out salad can still be found and that an unknown identifier returns `None`.
- **Line 13:** ends the input to Python.

### Building an order as shown in the video

In `teamlunch/order_entry.py`, the video keeps the specification docstring and adds the implementation below it. Start by typing:

```python
from teamlunch.contracts import Order, OrderLine
```

Copilot then suggested the next import from `teamlunch.menu`. After typing `def build_order`, Copilot offered the signature and then the body. This is the file after the rename that followed:

```python
"""Order entry for TeamLunch: turn item ids and quantities into a Lesson 9 Order.

SPEC: build_order(order_id, person, requests, menu=None) -> Order
  requests is a list of (item_id, quantity) pairs, kept in the given order
  each OrderLine copies item_id, quantity and the menu price as unit_price_cents (integer cents)
  the result is a teamlunch.contracts.Order built from OrderLine values
  menu None means use SAMPLE_MENU
  raise ValueError for an unknown item id, a sold-out item, an empty requests list,
  a quantity that is not an integer >= 1 (reject bool, float and str), or a blank order_id or person
"""

from teamlunch.contracts import Order, OrderLine
from teamlunch.menu import find_item, SAMPLE_MENU, MenuItem

def build_order(order_id: str, person: str, requests: list[tuple[str, int]], menu: list[MenuItem] | None = None) -> Order:
    if not order_id.strip():
        raise ValueError("Blank order_id")
    if not person.strip():
        raise ValueError("Blank person")
    if not requests:
        raise ValueError("Empty requests list")

    items = menu if menu is not None else SAMPLE_MENU
    order_lines = []
    for item_id, quantity in requests:
        if not isinstance(quantity, int) or quantity < 1:
            raise ValueError(f"Invalid quantity for item {item_id}: {quantity}")
        item = find_item(item_id, items)
        if item is None:
            raise ValueError(f"Unknown item id: {item_id}")
        if not item.available:
            raise ValueError(f"Sold-out item: {item_id}")
        order_lines.append(OrderLine(item_id=item.id, quantity=quantity, unit_price_cents=item.price_cents))

    return Order(order_id=order_id, person=person, lines=order_lines)
```

**How it actually works, numbering from this snippet:**

- **Lines 1–10:** preserve the original specification, so you can compare the implementation with it in the same file.
- **Line 12:** imports `Order` and `OrderLine` from the Lesson 9 contract module. `order_entry.py` does not define these names itself.
- **Line 13:** imports `find_item` for lookups, `SAMPLE_MENU` for the default menu and `MenuItem`, which is used in the signature.
- **Line 15:** defines `build_order`. `requests: list[tuple[str, int]]` describes a list of identifier-and-quantity pairs. `menu` defaults to `None` for the same reasons as in `list_menu`. The function returns an `Order`.
- **Lines 16–17:** reject a blank order identifier first. `strip()` removes surrounding whitespace, so both `""` and `"   "` become an empty string, which is falsy. The original identifier is not changed.
- **Lines 18–19:** apply the same check to the person's name.
- **Lines 20–21:** reject an empty request list before doing any work with the menu.
- **Line 23:** chooses the supplied menu or `SAMPLE_MENU`, preserving an explicitly empty menu. With `menu=[]`, every requested identifier is unknown.
- **Line 24:** creates an empty list for this call only. Creating it inside the function means that two orders never share the same list.
- **Line 25:** visits each request in the given order and unpacks each pair into `item_id` and `quantity`.
- **Lines 26–27:** check the quantity before looking up the item. The first condition rejects non-integers, such as `1.5` and `"2"`. Because `or` short-circuits, those values are rejected without trying to compare a string with `1`. The second condition rejects integers below 1. As explained below, this local check lets `True` through.
- **Line 28:** looks up the item in the chosen menu by delegating to `find_item`.
- **Lines 29–30:** stop if the identifier is unknown. This check must come before line 31: `None` has no `available` attribute, so checking availability first would raise `AttributeError` instead of the required `ValueError`.
- **Lines 31–32:** reject a known item that is sold out. Here, `item` is guaranteed to be a `MenuItem`, so `item.available` exists.
- **Line 33:** constructs an `OrderLine` from the item's identifier, the requested quantity and `item.price_cents`, then appends it. The price is copied as integer cents from the menu. If the menu price changes later, an order already created still holds the price copied at the time it was built. Constructing `OrderLine` also runs its own validation.
- **Line 35:** runs after every request has succeeded. It constructs and returns the `Order`, which validates its fields and stores the lines as a tuple. If any request raised an error, the function exits before this line, so the caller never receives a partial order.

The video's validation order is therefore: the order identifier, the person, the empty request list, and then, for each request, the quantity, the existence of the item, its availability, and finally the `OrderLine` constructor. When an input breaks several rules, the first failing check determines which error you see. Starting with checks that apply to the whole order avoids repeating them for every item.

### Review the menu type and the missing import

In an earlier rehearsal, Copilot suggested a different type for the menu parameter:

```python
def build_order(
    order_id: str,
    person: str,
    requests: list[tuple[str, int]],
    menu: list[OrderLine] | None = None,
) -> Order:
```

That type is wrong. The menu is the catalog of dishes that TeamLunch offers. Each `MenuItem` has `id`, `name`, `price_cents`, `dietary_tags` and `available`. An `OrderLine` is what `build_order` produces: one customer's quantity of one dish, with `item_id`, `quantity` and `unit_price_cents`. It has no availability flag and no `price_cents` field. Dismiss that suggestion with Escape and write the correct annotation:

```python
menu: list[MenuItem] | None = None,
```

Python does not enforce ordinary parameter annotations when a function is called. If you change only the annotation to `list[OrderLine]` and still pass `MenuItem` records, the demo code runs and all 80 tests can still pass. The annotation would nevertheless mislead readers and type checkers, which is why the signature needs a review even when the tests pass.

In the same earlier rehearsal, the import omitted `MenuItem`. Unlike the wrong type annotation, a missing import stops the module from loading on the course's Python version. To see it without losing your work, save a copy of a working file first. These commands assume your starter now contains the video's code shown above:

```bash
cp teamlunch/order_entry.py ../teamlunch-order-entry-backup.py
```

In VS Code, temporarily change the second import to:

```python
from teamlunch.menu import find_item, SAMPLE_MENU
```

Save the file and run:

```bash
python -m py_compile teamlunch/order_entry.py && echo order_entry.py compiles
python -c "import teamlunch.order_entry"
```

The first command succeeds because the file is still valid Python syntax. The second prints a traceback ending with:

```text
NameError: name 'MenuItem' is not defined
```

On Python 3.13, and on earlier versions unless a module postpones its annotations, Python evaluates the annotations in a `def` statement when it executes that statement. Loading a module executes its top-level statements, including the `def build_order` line. At that moment Python looks up `MenuItem` to build `list[MenuItem] | None`. Defining `MenuItem` in `teamlunch/menu.py` does not make the name available in `teamlunch/order_entry.py`, because each module has its own namespace. Without that import, `order_entry.py` has no definition of `MenuItem`, so loading the module fails before any test calls `build_order`. Pytest reports 15 failed and 65 passed for this version: the 15 order-building tests fail, while the 10 new menu tests and the 55 earlier tests still pass.

Restore the saved file:

```bash
cp ../teamlunch-order-entry-backup.py teamlunch/order_entry.py
rm ../teamlunch-order-entry-backup.py
python -c "import teamlunch.order_entry; print('order_entry imports')"
```

The first line restores your working file, the second removes the temporary copy, and the third confirms in a fresh interpreter that the module imports. In the recorded video, the suggested import already included `MenuItem`. Suggestions can differ from one run to the next, so read the imports as well as the function body.

### Rename `lines` with Next Edit Suggestions

The generated function originally stored its results in a local variable named `lines`. The video renames that variable to `order_lines` so that the local list is easier to distinguish from the `lines` field of `Order`. `Order` keeps its field name, because that field is part of the Lesson 9 data contract.

Before the rename, the three relevant lines were:

```python
    lines = []
...
        lines.append(OrderLine(item_id=item.id, quantity=quantity, unit_price_cents=item.price_cents))
...
    return Order(order_id=order_id, person=person, lines=lines)
```

After changing the first line to `order_lines = []`, a Next Edit Suggestions arrow appeared beside the `append` line. In the video, pressing Tab opened that suggestion, pressing Tab again accepted it, and another arrow then pointed to the return line. The result was:

```python
    order_lines = []
    ...
        order_lines.append(OrderLine(item_id=item.id, quantity=quantity, unit_price_cents=item.price_cents))
    ...
    return Order(order_id=order_id, person=person, lines=order_lines)
```

**How the renamed lines work:**

- `order_lines = []` binds the new local name to a fresh list.
- `order_lines.append(...)` adds each completed order line to that list. Without this update, calling the function would reach `lines.append(...)` and raise `NameError: name 'lines' is not defined`.
- `lines=order_lines` has two different names on either side of the equals sign. The left side, `lines=`, names the field that `Order` expects. The right side is the local variable whose value is passed to that field. Next Edit Suggestions changed only the right side.
- Renaming the keyword as well, to `order_lines=order_lines`, would raise `TypeError: Order.__init__() got an unexpected keyword argument 'order_lines'`.

The dots in these two excerpts stand for the unchanged lines between them; do not paste those excerpts over your file. Unlike a missing import used in an annotation, an incomplete rename inside a function body does not prevent the module from importing. The error appears only when the function runs and reaches the old name. Follow each suggestion, then check the full diff yourself.

### Boolean quantities

Consider this call with the video's code:

```python
build_order("TL-107", "Gbenga", [("jollof", True)])
```

In Python, `bool` is a subclass of `int`. `True` behaves like the integer 1 in numeric comparisons, and `False` behaves like 0. Look again at the video's local check:

```python
if not isinstance(quantity, int) or quantity < 1:
    raise ValueError(f"Invalid quantity for item {item_id}: {quantity}")
```

- **Line 1:** for `True`, `isinstance(quantity, int)` is `True`, so the first condition is false. `True < 1` is also false. Neither condition rejects the value, and execution continues to the menu lookup.
- **Line 2:** is skipped for `True`. `False` does raise this local error, because `False < 1` is true.

The item `jollof` exists and is available, so the video's code reaches the `OrderLine` constructor. `OrderLine.__post_init__` calls `_check_int`, whose condition is:

```python
if isinstance(value, bool) or not isinstance(value, int):
```

The first part catches both booleans explicitly. `OrderLine` therefore raises `ValueError: quantity must be an integer`, and no order is returned. The test for `True` passes because it only requires a `ValueError`, but it passes because of the later check, not because of the local one.

The distinction matters if this check is ever copied into another helper that does not construct an `OrderLine`: that helper would accept `True`. The downloadable solution checks booleans immediately, as shown in the next section.

### Reviewed solution

To use the downloadable solution in your starter, open the separate solution copy and compare its two files with yours:

```bash
diff -u teamlunch/menu.py ../teamlunch-lesson-10-solution/teamlunch/menu.py
diff -u teamlunch/order_entry.py ../teamlunch-lesson-10-solution/teamlunch/order_entry.py
```

`diff -u` prints the differences between your file and the solution file. Lines beginning with `-` are in your file, and lines beginning with `+` are in the solution. No output means the two files are identical. These commands do not change either file.

If you want to try the downloadable solution in your starter folder, copy its two changed files into that folder. This replaces your edits to those two files, so review the differences first:

```bash
cp ../teamlunch-lesson-10-solution/teamlunch/menu.py teamlunch/menu.py
cp ../teamlunch-lesson-10-solution/teamlunch/order_entry.py teamlunch/order_entry.py
```

Each command copies one reference file over the corresponding file in your practice project. The tests are already the same in both versions.

The downloadable `teamlunch/order_entry.py` is:

```python
"""Order entry for TeamLunch: turn item ids and quantities into a Lesson 9 Order."""
from teamlunch.contracts import Order, OrderLine
from teamlunch.menu import MenuItem, find_item


def build_order(
    order_id: str,
    person: str,
    requests: list[tuple[str, int]],
    menu: list[MenuItem] | None = None,
) -> Order:
    """Build an Order from (item_id, quantity) requests.

    Each line takes its unit_price_cents from the menu, so money stays in integer cents.
    Raises ValueError for an unknown item, a sold-out item, a quantity that is not an
    integer >= 1, an empty request list, or a blank order_id or person.
    """
    if not requests:
        raise ValueError("requests must contain at least one item")
    lines = []
    for item_id, quantity in requests:
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 1:
            raise ValueError(f"quantity must be an integer >= 1: {item_id}")
        item = find_item(item_id, menu)
        if item is None:
            raise ValueError(f"Unknown menu item: {item_id}")
        if not item.available:
            raise ValueError(f"Menu item is sold out: {item.name}")
        lines.append(OrderLine(item_id=item.id, quantity=quantity, unit_price_cents=item.price_cents))
    return Order(order_id=order_id, person=person, lines=tuple(lines))
```

**How it actually works, numbering from this snippet:**

- **Line 1:** a short module docstring replaces the long specification; the function has its own docstring.
- **Lines 2–3:** import the two contract classes and `MenuItem` and `find_item`. `SAMPLE_MENU` is not imported here, because this version forwards `menu` to `find_item` and lets the existing lookup choose the default.
- **Lines 6–11:** define the same parameters as the video, split across several lines. Parentheses allow Python to split a function signature this way. The menu is correctly annotated as `list[MenuItem] | None`, and it defaults to `None`.
- **Lines 12–17:** document where prices come from and which inputs raise `ValueError`.
- **Lines 18–19:** first reject an empty request list. This is the only check that applies to the whole order before the loop.
- **Line 20:** create a new local list named `lines`. The downloadable solution keeps this name; the video renames its equivalent variable to `order_lines`.
- **Line 21:** unpack each request, preserving the caller's order.
- **Lines 22–23:** reject invalid quantities. `isinstance(quantity, bool)` comes first, so `True` and `False` fail here immediately, before any menu lookup. If the value is not a boolean, `not isinstance(quantity, int)` rejects other non-integers. Only an actual integer proceeds to `quantity < 1`, which rejects zero and negative numbers. The f-string includes the item identifier in the error message.
- **Line 24:** pass the item identifier and the caller's `menu` to `find_item`, which passes both to `get_item_by_id`.
- **Lines 25–26:** reject an unknown item before accessing any of its attributes.
- **Lines 27–28:** reject a sold-out item. The message uses the dish's readable name.
- **Line 29:** create a validated `OrderLine` with the menu price and append it.
- **Line 30:** construct the final `Order`. It converts `lines` to a tuple. At this point `Order.__post_init__` validates `order_id` and `person`, rejecting blank or whitespace-only values. If those names are invalid, the exception stops the function, and the caller does not receive the order.

### Video code compared with the downloadable solution

| Situation | Code shown in the video | Downloadable solution |
| --- | --- | --- |
| Complete test suite | 80 passed | 80 passed |
| Quantity `True` for an available item | Passes the local check; `OrderLine` raises `ValueError: quantity must be an integer` | Rejected immediately: `ValueError: quantity must be an integer >= 1: jollof` |
| Quantity `True` for an unknown item | Passes the local check, then reports the unknown item | Reports the invalid quantity before looking up the item |
| Quantity `False` | Rejected by the local check | Rejected by the local check |
| Blank order identifier or person | Checked before the request list and the loop | Checked by `Order` after all lines are built |
| Order identifier that is not a string | Calling `.strip()` can raise `AttributeError`; for example `None` does | `Order` raises `ValueError`, provided the earlier checks succeed |
| Local list name | Renamed from `lines` to `order_lines` | Remains `lines` |

Run this in either completed version to inspect several invalid orders in a fresh interpreter:

```bash
python - <<'PY'
from teamlunch.order_entry import build_order

cases = [
    ("TL-101", "Ada", [("jollof", 2), ("suya", 1)]),
    ("TL-107", "Gbenga", [("jollof", True)]),
    ("TL-107", "Gbenga", [("pizza", True)]),
    ("TL-106", "Femi", [("jollof", 1), ("salad", 1)]),
    ("", "Ada", [("jollof", 1)]),
]
for order_id, person, requests in cases:
    try:
        order = build_order(order_id, person, requests)
        print(order.total_cents())
    except ValueError as exc:
        print("ValueError:", exc)
PY
```

**How it actually works, numbering from this command:**

- **Lines 1–2:** start a fresh Python interpreter and import `build_order`.
- **Lines 4–10:** prepare one valid order and four invalid ones. The valid order is two Jollof Rice dishes at 1350 cents and one Suya Beef Bowl at 1450 cents.
- **Lines 11–14:** unpack each case, try to build the order, and print its total if it succeeds. The valid order prints `4150`, which is `2 * 1350 + 1450`.
- **Lines 15–16:** catch the expected `ValueError` and print its message, so one invalid case does not stop the remaining cases.
- **Line 17:** ends the input to Python.

The video's version prints:

```text
4150
ValueError: quantity must be an integer
ValueError: Unknown item id: pizza
ValueError: Sold-out item: salad
ValueError: Blank order_id
```

The downloadable solution prints:

```text
4150
ValueError: quantity must be an integer >= 1: jollof
ValueError: quantity must be an integer >= 1: pizza
ValueError: Menu item is sold out: Lentil & Avocado Salad
ValueError: order_id must be a non-empty string
```

### Tests

The starter already includes `tests/test_menu_order_entry.py`. These are representative tests:

```python
def test_list_menu_returns_a_new_list():
    from teamlunch.menu import list_menu
    result = list_menu()
    assert result is not SAMPLE_MENU
    result.clear()
    assert len(SAMPLE_MENU) == 5


def test_list_menu_filters_by_dietary_tag():
    from teamlunch.menu import list_menu
    assert [i.id for i in list_menu("vegan", menu=MENU)] == ["shawarma", "salad"]
    assert [i.id for i in list_menu("gf", menu=MENU)] == ["jollof", "suya", "salad"]


def test_list_menu_tag_match_ignores_case():
    from teamlunch.menu import list_menu
    assert [i.id for i in list_menu("VEGAN", menu=MENU)] == ["shawarma", "salad"]


def test_list_menu_unknown_tag_returns_empty_list():
    from teamlunch.menu import list_menu
    assert list_menu("dessert", menu=MENU) == []
```

**How it actually works, numbering from this snippet:**

- **Lines 1–6:** store the result of `list_menu()`, check with `is not` that it is a different object from `SAMPLE_MENU`, clear it, and check that the original menu still has five items. Comparing only with `==` would not detect a function that returned the original list.
- **Lines 9–12:** check that `"vegan"` and `"gf"` return the expected identifiers in menu order. `MENU` is a separate list defined near the top of the test file, containing the same five dishes.
- **Lines 15–17:** use uppercase `VEGAN` and expect the same two items as lowercase `vegan`.
- **Lines 20–22:** check that an unknown tag, `dessert`, returns an empty list.

The following test checks invalid quantities:

```python
@pytest.mark.parametrize("bad_qty", [0, -2, 1.5, "2", True])
def test_build_order_rejects_invalid_quantity(bad_qty):
    from teamlunch.order_entry import build_order
    with pytest.raises(ValueError):
        build_order("TL-107", "Gbenga", [("jollof", bad_qty)], menu=MENU)
```

- **Line 1:** runs the test five times: with zero, a negative integer, a float, a string and a boolean.
- **Lines 2–3:** define the test and import `build_order` when the test runs. Importing inside the test lets the starter's existing tests still run even though the new functions are missing.
- **Lines 4–5:** pass only if building the order raises `ValueError`. If the order were created, or a different exception occurred, the test would fail.

### Run tests, review and commit

Save both files, then run these commands in your `teamlunch-lesson-10` practice folder, with its virtual environment active:

```bash
python -m pytest -q tests/test_menu_order_entry.py
python -m pytest -q
git --no-pager diff
```

**How these commands work:**

- **Line 1:** runs only the 25 new tests. Expect **25 passed**.
- **Line 2:** runs the complete suite. Expect **80 passed**: 25 new tests and the 55 earlier tests. Running the whole suite confirms that adding the new functions did not break contracts, billing, formatting or settlement.
- **Line 3:** shows the changes since the starting commit. `--no-pager` prints the diff directly in the terminal. Check that only `teamlunch/menu.py` and `teamlunch/order_entry.py` changed, that every name used in an annotation is imported, and that any renamed variable was updated consistently. In the video, this diff includes the rename to `order_lines`.

If the tests and the diff are correct, commit:

```bash
git add -A && git commit -m 'Add menu listing and order entry with Copilot suggestions'
git log -n 2 --oneline
git status
```

- **Line 1:** stages the changes and, only if staging succeeds, saves them with the same commit message used in the video. The virtual environment and caches remain excluded by `.gitignore`.
- **Line 2:** displays the two latest commits: this one and `Start Lesson 10`.
- **Line 3:** confirms that there are no uncommitted changes.

When you finish working in this terminal, leave the virtual environment:

```bash
deactivate
```

## Lesson 11. Copilot Chat Basics: Ask, Explain and Inline Chat

In Stage 3 we move from writing code with inline suggestions to understanding unfamiliar code with **Copilot Chat**. This lesson uses the TeamLunch codebase from the end of Lesson 10 (no new starter files; practice continues in the Stage 3 finale).

### Set up the lesson

**Lesson files:** [lesson-11-copilot-chat-basics-ask-explain-and-inline-chat](rebuild-2027/stage-03/lesson-11-copilot-chat-basics-ask-explain-and-inline-chat/README.md)

From the course repository root:

```bash
cp -R rebuild-2027/stage-03/lesson-11-*/teamlunch ../teamlunch-lesson-11
cd ../teamlunch-lesson-11
git init -b main
git add -A
git commit -m "Start Lesson 11"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
code . teamlunch/settlement.py teamlunch/menu.py
```

**How these commands work:**

- **Lines 1–2:** copy the Lesson 11 TeamLunch code into a separate folder beside the course repository and move into it.
- **Lines 3–5:** create a Git repository and commit the unchanged code. This gives you a starting point against which `git diff` and `git status` can show any changes.
- **Lines 6–8:** create and activate a virtual environment for this practice project, then install `pytest>=8.0`. The included `.gitignore` excludes `.venv` and cache files. If you open a new terminal, return to this folder and activate the environment again.
- **Line 9:** runs all tests. Expect **80 passed**, the same result as the Lesson 10 solution.
- **Line 10:** opens the project in VS Code together with the two files you will explore.
### 1. Open Copilot Chat in Ask mode (`teamlunch/settlement.py`)

1. Open `teamlunch/settlement.py` in VS Code.
2. Open the Copilot Chat sidebar (`Ctrl+Alt+I` on Windows/Linux, `Ctrl+Cmd+I` on macOS) and confirm `settlement.py` is attached as context.
3. Click the mode selector at the bottom of the Chat input box and switch from **Agent** to **Ask**. **Why:** Agent mode can modify files and run terminal commands; Ask mode answers your questions without directly editing your files while you are exploring.

Send this focused `/explain` prompt:

```text
/explain how split_by_weights avoids floating-point rounding drift and breaks remainder ties
```

**Why this prompt works:** Instead of typing `explain this`, it names the exact function (`split_by_weights`) and the two invariants that matter for money math (no float rounding drift, deterministic tie-breaking).

**Line-by-line check** against `teamlunch/settlement.py` (lines 29–37):

```python
weight_sum = sum(weights)
raw = [total_cents * w for w in weights]
shares = [x // weight_sum for x in raw]
remainders = [x % weight_sum for x in raw]
leftover = total_cents - sum(shares)
order = sorted(range(len(weights)), key=lambda i: (-remainders[i], i))
for i in order[:leftover]:
    shares[i] += 1
return shares
```

- **Line 29:** adds the weights to get the total weight, `weight_sum`.
- **Lines 30–32:** compute each share's numerator (`total_cents * w`), integer floor share (`// weight_sum`), and exact integer remainder (`% weight_sum`). With the expected integer inputs, no floating-point numbers are created, so there is no floating-point rounding drift.
- **Line 33:** computes how many leftover cents remain after floor division.
- **Line 34:** sorts the integer indices `0..len(weights)-1` using the tuple key `(-remainders[i], i)` — larger remainders first, ties broken by smaller index. In the recorded Ask-mode answer, Chat quoted this key exactly as `key=lambda i: (-remainders[i], i)`. Still compare Chat code with the file: line 34 sorts the integer indices, not the share values, and Chat can paraphrase syntax in other answers.
- **Lines 35–37:** add `1` cent to the first `leftover` indices in `order` and return `shares`.

### 2. Ask a follow-up trace and validation audit

In the same Ask-mode thread, ask:

```text
Trace split_by_weights(100, [1, 2, 3]) line by line, and check if bool or float inputs slip past the validation.
```

**What to verify in Chat's answer:**

- **Trace:** `weight_sum = 6`, `raw = [100, 200, 300]`, `shares = [16, 33, 50]`, `remainders = [4, 2, 0]`, `leftover = 1`, `order = [0, 1, 2]`, final result `[17, 33, 50]` (sums to `100`).
- **Validation gaps:** Python type hints are not enforced at runtime. `True` behaves like `1` (passes as `total_cents` or a weight); `False` behaves like `0` (passes as `total_cents = 0`, rejected as a weight because `0 <= 0`). `100.5` passes the validation on lines 23–28, making `leftover` a `float`, so `order[:leftover]` raises `TypeError` instead of the documented `ValueError`.

### 3. Use Inline Chat (`Ctrl+I`) on a tricky comprehension (`teamlunch/menu.py`)

1. Open `teamlunch/menu.py` and select line 42 inside `list_menu`:

```python
return [item for item in items if any(tag.lower() == wanted for tag in item.dietary_tags)]
```

2. Press `Ctrl+I` (`Cmd+I` on macOS) to open **Inline Chat** right inside the editor, and ask:

```text
/explain this comprehension step by step and what happens when dietary_tags is empty
```

**How line 42 works:**

- The outer list comprehension iterates through `items` in original menu order.
- For each `item`, `any(...)` consumes an inner generator expression that lowercases each `tag` in `item.dietary_tags` and compares it with `wanted` (already lowercased once on line 41).
- Because it is a generator expression inside `any(...)`, it short-circuits on the first matching tag.
- When `item.dietary_tags` is empty `()`, the generator yields nothing, so `any(...)` immediately returns `False` without error and excludes the item.
- Check the surrounding lines yourself: line 39 handles `category is None` by returning `list(items)`, and line 42 never filters out sold-out dishes.
- Press `Escape` to dismiss Inline Chat with zero edits.

### 4. Verify every claim in the terminal

Run these commands one at a time inside your `teamlunch-lesson-11` practice folder, with its virtual environment active. The fourth command is expected to fail.

```bash
python -c "from teamlunch.settlement import split_by_weights; print(split_by_weights(100, [1, 2, 3]))"
python -c "from teamlunch.settlement import split_by_weights; print(split_by_weights(True, [True, True]))"
python -c "from teamlunch.settlement import split_by_weights; print(split_by_weights(False, [1, 2]))"
python -c "from teamlunch.settlement import split_by_weights; split_by_weights(100.5, [1, 2, 3])"
python -c "from teamlunch.menu import MenuItem, list_menu; print(list_menu('vegan', [MenuItem('soup', 'Soup', 900)]))"
python -m pytest -q
git status
```

**How these commands verify the lesson:**

- **Line 1:** prints `[17, 33, 50]`, confirming Copilot's step-by-step arithmetic.
- **Lines 2–3:** print `[1, 0]` and `[0, 0]`, proving booleans slip past lines 23–28.
- **Line 4:** raises `TypeError: slice indices must be integers or None or have an __index__ method` on line 35, proving Copilot's float diagnosis.
- **Line 5:** prints `[]`, proving an empty `dietary_tags` tuple never crashes `list_menu`.
- **Line 6:** runs the complete test suite. Expect **80 passed**.
- **Line 7:** checks for uncommitted changes. After the setup above, expect a clean working tree because Ask mode and Inline Chat `/explain` made no file edits.

When you finish working in this terminal, leave the virtual environment:

```bash
deactivate
```

## Lesson 12. Giving Copilot the Right Context: Files, Selections, #codebase and Mentions

In Lesson 12 we control **what Copilot Chat sees** before pressing Enter. We continue directly on the **TeamLunch** codebase from Lesson 11 (80 passing tests, zero file edits required because every experiment runs in read-only **Ask mode**).

### 1. Copy TeamLunch into a clean practice folder and activate the environment

Run these commands from the root of your `eca-ai-assisted-python-github-copilot` checkout:

```bash
cp -r \
  rebuild-2027/stage-03/lesson-12-giving-copilot-the-right-context-files-selections-codebase-and-mentions/teamlunch \
  ../teamlunch-lesson-12
cd ../teamlunch-lesson-12
git init -b main
git add -A
git commit -m "Start Lesson 12"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**How these commands work:**

- **Lines 1–2:** copy the Lesson 12 TeamLunch folder beside your course repo and move into it so practice stays isolated.
- **Lines 3–5:** initialize a local Git repository and commit the clean baseline so `git status` proves Ask-mode exploration changed zero files.
- **Lines 6–8:** create and activate a Python virtual environment and install `pytest>=8.0`. (On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.)

### 2. Compare the exact same question with wrong context vs targeted context

1. Open `teamlunch/formatter.py` in VS Code and confirm the Chat sidebar is in **Ask mode**. Notice the active editor context chip above the Chat input box reads `formatter.py`.
2. Without changing files or attaching the order modules, ask:

```text
How does this code calculate order totals, and does it support
quantities or check sold-out items?
```

**What to observe:**

- Copilot starts from the stale active file. It traces the total from the formatter, reads seven files, and finishes 5 steps in 15 seconds. The recovered answer is mostly correct, but one bullet says `formatter.py merely displays sold out; it does not calculate totals or prevent ordering.` That detour is the cost of stale context.

3. Now open `teamlunch/orders.py` (`Ctrl+P`), highlight lines **12–22** (`calculate_order_total`), and confirm the active chip switches live to `orders.py:12-22`.
4. Start a fresh Chat session (`+` New Chat), type `#contracts` and press `Tab` to lock in the `contracts.py` chip, type `#order_entry` and press `Tab` to lock in the `order_entry.py` chip, and ask the exact same question:

```text
#contracts.py #order_entry.py How does TeamLunch calculate an order
total, and does it support item quantities or check sold-out items?
```

**What to observe line by line:**

- Copilot finishes 5 steps in 16 seconds, so the step count does not drop, but the answer stays on the attached order code and does not detour into formatting. It opens with `TeamLunch has two order models`:
  - **Legacy path (`orders.py:12–22`, `calculate_order_total`):** loops through `order.item_ids`, raises `ValueError` for unknown or sold-out items (lines 18 and 20), adds `item.price_cents` (line 21), and has no explicit quantity field.
  - **Modern contract (`contracts.py:82–85`, `Order.total_cents` + `order_entry.py`, `build_order`):** sums `line.quantity * line.unit_price_cents` across `OrderLine` values with integer quantities `>= 1` and explicit boolean rejection.
  - **Honest comparison:** the stale-context answer also recovered both order models, and it also noted that constructing `Order` directly does not check availability. What the attached files change is focus: each sentence is about the order code, so you can check it against the lines in front of you.

### 3. Tighten selection chips, inspect the `+` Add Context menu, and audit both `Order` models

1. Open `teamlunch/contracts.py` and highlight lines **82–85** (`Order.total_cents`) so the live chip reads `contracts.py:82-85`.
2. Click the `+` (**Add Context**) button at the bottom-left of the Chat input box to inspect the real 2027 VS Code attachment picker: `Files...`, `Files & Folders...`, `Sessions...`, `Issue...`, and `Pull Request...`. The live probe did not attach a file by dragging it from the Explorer into Chat, so use `#` + `Tab` or this menu.
3. Press `Escape`, start a fresh Chat, attach `#orders` (`Tab`) and `#order_entry` (`Tab`), and ask:

```text
#orders.py #order_entry.py Compare contracts.Order and orders.Order
on quantity validation, boolean rejection, and sold-out checks.
```

**Verify every claim against the source lines:**

- **Quantity validation:** `contracts.py` lines 73–80 verify non-empty `lines` of `OrderLine` instances; `OrderLine.__post_init__` enforces `quantity >= 1`. `orders.Order` has no quantity field.
- **Boolean rejection:** `contracts.py` line 26 (`_check_int`) explicitly rejects `isinstance(value, bool)` before checking `int`, called on lines 42 and 45. `orders.Order` performs no construction-time type checks.
- **Sold-out checks:** `contracts.Order` has no menu dependency; `calculate_order_total` checks `item.available` for `orders.Order`, while `build_order` checks `item.available` before constructing `contracts.Order`.

### 4. Use `#codebase` for whole-repository discovery (and the 2027 mentions reality check)

1. Open `teamlunch/menu.py` (a file with **no** order-total or tip calculations).
2. Start a fresh Chat in **Ask mode** and type:

```text
#codebase Where are totals and tips calculated across this project?
List every file, function, and line number.
```

**What to observe:**

- Typing `#codebase` highlights it in blue and adds a `codebase` chip next to `menu.py`.
- Copilot says it found three calculation paths: order totals, tip-inclusive bill splitting, and weighted remainder distribution. Under Order totals it lists:
  1. `contracts.py` — `Order.total_cents`, at line 84, summing quantity times unit price
  2. `orders.py` — `calculate_order_total`, which initializes the total at line 14, adds one price at line 21, and returns it at line 22
  3. `orders.py` — `summarize_orders`, which at line 27 calls `calculate_order_total` for every order
- Under Tips it lists `billing.py` — `split_with_tip`, and says the only tip calculation is at line 23 (`tip_cents = (total_cents * tip_percent + 50) // 100`; line 24 passes `total_cents + tip_cents` to `split_bill_even`). Further down it also lists `split_bill_even` and `settlement.py` `split_by_weights`.
- **2027 Mentions reality check:** older guides tell you to type `@workspace`, which has been replaced by `#codebase` in current VS Code. The `@vscode` participant remains available in VS Code's Local chat harness for editor settings, commands, and shortcuts.

### 5. Verify every claim in the terminal

Run these commands one at a time inside `../teamlunch-lesson-12` with `.venv` active. The second and fourth commands are expected to raise `ValueError`.

```bash
python -c "from teamlunch.menu import SAMPLE_MENU; \
from teamlunch.orders import Order, calculate_order_total; \
print(calculate_order_total(Order('Ada', ('jollof', 'jollof')), SAMPLE_MENU))"
python -c "from teamlunch.menu import SAMPLE_MENU; \
from teamlunch.orders import Order, calculate_order_total; \
calculate_order_total(Order('Ada', ('salad',)), SAMPLE_MENU)"
python -c "from teamlunch.menu import SAMPLE_MENU; \
from teamlunch.order_entry import build_order; \
o = build_order('ord-101', 'Ada', [('jollof', 2), ('suya', 1)], SAMPLE_MENU); \
print(o.total_cents())"
python -c "from teamlunch.menu import SAMPLE_MENU; \
from teamlunch.order_entry import build_order; \
build_order('ord-102', 'Ada', [('salad', 1)], SAMPLE_MENU)"
python -c "from teamlunch.contracts import Order, OrderLine; \
print(Order('ord-103', 'Ada', (OrderLine('salad', 2, 1200),)).total_cents())"
python -c "from teamlunch.billing import split_with_tip; \
shares = split_with_tip(4150, 3, 15); print(shares, sum(shares))"
python -m pytest -q
git status
```

**How these commands verify the lesson:**

- **Line 1:** prints `2700`, proving legacy `orders.Order` only expresses 2 portions by repeating `'jollof'`.
- **Line 2:** raises `ValueError: Menu item is sold out: Lentil & Avocado Salad`, proving `calculate_order_total` enforces availability.
- **Line 3:** prints `4150` (`2 * 1350 + 1 * 1450`), confirming `build_order` and `Order.total_cents()`.
- **Line 4:** raises `ValueError: Menu item is sold out: Lentil & Avocado Salad`, proving `build_order` rejects sold-out items before building the contract.
- **Line 5:** prints `2400` with no error, proving Copilot's nuance that constructing `contracts.Order` directly bypasses menu availability checks.
- **Line 6:** prints `[1591, 1591, 1591] 4773`, confirming `billing.split_with_tip` rounds 15% of 4150 to 623 cents and splits 4773 evenly across 3 people.
- **Lines 7–8:** confirm all **80 tests pass** and the working tree is completely clean.

When you finish working in this terminal, leave the virtual environment:

```bash
deactivate
```
## Lesson 13. Prompting with Goal, Context, Constraints and Expected Output

In Lesson 13, you pair Lesson 12's context discipline with the four-part prompt formula (**Goal**, **Context**, **Constraints**, **Expected Output**) to implement and test a real TeamLunch discount rule in `teamlunch/billing.py`.

### 1. Copy the Lesson 13 lab and activate your virtual environment

Start from the Lesson 12 TeamLunch state (or copy Lesson 13's finished reference folder to compare):

```bash
cp -R rebuild-2027/stage-03/lesson-12-*/teamlunch ../teamlunch-lesson-13
cd ../teamlunch-lesson-13
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
git init -b main
git add -A
git commit -m "Start Lesson 13"
python -m pytest -q
code .
```

**How these commands work:**

- **Lines 1–2:** copy the Lesson 12 TeamLunch project into a standalone `../teamlunch-lesson-13` practice folder and move into it.
- **Lines 3–5:** create and activate a local virtual environment and install `pytest` from `requirements.txt`. On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.
- **Lines 6–8:** initialize a clean Git baseline so `git diff --stat` at the end shows only your Lesson 13 edits.
- **Lines 9–10:** confirm the 80 baseline tests pass and open the project in VS Code.

### 2. Weak prompt vs structured 4-part prompt in Copilot Chat (Ask mode)

Open `teamlunch/billing.py` and switch Copilot Chat to **Ask** mode (strictly read-only).

First, send a **weak one-line prompt**:

```text
Write a Python function for a team discount in billing.py
```

**What to observe:**

- Even with `billing.py` attached as the active editor chip, Copilot inspects the repository, sees no existing team-discount specification or stub, and pauses with a 3-step clarification card asking for the function name and discount rules so it does not guess hidden behavior.

Now start a fresh Chat (`+`) and rewrite that exact request using **Goal, Context, Constraints, and Expected Output**:

```text
Goal: Write apply_team_discount(subtotal_cents: int, num_people: int,
  discount_percent: int = 10, min_people: int = 5) -> int for
  teamlunch/billing.py returning the discounted subtotal in integer cents.
Context: Match the style, docstrings, and half-up cent rounding in
  split_with_tip inside billing.py.
Constraints: Integer cents only, no floats, no imports; raise ValueError
  if subtotal_cents < 0, num_people <= 0, min_people <= 0, or
  discount_percent < 0 or discount_percent > 100; if num_people <
  min_people return subtotal_cents unchanged; otherwise compute
  discount_cents = (subtotal_cents * discount_percent + 50) // 100 and
  return subtotal_cents - discount_cents.
Expected Output: Return only the Python function ready to paste into
  billing.py and a 4-row edge-case table of inputs and exact outputs.
```

**How this structured prompt works:**

- **Goal** locks down the exact function name, parameter types, defaults, and return meaning.
- **Context** anchors Copilot to the existing `split_with_tip` pattern in `teamlunch/billing.py`.
- **Constraints** eliminate every financial rounding and validation ambiguity upfront (pure integer cents, half-up rounding via `+ 50 // 100`, and `ValueError` guards on invalid inputs).
- **Expected Output** produces paste-ready Python code plus a compact 4-row edge-case table with zero fluff.

Append the verified function to `teamlunch/billing.py`:

```python
# Apply a team discount when num_people >= min_people (half-up cents).
# Raise ValueError for negative subtotal, non-positive people/min,
# or discount_percent outside 0..100.
def apply_team_discount(
    subtotal_cents: int,
    num_people: int,
    discount_percent: int = 10,
    min_people: int = 5,
) -> int:
    """Apply a team discount to an integer-cent subtotal."""
    if subtotal_cents < 0:
        raise ValueError("subtotal_cents must be non-negative")
    if num_people <= 0:
        raise ValueError("num_people must be at least 1")
    if min_people <= 0:
        raise ValueError("min_people must be at least 1")
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("discount_percent must be between 0 and 100")
    if num_people < min_people:
        return subtotal_cents
    discount_cents = (subtotal_cents * discount_percent + 50) // 100
    return subtotal_cents - discount_cents
```

### 3. Generate targeted pytest unit tests with the same 4-part formula

Open `tests/test_billing.py`, start a fresh Chat, type `#billing` and press `Tab` to attach `teamlunch/billing.py`, and send:

```text
#billing Goal: Write pytest unit tests for apply_team_discount to append
  to tests/test_billing.py.
Context: Match the style and pytest.raises(ValueError, match=...)
  conventions in test_billing.py.
Constraints: Cover qualifying 5-person order, below-threshold 4-person
  order, half-up rounding on 4155 cents at 10% (-> 3739) and 5 cents at
  10% (-> 4), 0% and 100% discounts, all four ValueError validation
  branches, and composing apply_team_discount with split_with_tip. No
  fixtures or external imports.
Expected Output: Return only the updated import line and paste-ready
  test functions.
```

### 4. Run a constrained 3-gap edge-case audit

After pasting the 6 generated test functions into `tests/test_billing.py`, start a fresh Chat, attach `#billing`, and run an audit prompt that forbids speculative rewrites:

```text
#billing Goal: Audit apply_team_discount in billing.py and its tests in
  test_billing.py for untested edge cases.
Context: Only inspect billing.py and test_billing.py.
Constraints: Report at most 3 real gaps in the current code or tests;
  do not rewrite the function.
Expected Output: A numbered list of up to 3 gaps with one short pytest
  assertion for each.
```

**What to observe:**

- Copilot reports two concrete test gaps—custom `min_people` threshold (`assert apply_team_discount(1000, 3, min_people=3) == 900`) and rounding below half a cent (`assert apply_team_discount(104, 5, discount_percent=10) == 94`)—and confirms no clear correctness defect in `apply_team_discount`.
- Add those edge cases plus a zero-cent subtotal check (`assert apply_team_discount(0, 5) == 0`) to `tests/test_billing.py`.

### 5. Verify every discount boundary live in Python and pytest

Run these commands inside `../teamlunch-lesson-13` with `.venv` active:

```bash
python -m pytest -v tests/test_billing.py
python -c "from teamlunch.billing import apply_team_discount; \
print('5 people (10%):', apply_team_discount(4155, 5))"
python -c "from teamlunch.billing import apply_team_discount; \
print('4 people (unchanged):', apply_team_discount(4155, 4))"
python -c "from teamlunch.billing import apply_team_discount; \
print('5c->', apply_team_discount(5, 5), \
'4c->', apply_team_discount(4, 5), '0c->', apply_team_discount(0, 5))"
python -c "from teamlunch.billing import apply_team_discount, \
split_with_tip; d = apply_team_discount(4155, 5); \
s = split_with_tip(d, 5, 10); \
print('discounted:', d, 'shares:', s, 'sum:', sum(s))"
python -m pytest -q
git diff --stat
```

**How these commands verify the lesson:**

- **Line 1:** runs all 12 tests in `tests/test_billing.py` verbosely (5 original + 7 new).
- **Line 2:** prints `5 people (10%): 3739` because `(4155 * 10 + 50) // 100 = 416` and `4155 - 416 = 3739`.
- **Line 3:** prints `4 people (unchanged): 4155`, proving below-threshold orders are untouched.
- **Line 4:** prints `5c-> 4 4c-> 4 0c-> 0`, proving exact half-up vs below-half-cent rounding and zero-cent boundary handling.
- **Line 5:** prints `discounted: 3739 shares: [823, 823, 823, 822, 822] sum: 4113`, verifying composition with `split_with_tip`.
- **Lines 6–7:** confirm all **87 tests pass** and only `teamlunch/billing.py` and `tests/test_billing.py` were modified.

When you finish working in this terminal, leave the virtual environment:

```bash
deactivate
```

---

## Lesson 14. Exploring an Unfamiliar Codebase and Onboarding with Chat

**Goal:** Use Copilot Chat in **Ask** mode with `#codebase` to map an unfamiliar Python repository, find its real entry points, trace an order end to end, uncover competing models and gotchas, and verify every single claim live in the editor and terminal.

### 1. Prepare your working copy of TeamLunch (Lesson 14)

```bash
cd /path/to/eca-ai-assisted-python-github-copilot
cp -r rebuild-2027/stage-03/\
  lesson-14-exploring-an-unfamiliar-codebase-and-onboarding-with-chat/\
  teamlunch ../teamlunch-lesson-14
cd ../teamlunch-lesson-14
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
code .
```

**How this works line by line:**

- **Lines 1–3:** copies Lesson 14's TeamLunch workspace (8 package modules, 7 test files, 87 passing tests) into a clean sibling folder so you can explore freely without modifying your course repo clone.
- **Lines 4–7:** creates and activates an isolated virtual environment, installs `pytest`, and opens the folder in VS Code.

### 2. Prompt 1 — Map modules, tests, and what is NOT built yet (`#codebase`)

Open `README.md` in the editor, switch Copilot Chat to **Ask** mode (read-only), and run:

```text
#codebase Give me an onboarding map of this repository: list every Python
module in teamlunch/ with its responsibility, list the test files, and
tell me truthfully whether this project has an HTTP API, CLI entry point,
or database/storage layer yet.
```

**What to observe and verify:**

- Copilot catalogs all 8 files in `teamlunch/` (`__init__.py`, `menu.py`, `contracts.py`, `order_entry.py`, `orders.py`, `billing.py`, `settlement.py`, `formatter.py`) and all 7 test files in `tests/`.
- Under **Interface and storage status**, Copilot states truthfully: **no HTTP API**, **no CLI entry point**, and **no database/file storage layer**—everything lives in memory as Python dataclasses and the `SAMPLE_MENU` list in `teamlunch/menu.py` (open `menu.py` line 14 to confirm).

### 3. Prompt 2 — Find entry points and trace an order end to end

Open `teamlunch/order_entry.py`, start a fresh **Ask**-mode Chat, and run:

```text
#codebase Trace a TeamLunch order end to end from the main entry function
in order_entry.py through menu lookup, contract validation,
billing/discount/splitting, and formatting. Name the exact functions,
modules, and where data is stored.
```

**What to observe and verify:**

- Copilot flags that there is **no single orchestrator**—the caller composes separate helpers: `order_entry.build_order()` -> `menu.find_item()` (delegating to `get_item_by_id()`) -> `contracts.OrderLine` & `contracts.Order.total_cents()` -> `billing.apply_team_discount()` / `billing.split_with_tip()` (or `settlement.split_by_weights()`) -> `formatter.format_price()`.
- Open `teamlunch/contracts.py` and `teamlunch/billing.py` to confirm every function name and signature.

### 4. Prompt 3 — Uncover onboarding gotchas (two `Order` classes)

Open `teamlunch/orders.py`, start a fresh **Ask**-mode Chat, and run:

```text
#codebase Why does this codebase have two Order classes (in orders.py and
contracts.py)? Compare their fields, which functions use each one, and
point out any gotchas a new developer should verify before adding a new
feature.
```

**Four critical gotchas to note before editing code:**

- **Same class name, different constructors:** `orders.Order(person, item_ids)` is the simpler legacy model; `contracts.Order(order_id, person, lines)` is the Lesson 9 validated data contract.
- **Different pricing semantics:** `orders.calculate_order_total()` looks up live menu prices and availability at calculation time, whereas `contracts.Order.total_cents()` sums snapshotted line prices.
- **Deserialization boundary:** `contracts.Order.from_dict()` validates types and nonblank fields but does **not** check whether an `item_id` exists or is available in the menu (`build_order()` performs those menu checks).
- **Silent overwrite risk:** `orders.summarize_orders()` returns `{order.person: total}`, so two orders for the same person overwrite rather than accumulate.

### 5. Verify every claim live in the terminal

Run these commands inside `../teamlunch-lesson-14` with `.venv` active:

```bash
ls -1 teamlunch/ tests/
grep -rn '^def \|^class ' teamlunch/
python -m pytest -q
python -c "from teamlunch.order_entry import build_order; \
from teamlunch.billing import apply_team_discount, split_with_tip; \
from teamlunch.formatter import format_price; \
o = build_order('ORD-101', 'Ada', [('jollof', 3), ('shawarma', 2)]); \
sub = o.total_cents(); disc = apply_team_discount(sub, 5); \
shares = split_with_tip(disc, 5, 10); \
print('Order:', o.order_id, 'lines:', len(o.lines)); \
print('Subtotal:', format_price(sub), '-> Discounted:', \
format_price(disc), '-> Shares:', [format_price(s) for s in shares])"
python -c "from teamlunch.orders import Order as SimpleOrder, \
summarize_orders; from teamlunch.menu import SAMPLE_MENU; \
res = summarize_orders([SimpleOrder('Ada', ('jollof',)), \
SimpleOrder('Ada', ('shawarma',))], SAMPLE_MENU); \
print('summarize_orders duplicate person:', res)"
python -m pytest -v --tb=short | tail -n 12
```

**How these commands verify the lesson:**

- **Lines 1–2:** confirm the exact 8 package files, 7 test files, and every top-level class/function (`OrderLine` line 34, `Order` line 66 in `contracts.py`, `build_order` line 6 in `order_entry.py`).
- **Line 3:** runs the full suite and prints **87 passed** (proving `README.md`'s "55 tests" claim was stale by 32 tests).
- **Lines 4–12:** trace order `ORD-101` end to end in memory: `Subtotal: $62.50 -> Discounted: $56.25 -> Shares: ['$12.38', '$12.38', '$12.38', '$12.37', '$12.37']`.
- **Lines 13–17:** prove the `summarize_orders` overwrite gotcha live—printing `{'Ada': 1100}` instead of accumulating Ada's two orders.
- **Line 18:** confirms all **87 tests** remain green.

When you finish working in this terminal, leave the virtual environment:

```bash
deactivate
```

---

## Lesson 15 — Stage 3 Finale: Understand and Extend a Legacy Module Using Chat

**Folder:** `rebuild-2027/stage-03/lesson-15-stage-3-finale-understand-and-extend-a-legacy-module-using-chat/`  
**Resource:** `resources/stage-3-cheat-sheet.pdf` (1-page Stage 3 Cheat Sheet)

### 1. Copy the challenge workspace and verify the baseline (87 tests)

```bash
cp -r rebuild-2027/stage-03/\
  lesson-15-stage-3-finale-understand-and-extend-a-legacy-module-using-chat/\
  challenge/teamlunch ../teamlunch-lesson-15
cd ../teamlunch-lesson-15
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
```

**How this works:**

- **Lines 1–2:** create a working copy of the Stage 3 Finale challenge folder (TeamLunch from Lesson 14 plus the undocumented `teamlunch/legacy_reports.py`) without altering the repository's clean challenge snapshot.
- **Lines 3–5:** create and activate a virtual environment and install `pytest`.
- **Line 6:** confirms all **87 existing TeamLunch tests** pass before you begin auditing `legacy_reports.py`.

### 2. Prompt 1 — Read-only audit with `/explain` and `#codebase` (Ask mode)

Open `teamlunch/legacy_reports.py` in VS Code, confirm Copilot Chat is in **Ask** mode, and send:

```text
/explain Explain what calc_rpt, top_sp, and fmt_r do, decode the dict keys
(d, p, it, n) and magic numbers (5, 10, 50, 2500, 100), and use #codebase
to check which logic duplicates existing TeamLunch helpers.
```

**What to verify in the real source files:**

- **Dict schema:** `d` is a sequence of legacy order dicts; `p` is person name (whitespace-stripped); `it` is a list of `(qty, unit_price_cents)` tuples (rows with missing/empty `it` are skipped); `n` is party size (defaults to `1`).
- **Magic numbers:** `5` (minimum party size for team discount), `10` (10% discount), `50` (half-up integer rounding offset in `(s * 10 + 50) // 100`), `2500` ($25.00 post-discount high-value threshold), `100` (percentage denominator and cents-to-dollars divisor).
- **Duplicated helpers:** open `teamlunch/billing.py` (line 26, `apply_team_discount`) and `teamlunch/formatter.py` (line 5, `format_price`) to confirm both already exist in TeamLunch.

### 3. Prompt 2 — Own-words documentation + characterization tests (4-part formula)

Start a fresh **Ask**-mode Chat and send:

```text
Goal: Document legacy_reports.py and write characterization tests to pin
current behavior.
Context: #file:legacy_reports.py.
Constraints: Do not change any runtime behavior, function names, or return
types; cover empty input, skipped empty items, the 5-person 10% half-up
discount, the 2500-cent high-value threshold, whitespace-stripped names,
top_sp tie-breaking, and fmt_r output.
Expected output: Concise docstrings plus pytest characterization tests.
```

**Key takeaway:**

- Ask mode is **read-only**—Copilot drafts tests without mutating files on disk.
- Add your own-words module docstring and function docstrings to `teamlunch/legacy_reports.py` without changing any executable line, then create `tests/test_legacy_reports.py` with 9 characterization tests pinning every legacy rule and edge case.

### 4. Prompt 3 — Safely extend with `weekly_summary` and `format_weekly_summary`

Start a fresh **Ask**-mode Chat with `#file:legacy_reports.py`, `#file:billing.py`, and `#file:formatter.py`:

```text
Goal: Add weekly_summary(rows) and format_weekly_summary(rows) to group
legacy orders by day.
Context: #file:legacy_reports.py #file:billing.py #file:formatter.py.
Constraints: Do not modify calc_rpt, top_sp, or fmt_r; reuse
apply_team_discount and format_price; skip empty items; default missing
day to Unknown; keep first-seen day on busiest_day ties.
Expected output: Return dict with keys order_count, total_cents,
formatted_total, by_day, busiest_day, plus formatted weekly text and
pytest tests.
```

**Key takeaway:**

- Always settle the exact return schema (`order_count`, `total_cents`, `formatted_total`, `by_day`, `busiest_day`) and text format before coding.
- Add `_legacy_row_total_cents()`, `weekly_summary()`, and `format_weekly_summary()` below the legacy functions (leaving `calc_rpt`, `top_sp`, and `fmt_r` untouched), and add 7 unit tests to `tests/test_legacy_reports.py`.

### 5. Verify all 103 tests and live legacy vs weekly cross-check

```bash
python -m pytest tests/test_legacy_reports.py -v
python -m pytest -q
python -c "from teamlunch.legacy_reports import fmt_r, \
format_weekly_summary; \
rows = [{'d':'Mon','p':'Ada','it':[(3,1250),(2,1250)],'n':5}, \
{'d':'Mon','p':'Ben','it':[(1,1000)],'n':1}, \
{'d':'Tue','p':'Chi','it':[(2,1500)],'n':2}]; \
print('--- LEGACY fmt_r ---'); print(fmt_r(rows)); \
print('--- NEW format_weekly_summary ---'); \
print(format_weekly_summary(rows))"
python -c "from teamlunch.legacy_reports import calc_rpt, \
weekly_summary; \
rows = [{'d':'Mon','p':'Ada','it':[(1,2505)],'n':5}, \
{'d':'Wed','p':'Ben','it':[(2,1300)],'n':3}]; \
lt, lc, _, _ = calc_rpt(rows); wk = weekly_summary(rows); \
print('Legacy total/count:', lt, lc, '| Weekly:', \
wk['total_cents'], wk['order_count'], \
'MATCH:', lt == wk['total_cents'])"
deactivate
```

**Expected output:**

- **Line 1:** **16 passed** in `tests/test_legacy_reports.py` (9 characterization + 7 weekly summary tests).
- **Line 2:** **103 passed** across the full TeamLunch suite (87 original + 16 new, zero regressions).
- **Lines 3–10:** `fmt_r` prints `Orders: 3 / Total: $96.25 / High-value (>= $25.00): 2 / Top spender: Ada ($56.25)`; `format_weekly_summary` prints `Weekly Orders: 3 / Weekly Total: $96.25 / Busiest Day: Mon ($66.25) / - Mon: $66.25 / - Tue: $30.00`.
- **Lines 11–18:** `Legacy total/count: 4854 2 | Weekly: 4854 2 MATCH: True`.

---

## Lesson 16 — Refactoring vs Feature Changes: Keep Every Diff Focused

**Folder:** `rebuild-2027/stage-04/lesson-16-refactoring-vs-feature-changes-keep-every-diff-focused/`  
**Resource:** `resources/focused-diff-checklist.pdf` (1-page Focused Diff Checklist)

A refactor changes the internal structure of code while preserving its behaviour. A feature changes what the program does. When both are in one diff, a reviewer has to judge equivalence and new behaviour at the same time, and reverting one undoes the other. This lesson splits such a diff into two commits.

### 1. Copy the challenge workspace and create a baseline

Run from the root of the course repository. Remember this root path, because later steps copy supplemental files from it.

```bash
COURSE_ROOT="$PWD"
cp -r rebuild-2027/stage-04/lesson-16-refactoring-vs-feature-changes-keep-every-diff-focused/challenge/teamlunch \
    ../teamlunch-lesson-16
cd ../teamlunch-lesson-16
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
git init -b main
git add .
git commit -m "chore: Stage 3 finale baseline (103 passing tests)"
```

**How this works:**

- **Line 1:** Save the course repository's root so you can copy lesson resources later.
- **Lines 2–3:** Copy the Lesson 16 challenge, which is identical to the Lesson 15 solution, into a separate working folder.
- **Line 4:** Enter the working copy. Its own Git history will not affect the course repository.
- **Line 5:** Create an isolated Python environment.
- **Line 6:** Activate that environment so `pytest` and `python` use it.
- **Line 7:** Install pytest.
- **Line 8:** Confirm the starting point: **103 passed**.
- **Line 9:** Initialize a Git repository on the `main` branch.
- **Line 10:** Stage the baseline project. The `.gitignore` file excludes the virtual environment and caches.
- **Line 11:** Record the baseline commit. Git needs a user name and email configured before this works. If this is a new machine, configure your own Git identity first.

### 2. Review a mixed refactor and feature change

Open the working copy in VS Code and set Copilot Chat to **Ask** mode. Send this prompt:

```text
In #file:legacy_reports.py, refactor calc_rpt, top_sp, and fmt_r to reuse _legacy_row_total_cents and format_price, AND
add a new top_spenders(rows, limit=3) function returning the top spenders sorted descending. Explain what should be in a
refactor commit versus a feature commit.
```

Ask mode only suggests changes. Classify every suggested edit: reusing `_legacy_row_total_cents` and `format_price` preserves behaviour, while adding `top_spenders` introduces a new function. To reproduce the exact mixed diff from the lesson, apply the supplied mixed file.

### 3. Apply and inspect the mixed diff



```bash
cp "$COURSE_ROOT/rebuild-2027/stage-04/\
lesson-16-refactoring-vs-feature-changes-keep-every-diff-focused/resources/legacy_reports_mixed.py" \
    teamlunch/legacy_reports.py
git status -s && git diff --stat
git --no-pager diff -- teamlunch/legacy_reports.py
```

**How this works:**

- **Lines 1–3:** Replace the module with the lesson's mixed version. In your own work, this would be the change you chose to apply after reviewing Copilot's answer.
- **Line 4:** Show the short status, then the size of the unstaged change. Expect one modified file with **42 insertions and 52 deletions**.
- **Line 5:** Read the full diff. Lines beginning with `-` are removed and lines beginning with `+` are added. You can also press **Ctrl+Shift+G** and open `legacy_reports.py` under Changes in VS Code Source Control.

The first three hunks move imports and shared helpers, deduplicate the discount calculations, and use `format_price` in `fmt_r`. The fourth hunk adds `top_spenders`. In the lesson, Copilot's Generate Commit Message suggested a refactor for this mixed diff, which would have hidden the new feature. Do not commit a mixed change.

### 4. Stage only the refactor hunks



```bash
git add -p teamlunch/legacy_reports.py
git diff --cached --stat
git diff --stat
```

**How this works:**

- **Line 1:** Walk through the diff one hunk at a time. Answer **y** to hunks 1, 2 and 3 (the refactor), and **n** to hunk 4 (`top_spenders`). Use **s** when you need to split a hunk further, **q** to stop, and **?** to see all choices. In VS Code, you can instead select lines or a hunk in the working-tree diff and use **Stage Selected Ranges** or **Stage Hunk**.
- **Line 2:** Show what is staged. Expect **28 insertions and 52 deletions**: a net reduction of 24 lines.
- **Line 3:** Show what remains unstaged. Expect **14 insertions**, all belonging to the new `top_spenders` function.

### 5. Isolate, test and commit the refactor

Running the tests now would also test the unstaged feature. Set that feature aside first.

```bash
git stash push --keep-index -m "wip: top_spenders feature"
pytest -q
git diff HEAD -- tests
git status -s
git diff --cached --check
git commit -m "refactor(legacy_reports): deduplicate discount and formatting helpers"
```

**How this works:**

- **Line 1:** Save the staged and unstaged changes in a stash. `--keep-index` leaves the staged refactor on disk, so only the unstaged feature disappears from the working tree. `-m` gives the stash a recognisable name.
- **Line 2:** Test the staged refactor alone. Expect **103 passed**.
- **Line 3:** Confirm that no test file changed. No output means the existing tests are untouched.
- **Line 4:** Expect `M  teamlunch/legacy_reports.py`: the `M` in the first column means the change is staged.
- **Line 5:** Check the staged diff for whitespace errors and conflict markers. No output means none were found.
- **Line 6:** Commit only the staged refactor. You can generate or draft the message with Copilot's sparkle button in Source Control, then check that it describes only the refactor.

### 6. Restore the feature and commit it with its tests



```bash
git stash pop
cp "$COURSE_ROOT/rebuild-2027/stage-04/\
lesson-16-refactoring-vs-feature-changes-keep-every-diff-focused/solution/teamlunch/tests/test_legacy_reports.py" \
    tests/test_legacy_reports.py
pytest -q
git add teamlunch/legacy_reports.py tests/test_legacy_reports.py
git diff --cached --stat
git commit -m "feat(legacy_reports): add top_spenders ranking helper with tests"
```

**How this works:**

- **Line 1:** Restore the saved feature from the stash on top of the refactor commit and remove that stash entry if restoring succeeds.
- **Lines 2–4:** Copy the reference tests for the feature. To complete the challenge yourself, write the five tests in this file instead. They cover ranking, the limit, first-seen tie-breaking, empty and skipped rows, and non-positive limits.
- **Line 5:** Expect **108 passed**.
- **Line 6:** Stage both the restored feature and its tests. Now the whole remaining change has one purpose, so staging whole files is appropriate.
- **Line 7:** Confirm the second commit contains two files: **14 insertions** in the module and **44 insertions** in the tests (**58** total).
- **Line 8:** Create the separate feature commit.

The restored function at the end of `teamlunch/legacy_reports.py` works like this:

```python
def top_spenders(rows: list[dict], limit: int = 3) -> list[tuple[str, int]]:
    if limit <= 0:
        raise ValueError("limit must be at least 1")
    _, _, _, by_person = calc_rpt(rows)
    ranked = sorted(by_person.items(), key=lambda pair: -pair[1])
    return ranked[:limit]
```

The snippet omits the docstring. Line 1 defines the new public function with a default limit of three. Lines 2–3 reject zero or negative limits. Line 4 reuses `calc_rpt`, whose fourth return value maps each person to their spending. Line 5 sorts by descending spending; Python's sort is stable, so people with equal totals keep their original order. Line 6 returns at most `limit` pairs.

### 7. Verify the tests, history and live result



```bash
pytest -v tests/test_legacy_reports.py
pytest -q
git --no-pager log --oneline --stat -n 2
python3 -c "from teamlunch.legacy_reports import top_spenders; \
    rows=[{'p':'Ada','it':[(1,1500)]},{'p':'Ben','it':[(3,1200)]},{'p':'Chi','it':[(2,1100)]}]; \
    print(top_spenders(rows, limit=2))"
git status -s
```

**How this works:**

- **Line 1:** Show each test in the legacy reports suite. Expect **21 passed**: nine characterization tests, seven weekly summary tests and five `top_spenders` tests.
- **Line 2:** Run the entire suite. Expect **108 passed**.
- **Line 3:** Show the two latest commits without opening a pager. The newest is the feature commit; the one before it is the refactor, which changed no tests. Commit hashes will differ in your copy.
- **Lines 4–6:** Call the new function with three sample orders and a limit of two. Ada spent 1500 cents, Ben 3600 and Chi 2200. Expect `[('Ben', 3600), ('Chi', 2200)]`.
- **Line 7:** No output means the working tree is clean.

### 8. Optional: practise rolling back only the feature

This adds a new commit that reverses the feature. Create a throwaway branch if you want to try it and return to your two-commit history afterwards.

```bash
git switch -c practice-revert
git revert --no-edit HEAD
pytest -q
git switch main
deactivate
```

**How this works:**

- **Line 1:** Create and switch to a separate practice branch.
- **Line 2:** Create a commit that removes `top_spenders` and its five tests while retaining the refactor. Unlike resetting history, reverting preserves both earlier commits.
- **Line 3:** Expect **103 passed** after the feature is removed.
- **Line 4:** Return to `main`, where both the refactor and the feature are present.
- **Line 5:** Leave the virtual environment.

Focused commits make reviews faster, make rollbacks precise, and make `git blame` and `git bisect` point to the change that actually altered behaviour.

## Lesson 17 — Extracting Functions and Removing Duplication with Copilot

**Folder:** `rebuild-2027/stage-04/lesson-17-extracting-functions-and-removing-duplication-with-copilot/`  
**Resource:** `resources/refactor-checklist.pdf` (1-page Refactor Checklist)

Duplicated code is dangerous because the copies drift apart. A rule fixed in one place can stay wrong in the other. Extracting a function gives that rule one home. The catch is that not every repeated shape is the same rule. This lesson extracts only genuine shared business rules, and it proves that behaviour did not change: the same 108 tests pass before and after, and no test file is edited.

### 1. Copy the challenge workspace and create a baseline

Run from the root of the course repository.

```bash
cp -r rebuild-2027/stage-04/lesson-17-extracting-functions-and-removing-duplication-with-copilot/challenge/teamlunch \
    ../teamlunch-lesson-17
cd ../teamlunch-lesson-17
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
git init -b main
git add .
git commit -m "chore: Lesson 16 baseline (108 passing tests)"
```

**How this works:**

- **Lines 1–2:** Copy the Lesson 17 challenge, which is the Lesson 16 solution, into a separate working folder.
- **Line 3:** Enter that working copy so its Git history stays separate from the course repository.
- **Lines 4–6:** Create and activate a virtual environment, then install pytest.
- **Line 7:** Lock the starting behaviour. Expect **108 passed**.
- **Lines 8–10:** Start a Git repository and record the baseline, so every later diff is measured against known-good code.

### 2. Audit duplication without editing (Copilot Chat, `#codebase`)

Open the working copy in VS Code. In Copilot Chat, send:

```text
Do not edit any files yet. Audit #codebase in teamlunch/ for genuinely duplicated business logic worth extracting into
shared functions, and note any accidental similarity we should leave alone.
```

**How this works:**

- **"Do not edit any files yet"** keeps the first pass read-only, so you review the analysis before any code changes.
- **`#codebase`** lets Copilot search the whole project instead of only the open file, which is how copies in different modules get found.
- **"genuine" versus "accidental"** asks the key question: if this rule changes tomorrow, must every copy change with it? If yes, extract. If the code only looks alike, leave it.

In the lesson, Copilot listed three genuine candidates and warned against merging `split_bill_even` with weighted splitting, because those use different algorithms.

### 3. Extract `require_available_item` (Inline Chat, Ctrl+I)

In `teamlunch/orders.py`, select the five lines that look up the item and raise the unknown-item and sold-out errors. Press **Ctrl+I** and send:

```text
Replace this 5-line lookup and availability check with require_available_item(item_id, menu) from teamlunch.menu,
keeping exact ValueError messages.
```

The extracted helper, added at the end of `teamlunch/menu.py`:

```python
def require_available_item(item_id: str, menu: list[MenuItem] | None = None) -> MenuItem:
    """Look up a menu item by id and raise ValueError if missing or sold out."""
    item = get_item_by_id(item_id, menu)
    if item is None:
        raise ValueError(f"Unknown menu item: {item_id}")
    if not item.available:
        raise ValueError(f"Menu item is sold out: {item.name}")
    return item
```

**How this works:**

- **Line 1:** The name describes the rule: the caller requires an item that exists and is available. `menu` stays optional, matching the existing lookup helpers.
- **Line 3:** Reuse the existing `get_item_by_id` lookup instead of writing a new loop.
- **Lines 4–5:** A missing item raises the same `ValueError` and the same message as before.
- **Lines 6–7:** A sold-out item raises the same sold-out message, including the item name.
- **Line 8:** A valid item is returned, so callers can still read its price.

Both callers now use one line. In `orders.py`:

```python
        item = require_available_item(item_id, menu)
```

and in `order_entry.py`:

```python
        item = require_available_item(item_id, menu)
```

Update the imports in both files to `require_available_item`. The helper lives in `menu.py` because lookup and availability are menu rules, and both order modules already depend on `menu`.

### 4. Extract `percent_of_cents`

In `teamlunch/billing.py`, select the tip calculation and press **Ctrl+I**:

```text
Extract (amount * percent + 50) // 100 into percent_of_cents(amount_cents, percent) and reuse it in split_with_tip
and apply_team_discount.
```

```python
def percent_of_cents(amount_cents: int, percent: int) -> int:
    """Return percent% of amount_cents rounded half-up to the nearest integer cent."""
    return (amount_cents * percent + 50) // 100
```

**How this works:**

- **Line 1:** One function owns the rounding rule for every percentage of a cent amount.
- **Line 3:** Adding 50 before dividing by 100 rounds halves upward with integer arithmetic. For example, 5 percent of 110 cents is 5.5, and `(550 + 50) // 100` is 6.

The callers become:

```python
    tip_cents = percent_of_cents(total_cents, tip_percent)
```

```python
    discount_cents = percent_of_cents(subtotal_cents, discount_percent)
```

The formula is unchanged, so every rounding boundary stays the same. The name now explains the rule that the raw arithmetic hid.

### 5. Extract the legacy report helpers

In `teamlunch/legacy_reports.py`, select the row loop in `calc_rpt`, press **Ctrl+I**, and ask:

```text
Extract valid row iteration into _iter_valid_row_totals(rows) and first-seen strict-> max selection into
_highest_total_entry(totals), reusing both in calc_rpt, top_sp, and weekly_summary.
```

```python
def _iter_valid_row_totals(rows):
    """Yield (row, post_discount_total_cents) for each row with non-empty 'it'."""
    for row in rows:
        if not row.get("it"):
            continue
        yield row, _legacy_row_total_cents(row)


def _highest_total_entry(totals: dict[str, int]) -> tuple[str | None, int]:
    """Return (key, max_cents) keeping the first-seen key on ties, or (None, 0)."""
    if not totals:
        return (None, 0)
    best_key = None
    best_val = -1
    for key, val in totals.items():
        if val > best_val:
            best_key = key
            best_val = val
    return (best_key, best_val)
```

**How this works:**

- **Lines 1–6:** The generator skips rows whose `it` list is missing or empty, exactly as the old `continue` did, and yields each remaining row with its discounted total. `calc_rpt` and `weekly_summary` loop over it with `for x, s in _iter_valid_row_totals(d)`.
- **Lines 9–11:** An empty dictionary returns `(None, 0)`, which is what `top_sp` returned before.
- **Lines 14–17:** The winner changes only when a value is strictly greater. On a tie, the first key inserted stays the winner. Changing this to `>=` would silently pick the last tied key.

`top_sp` no longer rebuilds the per-person totals:

```python
    _, _, _, by_p = calc_rpt(d)
    return _highest_total_entry(by_p)
```

`calc_rpt` already returns the per-person totals as its fourth value, in insertion order, so the tie-break is preserved. `weekly_summary` finds its busiest day with `busiest_day, _ = _highest_total_entry(by_day)`.

### 6. Verify identical behaviour and commit the refactor

```bash
pytest -q
git status -s
git --no-pager diff --stat
git --no-pager diff --name-only -- tests/
git add teamlunch
git commit -m "refactor: extract shared lookup, rounding, and report helpers"
git --no-pager log --oneline --stat -n 1
```

**How this works:**

- **Line 1:** Expect **108 passed**, the same result as the baseline.
- **Line 2:** Expect five modified source files: `billing.py`, `legacy_reports.py`, `menu.py`, `order_entry.py` and `orders.py`.
- **Line 3:** Expect **5 files changed, 49 insertions(+), 46 deletions(-)**.
- **Line 4:** No output means no test file changed, so the tests still describe the original behaviour.
- **Lines 5–6:** Stage only the source files and record one refactor-only commit.
- **Line 7:** Review the committed file list and confirm the history contains one focused refactor.

### 7. When not to extract

- Do not extract just because two blocks have the same number of lines. Extract when they express one rule that must change together.
- Avoid helpers that need several boolean flags to behave differently for each caller. That usually means two rules were forced together.
- Keep exact error types, messages, rounding and tie-breaks. If Copilot changes one of them, reject that part of the suggestion.

---

## Lesson 18 — Renaming, Moving and Restructuring Code Across Files

**Stage 4 (Lesson 3 of 5).** Starting from the Lesson 17 solution (108 passing tests), this lesson combines VS Code's deterministic renaming (`F2` / `Ctrl+F2`), Copilot Inline Chat (`Ctrl+I`), and Next Edit Suggestions (NES) to replace cryptic legacy names and split `teamlunch/legacy_reports.py` into three cycle-free modules while preserving 100% backwards compatibility.

### 1. Pre-flight check and read-only Copilot audit

```bash
cd rebuild-2027/stage-04/lesson-18-renaming-moving-and-restructuring-code-across-files/challenge/teamlunch
pytest -q
git status -s
```

**Copilot Chat prompt (read-only):**

```text
Do not edit any files yet. Audit #codebase in teamlunch/legacy_reports.py:
list cryptic symbol and variable names to rename, and propose a clean split
into reporting_core.py, weekly_reports.py, and a backwards-compatible
legacy_reports.py facade with zero circular imports.
```

**How this works:**

- **`pytest -q`** locks the 108-test safety net before any symbol moves.
- **`Do not edit any files yet`** keeps the audit read-only so you inspect the dependency arrows before creating new files.

### 2. Deterministic rename (F2 / Ctrl+F2) vs Copilot Inline Chat (Ctrl+I) & NES

- **`F2` (Rename Symbol with Pylance):** Runs an AST-aware rename across the workspace—updates real code references without touching unrelated strings or dictionary keys.
- **`Ctrl+F2` (Change All Occurrences):** Multi-cursor lockstep rename inside the current file (e.g., renaming `_legacy_row_total_cents` to `compute_row_total_cents` on both its definition and call site).
- **`Ctrl+I` (Copilot Inline Chat):** Select `calc_rpt`, `top_sp`, and `fmt_r` and prompt Copilot to clarify cryptic locals (`d`, `tot`, `cnt`, `big`, `by_p`, `x`, `s`, `p`, `bp`, `bv`), update docstrings, and rename the functions to `calculate_report`, `top_spender`, and `format_report` with backwards-compatible aliases.
- **Next Edit Suggestions (NES):** After renaming `d` to `rows` in one function, press `Tab` to accept Copilot's predicted matching renames in adjacent functions and docstrings.

### 3. One-way three-module split (zero circular imports)

Create `teamlunch/reporting_core.py` as the lower-level module (imports only `apply_team_discount` from `teamlunch.billing`):

```python
from teamlunch.billing import apply_team_discount

HIGH_VALUE_THRESHOLD_CENTS = 2500


def compute_row_total_cents(row: dict) -> int:
    subtotal = sum(qty * unit_cents for qty, unit_cents in row["it"])
    headcount = row.get("n", 1)
    if headcount < 1:
        return subtotal
    return apply_team_discount(subtotal, headcount, discount_percent=10, min_people=5)


def iter_valid_row_totals(rows):
    for row in rows:
        if not row.get("it"):
            continue
        yield row, compute_row_total_cents(row)


def highest_total_entry(totals: dict[str, int]) -> tuple[str | None, int]:
    if not totals:
        return (None, 0)
    best_key, best_val = None, -1
    for key, val in totals.items():
        if val > best_val:
            best_key, best_val = key, val
    return (best_key, best_val)


def calculate_report(rows):
    total_cents = order_count = high_value_count = 0
    by_person: dict[str, int] = {}
    for row, row_total in iter_valid_row_totals(rows):
        total_cents += row_total
        order_count += 1
        if row_total >= HIGH_VALUE_THRESHOLD_CENTS:
            high_value_count += 1
        person = row.get("p", "").strip()
        by_person[person] = by_person.get(person, 0) + row_total
    return (total_cents, order_count, high_value_count, by_person)
```

Create `teamlunch/weekly_reports.py` for modern reporting (imports downward only from `reporting_core` and `formatter`):

```python
from teamlunch.formatter import format_price
from teamlunch.reporting_core import (
    calculate_report,
    highest_total_entry,
    iter_valid_row_totals,
)
```

Slim `teamlunch/legacy_reports.py` into a clean backwards-compatible facade with aliases and `__all__`:

```python
from teamlunch.formatter import format_price
from teamlunch.reporting_core import (
    HIGH_VALUE_THRESHOLD_CENTS,
    calculate_report,
    compute_row_total_cents,
    highest_total_entry,
    iter_valid_row_totals,
)
from teamlunch.weekly_reports import (
    format_weekly_summary,
    top_spenders,
    weekly_summary,
)

# Backwards-compatible legacy aliases for existing callers and tests
calc_rpt = calculate_report
top_sp = top_spender
fmt_r = format_report
```

**How this works:**

- **One-way dependency arrows:** `billing` & `formatter` -> `reporting_core` -> `weekly_reports` -> `legacy_reports`. Because no lower module imports from a higher module, circular imports are impossible.
- **Alias identity:** Assigning `calc_rpt = calculate_report` points both names at the exact same function object (`calc_rpt is calculate_report` is `True`), so legacy callers and tests keep working with zero wrapper drift.
- **Raw payload keys protected:** Python variables (`d`, `p`, `by_p`) are renamed, while raw dictionary keys (`"d"`, `"p"`, `"it"`, `"n"`) stay untouched.

### 4. Verify alias identity, zero test edits, and commit

```bash
pytest -v tests/test_legacy_reports.py
pytest -q
git --no-pager diff --name-only -- tests/
python3 -c "
from teamlunch.reporting_core import calculate_report
from teamlunch.weekly_reports import weekly_summary, top_spenders
from teamlunch.legacy_reports import calc_rpt, top_sp, fmt_r, top_spender, format_report
assert calc_rpt is calculate_report
assert top_sp is top_spender
assert fmt_r is format_report
print('All imports and aliases verified OK')
"
git add teamlunch/reporting_core.py teamlunch/weekly_reports.py teamlunch/legacy_reports.py
git commit -m "refactor: rename report symbols and split reporting modules"
git --no-pager log --oneline --stat -n 1
```

**How this works:**

- **Lines 1–2:** All 21 reporting tests and all 108 repository tests pass with zero modifications to `tests/`.
- **Line 3:** Empty output confirms 0 test files changed.
- **Lines 4–12:** Proves both the new module paths and legacy aliases work with zero circular imports.
- **Lines 13–15:** Records one focused refactor-only commit touching 3 files under `teamlunch/`.


## Lesson 19 — Modernizing Code: Type Hints, Dataclasses and Current Library APIs

**Stage 4 (Lesson 4 of 5).** Starting from the Lesson 18 solution (111 passing tests) plus a Python 3.8-style `teamlunch/report_export.py`, this lesson uses GitHub Copilot to add accurate modern type hints checked with `mypy`, introduce frozen dataclasses behind backwards-compatible adapters, and replace outdated standard-library usage with current APIs. Every Copilot suggestion is checked against `mypy`, `pytest`, and the Python documentation rather than trusted blindly.

### 1. Baseline check and read-only Copilot audit

```bash
cd rebuild-2027/stage-04
cd lesson-19-modernizing-code-type-hints-dataclasses-and-current-library-apis/challenge/teamlunch
pip install mypy
pytest -q
mypy --disallow-untyped-defs teamlunch/
```

**Copilot Chat prompt (read-only):**

```text
Do not edit any files yet. Audit #codebase in teamlunch/ for Python 3.12+ modernization
   opportunities:
1) missing or legacy typing.List/Dict/Optional/Tuple annotations,
2) dict or tuple records worth turning into frozen dataclasses while preserving existing
   caller contracts, and
3) deprecated stdlib APIs like datetime.utcnow() and os.path in report_export.py.
```

**How this works:**

- **`pytest -q`** reports **111 passed, 4 warnings**: the four warnings are Python 3.13 `DeprecationWarning`s from `datetime.utcnow()` in `report_export.py` (lines 14 and 30).
- **`mypy --disallow-untyped-defs teamlunch/`** reports **4 errors in 2 files**: functions without annotations (`reporting_core.py` lines 22 and 43, `legacy_reports.py` lines 25 and 35). `--disallow-untyped-defs` makes mypy flag every function that lacks a parameter or return annotation.
- **"Do not edit any files yet"** keeps the audit read-only so you can plan two focused commits before Copilot changes anything.

### 2. Commit 1 — modern type hints, `ReportRow` and `ReportSummary`

**Copilot Chat (Agent) prompt:**

```text
Now apply Commit 1 across teamlunch/reporting_core.py, teamlunch/weekly_reports.py, and
   teamlunch/legacy_reports.py only:
1) Add accurate Python 3.12+ type hints (collections.abc Mapping, Sequence, Iterator,
   PEP 585/604 syntax, no typing.List/Dict/Tuple/Optional) to every untyped function so
   mypy --disallow-untyped-defs passes on these three modules.
2) Add @dataclass(frozen=True) class ReportSummary(total_cents: int, order_count: int,
   high_value_count: int, by_person: dict[str, int]) with an as_tuple() method and
   summarize_report(rows) -> ReportSummary in reporting_core.py, and have
   calculate_report(rows) delegate to summarize_report(rows).as_tuple() so all existing
   tuple callers remain 100% compatible.
3) Do not touch report_export.py or any file in tests/.
```

The key new code in `teamlunch/reporting_core.py`:

```python
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from typing import NotRequired, TypedDict


class ReportRow(TypedDict):
    d: NotRequired[str]
    p: NotRequired[str]
    n: NotRequired[int]
    it: NotRequired[Sequence[tuple[int, int]]]


@dataclass(frozen=True)
class ReportSummary:
    total_cents: int
    order_count: int
    high_value_count: int
    by_person: dict[str, int]

    def as_tuple(self) -> tuple[int, int, int, dict[str, int]]:
        return (
            self.total_cents,
            self.order_count,
            self.high_value_count,
            self.by_person,
        )


def summarize_report(rows: Sequence[ReportRow]) -> ReportSummary:
    ...
    return ReportSummary(
        total_cents=total_cents,
        order_count=order_count,
        high_value_count=high_value_count,
        by_person=by_person,
    )


def calculate_report(
    rows: Sequence[ReportRow],
) -> tuple[int, int, int, dict[str, int]]:
    return summarize_report(rows).as_tuple()
```

**How this works, line by line:**

- **`from collections.abc import Iterator, Mapping, Sequence`** imports abstract collection types for annotations. `Sequence` accepts lists and tuples, `Mapping` accepts dicts and read-only mappings, and `Iterator` describes a generator's return value. Using them on parameters avoids rejecting callers that pass tuples.
- **`class ReportRow(TypedDict)`** describes the shape of the legacy order dictionaries without changing them at runtime: a `TypedDict` is still a plain `dict`, so existing callers and tests keep passing dictionaries.
- **`NotRequired[str]`** marks each key optional, because real rows may omit `"d"`, `"p"`, `"n"` or `"it"` (the code already uses `row.get(...)`).
- **`it: NotRequired[Sequence[tuple[int, int]]]`** says the items are a sequence of `(quantity, unit_cents)` pairs.
- **`@dataclass(frozen=True)`** generates `__init__`, `__repr__` and `__eq__` from the annotated fields, and `frozen=True` blocks reassignment, so a summary cannot be mutated after it is built.
- **`as_tuple()`** converts the named record back into the exact 4-tuple `(total_cents, order_count, high_value_count, by_person)` that old callers unpack.
- **`summarize_report(rows) -> ReportSummary`** holds the aggregation logic that used to live in `calculate_report`, now returning the dataclass.
- **`calculate_report`** becomes `return summarize_report(rows).as_tuple()`, so every existing caller, alias and test still receives the same tuple.

In `legacy_reports.py`, the two previously untyped functions become:

```python
def top_spender(rows: Sequence[ReportRow]) -> tuple[str | None, int]:
    ...

def format_report(rows: Sequence[ReportRow]) -> str:
    ...
```

- **`tuple[str | None, int]`** uses PEP 585 built-in generics and the PEP 604 `|` union: the person is `None` when there are no orders.
- In `weekly_reports.py`, `weekly_summary` returns a new `WeeklySummary` `TypedDict`, and `format_weekly_summary` copies `busiest_day` into a local followed by `assert busiest_day is not None` so mypy can narrow `str | None` to `str` before it is used as a dictionary key.

```bash
mypy --disallow-untyped-defs teamlunch/reporting_core.py teamlunch/weekly_reports.py
   teamlunch/legacy_reports.py
pytest -q
git add teamlunch/reporting_core.py teamlunch/weekly_reports.py teamlunch/legacy_reports.py
git commit -m "refactor: add modern type hints and ReportSummary dataclass to reporting
   modules"
```

### 3. Commit 2 — `pathlib`, timezone-aware UTC and `ExportReceipt`

**Copilot Chat (Agent) prompt:**

```text
Now apply Commit 2 to teamlunch/report_export.py only:
1) Remove typing.Dict/List/Optional/Tuple and use Python 3.12+ built-in generics, str |
   None, Sequence[ReportRow] from teamlunch.reporting_core, and pathlib.Path (remove os
   and os.path completely).
2) Replace deprecated datetime.utcnow() with timezone-aware datetime.now(timezone.utc)
   so pytest -W error::DeprecationWarning passes with zero warnings.
3) Add @dataclass(frozen=True) class ExportReceipt(path: Path, generated_at: datetime,
   order_count: int, total_cents: int) with an as_tuple() -> tuple[str, str, int, int]
   method and export_text_report_receipt(...) -> ExportReceipt, and have
   export_text_report(...) delegate to export_text_report_receipt(...).as_tuple() so all
   existing callers and tests keep working unchanged.
4) Do not edit any file in tests/.
```

The modernized `teamlunch/report_export.py`:

```python
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from teamlunch.legacy_reports import format_report
from teamlunch.reporting_core import ReportRow, calculate_report


@dataclass(frozen=True)
class ExportReceipt:
    path: Path
    generated_at: datetime
    order_count: int
    total_cents: int

    def as_tuple(self) -> tuple[str, str, int, int]:
        generated_iso = self.generated_at.isoformat(timespec="seconds").replace("+00:00", "Z")
        return (
            str(self.path),
            generated_iso,
            self.order_count,
            self.total_cents,
        )


def build_export_filename(prefix: str | None = None) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    label = (prefix or "teamlunch_report").strip()
    return f"{label}_{stamp}.txt"


def export_text_report_receipt(
    rows: Sequence[ReportRow],
    output_dir: str,
    filename: str | None = None,
) -> ExportReceipt:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    name = filename if filename else build_export_filename()
    full_path = output_path / name
    total_cents, order_count, _, _ = calculate_report(rows)
    generated_at = datetime.now(timezone.utc)
    generated_iso = generated_at.isoformat(timespec="seconds").replace("+00:00", "Z")
    body = f"Generated: {generated_iso}\n" + format_report(rows) + "\n"
    full_path.write_text(body, encoding="utf-8")
    return ExportReceipt(
        path=full_path,
        generated_at=generated_at,
        order_count=order_count,
        total_cents=total_cents,
    )


def export_text_report(
    rows: Sequence[ReportRow],
    output_dir: str,
    filename: str | None = None,
) -> tuple[str, str, int, int]:
    return export_text_report_receipt(rows, output_dir, filename).as_tuple()
```

**How this works, line by line:**

- **Imports:** `os`, `os.path` and `typing.Dict/List/Optional/Tuple` are gone. `Path` comes from `pathlib`, and `timezone` from `datetime`.
- **`path: Path`** stores the written file as a `Path` object; `as_tuple()` converts it with `str(self.path)` because the legacy tuple returned a string path.
- **`.replace("+00:00", "Z")`** is the verification detail: `datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")` produced a trailing `Z`, but `isoformat()` on a timezone-aware UTC datetime ends in `+00:00`. Replacing it keeps the exact timestamp format existing callers and tests expect.
- **`prefix: str | None = None`** replaces `Optional[str]` (PEP 604).
- **`datetime.now(timezone.utc)`** replaces the deprecated `datetime.utcnow()` and returns a timezone-aware UTC datetime, which removes the `DeprecationWarning`.
- **`output_path.mkdir(parents=True, exist_ok=True)`** replaces the `if not os.path.exists(...): os.makedirs(...)` check in one call, and also creates missing parent folders.
- **`full_path = output_path / name`** replaces `os.path.join(output_dir, name)`.
- **`full_path.write_text(body, encoding="utf-8")`** replaces the `with open(...) as fh: fh.write(body)` block.
- **`export_text_report`** keeps its legacy signature and 4-tuple return by delegating to the new receipt function, so no caller or test changes.

```bash
git add teamlunch/report_export.py
git commit -m "refactor: modernize report_export with pathlib, timezone-aware UTC, and
   ExportReceipt dataclass"
```

### 4. Verify both commits in the terminal

```bash
mypy --disallow-untyped-defs teamlunch/
pytest -W error::DeprecationWarning -q
git --no-pager log --oneline --stat -n 2
git diff --name-only HEAD~2 -- tests/ | wc -l
python3 -c "
from datetime import timezone
from pathlib import Path
import tempfile
from teamlunch.reporting_core import summarize_report, calculate_report, ReportSummary
from teamlunch.report_export import export_text_report_receipt, export_text_report,
   ExportReceipt

sample = [{'d': '2027-01-12', 'p': 'Ada', 'n': 5, 'it': [(2, 1500)]}]
summary = summarize_report(sample)
assert isinstance(summary, ReportSummary)
assert summary.as_tuple() == calculate_report(sample)
print('ReportSummary:', summary)

with tempfile.TemporaryDirectory() as tmp:
    receipt = export_text_report_receipt(sample, tmp, filename='demo.txt')
    assert isinstance(receipt, ExportReceipt)
    assert isinstance(receipt.path, Path) and receipt.path.exists()
    assert receipt.generated_at.tzinfo is timezone.utc
    assert receipt.as_tuple()[2:] == export_text_report(sample, tmp,
       filename='demo2.txt')[2:]
    print('ExportReceipt:', receipt)
    print('tzinfo:', receipt.generated_at.tzinfo)
"
```

**How this works:**

- **`mypy --disallow-untyped-defs teamlunch/`** reports **Success: no issues found in 12 source files**.
- **`pytest -W error::DeprecationWarning -q`** turns any `DeprecationWarning` into a test failure; the result is **111 passed** with zero warnings.
- **`git log --oneline --stat -n 2`** shows the two focused commits: Commit 1 touches the three reporting modules, Commit 2 touches only `report_export.py`.
- **`git diff --name-only HEAD~2 -- tests/ | wc -l`** prints **0**: no test was edited to make the modernization pass.
- **The Python check** proves at runtime that `ReportSummary.as_tuple()` equals `calculate_report()`, that `receipt.path` is a real `Path` on disk, and that `generated_at.tzinfo` is `timezone.utc`.

### 5. Modernization traps to check before committing

- **Breaking callers:** do not change a public tuple or dict return type in place; add a new typed function and keep the old one delegating through `as_tuple()`.
- **Timestamp drift:** `isoformat()` on an aware UTC datetime ends in `+00:00`, not `Z`; compare the output string with what tests and downstream consumers expect.
- **Over-constrained parameters:** prefer `Sequence` and `Mapping` for read-only inputs instead of `list` and `dict`.
- **Pytest alone is not enough:** passing tests do not prove annotations are correct, and pytest only displays deprecation warnings by default. Pair `mypy --disallow-untyped-defs` with `pytest -W error::DeprecationWarning`.

---

## Lesson 20 — Stage 4 Finale: Refactor the Pricing Engine and Review the Diff

**Folder:** `rebuild-2027/stage-04/lesson-20-stage-4-finale-refactor-the-pricing-engine-and-review-the-diff/`  
**Resource PDF:** `resources/stage-4-cheat-sheet.pdf` (1-page Stage 4 Cheat Sheet summarizing Lessons 16–20)

In this Stage 4 capstone, you combine every skill from Lessons 16–19 on TeamLunch's legacy `teamlunch/pricing_engine.py`, then review your entire AI-assisted diff hunk by hunk before shipping two focused commits.

### 1. Inspect the challenge baseline

```bash
cd rebuild-2027/stage-04/\
  lesson-20-stage-4-finale-refactor-the-pricing-engine-and-review-the-diff/\
  challenge/teamlunch
python3 -m pytest -q
mypy --disallow-untyped-defs teamlunch/
```

**How this works:**

- **`pytest -q`** passes all **118 tests**, locking every pricing rule, rounding edge case, error message, and dictionary key before you refactor.
- **6 `DeprecationWarning`s** appear because `pricing_engine.py` still calls `datetime.utcnow()`.
- **`mypy --disallow-untyped-defs teamlunch/`** fails with 1 error on `pricing_engine.py` because `calc_order_prc` and `fmt_prc_quote` lack type annotations.

### 2. Run a read-only Copilot Chat audit (`#codebase`)

Open `teamlunch/pricing_engine.py`, `teamlunch/billing.py`, and `tests/test_pricing_engine.py`, then ask Copilot Chat (read-only first):

```text
#codebase Audit teamlunch/pricing_engine.py against teamlunch/billing.py and
tests/test_pricing_engine.py. Do not edit files yet. List:
1) duplicated math we can reuse from teamlunch.billing
2) pure helpers to extract
3) modern Python 3.12+ upgrades (types, frozen dataclass, timezone.utc)
4) backwards-compatible aliases needed so 0 tests change.
```

**How this works:**

- Keeping the first prompt read-only gives you an auditable refactor plan before a single line changes.
- It maps the three duplicated calculations straight to `percent_of_cents`, `apply_team_discount`, and `split_bill_even` in `teamlunch.billing`.

### 3. Commit 1 — Extract, rename, and modernize `pricing_engine.py`

Apply the planned refactor to `teamlunch/pricing_engine.py`:

- Reuse `percent_of_cents`, `apply_team_discount`, and `split_bill_even` from `teamlunch.billing`.
- Extract `validate_pricing_inputs`, `compute_order_subtotal_cents`, and `compute_promo_discount_cents`.
- Add PEP 585/604 type hints (`Sequence`, `Mapping`, `str | None`, `datetime | None`), a frozen `PricingQuote` dataclass with an `as_dict()` adapter, `calculate_order_pricing`, and `format_pricing_quote`.
- Replace `datetime.utcnow()` with `datetime.now(timezone.utc)`.
- Keep `calc_order_prc` delegating to `calculate_order_pricing(...).as_dict()` and `fmt_prc_quote = format_pricing_quote`.

Stage and commit Commit 1:

```bash
git add teamlunch/pricing_engine.py
git commit -m "refactor: extract, rename, and modernize pricing_engine"
```

### 4. Review Commit 1 hunk by hunk and ship Commit 2 (polish)

Inspect the full diff of Commit 1 and ask Copilot Chat to hunt for subtle bugs that green tests might not exercise:

```bash
git show HEAD -- teamlunch/pricing_engine.py
```

```text
Review this git diff of teamlunch/pricing_engine.py hunk by hunk like a senior
Python reviewer. Flag any subtle edge cases (timezone handling, rounding parity,
backwards-compatible dict keys, public exports) even though all 118 tests pass.
```

**What the diff review catches:**

1. **Non-UTC aware timestamp bug:** `PricingQuote.as_dict()` called `self.timestamp.strftime("%Y-%m-%dT%H:%M:%SZ")`. If a caller passes an aware non-UTC datetime (such as UTC+1), appending `Z` without converting first stamps the wrong UTC clock time. Fix: normalize with `self.timestamp.astimezone(timezone.utc)` when `self.timestamp.tzinfo is not None`.
2. **Missing `__all__`:** define an explicit 9-symbol `__all__` listing both the modern public API and the two legacy compatibility aliases.

Stage and commit the polish fix as Commit 2:

```bash
git add teamlunch/pricing_engine.py
git commit -m "refactor: normalize UTC in PricingQuote.as_dict and export __all__"
```

### 5. Run the strict Stage 4 verification gate

```bash
mypy --disallow-untyped-defs teamlunch/
python3 -m pytest -W error::DeprecationWarning -q
git log --oneline --stat -n 2
git diff --name-only HEAD~2 -- tests/ | wc -l
python3 -c "
from datetime import datetime, timezone, timedelta
from teamlunch.pricing_engine import calculate_order_pricing, calc_order_prc, PricingQuote

items = [(5, 1000)]
q = calculate_order_pricing(items, headcount=5, promo='launch10',
                            tip_pct=15, tax_pct=8)
assert isinstance(q, PricingQuote)
assert q.as_dict() == calc_order_prc(items, 5, 'launch10', 15, 8)

lagos = datetime(2027, 1, 15, 13, 0, tzinfo=timezone(timedelta(hours=1)))
q_lagos = PricingQuote(1000, 0, 0, 0, 1000, (1000,), lagos)
assert q_lagos.as_dict()['ts'] == '2027-01-15T12:00:00Z'
print('PricingQuote:', q)
print('Normalized UTC ts:', q_lagos.as_dict()['ts'])
"
```

**How this works:**

- **`mypy --disallow-untyped-defs teamlunch/`** reports **Success: no issues found in 13 source files**.
- **`pytest -W error::DeprecationWarning -q`** passes all **118 tests** with zero deprecation warnings.
- **`git diff --name-only HEAD~2 -- tests/ | wc -l`** prints **0**, proving zero test edits.
- **The Python check** proves that a `13:00+01:00` aware timestamp normalizes cleanly to `12:00:00Z` and that `PricingQuote.as_dict()` matches `calc_order_prc()` identically.

---

## Lesson 21 — Generating Unit Tests with Copilot and Reviewing Them Critically

**Folder:** `rebuild-2027/stage-05/lesson-21-generating-unit-tests-with-copilot-and-reviewing-them-critically/`  
**Resource PDF:** `resources/test-review-checklist.pdf` (1-page printable Test Review Checklist)

In the Stage 5 opener, you generate a dedicated pytest suite for TeamLunch's modernized `teamlunch/pricing_engine.py` with Copilot Chat `/tests`, audit every generated assertion critically, harden weak checks and missing boundaries in Commit 2, and prove with a live mutation check that your tests actually catch bugs.

### 1. Inspect the Stage 5 starter baseline

```bash
cd rebuild-2027/stage-05/\
  lesson-21-generating-unit-tests-with-copilot-and-reviewing-them-critically/\
  challenge/teamlunch
python3 -m pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
```

**How this works:**

- **`pytest`** passes all **118 existing tests**, but `tests/test_pricing_engine.py` only exercises the legacy `calc_order_prc` / `fmt_prc_quote` adapter — the modern `PricingQuote` API has no dedicated unit tests yet.
- **`mypy`** confirms all 13 source files are strictly typed before we begin.

### 2. Commit 1 — Generate initial unit tests with Copilot Chat `/tests`

Open `teamlunch/pricing_engine.py` and `tests/test_pricing_engine.py`, then run this prompt in Copilot Chat:

```text
/tests Generate unit tests for teamlunch/pricing_engine.py in a new file
tests/test_pricing_engine_unit.py covering PricingQuote, calculate_order_pricing,
compute_order_subtotal_cents, compute_promo_discount_cents, validate_pricing_inputs,
and format_pricing_quote. Do not modify teamlunch/pricing_engine.py or
tests/test_pricing_engine.py.
```

Stage and commit the raw Copilot-generated draft as Commit 1:

```bash
git add tests/test_pricing_engine_unit.py
git commit -m "test: add initial Copilot-generated unit tests for pricing_engine"
```

### 3. Commit 2 — Critically review and harden the generated tests

Audit every test in `tests/test_pricing_engine_unit.py` against the **Test Review Checklist** and fix four concrete weaknesses:

1. Replace broad `pytest.raises(AttributeError)` with `pytest.raises(FrozenInstanceError)`.
2. Replace weak `assert sum(quote.shares_cents) == quote.total_cents` in the half-up rounding test with the exact tuple `assert quote.shares_cents == (12, 12, 12, 12, 11)`.
3. Add `test_team_discount_boundary_requires_five_people` comparing `headcount=4` (0 discount, 1000 cents) against `headcount=5` (100 cents discount, 900 cents).
4. Add `test_calculate_order_pricing_stacks_team_then_vip15_discount` with independent hand-calculated cents (`1000 -> 900 -> 765`, `shares == (153,) * 5`), and parametrize `2027` timestamp normalization across both `UTC-5` and `UTC+1`.

Stage and commit the hardened suite as Commit 2:

```bash
git add tests/test_pricing_engine_unit.py
git commit -m "test: harden pricing_engine unit tests with exact assertions and boundaries"
```

### 4. Run the strict verification gate & live mutation check

```bash
python3 -m pytest -v tests/test_pricing_engine_unit.py
python3 -m pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
git log --oneline --stat -n 2
python3 -c "
from unittest.mock import patch
import teamlunch.pricing_engine as pe
from tests.test_pricing_engine_unit import (
    test_team_discount_boundary_requires_five_people,
)

test_team_discount_boundary_requires_five_people()
print('Baseline (min_people=5): PASS')

real_fn = pe.apply_team_discount
def mutated(subtotal_cents, headcount, discount_percent=10, min_people=5):
    return real_fn(subtotal_cents, headcount,
                   discount_percent=discount_percent, min_people=4)

with patch.object(pe, 'apply_team_discount', side_effect=mutated):
    try:
        test_team_discount_boundary_requires_five_people()
        raise SystemExit('MUTATION MISSED!')
    except AssertionError:
        print('Mutation (min_people=4) CAUGHT -> AssertionError!')
"
```

**How this works:**

- **`pytest -W error::DeprecationWarning -q`** passes all **150 tests** with zero warnings.
- **`mypy --disallow-untyped-defs teamlunch/`** confirms all **13 source files** remain clean.
- **The live mutation check** proves that if the team-discount threshold regresses from `5` to `4`, `test_team_discount_boundary_requires_five_people` fails immediately with `AssertionError`.

## Lesson 22 — Boundary Cases, Parameterized Tests and Expected Exceptions

**Folder:** `rebuild-2027/stage-05/lesson-22-boundary-cases-parameterized-tests-and-expected-exceptions/`

In Lesson 22, you use GitHub Copilot to add `@pytest.mark.parametrize` tests for zero, negative, and rounding cases across `teamlunch/billing.py` and `teamlunch/pricing_engine.py`, assert validation errors with anchored `pytest.raises(..., match=r"^...$")` patterns, catch five real edge-case gaps Copilot misses on its first pass, and verify with a live banker's-rounding mutation check.

### 1. Inspect the Lesson 22 starter baseline

```bash
cd rebuild-2027/stage-05/\
  lesson-22-boundary-cases-parameterized-tests-and-expected-exceptions/\
  challenge/teamlunch
python3 -m pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
```

**How this works:**
- **`pytest` passes 150 existing tests** from Lesson 21 with zero warnings.
- **`mypy --disallow-untyped-defs teamlunch/`** confirms all 13 source files remain strictly typed before adding new boundary tests.

### 2. Commit 1 — Generate parameterized boundary and exception tests with Copilot Chat

Open `teamlunch/billing.py` and `teamlunch/pricing_engine.py`, then run this prompt in Copilot Chat:

```text
Add parameterized boundary and exception tests in a new file
tests/test_billing_pricing_boundaries.py using pytest.mark.parametrize and
pytest.raises(..., match=...) covering zero, negative, and rounding cases for
teamlunch/billing.py (percent_of_cents, split_bill_even, split_with_tip,
apply_team_discount) and teamlunch/pricing_engine.py (validate_pricing_inputs,
calculate_order_pricing). Run pytest after creating the file. Do not modify
production code.
```

Stage and commit the initial draft as Commit 1 (193 tests passing):

```bash
git add tests/test_billing_pricing_boundaries.py
git commit -m "test: add parameterized boundary and exception tests for billing and pricing"
```

### 3. Commit 2 — Catch missed edge cases and tighten `match=` regexes

Audit Copilot's draft and fix five concrete edge-case gaps in Commit 2:

1. **Exact `.49`/`.50` rounding threshold & banker's-rounding traps** in `percent_of_cents`: add `(49, 1, 0)`, `(50, 1, 1)`, `(5, 10, 1)`, and `(25, 10, 3)` (where Python's built-in `round(2.5)` returns `2` instead of half-up `3`).
2. **Tiny-total remainder & dual-invalid precedence** in `split_bill_even`: add `(2, 5, [1, 1, 0, 0, 0])`, negative `num_people=-1`, and `(-10, 0)` proving `total_cents` validation fires first.
3. **Zero subtotal with positive tip & error propagation** in `split_with_tip`: add `(0, 3, 15, [0, 0, 0])` plus negative `total_cents` and zero/negative `num_people` propagation.
4. **Multi-item validation & negative headcount** in `validate_pricing_inputs`: add `headcount=-2` and two-item lists where the second item is negative (`[(2, 500), (1, -1)]`, `[(2, 500), (-1, 500)]`).
5. **Exact `shares_cents` tuples, whitespace promo, and anchored `match=` regexes**: replace `sum(quote.shares_cents) == quote.total_cents` with exact tuples, test `promo="   "` with `headcount=4`, and anchor every `pytest.raises(ValueError, match=r"^...$")`.

Stage and commit the hardened suite as Commit 2 (209 tests passing):

```bash
git add tests/test_billing_pricing_boundaries.py
git commit -m "test: cover missed rounding, remainder, multi-item, and anchored exception cases"
```

### 4. Final verification gate & banker's-rounding mutation proof

```bash
python3 -m pytest -v tests/test_billing_pricing_boundaries.py
python3 -m pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
```

Run the live mutation sanity check to prove our parameterized rounding test catches a switch to Python's banker's `round()`:

```bash
PYTHONPATH=. python3 - <<'PY'
from unittest.mock import patch
import tests.test_billing_pricing_boundaries as tb

tb.test_percent_of_cents_boundaries_and_rounding(25, 10, 3)
print("Baseline half-up (25 * 10% -> 3): PASS")

def bankers_round_percent(amount_cents: int, percent: int) -> int:
    return round(amount_cents * percent / 100)

with patch.object(tb, "percent_of_cents", side_effect=bankers_round_percent):
    try:
        tb.test_percent_of_cents_boundaries_and_rounding(25, 10, 3)
        print("MUTATION MISSED!")
    except AssertionError:
        print("Mutation (banker's round: 2.5 -> 2) CAUGHT -> AssertionError!")
PY
```

**How this works:**
- **209/209 tests pass** in ~0.13s with zero deprecation warnings and zero `mypy` issues across all 13 source files.
- **Replacing half-up integer math with Python's `round()`** turns `25 * 10% = 2.5` into `2` instead of `3`, immediately failing `test_percent_of_cents_boundaries_and_rounding(25, 10, 3)` with `AssertionError`.

## Lesson 23 — Fixtures, Temporary Databases and Integration Tests

**Folder:** `rebuild-2027/stage-05/lesson-23-fixtures-temporary-databases-and-integration-tests/`

In Lesson 23, you build real SQLite integration tests for `teamlunch/order_store.py` (`SQLiteOrderStore`) with pytest fixtures in `tests/conftest.py`, catch a module-scope shared-state isolation flaw on screen, refactor to a function-scoped `tmp_path` fixture with automatic `close()` teardown, and prove both reverse-order isolation and zero hits to `DEFAULT_DB_PATH` (`teamlunch_orders.db`).

### 1. Inspect the Lesson 23 starter baseline

```bash
cd rebuild-2027/stage-05/\
  lesson-23-fixtures-temporary-databases-and-integration-tests/\
  challenge/teamlunch
python3 -m pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
```

**How this works:**
- **`pytest` passes 209 existing tests** from Lesson 22 with zero warnings.
- **`mypy --disallow-untyped-defs teamlunch/`** confirms all 14 source files (including the new `teamlunch/order_store.py`) are strictly typed.

### 2. Commit 1 — Generate initial SQLite fixtures and integration tests

Open `teamlunch/order_store.py` and `teamlunch/order_entry.py`, then prompt Copilot Chat:

```text
Create pytest fixtures in tests/conftest.py and integration tests in
tests/test_order_store_integration.py for teamlunch/order_store.py
(SQLiteOrderStore). Reuse a module-scoped SQLite database fixture across
tests for speed, and write integration tests that save, load, list, update,
and delete TeamLunch Order objects built with build_order. Run pytest after
creating the files. Do not modify production code.
```

Stage and commit the initial draft as Commit 1 (214 tests passing):

```bash
git add tests/conftest.py tests/test_order_store_integration.py
git commit -m "test: add initial SQLite order_store fixtures and integration tests"
```

### 3. Catch the module-scope isolation flaw live & fix it in Commit 2

Inspect `tests/conftest.py`: `sqlite_db_path`, `sqlite_order_store`, and the shared `order_store` alias all use `scope="module"`. Prove the leak live:

```bash
python3 -c "from pathlib import Path; import tempfile; \
from teamlunch.order_store import SQLiteOrderStore; \
from teamlunch.order_entry import build_order; \
db = Path(tempfile.mkdtemp())/'shared.db'; s = SQLiteOrderStore(db); \
s.save_order(build_order('TL-LEAK-1','Ada',[('jollof',1)])); \
rows = s.list_orders(); s.close(); \
assert rows == [], f'ISOLATION FAILURE: leaked {len(rows)} order(s)'"
```

Replace the module-scoped fixtures and delete-loop workaround with one clean function-scoped fixture in `tests/conftest.py`:

```python
@pytest.fixture
def order_store(tmp_path):
    """Provide an isolated SQLite store for each test."""
    with SQLiteOrderStore(tmp_path / "teamlunch_test.db") as store:
        yield store
```

Update `tests/test_order_store_integration.py` to use `order_store`, add consecutive isolation tests (`test_first_order_store_starts_empty`, `test_second_order_store_starts_empty`), and add `test_default_database_is_not_created` proving `teamlunch_orders.db` is never created. Commit as Commit 2 (217 tests passing):

```bash
git add tests/conftest.py tests/test_order_store_integration.py
git commit -m "test: isolate SQLite fixtures with function-scoped tmp_path and teardown"
```

### 4. Final verification gate & reverse-order isolation proof

```bash
python3 -m pytest -v tests/test_order_store_integration.py
python3 -m pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
```

Verify `teamlunch_orders.db` is never created and tests pass in reverse order:

```bash
PYTHONPATH=. python3 - <<'PY'
from pathlib import Path
import subprocess, sys
from teamlunch.order_store import DEFAULT_DB_PATH

assert not Path(DEFAULT_DB_PATH).exists(), "Real DB file was created!"
print(f"Real DB check ({DEFAULT_DB_PATH}): ABSENT (clean)")

for target in [
    "tests/test_order_store_integration.py::test_second_order_store_starts_empty",
    "tests/test_order_store_integration.py::test_first_order_store_starts_empty",
]:
    subprocess.check_call([sys.executable, "-m", "pytest", "-q", target])
print("Reverse-order isolation run: PASS")
PY
```

**How this works:**
- **217/217 tests pass** with zero deprecation warnings and clean `mypy` across all 14 source files.
- **Every test receives its own `tmp_path / "teamlunch_test.db"`** and closes the SQLite connection automatically via `with SQLiteOrderStore(...) as store: yield store`.

---

## Lesson 24 — Mocks, Fakes and Testing External Services Safely

**Folder:** `rebuild-2027/stage-05/lesson-24-mocks-fakes-and-testing-external-services-safely/`  
**Resource:** `resources/mock-vs-fake-decision-card.pdf` (1-page decision card)

### 1. Inspect the External Service Client & Starter Baseline
```bash
cd rebuild-2027/stage-05/lesson-24-mocks-fakes-and-testing-external-services-safely/challenge/teamlunch
pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
```

**How this works:**
- `teamlunch/payment_notifier.py` defines three clean layers: `PaymentNotifier` (a `typing.Protocol`), `HTTPPaymentNotifier` (the thin `urllib.request.urlopen` webhook client), and `submit_order_with_notification` (saves the order to `SQLiteOrderStore` first, retries external notification up to `max_retries` times, logs a `WARNING` on every failure, and returns `CheckoutResult(notified=False, ...)` if all attempts fail so no confirmed lunch order is ever lost).
- Baseline starts at **217 passed**, 0 warnings, and clean strict `mypy` across **15 source files**.

### 2. Live Over-Mocking Demonstration (False Green vs. Real SQLite Failure)
In Commit 1 (`57813b4`), Copilot generates `tests/test_payment_notifier.py` including an over-mocked test (`test_submit_order_with_notification_uses_mocked_boundaries`) that passes `MagicMock()` for `store`.

Injecting a real bug — calling a nonexistent `store.flush_cache()` right after `store.save_order(order)` in `teamlunch/payment_notifier.py` — proves the trap directly inside `pytest`:

```bash
# Over-mocked MagicMock(store) test STILL PASSES GREEN despite broken code:
pytest -v tests/test_payment_notifier.py -k mocked_boundaries

# Real tmp_path SQLiteOrderStore test FAILS IMMEDIATELY with AttributeError:
pytest -v tests/test_payment_notifier.py -k retries

# Restore production file:
git checkout -- teamlunch/payment_notifier.py
```

**How this works:**
- `MagicMock()` silently invents any attribute accessed on it (`store.flush_cache()`), returning another mock and letting broken production code pass green.
- The real `order_store` fixture backed by `tmp_path / "teamlunch_test.db"` runs against the actual `SQLiteOrderStore` class and fails immediately with `AttributeError: 'SQLiteOrderStore' object has no attribute 'flush_cache'`.

### 3. Refactored Suite: `FakePaymentNotifier` + Real `order_store` + Boundary `patch`
In Commit 2 (`69cee24`), we replace the over-mocked store test with a hand-written in-memory `FakePaymentNotifier(PaymentNotifier)` plus the real `order_store` fixture, and keep `unittest.mock.patch` strictly at the external HTTP boundary (`teamlunch.payment_notifier.urlopen`):

```bash
cd rebuild-2027/stage-05/lesson-24-mocks-fakes-and-testing-external-services-safely/solution/teamlunch
pytest -v tests/test_payment_notifier.py
pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
```

**How this works:**
- **`HTTPPaymentNotifier` boundary tests (3 tests):** `patch("teamlunch.payment_notifier.urlopen", ...)` supplies a mocked context-manager response whose `read()` returns JSON bytes, plus `side_effect=TimeoutError(...)` and `side_effect=HTTPError(..., 503, ...)`. `mock_urlopen.assert_called_once_with(ANY, timeout=...)` checks the call count and timeout without making live network calls.
- **`submit_order_with_notification` workflow tests (4 tests):** use `FakePaymentNotifier` (records `(order_id, amount_cents, person)` in `self.sent` and replays scripted receipts or `PaymentNotificationError`s) paired with the real `order_store` fixture. Verifies `order_store.load_order(order.order_id) == order`, retry-then-succeed, persistent outage with `caplog.at_level(logging.WARNING)`, and `max_retries=0`.
- **Final check:** **224 passed in 0.22s**, 0 deprecation warnings, clean strict `mypy` across all 15 source files.

### 4. Line-by-Line: `FakePaymentNotifier`
```python
class FakePaymentNotifier(PaymentNotifier):
    def __init__(self, *responses: str | BaseException) -> None:
        self.responses = list(responses)
        self.sent: list[tuple[str, int, str]] = []

    def notify(self, order_id: str, amount_cents: int, person: str) -> str:
        self.sent.append((order_id, amount_cents, person))
        if not self.responses:
            raise AssertionError("FakePaymentNotifier has no scripted response")
        response = self.responses.pop(0)
        if isinstance(response, BaseException):
            raise response
        return response
```

**How this works:**
- `class FakePaymentNotifier(PaymentNotifier):` implements the same `PaymentNotifier` protocol as `HTTPPaymentNotifier`, so `submit_order_with_notification` treats it identically.
- `def __init__(self, *responses: str | BaseException) -> None:` accepts scripted receipt strings or exceptions as positional arguments and stores them in `self.responses`.
- `self.sent: list[tuple[str, int, str]] = []` starts empty for every fake instance and records every `(order_id, amount_cents, person)` call.
- `if not self.responses:` raises `AssertionError` if production code makes more notification attempts than expected.
- `response = self.responses.pop(0)` dequeues the next scripted outcome; if it is a `BaseException`, `notify` raises it to simulate a timeout or outage, otherwise it returns the receipt string.

### 5. Repeat the Mutation Check Against the Fixed Suite
Temporarily insert `store.flush_cache()` right after `store.save_order(order)` in `teamlunch/payment_notifier.py`, inspect the diff, and run the payment-notifier test file:

```bash
sed -i '/store.save_order(order)/a\    store.flush_cache()' \
  teamlunch/payment_notifier.py
git diff -U1 teamlunch/payment_notifier.py
pytest -q --tb=line tests/test_payment_notifier.py
git checkout -- teamlunch/payment_notifier.py && pytest -q tests/test_payment_notifier.py
```

**How this works:**
- `sed -i ... && git diff -U1` visibly inserts `store.flush_cache()` on line 89 right below `store.save_order(order)`.
- `pytest -q --tb=line tests/test_payment_notifier.py` fails all four `FakePaymentNotifier` + real `order_store` workflow tests with `AttributeError: 'SQLiteOrderStore' object has no attribute 'flush_cache'`, while the three HTTP boundary tests still pass (`4 failed, 3 passed`).
- `git checkout -- teamlunch/payment_notifier.py && pytest -q tests/test_payment_notifier.py` restores the file cleanly and brings all seven tests back to green (`7 passed`).

---

## Lesson 25 — Stage 5 Finale: Raise Coverage Meaningfully and Review AI-Generated Tests

**Folder:** `rebuild-2027/stage-05/lesson-25-raise-coverage-meaningfully-and-review-ai-generated-tests/`  
**Resource:** `resources/stage-5-cheat-sheet.pdf` (1-page Stage 5 Cheat Sheet, Lessons 21–25)

### 1. Measure the Baseline with Branch Coverage
```bash
cd rebuild-2027/stage-05/lesson-25-raise-coverage-meaningfully-and-review-ai-generated-tests/challenge/teamlunch
python -m coverage run --branch --source=teamlunch -m pytest -q
python -m coverage report --show-missing --precision=1
```

**How this works:**
- `coverage run --branch` records both statements and both directions of each decision. `--source=teamlunch` limits the measurement to application code.
- `coverage report --show-missing --precision=1` prints missing lines and partial branches.
- The recorded baseline is **224 passed** and **98.5%** combined coverage: 479 statements with 5 missed, and 120 branches with 4 partial.
- The gaps are `contracts.py` line 80 and lines 95-96, `payment_notifier.py` line 86, `reporting_core.py` line 45, and the partial branch `order_store.py` 101 to 99.

### 2. Show a Covered Line That Is Not Asserted
In the starter, line 40 of `teamlunch/payment_notifier.py` writes `"amount_cents": amount_cents` into the webhook payload. That line runs during the existing payment-notifier tests, but those tests never decode `request.data`.

```bash
# Change line 40 to: "amount_cents": 0,
pytest -q tests/test_payment_notifier.py
git checkout -- teamlunch/payment_notifier.py
```

**How this works:**
- The recorded run still reports **7 passed in 0.05s** after the payload amount is forced to 0.
- Line coverage can be complete while the assertion never checks the value that line produced.

### 3. Review the First Copilot Tests, Then Strengthen Them
Commit 1 (`aff7bd4`) adds `tests/test_stage5_coverage_review.py` (114 lines, 9 tests) with smoke assertions such as `assert result` and `assert len(orders) > 0`.

Commit 2 (`73e48f1`) strengthens that file to 144 lines and 10 tests. The strengthened payload test decodes the JSON body and checks the default timeout:

```python
request = mock_urlopen.call_args.args[0]
assert json.loads(request.data) == {
    "order_id": "TL-SMOKE",
    "amount_cents": 2500,
    "person": "Ada",
}
assert request.get_header("Content-type") == "application/json"
assert notifier.timeout_seconds == 3.0
```

**How this works:**
- `json.loads(request.data)` turns the bytes passed to `urlopen` into a dictionary, so a wrong `amount_cents` fails the equality check.
- `assert_called_once_with(ANY, timeout=3.0)` checks the call and the default timeout, but `ANY` does not inspect the JSON body. The decoded payload assertion is what catches the zero amount.
- Error-path tests also check side effects: after a negative `max_retries`, `order_store.load_order(...)` is `None` and `notifier.notify` was not called.
- `Order.from_dict` missing-key tests check `exc_info.value.__cause__` is a `KeyError`.
- The mid-iteration deletion test asserts `orders == [first]` instead of a length check.

### 4. Final Gate and Mutation Proof
```bash
cd rebuild-2027/stage-05/lesson-25-raise-coverage-meaningfully-and-review-ai-generated-tests/solution/teamlunch
python -m coverage run --branch --source=teamlunch -m pytest -W error::DeprecationWarning -q
python -m coverage report --show-missing --precision=1
mypy --disallow-untyped-defs teamlunch/
sed -i 's/: amount_cents,/: 0,/' teamlunch/payment_notifier.py
git diff -U1 teamlunch/payment_notifier.py
pytest -q --tb=line tests/test_stage5_coverage_review.py
git checkout -- teamlunch/payment_notifier.py
pytest -q tests/test_stage5_coverage_review.py
```

**How this works:**
- The recorded final suite is **234 passed in 0.36s**.
- Coverage is **100.0%**: 479 statements, 0 missed, 120 branches, 0 partial.
- Strict mypy reports **Success: no issues found in 15 source files**.
- After the mutation, the strengthened file reports **1 failed, 9 passed**. The failing test is `test_http_payment_notifier_sends_payment_payload`.
- Restoring the file returns **10 passed**.

---

## Lesson 26 — Reading Tracebacks and Asking Copilot for Hypotheses

**Folder:** `rebuild-2027/stage-06/lesson-26-reading-tracebacks-and-asking-copilot-for-hypotheses/`  
**Resource:** `resources/debugging-loop-diagram.pdf` (1-page Evidence-First Debugging Loop Diagram)

### 1. Trigger the Failure with a Full Traceback
```bash
cd rebuild-2027/stage-06/lesson-26-reading-tracebacks-and-asking-copilot-for-hypotheses/challenge/teamlunch
pytest tests/test_order_totals_debug.py -k promo_tax_and_tip
```

**How this works:**
- Running `pytest` without `--tb=line` prints the full 4-frame traceback so you can read it backward from the crash site to your application code.
- Bottom line (error): `TypeError: '<' not supported between instances of 'str' and 'int'`.
- Last frame: `teamlunch/pricing_engine.py:68` (`if quantity < 0 or unit_cents < 0:`).
- Caller chain upward: `calculate_order_pricing` (`pricing_engine.py:102`) -> `build_checkout_summary` (`order_totals.py:33`) -> `test_order_totals_debug.py:17`.

### 2. Ask Copilot for Ranked Hypotheses (Zero Edits) & Test Live in the REPL
Paste the verbatim traceback into Copilot Chat with `#file:teamlunch/order_totals.py` and `#file:teamlunch/pricing_engine.py`, explicitly forbidding edits and requesting 3 ranked hypotheses with 1-line checks.

```bash
# Hypothesis 1 check (numeric strings from Order.from_dict?):
python -c "from teamlunch.contracts import Order; \
  o = Order.from_dict({'order_id': 'TL-2601', 'person': 'Ada', \
  'lines': [{'item_id': 'jollof', 'quantity': 2, 'unit_price_cents': 1250}]}); \
  print(o.lines, type(o.lines[0].quantity), type(o.lines[0].unit_price_cents))"

# Hypothesis 2 check (wrong tuple field in extract_pricing_items?):
python -c "from teamlunch.contracts import Order; \
  from teamlunch.order_totals import extract_pricing_items; \
  o = Order.from_dict({'order_id': 'TL-2601', 'person': 'Ada', \
  'lines': [{'item_id': 'jollof', 'quantity': 2, 'unit_price_cents': 1250}]}); \
  items = extract_pricing_items(o); print(items, type(items[0][0]))"
```

**How this works:**
- Check 1 prints `<class 'int'> <class 'int'>` — rejecting the hypothesis that `Order.from_dict` left numeric strings.
- Check 2 prints `[('jollof', 1250)] <class 'str'>` — confirming that `extract_pricing_items` passed `line.item_id` instead of `line.quantity`.

### 3. Minimal Fix, Static Type Guard & Verification Gate
In commit `8baf134`, `extract_pricing_items` in `teamlunch/order_totals.py` is fixed to return `[(line.quantity, line.unit_price_cents) for line in order.lines]` and its return type is tightened from `list[Any]` to `list[tuple[int, int]]`:

```bash
cd rebuild-2027/stage-06/lesson-26-reading-tracebacks-and-asking-copilot-for-hypotheses/solution/teamlunch
pytest -v tests/test_order_totals_debug.py
pytest -W error::DeprecationWarning -q
mypy --disallow-untyped-defs teamlunch/
```

**How this works:**
- All **3** targeted checkout summary tests and all **237** suite tests pass with zero deprecation warnings.
- `mypy --disallow-untyped-defs teamlunch/` passes across **16 source files** — and temporarily swapping `line.quantity` back to `line.item_id` now triggers an immediate `mypy` type error on line 11 before `pytest` even runs.


## Lesson 27 — Debugging with Breakpoints, the Debugger and Copilot Chat

**Folder:** `rebuild-2027/stage-06/lesson-27-debugging-with-breakpoints-the-debugger-and-copilot-chat/`  
**Resource:** `resources/vscode-debugger-quick-reference.pdf` (1-page VS Code Debugger Quick Reference)

### 1. Reproduce the Silent Logic Bug
```bash
cd rebuild-2027/stage-06/lesson-27-debugging-with-breakpoints-the-debugger-and-copilot-chat/challenge/teamlunch
pytest -v tests/test_group_discounts_debug.py
```

**How this works:**
- The starter computes each line discount before adding that line to `running_subtotal`.
- There is no crash and no exception inside `teamlunch/group_discounts.py`. Two tests fail with wrong totals: `assert 200 == 300` and `assert 0 == 200`. One test, the below-threshold case, passes.
- `.vscode/launch.json` launches `debugpy` with `module` set to `pytest` and `args` `["-v", "tests/test_group_discounts_debug.py"]`, `console` `integratedTerminal`, and `justMyCode` true. The Testing panel lists the three tests with **Debug Test**.

### 2. Pause on the Failing Iteration
In `apply_tiered_item_discounts`:
- Put a logpoint on the assignment that follows `line_subtotal = quantity * unit_cents`, with the message `idx={idx} item={name} line={line_subtotal} running={running_subtotal}`. A logpoint on the assignment line itself fires before `line_subtotal` exists.
- Put a conditional breakpoint on the discount line with condition `idx == 2`.
- Add the Watch expression `running_subtotal + line_subtotal`.
- Press F5 to launch **Pytest: Group Discounts Debug**.

**How this works:**
- The Debug Console logs iteration 0 (`jollof`, line 3000, running 0) and iteration 1 (`suya`, line 1500, running 3000) without pausing.
- Execution pauses at `idx == 2`, item `plantain`, `line_subtotal` 1000. Variables show `running_subtotal` 4500 because the current line has not been added yet. Watch shows `running_subtotal + line_subtotal` = 5500, already past the 5000-cent threshold, while `discount` is 0.
- F11 steps into `compute_line_discount_cents`. The Call Stack shows that function on top of `apply_tiered_item_discounts`, and `cumulative_subtotal` is 4500, so it returns 0.
- Shift+F11 steps out and F10 steps over. In the Debug Console, `compute_line_discount_cents(line_subtotal, running_subtotal + line_subtotal)` returns 100.

### 3. Ask Copilot Chat, Verify, and Apply the Minimal Fix
Paste the observed values into Copilot Chat with `#file:teamlunch/group_discounts.py`: item plantain, `line_subtotal` 1000, `running_subtotal` 4500, `running_subtotal + line_subtotal` 5500, actual discount 0, expected discount 100. Ask why this happened and for the minimal fix.

**How this works:**
- Copilot's explanation matches the debugger: `running_subtotal` was incremented after the discount call, so the threshold-crossing item was evaluated against the old subtotal.
- The minimal fix moves `running_subtotal += line_subtotal` one line earlier, above `discount = compute_line_discount_cents(...)`.
- The recorded commit is `43b713b` (`fix: update running_subtotal before computing tiered line discount`).

```bash
cd rebuild-2027/stage-06/lesson-27-debugging-with-breakpoints-the-debugger-and-copilot-chat/solution/teamlunch
pytest -v tests/test_group_discounts_debug.py
pytest -q
mypy --disallow-untyped-defs teamlunch/
```

**How this works:**
- The targeted file reports **3 passed**.
- The full suite reports **240 passed**.
- `mypy --disallow-untyped-defs teamlunch/` reports success across **17 source files**.


## Lesson 28 — Writing a Regression Test Before the Fix

**Folder:** `rebuild-2027/stage-06/lesson-28-writing-a-regression-test-before-the-fix/`  
**Resource:** `resources/regression-test-recipe.pdf` (1-page Regression Test Recipe)

### 1. Read Issue #42 and Reproduce It
```bash
cd rebuild-2027/stage-06/\
lesson-28-writing-a-regression-test-before-the-fix/\
challenge/teamlunch
pytest -v tests/test_delivery_schedule.py
python -c "from datetime import datetime, timezone; \
from teamlunch.delivery_schedule import schedule_delivery_date; \
print(schedule_delivery_date(datetime(2027, 3, 9, 23, 30, \
tzinfo=timezone.utc), utc_offset_hours=1))"
```

**How this works:**
- `BUG_REPORT_ISSUE_42.md` says a Lagos customer (UTC+1) ordered at 23:30 UTC on Tuesday, 2027-03-09. Local time was 00:30 on Wednesday, 2027-03-10, before the 10:30 cutoff. Expected delivery date: `2027-03-10`. Actual: `2027-03-09`.
- The Friday edge case is 23:30 UTC on 2027-03-12, which is 00:30 local Saturday and should roll to Monday, `2027-03-15`.
- The three existing tests only cover daytime orders, so they pass: **3 passed**. The full starter suite reports **243 passed**.
- The one-line reproduction prints `2027-03-09`, so the bug is confirmed on this machine before any production edit.
- Why write the failing test first: it turns the ticket into an automated reproduction, the red-to-green flip proves the fix, and the test stays in the suite so the bug cannot return unnoticed.

### 2. Draft the Regression Tests with Copilot Chat and Review Them
In Copilot Chat, with `tests/test_delivery_schedule.py` open, the prompt names the bug ticket and the production file:

```text
From BUG_REPORT_ISSUE_42.md and
teamlunch/delivery_schedule.py, draft 2 pytest
regression tests named after issue_42 with exact
date assertions for Tuesday 23:30 UTC -> 2027-03-10
and Friday 23:30 UTC -> 2027-03-15.
Do not edit production code.
```

**How this works:**
- The prompt gives Copilot the ticket facts and forbids production edits, so the draft is a test, not a fix.
- Review checklist: the test must fail for the right reason, the assertions must be exact `date` objects rather than loose checks, and the name must identify Issue #42.
- Copilot's draft used names beginning `test_issue_42_midnight_crossing_...` and the ticket inputs `datetime(2027, 3, 9, 23, 30, tzinfo=timezone.utc)` and `datetime(2027, 3, 12, 23, 30, tzinfo=timezone.utc)`.
- The tests committed in the solution are:

```python
def test_issue_42_order_just_before_midnight_utc_uses_local_date() -> None:
    """Issue #42: 23:30 UTC Tuesday is 00:30 local Wednesday (UTC+1) -> same local day."""
    placed = datetime(2027, 3, 9, 23, 30, tzinfo=timezone.utc)
    assert schedule_delivery_date(placed, utc_offset_hours=1) == date(2027, 3, 10)


def test_issue_42_friday_before_midnight_utc_rolls_to_monday() -> None:
    """Issue #42 edge case: 23:30 UTC Friday is 00:30 local Saturday -> Monday."""
    placed = datetime(2027, 3, 12, 23, 30, tzinfo=timezone.utc)
    assert schedule_delivery_date(placed, utc_offset_hours=1) == date(2027, 3, 15)
```

- `placed` copies the ticket timestamp, including `tzinfo=timezone.utc`, so the test is the reported case rather than a nearby daytime case.
- `== date(2027, 3, 10)` and `== date(2027, 3, 15)` are exact expected dates from the ticket.

```bash
pytest -v tests/test_delivery_schedule.py
```

**How this works:**
- On the starter this reports **2 failed, 3 passed**.
- The failures are readable: `AssertionError` because `date(2027, 3, 9) != date(2027, 3, 10)`, and March 12 does not equal March 15. The tests fail for the reported reason, not because of an import error or a crash.

### 3. Apply the Minimal Fix and Verify
Ask Copilot Chat for the minimal fix in `teamlunch/delivery_schedule.py`. The buggy line initializes the delivery date from the UTC date:

```python
delivery = utc_dt.date()
```

The fix uses the local date that was already computed for the cutoff check:

```python
delivery = local_dt.date()
```

**How this works:**
- `utc_dt = placed_at_utc.astimezone(timezone.utc)` normalizes the timestamp.
- `local_dt = utc_dt + timedelta(hours=utc_offset_hours)` is the customer's local time. The 10:30 cutoff already uses `local_dt`.
- For daytime orders, `utc_dt.date()` and `local_dt.date()` are the same day, which is why the original three tests stayed green.
- At 23:30 UTC with UTC+1, `local_dt` is 00:30 on the next calendar day, so starting from `utc_dt.date()` returns yesterday.
- After the cutoff, the function still adds one day, and `_next_business_day` still skips Saturday and Sunday. That is why the Friday-night case lands on Monday.

```bash
pytest -v tests/test_delivery_schedule.py
pytest -q
mypy --disallow-untyped-defs teamlunch/
```

**How this works:**
- Targeted tests: **5 passed**.
- Full suite: **245 passed**.
- `mypy --disallow-untyped-defs teamlunch/`: **Success: no issues found in 18 source files**.

### 4. Mutation Check and Commit
```bash
git checkout -- teamlunch/delivery_schedule.py
pytest -v tests/test_delivery_schedule.py
git checkout HEAD -- teamlunch/delivery_schedule.py
pytest -v tests/test_delivery_schedule.py
git diff teamlunch/delivery_schedule.py
git add teamlunch/delivery_schedule.py tests/test_delivery_schedule.py
git commit -m "fix(delivery): use local date for midnight-crossing orders (fixes #42)"
git log -1 --stat
```

**How this works:**
- `git checkout -- teamlunch/delivery_schedule.py` restores only the production file to the buggy `utc_dt.date()` version. The new regression tests stay in place.
- Pytest turns red again with the same two AssertionErrors, while the three daytime tests still pass. That proves the new tests guard this bug.
- Restoring the fix returns **5 passed**.
- The recorded commit is `7b2aa3f` (`fix(delivery): use local date for midnight-crossing orders (fixes #42)`). `git log -1 --stat` shows both `teamlunch/delivery_schedule.py` and `tests/test_delivery_schedule.py`.

## Lesson 29 — Fixing Failing Tests and CI Errors with Copilot

**Folder:** `rebuild-2027/stage-06/lesson-29-fixing-failing-tests-and-ci-errors-with-copilot/`  
**Resource:** `resources/ci-debugging-checklist.pdf` (1-page CI Debugging Checklist)

### 1. See the Local Pass, Then Push the Feature Branch
```bash
cd rebuild-2027/stage-06/\
lesson-29-fixing-failing-tests-and-ci-errors-with-copilot/\
challenge/teamlunch
pytest -v tests/test_receipt_formatter.py
git push -u origin feat/lesson-29-receipt-ci
```

**How this works:**
- `.github/workflows/ci.yml` runs on pushes to branches named `feat/**`. The job uses `ubuntu-latest` and Python 3.13, then runs `pytest -v`, `mypy --disallow-untyped-defs teamlunch/`, and `ruff check --select F teamlunch/`.
- `format_receipt_time` calls `placed_at_utc.astimezone()` with no timezone argument. That converts to the host operating system's timezone.
- On a UTC+1 machine the three receipt tests pass. On the GitHub Actions runner the clock is UTC, so the same tests fail. This is an environment difference, not a random CI failure.
- Other common causes of "passes locally, fails in CI" are a missing dependency in requirements, a Python-version difference in a matrix, and a test-order dependency.

### 2. Read the First Real CI Error and Reproduce It Locally
Open the failed TeamLunch CI run on GitHub. The run summary shows `Status: Failure`. The job log itself asks you to sign in, so the public annotations are the readable failure record. They include `pytest failure (ubuntu-latest UTC+0000)` and the assertion text.

```text
AssertionError: assert '2027-03-09 23:30' == '2027-03-10 00:30'
AssertionError: assert '2027-03-09 10:15' == '2027-03-09 11:15'
```

```bash
TZ=UTC pytest -v tests/test_receipt_formatter.py
```

**How this works:**
- Start at the first real error, not the final exit code.
- Both failures are shifted backward by exactly one hour. CI formatted the timestamp in UTC, while the local machine formatted it in UTC+1.
- `TZ=UTC` makes the local process use the runner timezone, so the same two tests fail locally: **2 failed, 1 passed**.

### 3. Ask Copilot Chat, Verify the Hypothesis, and Fix the Root Cause
Paste the CI failure into Copilot Chat and ask for root-cause hypotheses and a minimal fix that does not skip the test.

```text
This test passes locally and fails in GitHub Actions
on ubuntu-latest, where the timezone is UTC.
Here is the failure log. Give root-cause hypotheses
and a minimal fix. Do not skip the test.
```

The buggy line is:

```python
local_dt = placed_at_utc.astimezone()
```

The recorded fix is:

```python
from datetime import datetime, timedelta, timezone

def format_receipt_time(placed_at_utc: datetime, utc_offset_hours: int = 1) -> str:
    """Format an order timestamp for the kitchen receipt header."""
    if placed_at_utc.tzinfo is None:
        raise ValueError("placed_at_utc must be timezone-aware")
    local_dt = placed_at_utc.astimezone(timezone(timedelta(hours=utc_offset_hours)))
    return local_dt.strftime("%Y-%m-%d %H:%M")
```

**How this works:**
- Copilot's useful hypothesis is that `astimezone()` with no argument uses the host timezone. Check that line yourself before accepting it.
- `timezone(timedelta(hours=utc_offset_hours))` is an explicit UTC+1 zone, so the conversion no longer depends on the machine clock.
- `utc_offset_hours: int = 1` keeps the kitchen timezone visible in the function signature.
- Do not mark the test skipped. The test is correctly describing the receipt contract.

```bash
TZ=UTC pytest -v tests/test_receipt_formatter.py
```

**How this works:**
- After the timezone fix, the three receipt tests pass under UTC: **3 passed**.

### 4. Update the Test Only When the Spec Changed on Purpose
`RECEIPT_SPEC_CHANGE.md` says Operations intentionally changed the summary line from `Total: $` to `Total (USD): $`.

```python
return f"Order {order_id} | Total (USD): ${total_usd:.2f}"
```

```bash
TZ=UTC pytest -v tests/test_receipt_formatter.py
```

**How this works:**
- After the production label changes, `test_format_receipt_summary_currency_label` fails because it still expects `Order ORD-104 | Total: $18.50`.
- Decision rule: if the behavior contract did not change, fix the production code. If a written spec changed the contract on purpose, update the production code to match the spec, then update the test so it locks in the new contract.
- Here the spec changed, so the assertion becomes:

```python
assert format_receipt_summary("ORD-104", 18.5) == "Order ORD-104 | Total (USD): $18.50"
```

### 5. Run the Three CI Gates, Push, and Confirm Green
```bash
TZ=UTC pytest -q
mypy --disallow-untyped-defs teamlunch/
ruff check --select F teamlunch/
git add teamlunch/receipt_formatter.py tests/test_receipt_formatter.py
git commit -m "fix(receipt): use explicit timezone and USD summary label"
git push
```

**How this works:**
- `TZ=UTC pytest -q` runs the full suite in the CI timezone. The recorded solution reports **248 passed**.
- `mypy --disallow-untyped-defs teamlunch/` reports **Success: no issues found in 19 source files**.
- `ruff check --select F teamlunch/` reports **All checks passed!**.
- The recorded commit is `6c87201`. The following TeamLunch CI run on `feat/lesson-29-receipt-ci` finished with `Status: Success`, and the annotations show pytest passed under `ubuntu-latest UTC+0000`, mypy clean, and ruff clean.

## Lesson 30 — Stage 6 Finale: Documentation, Docstrings, README and API Docs

**Folder:** `rebuild-2027/stage-06/lesson-30-stage-6-finale-documentation-docstrings-readme-and-api-docs/`  
**Resource:** `resources/stage-6-cheat-sheet.pdf` (1-page Stage 6 Cheat Sheet, Lessons 26–30)

### 1. Review Copilot Docstrings Against the Real Code
Ask Copilot Chat for Google-style docstrings with Args, Returns, Raises, and runnable doctest Examples. Then check three defects before you keep a line:

- Wrong types: TeamLunch discount and pricing helpers use integer cents, while `format_receipt_summary` takes a float total in US dollars.
- Invented behavior: delete claims about rounding, caching, or defaults that the function body does not perform.
- Missing Raises: `format_receipt_time` and `schedule_delivery_date` raise `ValueError` when `placed_at_utc` is naive, and `build_checkout_summary` raises `ValueError` when the order payload fails validation.

A verified Google-style docstring looks like this:

```python
def format_receipt_time(placed_at_utc: datetime, utc_offset_hours: int = 1) -> str:
    """Format an order timestamp for the kitchen receipt header.

    Args:
        placed_at_utc: Timezone-aware UTC datetime when placed.
        utc_offset_hours: Fixed kitchen offset from UTC in hours.

    Returns:
        Formatted timestamp string in YYYY-MM-DD HH:MM format.

    Raises:
        ValueError: If placed_at_utc has no timezone info.

    Examples:
        >>> from datetime import datetime, timezone
        >>> dt = datetime(2027, 3, 9, 23, 30, tzinfo=timezone.utc)
        >>> format_receipt_time(dt)
        '2027-03-10 00:30'
    """
```

**How this works:**
- The summary line states what the function does, not how a caller might wish it worked.
- `Args` names each parameter and its real type. `placed_at_utc` must be timezone-aware, and `utc_offset_hours` is an integer hour offset.
- `Raises` records the contract callers can hit. The example uses `2027-03-09 23:30` UTC, which becomes `2027-03-10 00:30` at UTC+1, matching the Lesson 29 timezone fix.
- The `>>>` lines are doctest examples. They are documentation only if they actually run.

### 2. Run the Two Documentation Truth Gates
```bash
cd rebuild-2027/stage-06/lesson-30-stage-6-finale-documentation-docstrings-readme-and-api-docs/solution/teamlunch
ruff check --select D --config 'lint.pydocstyle.convention = "google"' \
  teamlunch/order_totals.py teamlunch/group_discounts.py \
  teamlunch/receipt_formatter.py
TZ=UTC pytest --doctest-modules teamlunch/ tests/ -q
```

**How this works:**
- `ruff check --select D` enables pydocstyle docstring rules. `lint.pydocstyle.convention = "google"` checks Google-style section names and layout.
- `--doctest-modules` makes pytest execute the examples inside module docstrings, then run the normal test suite.
- `TZ=UTC` keeps the process in the same timezone used by the Lesson 29 CI checks.

### 3. Upgrade the README and Run Every Command
The old TeamLunch README still described the Stage 2, Lesson 9 solution and 55 passing tests. The recorded 2027 README lists setup, testing, typing, docstring lint, and local API docs.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt pytest mypy ruff pdoc
TZ=UTC pytest --doctest-modules teamlunch/ tests/ -q
mypy --disallow-untyped-defs teamlunch/
ruff check --select F,D --config 'lint.pydocstyle.convention = "google"' \
  teamlunch/order_totals.py teamlunch/group_discounts.py \
  teamlunch/receipt_formatter.py
```

**How this works:**
- Never publish a README command you have not executed.
- The recorded lesson run reports the full suite plus doctests passing, strict mypy clean across 19 source files, and ruff clean on the three documented modules.
- The README CI badge points at the TeamLunch workflow. A badge is only useful when the commands it represents still pass.

### 4. Generate Local HTML API Docs and Commit
```bash
python -m pdoc teamlunch.order_totals \
  teamlunch.group_discounts teamlunch.receipt_formatter \
  -o docs/api
git add teamlunch/order_totals.py teamlunch/group_discounts.py teamlunch/receipt_formatter.py README.md
git commit -m "docs(stage-06): add verified Google docstrings, doctests, and 2027 README"
```

**How this works:**
- `pdoc` reads the source and writes HTML under `docs/api`. Open `docs/api/index.html` locally. The pages show the Google-style Args, Returns, Raises, and Examples from the verified docstrings.
- `docs/api/` is listed in `.gitignore`, so the generated HTML stays a local artifact. The commit records the source docstrings and the README.
- The recorded documentation commit in the lesson lab is `b2e66d3`.

### 5. Stage 6 Challenge
In `challenge/teamlunch/`, add verified Google-style docstrings with Raises and runnable doctests to `teamlunch/delivery_schedule.py`, pass the ruff D rules and `pytest --doctest-modules`, and regenerate the pdoc HTML. Compare your file with `solution/teamlunch/teamlunch/delivery_schedule.py`.

```bash
cd ../solution/teamlunch
ruff check --select F,D --config 'lint.pydocstyle.convention = "google"' \
  teamlunch/delivery_schedule.py teamlunch/order_totals.py \
  teamlunch/group_discounts.py teamlunch/receipt_formatter.py
TZ=UTC pytest --doctest-modules teamlunch/ tests/ -q
```

**How this works:**
- The solution documents `_next_business_day` and `schedule_delivery_date`, including `Raises: ValueError` for a naive timestamp.
- The solution suite plus doctests reports **257 passed**.


## Lesson 31 — Agent Mode Explained: Ask, Plan and Agent in VS Code

**Folder:** `rebuild-2027/stage-07/lesson-31-agent-mode-explained-ask-plan-and-agent-in-vs-code/`  
**Resource:** `resources/ask-vs-plan-vs-agent-card.pdf` (1-page Ask vs Plan vs Agent card)

### 1. Pick the Mode Before You Press Enter
The same TeamLunch task is used for all three modes: add `format_kitchen_note(order_id, delivery_date)` to `teamlunch/receipt_formatter.py`.

- **Ask** answers. It can explain the change and propose code in chat, and it does not edit the project.
- **Plan** designs. It writes a reviewable plan and waits. It does not edit files until you choose **Implement Plan**.
- **Agent** changes the project. It edits files, can run commands, and leaves a checkpoint you can restore.

On the Copilot harness, the mode picker lists **Agent**, **Ask**, and **Configure Custom Agents**. **Plan** is not in that picker. Plan is an Agent mode, in the menu under the chat input that starts on **Interactive**, next to **Autopilot**.

### 2. Ask Mode Explains Without Editing
Focus the chat input and press `Ctrl+.` to open the mode picker, then choose **Ask**. Send:

```text
Explain how to add format_kitchen_note(order_id, delivery_date) to teamlunch/receipt_formatter.py. Do not edit any files.
```

Then check the workspace:

```bash
git status
```

**How this works:**
- Ask is a conversation. The answer can include the function, but the editor and the working tree stay unchanged.
- In the Lesson 31 recording, `git status` reported a clean working tree after the Ask reply.

### 3. Plan Mode Writes a Plan and Waits
Switch the mode picker back to **Agent**. Open the Agent mode control under the chat input and choose **Plan**. Send the same kitchen-note task. Review the plan, and open **Open Full Plan** if you want the whole design.

```bash
git status
```

**How this works:**
- Plan may ask a clarifying question before it writes the plan.
- The review panel offers **Review Plan**, **Open Full Plan**, **Approve Plan Only**, and **Reject**.
- **Approve Plan Only** accepts the design without starting the edits.
- In the Lesson 31 recording, `git status` was still clean while the plan was waiting for approval.

### 4. Implement the Plan with Agent
On the review panel, open the dropdown beside **Approve Plan Only** and choose **Implement Plan**. Agent then edits the project.

The recorded implementation adds this function:

```python
def format_kitchen_note(order_id: str, delivery_date: date) -> str:
    """Format a kitchen note with the order ID and delivery date."""
    return f"Kitchen: {order_id} | Delivery: {delivery_date.isoformat()}"
```

It also adds `test_format_kitchen_note` to `tests/test_receipt_formatter.py`. Verify the result yourself:

```bash
cd rebuild-2027/stage-07/lesson-31-agent-mode-explained-ask-plan-and-agent-in-vs-code/solution/teamlunch
TZ=UTC pytest tests/test_receipt_formatter.py --doctest-modules teamlunch/receipt_formatter.py -q
git diff --stat
```

**How this works:**
- `delivery_date.isoformat()` formats the date as `YYYY-MM-DD`, so the example returns `Kitchen: ORD-104 | Delivery: 2027-03-10`.
- The recorded Agent change touched 2 files, with 28 insertions and 2 deletions.
- The focused receipt formatter tests plus the module doctests report **7 passed**.

### 5. Keep the Edit or Restore the Checkpoint
After Agent edits, the changed files show **Keep** and **Undo**. Keep accepts the edits. Undo discards them.

To roll the workspace back to the checkpoint from before the request, open the Command Palette and run **Chat: Restore Last Checkpoint**. Confirm the dialog, then check:

```bash
git status
```

**How this works:**
- Restore Last Checkpoint removes the last request and undoes the edits Agent made to the working set.
- In the Lesson 31 recording, the kitchen-note function disappeared and `git status` was clean again.

### 6. Practice
In `challenge/teamlunch/`, repeat the same task in Ask, then in Plan, then with Implement Plan. Compare `git status` after each mode. Use the Ask vs Plan vs Agent card to decide which mode fits the next task. Compare your files with `solution/teamlunch/`.


## Lesson 32 — Plan First: Designing a Feature with the Plan Agent

**Folder:** `rebuild-2027/stage-07/lesson-32-plan-first-designing-a-feature-with-the-plan-agent/`  
**Resource:** `resources/plan-template.pdf` (1-page Plan template)

### 1. Plan Before Any File Changes
Lesson 31 showed that Ask answers, Plan designs, and Agent changes the project. Lesson 32 stays with Plan long enough to review and refine the design.

A useful plan names:
- the problem in one sentence
- the files it expects to touch
- the steps in order, including the helper to reuse
- the checks that prove the work is done
- the behavior that must not change

If a step is vague, refine the plan while the files are still untouched.

### 2. The Group-Order Feature
TeamLunch already has `split_bill_even` in `teamlunch/billing.py`. It splits an integer cent total across a number of people and gives leftover cents to the first people.

The new helper should return one share per named person:

```python
def split_group_order(total_cents: int, people: list[str]) -> list[tuple[str, int]]:
    """Split a total evenly and pair each person with their share in input order."""
    shares = split_bill_even(total_cents, len(people))
    return list(zip(people, shares))
```

The plan should reuse `split_bill_even`, keep the names in input order, reject an empty list and a negative total, add focused tests, and leave `split_bill_even` and `split_with_tip` unchanged. One remainder check is 1000 cents across three people, expecting 334, 333, and 333.

### 3. Switch Agent to Plan and Send the Request
Keep **Agent** selected. Open the Agent mode control under the chat input and change **Interactive** to **Plan**. Then send a request such as:

```text
Design split_group_order(total_cents, people) for a TeamLunch
group order. Reuse split_bill_even, pair each name with its
share, and include focused tests. Do not edit any files yet.
```

**How this works:**
- Plan is an Agent mode, in the menu under the chat input, next to Interactive.
- Plan may ask a clarifying question before it writes the plan.
- Do not approve implementation yet.

### 4. Read the Full Plan
When the review panel appears, choose **Open Full Plan** and read the plan line by line. Look for the function name, the inputs, the return value, the remainder rule, and the tests. Also look for anything the plan invented, or any existing function it wants to rewrite.

```bash
git status
```

**How this works:**
- In the Lesson 32 recording, `git status` stayed clean while the plan was open, because Plan designs and does not edit.
- The refined plan reused `split_bill_even` without another remainder algorithm, kept the original name order, and named `teamlunch/billing.py` and `tests/test_billing.py`.

### 5. Refine the Plan with Feedback
Use the feedback box on the review panel, then **Submit Feedback**. Ask for the missing corrections:

- Reuse `split_bill_even` instead of writing a second remainder algorithm.
- Keep each name paired with its share in the original order.
- Add a focused test for 1000 cents across three people, expecting 334, 333, and 333.
- Leave `split_bill_even` and `split_with_tip` unchanged.
- Raise `ValueError` for an empty list of people.

Read the updated plan again and compare it with those requests. The files should still be unchanged.

### 6. Hand the Refined Plan to Agent
On the review panel, the main button is **Implement Plan**. The dropdown beside it offers **Implement with Autopilot** and **Approve Plan Only**. **Approve Plan Only** accepts the design without starting the edits.

Choose **Implement Plan** so Agent receives the refined design. Watch which files Agent opens. Do not treat the handoff as the finished feature. Lesson 33 follows the implementation through multi-file edits, terminal commands, and self-correction.

The recorded Agent result, after the handoff, adds `split_group_order` and focused tests. Verify that result yourself:

```bash
cd rebuild-2027/stage-07/lesson-32-plan-first-designing-a-feature-with-the-plan-agent/solution
TZ=UTC pytest -q tests/test_billing.py
git diff --stat
```

**How this works:**
- The recorded change touched 2 files, with 34 insertions and 1 deletion.
- The focused billing tests in the solution report **16 passed**.
- The challenge starter still reports **12 passed**, and it does not contain `split_group_order`.

### 7. Practice
In `challenge/teamlunch/`, switch to Plan, ask for the group-order design, read the full plan, refine it, and confirm `git status` is clean before you choose **Implement Plan**. Fill in the Plan template from the lesson resources. Compare your files with `solution/`.


## Lesson 33 — Agent Mode in Action: Multi-File Edits, Terminal Commands and Self-Correction

**Folder:** `rebuild-2027/stage-07/lesson-33-agent-mode-in-action-multi-file-edits-terminal-commands-and-self-correction/`

### 1. Continue from the Lesson 32 Handoff
Lesson 32 stopped when the refined group-order plan was handed to Agent with **Implement Plan**. In that recording, Agent edited `teamlunch/billing.py` and `tests/test_billing.py`, then reported focused billing tests: **16 passed**, with 2 files changed (+34, −1).

Lesson 33 reviews that result, then records a live Agent follow-up. The follow-up is a real multi-file task. It is not a staged test failure.

### 2. Review Each Changed File
A multi-file change is useful only if each file still matches the plan. The refined plan named two files: `teamlunch/billing.py` and `tests/test_billing.py`.

```bash
git diff --stat
```

**How this works:**
- After the Lesson 32 handoff, the recorded diff is `billing.py` +6 and `tests/test_billing.py` +29/−1.
- The summary is 2 files changed, 34 insertions, 1 deletion.
- `split_bill_even` and `split_with_tip` are not rewritten.

### 3. Read split_group_order Line by Line

```python
def split_group_order(total_cents: int, people: list[str]) -> list[tuple[str, int]]:
    """Split a total evenly and pair each person with their share in input order."""
    shares = split_bill_even(total_cents, len(people))
    return list(zip(people, shares))
```

**How this works:**
- The function asks `split_bill_even` for one share per person.
- `zip` pairs each name with its share in input order.
- For 1000 cents across Ada, Ben, and Cleo, the shares are 334, 333, and 333.

### 4. Read the Focused Tests
- Remainder: 1000 cents across Ada, Ben, and Cleo gives 334, 333, and 333, and the shares sum to 1000.
- Exact and zero: 600 across Ada and Ben gives 300 and 300; a zero total gives 0 and 0.
- Duplicate names: 3 cents across `["Ada", "Ada"]` gives 2 and 1, and both names stay.
- Invalid inputs: an empty list and a negative total raise `ValueError`.

### 5. Live Agent Follow-up
In Agent mode, the recorded follow-up asks Agent to make a blank or whitespace-only name raise `ValueError` mentioning name, update the docstring, add focused tests in `tests/test_billing.py`, reject duplicate names with `ValueError`, leave `split_bill_even` and `split_with_tip` unchanged, and run pytest, strict mypy, and ruff in the integrated terminal before finishing.

The duplicate-name request is an honest conflict, because the earlier focused test kept duplicate names. In the recording, Agent noted that conflict and replaced the retaining test before the first check. Pytest therefore did not fail on duplicate names.

Agent edited both `teamlunch/billing.py` and `tests/test_billing.py`. The follow-up helper is:

```python
def split_group_order(total_cents: int, people: list[str]) -> list[tuple[str, int]]:
    """Split a total in input order; reject blank or duplicate names with ValueError."""
    shares = split_bill_even(total_cents, len(people))
    if any(not name.strip() for name in people):
        raise ValueError("name must not be blank")
    if len(set(people)) != len(people):
        raise ValueError("duplicate names are not allowed")
    return list(zip(people, shares))
```

### 6. Terminal Approval, Ruff Failure, and Self-Correction
Agent asks to create and run a terminal task. The approval prompt says **Allow task creation and execution?** and shows a command that uses the project virtual environment and pytest. The recording chooses **Allow Once**.

The approved task runs:

```bash
pytest -q tests/test_billing.py
python -m mypy --strict teamlunch/billing.py
python -m ruff check teamlunch/billing.py tests/test_billing.py
```

**How this works:**
- The first run reports **19 passed**, and mypy reports **Success: no issues found in 1 source file**.
- Ruff then fails with **I001**: the import block in `tests/test_billing.py` is un-sorted or un-formatted, and the blank line after `import pytest` is missing.
- The task ends with exit code 1, and chat records that failure.
- Agent reads the ruff error and adds the blank line in `tests/test_billing.py`.
- The rerun reports **19 passed**, mypy success, and **All checks passed!**.

The failure Agent corrected was this ruff import-formatting error, not a pytest failure.

### 7. Decide What to Keep
Keep accepts the edits. Undo puts the files back. Keep the follow-up only after you have read the files, the terminal approval, the ruff failure, and the green rerun.

Lesson 34 is about staying in control: tool approvals, permissions, checkpoints, and undo.

## Lesson 34 — Staying in Control: Tool Approvals, Permissions, Checkpoints and Undo

**Folder:** `rebuild-2027/stage-07/lesson-34-staying-in-control-tool-approvals-permissions-checkpoints-and-undo/`

### 1. Continue from the Reviewed Lesson 33 Project
Lesson 33 left TeamLunch in the reviewed state. The focused billing tests report **19 passed**, and `teamlunch/billing.py` does not contain a Lesson 34 comment.

Lesson 34 stays with that project and records the controls that decide what Agent may do, and how to step back when a change should not stay.

Open the project in Visual Studio Code so the Explorer, the editor, and the integrated terminal are visible together. The integrated terminal prompt is `corels@ecacademy-lab`, with the virtual environment active.

### 2. Read the Permission Settings
In the chat footer, the control reads **Manual permissions**. Opening it shows **Agent mode Interactive**, then **Permissions**.

- **Manual permissions** says it asks when approval settings do not apply.
- **Assisted permissions** says it evaluates risk before running tools, and it is marked Recommended.
- **Allow all** says it runs tool calls without asking.
- **Sandbox** is a separate toggle, and it is off in the recording.

The recording keeps **Manual permissions** and closes the menu without changing it.

### 3. Leave Global Auto Approve Off
The settings page has a separate always-allow control: **Chat › Tools: Global: Auto Approve**, marked Experimental.

Its description says global auto approve, also known as YOLO mode, disables manual approval completely for all tools in all workspaces. It also says the feature disables critical security protections.

The checkbox is empty. Leave it off. This checkbox is separate from the footer menu, so check both places before you assume approvals are required.

### 4. Read the Approval Prompt
Ask Agent to run the focused billing tests and not to edit files. The live prompt says **Run in terminal: Check Python and pytest module availability**. The command is:

```bash
python --version && python -m pytest --version
```

The menu beside **Allow Once** shows:

- **Allow Exact Command in this Session**
- **Always Allow Exact Command**

**Allow Once** lets that one request proceed. It does not turn later requests into automatic approvals. **Always Allow Exact Command** is the always-allow choice for that command. The recording does not choose it. It chooses **Allow Once**.

The approved command reports `python: command not found`. A second prompt asks to check Python 3 and pytest:

```bash
python3 --version && python3 -m pytest --version
```

The recording chooses **Allow Once** again. Agent then reports that pytest could not run: `pytest: command not found`, and `python3 -m pytest` reports that the pytest module is not installed. That report is about the shell Agent used. It is not the result of the activated project environment.

### 5. Check the Activated Environment
In the integrated terminal, run the focused tests yourself:

```bash
python -m pytest -q tests/test_billing.py
```

The recorded result is **19 passed in 0.01 seconds**.

### 6. Keep and Undo Stay Visible
Ask Agent to add one comment line to `teamlunch/billing.py` that says `Lesson 34 checkpoint demo`, and not to change any code. Agent adds the comment at the end of the file, not at the top:

```python
# Lesson 34 checkpoint demo.
```

The editor shows **Keep** and **Undo** beside that change. The chat footer also shows **1 file changed**, with **Keep** and **Undo**. Keep would accept the edit. Undo would reverse it. The recording leaves both buttons visible and does not click them, because the next step restores the checkpoint.

### 7. Restore the Last Checkpoint
Open the Command Palette and run **Chat: Restore to Last Checkpoint**.

The dialog says: **This will remove your last request and undo the edits made to billing.py. Do you want to proceed?** The choices are **Cancel** and **Yes**. The recording chooses **Yes**.

The comment is gone from the end of `billing.py`. The last request text is back in the chat input. Chat shows **Checkpoint Restored**.

Run the focused tests again:

```bash
python -m pytest -q tests/test_billing.py
```

The recorded result is **19 passed in 0.02 seconds**. The project is back in the reviewed state.

### 8. Control Order
1. Keep **Manual permissions**, and leave **Global Auto Approve** off.
2. Read the command on the approval prompt.
3. Compare **Allow Once** with **Always Allow Exact Command**, and choose **Allow Once** when the next command should still be reviewed.
4. When Agent edits a file, look at **Keep** and **Undo** before you accept the change.
5. Restore the last checkpoint when that edit should not stay, then confirm the file and rerun the focused tests.

Lesson 35 is the Stage 7 practice finale: build a feature end to end with Plan and Agent mode.

## Lesson 35 — Stage 7 Finale: Build a Feature End to End with Plan and Agent Mode

**Folder:** `rebuild-2027/stage-07/lesson-35-stage-7-finale-build-a-feature-end-to-end-with-plan-and-agent-mode/`

### 1. Start from the Lesson 33 Solution
The finale starts from the Lesson 33 solution, where orders already live in SQLite. The full suite at that point is **255 passed**.

The feature is order history and receipts. Plan designs it. Agent implements only the planned files. You then review the code and the diff and run the full test suite yourself.

### 2. Choose Plan
In Copilot Chat, open the mode menu from the **Interactive** chip. The menu lists **Interactive**, **Plan**, **Autopilot**, and **Permissions**. Choose **Plan**, described as **Plan first, execute when ready**.

Type a request that asks for a plan and says not to edit files until you approve it:

```text
Plan a TeamLunch feature: order history and receipts. Add a new module
    teamlunch/order_history.py with order_history(store) that returns the stored orders
    from SQLiteOrderStore.list_orders(), sorted by order_id, and
    format_order_receipt(order) that returns a multi-line receipt with the order id, the
    person, one line per OrderLine, and the total from format_receipt_summary. Add
    focused tests in tests/test_order_history.py using a temporary SQLite database. Do
    not change existing modules. Do not edit any files until I approve the plan.
```

### 3. Answer the Format Questions
Plan asks about the order line format. The recorded answer is:

```text
item_id: quantity × unit price $x.xx
```

The second question is the header format. The recorded answer keeps the order id and the person on separate lines:

```text
Order ID: {order_id}
Person: {person}
```

The answers are recorded in chat, and the **Review Plan** card appears. No implementation has started yet.

### 4. Read the Full Plan
Choose **Open Full Plan** and read `plan.md` in the editor.

The problem says TeamLunch needs a small history module that retrieves persisted orders and renders a complete text receipt without changing existing modules.

The approach names `order_history(store)`, which returns the stored orders sorted by `order_id`, and `format_order_receipt(order)`, which writes the receipt.

Scope stays strict:

- Create only `teamlunch/order_history.py`.
- Create only `tests/test_order_history.py`.
- Do not modify existing TeamLunch modules or tests.

Chat also says: **Plan ready for your approval. No files in the repository have been changed.**

### 5. Ask Agent to Implement the Plan
The recording continues by asking Agent in chat:

```text
Implement the plan in plan.md now. Create only teamlunch/order_history.py and
    tests/test_order_history.py exactly as planned. Do not change existing modules.
```

Agent creates the two files. It asks before running the focused tests:

```bash
pytest -q tests/test_order_history.py
```

It also asks before the type check:

```bash
mypy --disallow-untyped-defs teamlunch/order_history.py
```

Choose **Allow Once** when you want that command to run. The finished report says the two files were added, **3 focused tests passed**, **Mypy passed**, and **Ruff passed**. The change summary is **2 files changed +81 −0**. **Keep** and **Undo** stay available.

### 6. Read the Module and the Tests
`order_history` returns stored orders sorted by order id:

```python
def order_history(store: SQLiteOrderStore) -> list[Order]:
    """Return stored orders sorted by order_id."""
    return sorted(store.list_orders(), key=lambda order: order.order_id)
```

`format_order_receipt` writes the order id, the person, one line per order line, and the existing receipt summary.

The focused tests use a temporary SQLite database. They cover an empty history, sorting by order id, and a receipt that includes the headers, the jollof and suya lines, and `Order ORD-104 | Total (USD): $39.50`.

### 7. Review the Diff and Run the Full Suite
Source Control lists the two new files as untracked.

```bash
git status --short
git diff --no-index -- /dev/null teamlunch/order_history.py
```

The diff shows additions only, which matches a new file.

Then run the full suite yourself:

```bash
python -m pytest -q
```

The recorded result is **258 passed in 6.27s**. The Lesson 33 baseline was 255 passed, so the three new focused tests account for the increase.

### 8. Stage 7 Challenge
Use `challenge/teamlunch/`. Plan one more small feature: `order_count(store)` in `teamlunch/order_count.py`, with focused tests in `tests/test_order_count.py`. Implement it with Agent, review the diff, and run the full suite. Compare your result with `solution/teamlunch/`. The one-page Stage 7 cheat sheet is `resources/stage-7-cheat-sheet.pdf`.

## Lesson 36 — Reviewing Local Changes Before You Commit

**Folder:** `rebuild-2027/stage-08/lesson-36-reviewing-local-changes-before-you-commit/`

### 1. Catch the Change While It Is Still Local
Lesson 36 opens Stage 8, Code Review with GitHub Copilot. The goal is to catch problems before code leaves your machine. The practice is to run a local review with `/review` on uncommitted TeamLunch changes in Visual Studio Code.

The local change is in `teamlunch/billing.py`. The committed line is `if num_people < min_people:`. The working tree changes it to `if num_people <= min_people:`, so an order with exactly the minimum headcount skips the team discount.

### 2. Confirm the Change Is Uncommitted
Open the project so the project tree, the editor, and the integrated terminal are visible together. The prompt is `corels@ecacademy-lab`.

```bash
git status
git diff -- teamlunch/billing.py
```

The recorded `git status` says changes not staged for commit, and the modified file is `teamlunch/billing.py`. The recorded diff removes `if num_people < min_people:` and adds `if num_people <= min_people:`.

Source Control marks `billing.py` with an **M**, and Changes has a count of one. The Commit button is visible. Do not use it.

### 3. Run /review
In Copilot Chat, type `/review`. The menu says **Run code review agent to analyze changes**. `/security-review` is listed separately and scans uncommitted changes for security issues. This lesson uses `/review`.

The command can appear as a chip. The first Return can select it, and the next Return submits it.

Copilot asks to run billing tests. Read each command, then choose **Allow Once** when it matches the review. The recording has three prompts: **Run billing-focused tests**, **Run billing tests using Python**, and **Check virtual environment and run billing tests**.

### 4. Read the Finding and the Line
The chat title is **Team discount condition error**. It says **Completed 2 steps in 35s**. Under **Findings**, the severity is **Medium**:

> Medium: Team discount is skipped at the minimum threshold in teamlunch/billing.py. The condition incorrectly requires num_people < min_people; it should apply when num_people >= min_people, or the discount is skipped for exact-threshold orders.

Open the `teamlunch/billing.py` link. The editor opens line 59, and that line reads `if num_people <= min_people:`. Compare the line with the finding and with the diff.

### 5. Check the Tests and Confirm It Is Still Local
```bash
python -m pytest -q
git status --short
git log -1 --oneline
```

The recorded summary is **21 failed, 234 passed**. `git status --short` prints `M teamlunch/billing.py`. The latest commit is the reviewed Stage 7 state before this local review. Source Control still shows `billing.py` modified, and Commit is still unused.

### 6. Local Review Order
1. Confirm the change is uncommitted with `git status` and `git diff`.
2. Open Source Control and see the modified file, without pressing Commit.
3. Run `/review` in Copilot Chat on those uncommitted changes.
4. Read any approval prompt, and choose **Allow Once** when the test command matches the review.
5. Read the finding, including its severity and the file it names.
6. Open the file link and compare the editor line with the diff.
7. Rerun the tests, then check `git status` again. If the file is still modified, the review happened before the commit.

Do not treat the finding as a commit message, and do not press Commit just because the review finished.

The one-page local review checklist is `resources/local-review-checklist.pdf`.

Lesson 37 is Requesting Copilot Code Review on a Pull Request.

---

## Lesson 37 — Requesting Copilot Code Review on a Pull Request

**Goal:** Request, read, and apply Copilot review comments on a pull request.
**Practice:** Open a PR with a seeded bug; request a Copilot review; apply a suggested fix.

### 1. Inspect the Seeded Bug and Local Tests
In `teamlunch/order_history.py`, `average_order_cents(store)` documents that it returns `0` when there are no orders, yet line 16 divides directly by `len(orders)` with no empty guard.

```bash
git log -1 --stat
python -m pytest -q tests/test_order_history.py
```

The focused test run reports **4 passed in 0.04s** because the initial unit test only checks a populated store.

### 2. Push the Feature Branch and Open the Pull Request
```bash
git push -u origin feat/lesson-37-pr-review-demo
```

Open the **GitHub Pull Requests** sidebar in Visual Studio Code, click **Create Pull Request**, confirm base `main` and compare `feat/lesson-37-pr-review-demo`, enter a short description, and click **Create**. Pull Request **#4** opens inside Visual Studio Code.

### 3. Request Copilot Code Review on the Pull Request
In the pull request view, open the **Reviewers** section on the right and click the Copilot icon (**Request review from Copilot**). The pull request timeline records that a review was requested from Copilot, and Copilot appears under **Reviewers**.

### 4. Read the Review Summary and Inline Comment
When Copilot finishes, the review card reports **Changes recommended** with **1 open issue (Medium)** at **Review effort: Balanced**:

> The average calculation raises ZeroDivisionError when a new database has no orders; it needs an empty-orders guard returning 0 and a regression test.

Open the **Comments (1)** tab in the bottom panel to jump directly to `teamlunch/order_history.py` line 16 and read Copilot's inline review comment.

### 5. Apply the Fix, Add a Regression Test, Verify, and Push
Add the empty-orders guard in `teamlunch/order_history.py`:

```python
    if not orders:
        return 0
```

Add `test_average_order_cents_returns_zero_when_store_is_empty` to `tests/test_order_history.py`, verify with `git diff --stat` (**2 files changed, 7 insertions(+)**) and `pytest`, then push the fix to the open pull request:

```bash
git diff --stat
python -m pytest -q tests/test_order_history.py
git add -A && git commit -m "fix(order-history): return 0 when no orders exist" && git push
```

All **5 passed in 0.06s**, and commit `20a9269` updates Pull Request #4 without merging prematurely.

The one-page PR review checklist is `resources/lesson37_pr_review_checklist.pdf`.

Lesson 38 is Review Effort Levels: Lite, Adaptive and Max, Plus Severity Filters.

---

## Lesson 38 — Review Effort Levels: Lite, Adaptive and Max, Plus Severity Filters

**Folder:** `rebuild-2027/stage-08/lesson-38-review-effort-levels-lite-adaptive-max-severity-filters/`

### 1. Match Review Effort to Pull Request Risk
GitHub Copilot code review provides four generally available effort levels (GitHub Docs & Changelog, Aug–Dec 2026):

| Effort Level | Approximate Average (Typical Range) | Best Fit | Notes |
| --- | --- | --- | --- |
| **Lite** (formerly Low) | ~$0.25 USD ($0.05 – $1.00) | Docs, typos, small cleanups | Fastest pass; lowest AI credit cost |
| **Balanced** (formerly Medium) | ~$1.50 USD ($0.25 – $5.00) | Everyday feature & bugfix PRs | Higher-reasoning model; built-in default until January 14, 2027 |
| **Max** | ~$10.00 USD ($1.50 – $25.00) | Billing, settlement, auth, migrations, cross-service PRs | Deepest multi-model reasoning |
| **Adaptive** | Bills at the selected level | Teams wanting automatic risk-based routing | Picks Lite, Balanced, or Max; built-in default January 14, 2027; never exceeds the configured maximum review effort cap |

Every review labels which effort level ran in both the pull request timeline and the overview comment.

### 2. Configure Repository Severity Filters
Every Copilot code review comment carries a severity of **Low**, **Medium**, or **High**. Repository administrators configure **Repository Settings -> Copilot -> Code review -> Filter comments by severity** (GA December 9, 2026):

- **Show all comments** (default): posts Low, Medium, and High — ideal for learning projects and onboarding.
- **Show medium and high**: drops Low-severity comments — ideal for mature Python repositories already running Ruff and Mypy.
- **Show high only**: posts only High-severity defects — keeps signal tight on high-traffic repositories to prevent review fatigue.

Filtered comments are never posted to the PR timeline, and the setting applies consistently to both automatic and manual reviews.

### 3. Live TeamLunch PR Lab Commands
Branch: `feature/pr-38-settlement-discount-and-receipts` (3 files changed, 6 insertions, 4 deletions):
- **High** (`teamlunch/settlement.py`): off-by-one leftover cent loop (`if leftover > 1: for i in order[: leftover - 1]:`) silently drops 1 cent on uneven splits.
- **Medium** (`teamlunch/billing.py`): `apply_team_discount` dropped the `discount_percent > 100` upper-bound guard.
- **Low** (`teamlunch/receipt_formatter.py`): unused local variable `currency_label = "USD"` (caught by Ruff `F841`).

```bash
git branch --show-current
git log -n 2 --oneline
git diff master..HEAD --stat
git diff master..HEAD
python -m pytest -q --tb=short
ruff check teamlunch/settlement.py teamlunch/billing.py teamlunch/receipt_formatter.py
mypy teamlunch/
```

Before fixes: `pytest` reports **5 failed, 250 passed**, `ruff check` reports **1 error (F841)**, and `mypy teamlunch/` reports **Success: no issues found in 19 source files**.

### 4. Apply Fixes and Re-Verify
Restore the full leftover-cent loop in `teamlunch/settlement.py`, restore the `discount_percent > 100` guard in `teamlunch/billing.py`, and remove the unused `currency_label` variable in `teamlunch/receipt_formatter.py`:

```bash
python -m pytest -q
ruff check teamlunch/settlement.py teamlunch/billing.py teamlunch/receipt_formatter.py
mypy teamlunch/
git diff --stat
```

After fixes: **255 passed**, **All checks passed!** in Ruff, and **Success: no issues found in 19 source files** in Mypy. See `resources/effort-level-and-severity-guide.pdf` for the downloadable team reference sheet.

---

## Lesson 39 — Automatic Reviews, Re-Reviews and Copilot Pull Request Summaries

**Folder:** `rebuild-2027/stage-08/lesson-39-automatic-reviews-re-reviews-and-copilot-pull-request-summaries/`

### 1. Enable Automatic Copilot Code Reviews
GitHub provides two independent scopes for automatic Copilot code reviews (Official GitHub Docs: *Configuring code review by GitHub Copilot*):

- **Personal settings** (Copilot Pro, Pro+, Max, Business, Enterprise; not managed user accounts): click your profile picture -> **Copilot settings** -> **Code review** -> enable **Automatic Copilot code review**, plus optional **Review new pushes** and **Review draft pull requests**.
- **Repository branch ruleset** (team-wide): **Settings** -> **Rulesets** -> **New ruleset** -> **New branch ruleset** -> set **Enforcement Status** to **Active** -> add **Target branches** (for example, default branch) -> under **Branch rules**, select **Automatically request Copilot code review**, plus optional **Review new pushes** and **Review draft pull requests** -> click **Create**.

If multiple sources apply (user settings + repository/organization rulesets), Copilot still posts a **single review**. User settings cannot disable push or draft reviews enabled by a ruleset.

### 2. Re-Reviews on Follow-Up Pushes
By default, Copilot reviews a pull request once. Pushing new commits does not trigger a re-review unless **Review new pushes** is enabled:

- **Manual re-review:** click the re-request button next to Copilot's name in the pull request **Reviewers** menu.
- **Automatic re-review:** enable **Review new pushes** in the automatic review ruleset or personal settings.
- **Caveats:** every re-review consumes AI credits again, and Copilot may repeat comments even if they were previously resolved or downvoted.

### 3. Generate a Copilot Pull Request Summary
Available on paid GitHub Copilot plans (not Copilot Free): open a pull request description or comment box, select the **Copilot** icon in the field header, and click **Summary**. Copilot does not take existing description text into account, so start from a blank description, then verify every line against `git diff` and tests before saving.

### 4. Live TeamLunch Lab Commands
Branch: `feature/pr-39-auto-review-and-summary`

```bash
git branch --show-current && git log -n 2 --oneline
git diff master..HEAD --stat
git --no-pager diff master..HEAD -- teamlunch/delivery_schedule.py
python -m pytest -q tests/test_delivery_schedule.py
```

Initial PR baseline: **7 passed** in `tests/test_delivery_schedule.py` (**257 passed** total), while Copilot flags the missing `distance_km < 0` guard in `delivery_fee_cents`.

After adding `if distance_km < 0: raise ValueError("distance_km must be non-negative")` and `test_delivery_fee_rejects_negative_distance`:

```bash
python -m pytest -q tests/test_delivery_schedule.py
python -m pytest -q
git add -A && git commit -m "fix(pr-39): reject negative distance_km and add regression test"
git log -n 3 --oneline && git --no-pager diff HEAD~1..HEAD --stat
git diff master..HEAD --stat
```

Verified result: **8 passed** in `tests/test_delivery_schedule.py` and **258 passed** across the full suite. See `resources/automatic-review-and-pr-summary-guide.pdf` for the downloadable reference sheet.


---

### Lesson 38 Addendum — Live PR #6 Copilot Review & Local Verification Commands (2027)
- **Live PR:** `https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot/pull/6` (`feature/pr-38-settlement-discount-and-receipts`, seeded `fe259e4`, fixed `f210fb0`).
- **Live Copilot Review Result:** `Changes recommended`, `Review effort: Balanced`, **2 High-severity open issues** (`billing.py:58` discount > 100%, `settlement.py:37` dropped remainder cent); `receipt_formatter.py` unused `currency_label` noted in `What changed in this PR` but omitted from open issues.
- **Push & Verification Commands Used Live:**
  - `git log -1 --stat` — inspect seeded 3-file commit (`fe259e4`, 3 files changed, 6 insertions, 4 deletions).
  - `git push -u origin feature/pr-38-settlement-discount-and-receipts` — publish branch and open PR #6 via the VS Code GitHub Pull Requests extension.
  - `pytest -q --tb=no` — baseline `5 failed, 255 passed in 0.32s` -> after live fixes `260 passed in 0.28s`.
  - `ruff check teamlunch/settlement.py teamlunch/billing.py teamlunch/receipt_formatter.py` — baseline `F841` (1 error on `receipt_formatter.py:45`) -> after live fix `All checks passed!`.
  - `mypy teamlunch/` — `Success: no issues found in 21 source files`.
  - `git add teamlunch/settlement.py teamlunch/billing.py teamlunch/receipt_formatter.py && git commit -m "fix(pr-38): restore remainder split, discount bound, and remove unused label" && git push` — push fix commit `f210fb0` to PR #6.


## Lesson 40 — Stage 8 Finale: Human + Copilot Review — What AI Review Misses

**Folder:** `rebuild-2027/stage-08/lesson-40-stage-8-finale-human-copilot-review-what-ai-review-misses/`

### 1. Official Code Review Rules Used in the Finale
From GitHub's Copilot code review documentation:

- Copilot always leaves **comment-only** reviews. It never approves a pull request, never submits a formal request-changes block, and its review never counts toward required human approvals.
- Every pull request review, and every manual re-review from the Reviewers panel, consumes AI credits. A re-review can sometimes repeat earlier comments on code that changed nearby.
- Automatic reviews can be enabled in personal Copilot settings or in a repository branch ruleset, with optional **Review new pushes** and **Review draft pull requests**. GitHub deduplicates triggers so Copilot runs only once per event.
- Copilot pull request summaries are available on paid Copilot plans, not Copilot Free. Copilot ignores text already typed in the description, so start from a blank description before **Generate with Copilot**.

### 2. Live Pull Request #7
- **Live PR:** `https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot/pull/7`
- **Title:** Add loyalty tier discount calculation and tests #7
- **Branch:** `feature/pr-40-stage-8-finale-review`
- **Starting commit:** `012c888` `feat(discounts): add loyalty_tier_discount_cents helper and initial tests`
- **Fix commit:** `5715afb` `fix(discounts): validate inputs, fix 10-person boundary, add half-up rounding and 5 cap`

The live review ran in VS Code through the signed-in GitHub Pull Requests extension.

### 3. What Copilot Caught and What the Human Review Caught
Copilot's first review landed as **Changes recommended** with one inline comment on `group_discounts.py` lines 75-77. It caught that Python's `round()` uses ties-to-even rounding instead of the half-up rule in `teamlunch/billing.py` lines 4-6: 8,150 cents for 12 people returned 1,222 instead of 1,223.

On the same lines, the human review still had to catch:
- `if team_size > 10:` instead of `team_size >= 10`, so a 10-person team received 5 percent instead of 15 percent
- no 2,500-cent (25 dollar) maximum discount cap
- no rejection of a negative `subtotal_cents` or a non-positive `team_size`

### 4. Challenge and Solution Commands
`challenge/teamlunch/` is commit `012c888`. `solution/teamlunch/` is commit `5715afb`.

From either `teamlunch` folder:

```bash
python -m pytest -q tests/test_loyalty_tier_discount.py
python -m pytest -q
```

Challenge baseline: **3 passed** in `tests/test_loyalty_tier_discount.py` and **263 passed** across the full suite. The happy-path tests pass even though the review bugs are still present.

Fixed helper:

```python
def loyalty_tier_discount_cents(subtotal_cents: int, team_size: int) -> int:
    """Return the TeamLunch loyalty discount in cents for a group order."""
    if subtotal_cents < 0:
        raise ValueError("subtotal_cents must be non-negative")
    if team_size <= 0:
        raise ValueError("team_size must be positive")
    if team_size >= 10:
        return min((subtotal_cents * 15 + 50) // 100, 2_500)
    if team_size >= 5:
        return (subtotal_cents * 5 + 50) // 100
    return 0
```

Solution result: **7 passed** in the focused file and **267 passed** across the full suite. See `resources/stage-8-code-review-cheat-sheet.pdf`.
## Lesson 41 — Copilot in the Cloud Explained (Formerly the Copilot Coding Agent)

**Stage 9 — Copilot in the Cloud: Delegating Issues to Pull Requests**

### 1. Concept Summary & Official Runtime Modes (2027)
**Copilot in the Cloud** (formerly the **Copilot coding agent**) runs asynchronously inside an isolated GitHub-hosted cloud sandbox while your local IDE stays free.

- **Local Agent mode (VS Code):** Interactive exploration and rapid pairing in your local workspace.
- **Cloud Sandbox (default async runtime):** Zero-setup isolated Linux container for scoped GitHub issues, Draft PRs, and cross-client handoff.
- **GitHub Actions runtime:** Use when a repository requires custom `copilot-setup-steps.yml`, self-hosted runners, or Windows environments.

Built-in GitHub security guardrails on every cloud delegation:
1. Copilot only pushes to `copilot/`-prefixed branches.
2. Copilot always opens a **Draft Pull Request** linked to the originating issue.
3. **GitHub Actions workflows do not run automatically** until a maintainer explicitly approves them (`2 workflows awaiting approval`).
4. Human review and approval are always required before merge.

### 2. Live Workflow Trace (Issue #8 -> Draft PR #9)
- **GitHub Issue #8:** `feat(teamlunch): add format_weekly_csv_row helper with unit tests (Lesson 41)`
  - Assigned live from VS Code's GitHub Issues sidebar via **Right-click -> Assign to Coding Agent** (assignees: `emmanuelcorelscreatives`, `Copilot`).
- **Draft Pull Request #9:** `Add weekly CSV row formatter` on branch `copilot/feat-teamlunch-add-format-weekly-csv-row-helper` (linked `Fixes #8`).
- **Cryptographically Signed Commits:**
  - `1c40f2a` — `Initial plan` (`Verified`)
  - `4f1de93` — `Add weekly CSV row formatter and tests` (`Verified`)
- **Live `@copilot` PR Iteration Comment:**
  `@copilot Please add a docstring note confirming integer-cent arithmetic with no float rounding, and add a unit test for zero cents (0 -> 0.00).`

### 3. Local Checkout & Deterministic Verification Commands
Click **Checkout** on PR #9 in VS Code (or run `gh pr checkout 9`), then verify Copilot's branch in the integrated terminal:

```bash
git status -sb && git log -3 --oneline
cd rebuild-2027/stage-07/lesson-35-stage-7-finale-build-a-feature-end-to-end-with-plan-and-agent-mode/solution/teamlunch
pytest -v tests/test_receipt_formatter.py
pytest -q
ruff check teamlunch/receipt_formatter.py tests/test_receipt_formatter.py
mypy teamlunch/receipt_formatter.py
```

Verified live results on PR #9:
- `pytest -v tests/test_receipt_formatter.py`: **11 passed in 0.04s**
- `pytest -q`: **268 passed in 0.71s** (zero regressions)
- `ruff check`: Copilot's new `format_weekly_csv_row` implementation in `receipt_formatter.py` is lint-clean; `ruff` flagged 2 pre-existing `UP017` (`datetime.UTC`) lines in older tests
- `mypy teamlunch/receipt_formatter.py`: **Success: no issues found in 1 source file**

See `rebuild-2027/stage-09/lesson-41-copilot-in-the-cloud-explained/resources/copilot-in-the-cloud-architecture-guide.pdf`.

## Lesson 42 — Writing Good Issues and Assigning Them to Copilot

**Stage 9 — Copilot in the Cloud: Delegating Issues to Pull Requests**

### 1. Treat the Assigned Issue as a Prompt
GitHub's best practices for Copilot cloud tasks say to treat the issue you assign as a prompt. A Copilot-ready issue has four blocks:

1. **Problem / Goal** — the behavior to add or fix, in plain language.
2. **Target Files** — exact paths to create or edit, plus existing helpers to reuse.
3. **Acceptance Criteria** — function signature, edge cases, and required unit tests.
4. **Non-Goals & Verification** — what not to change, and the commands that prove the change.

Reusable template in this lesson: `rebuild-2027/stage-09/lesson-42-writing-good-issues-and-assigning-them-to-copilot/templates/copilot-task.md`. Copy it to `.github/ISSUE_TEMPLATE/copilot-task.md` in a repository that should offer it when someone opens a new issue.

Delegate bounded work: a reproducible bug, a self-contained feature, tests, or docs. Keep complex refactors, security or personal-data changes, ambiguous requirements, and learning tasks for yourself.

### 2. Live Workflow Trace (Issue #10 -> Draft PR #11)
- **GitHub Issue #10:** `feat(teamlunch): add weekly_csv_export module for weekly lunch orders CSV (Lesson 42)`
  - Created live in VS Code with Command Palette, **GitHub Issues: Create Issue**.
  - Assigned live from the GitHub sidebar via **Right-click -> Assign to Coding Agent**.
- **Draft Pull Request #11:** `Add weekly lunch orders CSV export` on branch `copilot/feat-teamlunch-add-weekly-csv-export-module` (linked `Fixes #10`).
- **Commits:**
  - `82693a5` — `Initial plan`
  - `618063a` — `Add weekly orders CSV export`
- **Cloud session:** finished in 18 steps; 5 targeted tests passed; full suite 265 passed; zero CodeQL alerts; 2 files changed.

This feature is separate from Lesson 41, which added `format_weekly_csv_row` through Issue #8 and draft PR #9.

### 3. What Copilot Added
- `teamlunch/weekly_csv_export.py` — 19 lines. `export_weekly_orders_csv(rows: Sequence[ReportRow]) -> str` uses `csv.writer` with `lineterminator="\n"`, writes the header `day,total_cents,formatted_total`, and reuses `weekly_summary` and `format_price`.
- `tests/test_weekly_csv_export.py` — 5 tests: first-seen day order, empty input, skipped empty or missing items, missing or blank days, and CSV quoting for special day labels.

### 4. Local Checkout & Verification Commands
Check out draft PR #11 in VS Code, then verify in the integrated terminal from the TeamLunch solution folder:

```bash
git log -3 --oneline
git diff --stat origin/main
cd rebuild-2027/stage-07/lesson-35-stage-7-finale-build-a-feature-end-to-end-with-plan-and-agent-mode/solution/teamlunch
python -m pytest -q tests/test_weekly_csv_export.py
python -m pytest -q
python -m mypy --disallow-untyped-defs teamlunch/weekly_csv_export.py
```

Verified live results on PR #11:
- `git log`: `618063a Add weekly orders CSV export` and `82693a5 Initial plan`
- `git diff --stat origin/main`: **2 files changed, 72 insertions, 0 deletions**
- focused pytest: **5 passed in 0.03s**
- full suite: **265 passed in 0.58s**
- strict mypy: **Success: no issues found in 1 source file**

The draft pull request was left unmerged, and workflows awaiting approval were not approved.

See `rebuild-2027/stage-09/lesson-42-writing-good-issues-and-assigning-them-to-copilot/resources/copilot-issue-template.pdf`.

## Lesson 43 — Steering a Cloud Session and Reviewing the Pull Request It Opens

**Stage 9 — Copilot in the Cloud: Delegating Issues to Pull Requests**

### 1. Follow the Cloud Session and Steer Without Starting Over
A Cloud Session log shows Copilot's steps, the tools it used, and the tests and checks it ran. You can steer the session by typing a follow-up in the prompt box under the session log. Copilot applies that instruction after its current tool call and keeps commits already pushed to the branch.

Live steering prompt used on draft pull request #11:

```text
Add an optional keyword-only parameter include_total_row: bool = False
to export_weekly_orders_csv so callers can append a final
TOTAL,<total_cents>,<formatted_total> row when there is at least one
valid day (omit TOTAL on empty input). Add unit tests in
tests/test_weekly_csv_export.py for include_total_row=True on multi-day
and empty input. Touch only weekly_csv_export.py and
test_weekly_csv_export.py.
```

After the follow-up, the session showed **Completed 9 steps in 3m 6s**. Copilot's response said the exporter appends a formatted TOTAL row only when valid day totals exist, focused tests passed, CodeQL found no alerts, and the changes were committed as `53c9b30`.

### 2. Review the Pull Request the Session Updates
- Draft pull request #11 gained Verified commit `53c9b30` — `Add optional weekly CSV total row`.
- **2 workflows awaiting approval** stayed paused. Do not approve workflows until the diff has been inspected, especially files under `.github/workflows/`.
- A focused review comment was posted on the pull request:

```text
@copilot Nice scoped diff for include_total_row. Please add a one-line
docstring on export_weekly_orders_csv noting that include_total_row=True
appends a TOTAL row only when valid day totals exist.
```

If the repository requires pull request approvals, the requester's own approval of a Copilot pull request does not count toward the required number. Another reviewer must approve.

### 3. What the Steered Commit Changed
- `teamlunch/weekly_csv_export.py` — `include_total_row: bool = False` is keyword-only. When it is true and `summary["by_day"]` is not empty, the function appends `TOTAL`, the total cents, and `format_price(total_cents)`.
- `tests/test_weekly_csv_export.py` — the multi-day test expects `TOTAL,4354,$43.54`, and the empty-input test confirms that `include_total_row=True` does not add a TOTAL row.

### 4. Local Verification Commands
From the checked-out branch, in the TeamLunch solution folder:

```bash
git log -n 4 --oneline
git diff --stat origin/main...HEAD
python -m pytest -q tests/test_weekly_csv_export.py
python -m pytest -q
python -m mypy --disallow-untyped-defs teamlunch/weekly_csv_export.py
```

Verified live results at `53c9b30`:
- `git log`: `53c9b30 Add optional weekly CSV total row`, `618063a Add weekly orders CSV export`, `82693a5 Initial plan`
- `git diff --stat origin/main...HEAD`: **2 files changed, 89 insertions**
- focused pytest: **5 passed**
- full suite: **265 passed**
- strict mypy: **Success: no issues found in 1 source file**

The draft pull request was left unmerged, and workflows awaiting approval were not approved.

See `rebuild-2027/stage-09/lesson-43-steering-a-cloud-session-and-reviewing-the-pull-request-it-opens/resources/copilot-pr-review-checklist.pdf`.


---

## Lesson 44 — Continuing Cloud Sessions Across VS Code, the Copilot App and Mobile

**Stage 9 — Copilot in the Cloud: Delegating Issues to Pull Requests**

Cloud sandbox sessions decouple execution from any single device or window so you can start work in one Copilot client and pick up or steer the exact same session in another without copying files or repeating repository context.

### Four-Client Handoff Flow & Entry Points

- **VS Code:** Open the **Agents** window (`Open Agents Window`) or **Chat → Sessions** panel with **Environment → Cloud**. Keep `chat.remoteAgentHostsEnabled` enabled (on by default).
- **GitHub Copilot App:** Left sidebar grouped by repository; choose Environment (`This computer` vs. `Cloud`), Workspace (`New worktree` vs. `Current checkout`), and Session Mode (`Interactive`, `Plan`, or `Autopilot`).
- **GitHub Mobile:** Tap the Copilot icon (bottom-right) → **Agent sessions** to filter Open/Merged tasks, steer running sessions, or tap **New Session** with the Cloud sandbox default.
- **GitHub.com & Copilot CLI:** Visit `github.com/copilot` (*"Pick up where you left off"*) or the repository **Agents** tab; in Copilot CLI, run `/sessions` (Remote tab), `/resume`, or `copilot --connect=<session-or-task-id>`.

### Visibility, Sharing & Environment Rules

- **Choose Cloud upfront:** You cannot switch a session's environment after it starts.
- **Cloud sessions** are shared by default on the repository **Agents** tab (`All sessions`) and can be stopped (preserving pushed commits) and archived, not deleted.
- **Local sessions** (VS Code, Copilot app, CLI, JetBrains) are private by default and can be deleted.
- **Cloud Session vs. GitHub Environments vs. SSH/Dev Tunnels:** Cloud sessions require no local machine online; GitHub Environments require your machine and Agent Host to remain running; SSH/Dev Tunnels provide VS Code-specific remote access.

### Verified Live VS Code Continuity Run

```bash
cd rebuild-2027/stage-07/lesson-35-stage-7-finale-build-a-feature-end-to-end-with-plan-and-agent-mode/solution/teamlunch
git status --short && echo CLEAN_WORKSPACE
pytest -q
```

- **Turn 1 (Agents window, Cloud sandbox):** Read-only TeamLunch exploration finished **7 steps in 28s**, summarizing modules, tracing order validation/formatting, and proposing 3 improvements (`order_totals.py`, `order_history.py`, `order_store.py`).
- **Turn 2 (Second VS Code window, Chat → Sessions):** Resumed the exact same cloud session and steered improvement #2 into a concrete implementation plan with affected files, 3 acceptance criteria, and 3 focused pytest cases in **8s** with zero repeated file paths.
- **Bidirectional sync & local checks:** Turn 2 synced back to the Agents window; PR #11's cloud session log opened inside signed-in VS Code; local workspace remained clean (`CLEAN_WORKSPACE`, **260 passed in 0.47s**).

See `rebuild-2027/stage-09/lesson-44-continuing-cloud-sessions-across-vs-code-the-copilot-app-and-mobile/resources/cross-client-cloud-sessions-guide.pdf`.

## Lesson 45 — Stage 9 Finale: Agent Merge — Getting a Pull Request Ready to Merge

GitHub Copilot **Agent Merge** keeps a pull request ready to merge by watching for blockers and delegating fixes automatically inside a GitHub Actions-based development environment — without enabling Auto-merge or replacing human review.

### Agent Merge: Five Watch-and-Fix Actions

In a pull request's merge box, click **Watch and fix** and select any combination of:

1. **Fix failed Actions workflows** — investigates failing CI runs and pushes targeted fixes.
2. **Resolve merge conflicts** — updates the branch cleanly when base-branch changes conflict.
3. **Address review feedback** — acts on review comments from users with write access.
4. **Address Copilot code review feedback** — applies verified fixes from Copilot's own review.
5. **Address code scanning alerts** — resolves GitHub Advanced Security alerts introduced on the PR.

### Environment, Governance, Billing & Boundaries

- **Actions-based environment:** Agent Merge runs inside a GitHub Actions-based development environment (honoring `.github/workflows/copilot-setup-steps.yml`, custom instructions, and agent skills).
- **Prerequisites & limits:** Requires a paid Copilot plan and the repository **Enable automations** policy. Not supported for forked pull requests or stacked pull requests.
- **Auto-enrollment:** Individuals can opt in at `Settings → Copilot → Cloud → Enable Agent Merge automatically for pull requests I create`; repo/org admins can configure `Settings → Pull requests → Policies → Automatically enroll pull requests in Copilot Agent Merge`.
- **Billing & opt-out:** AI credits bill to the **PR author** even if another teammate enables Agent Merge. Disable anytime with **Unassign Copilot**.
- **Human boundary:** Agent Merge never turns on Auto-merge and never replaces human review or maintainer approval of pending Actions workflows.

### Verified Stage 9 Finale Live Run (PR #12 — `teamlunch/daily_digest.py`)

```bash
cd rebuild-2027/stage-09/\
lesson-45-stage-9-finale-agent-merge-getting-a-pull-request-ready-to-merge/\
solution/teamlunch
git log -n 3 --oneline
git diff --stat origin/main...HEAD
python -m pytest -q tests/test_daily_digest.py
python -m pytest -q
python -m mypy --disallow-untyped-defs teamlunch/daily_digest.py
```

- **Baseline (`58bbb3a` on `feat/stage9-finale-daily-digest`):** Real GitHub Actions `Python tests` failed on PR #12 (3 failing tests in `tests/test_daily_digest.py`).
- **Scoped `@copilot` fix → Verified commit `830fa45`:** Copilot pushed *"Fix daily digest header and empty total"* (`2 files changed, 24 insertions(+), 2 deletions(-)`), added 2 edge-case tests, and paused at the real maintainer gate (`2 workflows awaiting approval`).
- **Local verification in VS Code:** `5 passed in 0.02s` (focused), `265 passed in 0.47s` (full TeamLunch suite), and `mypy --disallow-untyped-defs` reported `Success: no issues found in 1 source file`.

See `rebuild-2027/stage-09/lesson-45-stage-9-finale-agent-merge-getting-a-pull-request-ready-to-merge/resources/stage-9-cloud-agent-cheat-sheet.pdf` and `templates/agent-merge-checklist.md`.


## Lesson 46 — Repository Custom Instructions with `.github/copilot-instructions.md` (Stage 10, Lesson 1)

**What you learn:** Stop repeating team conventions in every Copilot prompt by putting concise, repository-wide rules in `.github/copilot-instructions.md`. Compare live Copilot Agent output in VS Code **before and after** adding TeamLunch's conventions, then verify locally with `pytest` and strict `mypy`.

### GitHub Copilot 2027 Custom Instructions Hierarchy

1. **`.github/copilot-instructions.md`** — Repository-wide, always-on instructions loaded automatically for every Copilot chat and agent session in the repo. Keep under 2 pages; never put one-off task instructions here.
2. **`.github/instructions/<NAME>.instructions.md`** — Path-specific instructions with YAML frontmatter `applyTo` globs (e.g., `applyTo: "tests/**"`) covered in Lesson 47.
3. **`AGENTS.md`** (and root `CLAUDE.md` / `GEMINI.md`) — Agent-specific instructions where the nearest `AGENTS.md` in the directory tree takes precedence.

### Four Pillars of a High-Signal `.github/copilot-instructions.md`

- **Stack & Project Layout** — Python version, package layout (`teamlunch/`), and mirrored test layout (`tests/test_<module>.py`).
- **Domain & Coding Conventions** — `from __future__ import annotations`, integer cents (`*_cents: int`, zero floats), helper reuse (`format_price`, `percent_of_cents`, `split_bill_even`), immutable `@dataclass(frozen=True, slots=True)` result types, single-line pipe-delimited summaries, explicit `ValueError` guards, and strict typing.
- **Testing Style** — Function-based `pytest` tests with Arrange / Act / Assert sections and boundary cases (zero tip, uneven remainders, invalid inputs).
- **Verification Commands** — Exact commands developers and agents run locally.

### Verified Live Before vs After Experiment (VS Code Copilot Agent)

**Same one-sentence prompt used in both runs:**

```text
Create teamlunch/tip_split.py with a calculate_tip_split function that calculates the tip, total, per-person share, and a formatted summary string for a group lunch order, plus unit tests in tests/test_tip_split.py.
```

- **BEFORE (no `.github/copilot-instructions.md`):** Copilot guessed a mutable `TypedDict` (`TipSplitSummary`) with `list[int]`, omitted `from __future__ import annotations`, skipped an explicit `num_people <= 0` entry guard, emitted a 4-line multiline summary, and omitted Arrange / Act / Assert test structure.
- **AFTER (23-line `.github/copilot-instructions.md` active):** Copilot automatically loaded the instructions file (without it being open as the active tab) and generated `from __future__ import annotations`, an immutable `@dataclass(frozen=True, slots=True)` `TipSplit` with `tuple[int, ...]` shares, explicit integer/range `ValueError` guards for all inputs, our exact single-line pipe-delimited `format_price()` summary, and Arrange / Act / Assert `pytest` tests including `FrozenInstanceError` immutability checks.

### Local Verification Commands (VS Code Integrated Terminal)

```bash
.venv/bin/pytest tests/test_tip_split.py -v
TZ=UTC .venv/bin/pytest -q
.venv/bin/mypy --disallow-untyped-defs teamlunch/tip_split.py
git status -s
```

- **Focused tests:** `11 passed in 0.04s`
- **Full TeamLunch regression suite:** `271 passed in 0.45s`
- **Strict typing (`mypy --disallow-untyped-defs`):** `Success: no issues found in 1 source file`

See `rebuild-2027/stage-10/lesson-46-repository-custom-instructions-with-copilot-instructions-md/resources/copilot-instructions-starter-template.pdf` and `templates/copilot-instructions.md`.


## Lesson 47 — Path-Specific Instructions and `AGENTS.md` (Stage 10, Lesson 2)

**What you learn:** Keep `.github/copilot-instructions.md` lean by scoping folder-specific conventions into `.github/instructions/<NAME>.instructions.md` with `applyTo` globs and adding cross-agent operating guardrails in `AGENTS.md`. Compare live Copilot Agent output in VS Code **before and after** using the exact same prompt.

### Path-Specific Instructions (`.github/instructions/*.instructions.md`)

- **Location & naming:** Store one or more Markdown files inside `.github/instructions/` (subdirectories allowed); filenames **must** end with `.instructions.md`.
- **YAML frontmatter:**
  - `applyTo: "tests/**/*.py"` — glob pattern (or comma-separated globs like `"tests/**/*.py,tests/**/conftest.py"`).
  - `excludeAgent: "code-review"` or `"cloud-agent"` (optional) — omit to apply to both.
- **Additive stacking:** When Copilot edits a file matching `applyTo`, it loads **both** `.github/copilot-instructions.md` and the matching `.instructions.md` file together.

### `AGENTS.md` & Three-Layer Precedence

- **Open cross-agent format:** Supported by GitHub Copilot and other coding agents without duplicating runbooks across vendor files.
- **Nearest-file precedence:** Place `AGENTS.md` at the repository root and optionally inside subdirectories; the nearest `AGENTS.md` in the directory tree takes precedence.
- **Clean 3-layer stack:** Repo-wide invariants in `.github/copilot-instructions.md` + folder-scoped style rules in `.github/instructions/*.instructions.md` + agent scope boundaries & verification commands in `AGENTS.md`.

### Verified Live Before vs After Experiment (VS Code Copilot Agent)

**Same one-sentence prompt used in both runs:**

```text
Create tests/test_order_totals_scoped.py with unit tests for normalize_promo_code and extract_pricing_items covering whitespace normalization, blank strings, None, and multi-line orders.
```

- **BEFORE (repo-wide `.github/copilot-instructions.md` only):** Copilot wrote `"""Focused tests..."""`, hardcoded an inline `Order(...)` constructor, wrote 3 separate unparametrized promo tests, and omitted failure messages on `assert` statements.
- **AFTER (`.github/instructions/tests.instructions.md` + root `AGENTS.md` active):** Copilot automatically loaded both new files and generated `"""Unit tests for ..."""`, a reusable `@pytest.fixture` (`multi_line_order`), `@pytest.mark.parametrize(..., ids=["surrounding-whitespace-and-case", "whitespace-only", "empty-string", "none"])`, descriptive failure messages on every `assert`, and **zero edits** to `teamlunch/`.

### Local Verification Commands (VS Code Integrated Terminal)

```bash
.venv/bin/pytest tests/test_order_totals_scoped.py -v
TZ=UTC .venv/bin/pytest -q
git status -s
```

- **Focused tests:** `5 passed in 0.02s` (printing all 4 human-readable parametrize IDs)
- **Full TeamLunch regression suite:** `270 passed in 0.26s`
- **Clean diff:** `git status -s` showed only `.github/instructions/`, `AGENTS.md`, and `tests/test_order_totals_scoped.py` (zero edits under `teamlunch/`).

See `rebuild-2027/stage-10/lesson-47-path-specific-instructions-and-agents-md/` for `templates/tests.instructions.md`, `templates/AGENTS.md`, and the verified solution.


---

## Lesson 48 — Reusable Prompt Files for Tests, Reviews and Docs (Stage 10)

Store repeatable, on-demand Copilot workflows as version-controlled Markdown files under `.github/prompts/*.prompt.md`. Unlike always-on repository instructions (`.github/copilot-instructions.md`) or glob-matched path instructions (`.github/instructions/*.instructions.md`), prompt files only run when you invoke them via `/<name>` in VS Code Chat (Local harness), the Editor Play button, or `Chat: Run Prompt`.

### 1. Test Generation Prompt (`.github/prompts/generate-tests.prompt.md`)

```markdown
---
name: generate-tests
description: Generate focused pytest boundary tests for a TeamLunch module
agent: agent
argument-hint: "[module path, e.g. teamlunch/group_discounts.py]"
---
Generate a focused unit test file for `${input:modulePath:teamlunch/group_discounts.py}`.

Follow [TeamLunch repository instructions](../copilot-instructions.md) and [pytest file conventions](../instructions/tests.instructions.md).

Requirements:
- Create a new test file named `tests/test_<module_stem>_prompt.py` without modifying any file inside `teamlunch/`.
- Include a `@pytest.fixture` for sample order items, at least one `@pytest.mark.parametrize(..., ids=[...])` boundary table, and a descriptive failure message on every `assert`.
- Run `.venv/bin/pytest tests/test_<module_stem>_prompt.py -v` to verify all generated tests pass.
```

### 2. Strictly Read-Only Review Prompt (`.github/prompts/review-checklist.prompt.md`)

```markdown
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
```

### 3. Module Documentation Prompt (`.github/prompts/document-module.prompt.md`)

```markdown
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
```

### Local Verification Commands (VS Code Integrated Terminal)

```bash
git status -s
.venv/bin/pytest tests/test_group_discounts_prompt.py -v
TZ=UTC .venv/bin/pytest -q
```

- **Targeted prompt-generated tests:** `6 passed in 0.03s` (`tests/test_group_discounts_prompt.py`)
- **Full TeamLunch regression suite:** `271 passed in 0.41s`
- **Read-only guardrails verified:** `git status -s` shows only `.github/prompts/`, `docs/group_discounts.md`, and `tests/test_group_discounts_prompt.py` (0 edits to `teamlunch/`)

See `rebuild-2027/stage-10/lesson-48-reusable-prompt-files-for-tests-reviews-and-docs/` for templates, the 1-page `resources/stage-10-prompt-file-pack.pdf`, challenge, and verified solution.

---

## Lesson 49 — Custom Agents, Agent Skills and Hooks (Stage 10, Lesson 4)

### 1. Read-Only Reviewer Custom Agent (`.github/agents/read-only-reviewer.agent.md`)

Restrict a specialist agent to read-only tools at the Copilot harness level so it physically cannot modify files or run terminal commands:

```markdown
---
name: Read-Only Reviewer
description: Review TeamLunch Python code for edge cases, integer-cent bugs, and missing tests without editing files
tools: ['read', 'search']
---

Review the requested Python module and its related tests.
Focus on integer-cent invariants, missing pytest coverage, and error handling.
Report concise, actionable findings with exact file paths and line numbers.
Do not edit any files or run terminal commands.
```

### 2. Portable Agent Skill Folder (`.github/skills/release-notes/`)

Package reusable instructions alongside a bundled output template (`SKILL.md` + `template.md`) following the open Agent Skills standard (portable across VS Code, Copilot CLI, and Codex):

```markdown
---
name: release-notes
description: Generate categorized TeamLunch release notes from recent git commits and changed modules. Use when preparing a changelog or release summary.
---

# TeamLunch Release Notes Skill
1. Inspect recent commits and customization files (`.github/`, `AGENTS.md`, `teamlunch/`, `tests/`).
2. Follow the exact structure in [template.md](./template.md).
3. Group changes under **Added**, **Changed**, and **Verification** with concrete file paths.
```

### 3. Deterministic PostToolUse Formatter Hook (`.github/hooks/format-after-edit.json`)

Automatically run `ruff format` after Copilot edits a Python file without relying on the model to remember:

```json
{
  "version": 1,
  "hooks": {
    "postToolUse": [
      {
        "type": "command",
        "command": "python3 .github/hooks/format_python.py",
        "timeoutSec": 15
      }
    ]
  }
}
```

Add `.github/hooks/format-hook.log` to `.gitignore`.

### Local Verification Commands (VS Code Integrated Terminal)

```bash
.venv/bin/ruff format --check teamlunch/format_hook_demo.py .github/hooks/format_python.py
TZ=UTC .venv/bin/pytest -q
cat .github/hooks/format-hook.log
git status -s
```

- **Formatter check:** `2 files already formatted` (after `postToolUse` automatically formatted `teamlunch/format_hook_demo.py` on `apply_patch`)
- **Full TeamLunch regression suite:** `271 passed in 0.34s`
- **Hook audit log:** recorded `postToolUse | tool=apply_patch | formatted=teamlunch/format_hook_demo.py`

See `rebuild-2027/stage-10/lesson-49-custom-agents-agent-skills-and-hooks/` for templates, the 1-page `resources/customization-cheat-sheet.pdf`, challenge, and verified solution.



---

## Lesson 50 — Stage 10 Finale: MCP Servers — GitHub MCP, Playwright MCP and the MCP Registry (Stage 10, Lesson 5)

Connect GitHub Copilot in VS Code to live external tools using Model Context Protocol (MCP) servers configured in `.vscode/mcp.json`, tying together the complete Stage 10 customization stack (Lessons 46–50).

### 1. Discover Servers in the 2027 VS Code MCP Registry

1. Open the Command Palette (`Ctrl+Shift+P` / `Cmd+Shift+P`) and run **`Chat: Open Customizations`**.
2. Select **Browse** and filter with `@type:mcp` to inspect verified connectors and community MCP servers.
3. Switch to **MCP Servers** to inspect **Built-in** (`github-mcp-server`), **User**, and **Workspace** servers.

### 2. Workspace MCP Configuration (`.vscode/mcp.json`)

```json
{
  "servers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": [
        "-y",
        "@playwright/mcp@latest",
        "--headless",
        "--executable-path",
        "/usr/bin/google-chrome",
        "--no-sandbox",
        "--isolated"
      ]
    }
  }
}
```

- **Remote HTTP MCP (`github`):** Uses your signed-in GitHub OAuth session inside VS Code — never paste personal access tokens into `.vscode/mcp.json`.
- **Local stdio MCP (`playwright`):** Launches isolated headless Chrome on demand. Always inspect the JSON arguments on every **Allow Once** approval dialog before approving browser clicks or writes.

### 3. Live TeamLunch Web UI & Local Verification Commands

```bash
.venv/bin/python -m teamlunch.web_ui
git status -s
.venv/bin/pytest tests/test_web_ui.py -v
TZ=UTC .venv/bin/pytest -q
```

- **Live GitHub MCP result:** Listed open issues (#10, #8) and recent pull requests (#12 merged, #11/#9 draft) directly in Copilot Chat (5 steps in 13s, 0 files edited).
- **Live Playwright MCP result:** Navigated to `http://127.0.0.1:8765`, confirmed *Lentil & Avocado Salad* is **Sold Out**, submitted 4x *Jollof Rice & Grilled Chicken*, and verified `$54.00` subtotal, `-$5.40` (10% group discount), and `$48.60` final total (13 steps in 20s).
- **Local pytest verification:** `5 passed in 0.03s` (`tests/test_web_ui.py`) and `276 passed in 0.24s` (full TeamLunch regression suite).

See `rebuild-2027/stage-10/lesson-50-stage-10-finale-mcp-servers-github-mcp-playwright-mcp-and-the-mcp-registry/` for templates, the 1-page `resources/stage-10-mcp-cheat-sheet.pdf`, Stage 10 challenge, and verified solution.

---

## Lesson 51 — Installing GitHub Copilot CLI and Your First Terminal Session (Stage 11, Lesson 1)

### 1. Installing the Standalone Binary (Linux / macOS / npm / WinGet)

```bash
# Official Linux/macOS install script (validates checksum, installs to ~/.local/bin/copilot)
curl -fsSL https://gh.io/copilot-install | PREFIX="$HOME/.local" bash
export PATH="$HOME/.local/bin:$PATH"
which copilot && copilot --version

# Cross-platform alternatives
npm install -g @github/copilot          # Node.js 22+
brew install --cask copilot-cli         # Homebrew
winget install GitHub.Copilot           # Windows WinGet
```

### 2. Authentication & BYOK Options (2027)

```bash
copilot login                           # OAuth browser flow (desktop) or --device-code (SSH/CI)
# Headless env token precedence: COPILOT_GITHUB_TOKEN > GH_TOKEN > GITHUB_TOKEN
# BYOK (OpenAI-compatible / Ollama): COPILOT_PROVIDER_BASE_URL + COPILOT_PROVIDER_API_KEY
```

### 3. Read-Only Repo Orientation & Small Scoped Edit (`copilot -p`)

```bash
# Step 1: Orient read-only first (+0 -0 lines changed, prints --resume=<id>)
copilot -p "Explain the architecture of this TeamLunch repository in 5 concise bullets, citing main modules in teamlunch/ and how tests are run." --allow-all-paths --no-auto-update

# Step 2: Scoped edit + focused pytest tests
copilot -p "Add format_item_count(count: int) -> str to teamlunch/formatter.py returning '1 item' for 1 and '<count> items' otherwise, raising ValueError if count < 0, plus 3 focused pytest tests in tests/test_formatter_cli.py." --allow-all-tools --no-auto-update
```

### 4. Local Diff Review & Pytest Verification (VS Code Integrated Terminal)

```bash
git diff teamlunch/formatter.py
.venv/bin/pytest tests/test_formatter_cli.py -v
TZ=UTC .venv/bin/pytest -q
git status -s
```

- **Focused tests:** `5 passed in 0.06s` (with parametrized `[zero]`, `[two]`, `[ten]` IDs loaded automatically from `.github/instructions/tests.instructions.md`)
- **Full TeamLunch regression suite:** `276 passed in 0.49s`
- **Clean diff:** `git status -s` showed only `M teamlunch/formatter.py` and `?? tests/test_formatter_cli.py`.

See `rebuild-2027/stage-11/lesson-51-installing-github-copilot-cli-and-your-first-terminal-session/` for the 1-page `resources/cli-command-card.pdf`, challenge, and verified solution.

---

## Lesson 52 — Copilot CLI Workflows: Allowing and Denying Tools, Scripting and Git Tasks (Stage 11, Lesson 2)

### 1. Enforcing Least-Privilege Permissions (Deny Always Wins)

```bash
copilot -p "Check git status, show the latest commit with git log -1 --oneline, and try running git push --dry-run to verify deny rules." \
  --allow-tool 'shell(git:*)' \
  --deny-tool 'shell(git push)' \
  --deny-tool 'write(.env)' \
  --no-auto-update
```

- `--allow-tool 'shell(git:*)'` permits read-only Git inspection, while `--deny-tool 'shell(git push)'` overrides it immediately — even inside a chained `&&` command — proving strict **deny-wins precedence**.
- Always re-apply explicit permission flags when continuing a session with `copilot --resume=<id>`.

### 2. Generating a Reusable Python Maintenance Script (No Shell Access)

```bash
copilot -p "Create scripts/check_menu_invariants.py that imports MenuItem from teamlunch.menu and format_price from teamlunch.formatter, verifies sample TeamLunch items have non-empty names and positive int price_cents, prints OK with item count, and exits 0." \
  --allow-tool 'write' \
  --allow-tool 'read' \
  --deny-tool 'shell(rm:*)' \
  --deny-tool 'shell(git push)' \
  --no-auto-update
```

- Granting only `read` and `write` lets Copilot inspect `teamlunch/menu.py` and write `scripts/check_menu_invariants.py` while blocking unattended shell execution until you review the file in VS Code.

### 3. Running Locally, Staging, and Drafting a Conventional Commit Message

```bash
PYTHONPATH=. .venv/bin/python scripts/check_menu_invariants.py && git add scripts/check_menu_invariants.py

copilot -p "Inspect the staged changes with git diff --staged and git status -s, then draft a Conventional Commit message (subject line plus two concise bullet points). Do not run git commit or git push." \
  --allow-tool 'shell(git diff:*)' \
  --allow-tool 'shell(git status:*)' \
  --deny-tool 'shell(git commit)' \
  --deny-tool 'shell(git push)' \
  --no-auto-update
```

- Copilot inspects `git status -s && git diff --staged` and drafts a grounded Conventional Commit message (`feat(scripts): add check_menu_invariants.py`) while `git commit` and `git push` remain explicitly denied.

### 4. Local Verification Gate (VS Code Integrated Terminal)

```bash
git status -s && PYTHONPATH=. .venv/bin/python scripts/check_menu_invariants.py && TZ=UTC .venv/bin/pytest -q
```

- **Staged status:** `A  scripts/check_menu_invariants.py`
- **Invariant script:** `OK: 5 items` (exit code 0)
- **Full TeamLunch regression suite:** `276 passed in 0.43s`

See `rebuild-2027/stage-11/lesson-52-copilot-cli-workflows-allowing-and-denying-tools-scripting-and-git-tasks/` for the verified script, command summary, and practice prompt.

## Lesson 53 — The GitHub Copilot App: Parallel Sessions, Plan and Autopilot Modes (Stage 11, Lesson 3)

The GitHub Copilot desktop app runs several agent sessions on one repository at the same time. Each session can use its own git worktree, so the sessions do not overwrite each other's files. You still review every diff and run the tests yourself before you keep the changes.

### 1. Start a Session on a New Worktree

In the app, choose **+** next to Sessions, pick the local repository (`teamlunch_l53`), and check the composer bar before you send the prompt:

- Repository: `teamlunch_l53`
- Where to work: **Worktree master** opens a menu with **New worktree** (toggle on) or **Branch**. With New worktree on, the session gets its own directory under `~/.copilot/copilot-worktrees/teamlunch_l53/` and its own branch.
- Where it runs: **Computer** (local) or Cloud.
- Mode: **Interactive**, **Plan**, or **Autopilot**.

### 2. Session 1 — Interactive Mode

Interactive mode is "Step-by-step collaboration". Copilot stops and asks before it runs commands, so you approve each step.

Prompt used in the live session:

```text
Add summarize_order_counts(counts: list[int]) -> dict[str, int] to teamlunch/order_count.py returning total_orders, non_zero_days, and peak_orders (0 for empty list). Add unit tests in tests/test_order_count.py and run .venv/bin/pytest tests/test_order_count.py.
```

- The session renamed its branch to `emmanuelcorelscreatives-summarize-order-counts`.
- Interactive mode showed the proposed implementation and asked **Run these commands**. Choosing **Run these commands** let it write the files and run the tests.
- Result: `summarize_order_counts` added to `teamlunch/order_count.py`, with a parametrized test in `tests/test_order_count.py` covering four cases: an empty list, all-zero days, a single day, and mixed days.

### 3. Session 2 — Plan Mode (Second Worktree, in Parallel)

Plan mode is "Plan first, execute when ready". Copilot writes a plan and waits for your approval before it edits files.

```text
Add format_digest_header(team_name: str, order_count: int) -> str to teamlunch/daily_digest.py returning a header line with singular/plural order label, plus unit tests in tests/test_daily_digest.py. Verify with the main checkout's .venv/bin/pytest tests/test_daily_digest.py.
```

- The plan panel showed **Plan: format_digest_header**: the output format, the `ValueError` cases for a blank team name or a negative count, and the test cases.
- **Review plan** offers **Approve and implement this plan**, **Exit plan mode and I will prompt myself**, or **Suggest changes to the plan**. Choose **Continue** to approve.
- A worktree has no `.venv` of its own, so the tests ran with the main checkout's `.venv/bin/pytest`. Result: the focused tests and the full suite passed in the worktree.

### 4. Session 3 — Autopilot Mode (Third Worktree)

Autopilot mode is "End-to-end execution without interruption". The same Mode menu also holds **Tool permissions** (Default, Assisted, or Approve all).

```text
Add format_receipt_footer(item_count: int, currency: str = 'USD') -> str to teamlunch/receipt_formatter.py returning a formatted footer with singular/plural item count and currency, raising ValueError for negative item_count. Add unit tests in tests/test_receipt_formatter.py and verify with the main checkout's .venv/bin/pytest tests/test_receipt_formatter.py.
```

- Autopilot edited `teamlunch/receipt_formatter.py`, added tests to `tests/test_receipt_formatter.py`, and ran the tests without stopping for approval.
- The sidebar listed all three TeamLunch sessions together: Receipt footer formatter, Digest header formatting, and Summarize order counts function.

### 5. Review the Worktrees in VS Code

Open the TeamLunch folder in VS Code so the project tree, the editor, and the integrated terminal are visible together.

```bash
git worktree list
git status
git -C ~/.copilot/copilot-worktrees/teamlunch_l53/emmanuelcorelscreatives-silver-guide diff teamlunch/order_count.py
git -C ~/.copilot/copilot-worktrees/teamlunch_l53/emmanuelcorelscreatives-cautious-couscous diff teamlunch/daily_digest.py
git -C ~/.copilot/copilot-worktrees/teamlunch_l53/emmanuelcorelscreatives-urban-sniffle diff teamlunch/receipt_formatter.py
```

- `git worktree list` shows the main checkout on `master` plus one worktree per session, each on its own branch.
- `git status` in the main checkout stays clean while the sessions work.
- Read each diff line by line: the empty-list default in `summarize_order_counts`, the singular/plural label and validation in `format_digest_header`, and the `ValueError` for a negative `item_count` in `format_receipt_footer`.

### 6. Bring the Reviewed Changes Together and Run the Full Suite

```bash
for wt in emmanuelcorelscreatives-silver-guide emmanuelcorelscreatives-cautious-couscous emmanuelcorelscreatives-urban-sniffle; do
  git -C ~/.copilot/copilot-worktrees/teamlunch_l53/"$wt" diff | git apply
done
git status --short
.venv/bin/pytest -q
```

- Each session changed a different module, so the three diffs applied with no conflicts.
- `git status --short` lists the six modified files: three modules and three test files.
- Full suite after integration: `290 passed` (276 before this lesson, plus 14 new tests).

Next, Lesson 54 covers Copilot on GitHub.com and mobile, Spaces, and Copilot Memory.

## Lesson 54 — Copilot on GitHub.com and Mobile, Spaces and Copilot Memory (Stage 11, Lesson 4)

Copilot is not limited to the editor. On GitHub.com you can attach a repository as context, ask a question, and follow up in the same conversation. Copilot Spaces keep a reusable set of instructions and sources, and Copilot Memory can carry repository facts and personal preferences across sessions when your plan and settings allow it. GitHub Mobile offers the same ask-and-check habit on a phone.

### 1. Ask a Repository Question on GitHub.com

1. Open GitHub Copilot on GitHub.com and start a new chat.
2. Click the **+** menu in the prompt box, choose **Repository**, and pick the course repository `eca-ai-assisted-python-github-copilot`. The repository chip appears inside the prompt box.
3. Check the chip before you send. If an unrelated repository is attached, remove it so the answer is grounded in the right codebase.
4. Ask one clear question:

```text
What is the main purpose of this repository, and how is the code organized?
```

- Copilot described the repository as the Emmanuel Corels Academy 2027 course repository for learning AI-assisted Python development with GitHub Copilot, built around the TeamLunch lunch-ordering and settlement app.
- It listed `README.md`, `COMMANDS_AND_EXPLANATIONS.md`, the stage folders under `rebuild-2027/`, each lesson's README, PDF resources, challenge and solution, the self-contained TeamLunch labs (`teamlunch/` modules, `tests/`, `requirements.txt`, `pytest.ini`), and the CI workflow `.github/workflows/python-tests.yml`.
- It concluded that the repository is primarily educational courseware.

### 2. Follow Up in the Same Conversation

Keep the follow-up in the same thread. The repository stays attached, so you do not have to restate it.

```text
Where are the tests for the TeamLunch app, and how do I run them?
```

- Copilot answered that the tests are in each TeamLunch lab's `tests/` directory, for example `rebuild-2027/stage-03/lesson-11-.../teamlunch/tests/`.
- Run them from that lab's `teamlunch/` directory (the parent of `tests/`):

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

- Each lab has its own `requirements.txt` and `pytest.ini`, so run the commands from the specific lab you want to test.
- Copilot can explain the project, but the repository is the source of truth. If an answer names a file or path, open it and confirm.

### 3. Configure a Copilot Space

A space organizes the files, pull requests, issues, and standards Copilot uses to answer questions.

1. Open **Spaces** in the Copilot sidebar. **Create space** lets you name a new space and choose whether you or an organization owns it.
2. Open the space. In this lesson the private space **TeamLunch specs and issues** is used.
3. Open **Instructions** and add free text that says what the space should focus on, then click **Save**:

```text
Explain TeamLunch code for beginners. Prefer pytest examples and point to the exact file.
```

- Instructions guide every chat started from the space. The optional description helps people understand the space but does not change Copilot's answers.

4. Click **Add sources** and add the course repository. The source row shows the note **Spaces work best with specific files added**.
   - A whole repository is searched, and relevant content is retrieved.
   - An individual file is loaded in full for every question in the space.
5. The space's **Visibility** shows **No access** for others, so this private space is not shared.

### 4. Ask the Space a Question

1. Click **Start chat** in the top right. The new session shows the chip **Space: TeamLunch specs and issues**.
2. Ask a question that the attached source can answer:

```text
Which files handle the weekly order digest?
```

- Copilot answered: for the weekly order summary, start with `weekly_reports.py`, which groups orders into a weekly summary and formats the readable report, and `weekly_csv_export.py`, which exports that summary as CSV.
- The links pointed to the Stage 9 solution, and Copilot noted that `daily_digest.py` is a separate daily digest, not the weekly summary.
- Read which files the answer names and open them to confirm.

### 5. Check Copilot Memory and Spaces in Settings

Open your Copilot settings on GitHub.com (**Settings**, then **Copilot**, then **Features**).

- The top of the page shows that **GitHub Copilot Pro** is active for the account.
- **Copilot Memory** is set to **User and repository memories allowed**.
  - Repository-level facts describe a codebase, such as conventions, architecture, and test commands, and can help collaborators.
  - User-level preferences describe how you personally like to work, such as explaining changes before applying them, and follow you between repositories.
  - Disabling memory does not delete existing memories. Organization and repository policies can still limit what is supplied.
- **Dreaming (Preview)** is **Disabled**. Dreaming works in the background to improve memories and guidance.
- **Copilot Spaces**, **Copilot Spaces Individual Access**, and **Copilot Spaces Individual Sharing** are **Enabled**.

### 6. Copilot on GitHub Mobile

This part is shown from the official GitHub documentation, not from a phone.

- In GitHub Mobile, tap the Copilot icon, often in the bottom right, and type in the **Ask Copilot** box. The icon is not on every page, so move to another page and look again if it is missing.
- Open a repository first to ask about that repository. Open a file to ask about the whole file, or copy specific lines and paste them into the chat.
- Follow-up questions stay in the same conversation. Organization policies can limit Copilot Chat in GitHub Mobile.

### Checklist

- [ ] Attach the right repository before asking a question on GitHub.com.
- [ ] Ask one clear question, then follow up in the same conversation.
- [ ] Confirm any file path or command Copilot names against the repository.
- [ ] Give a space clear instructions and add the sources it should use.
- [ ] Start the chat from the space and check which files the answer names.
- [ ] Check the Copilot settings page for your plan, Memory setting, and Spaces access.

Next, Lesson 55 is the Stage 11 finale: Copilot Automations for recurring repository tasks.

## Lesson 55 — Stage 11 Finale: Copilot Automations for Recurring Repository Tasks (Stage 11, Lesson 5)

**Outcome:** Automate a recurring repository task on a schedule or event.

**Practice:** Create a weekly automation that checks for missing tests and proposes additions.

**Deliverable:** Stage 11 challenge and solution, plus a one-page cheat sheet.

### Stage 11 recap

Lesson 51 installed GitHub Copilot CLI and opened a first terminal session. Lesson 52 controlled what the CLI may run: allow and deny tools, draft a commit message, and write a small maintenance script. Lesson 53 used the GitHub Copilot app for parallel sessions, with Interactive and Plan modes. Lesson 54 used Copilot on GitHub.com and mobile, built a TeamLunch Space, and looked at Copilot Memory. Those surfaces start work when you ask. An automation saves the task once, then starts Copilot cloud agent when a schedule, a repository event, or the API fires.

### What Copilot automations are

GitHub documents Copilot automations as a way to run Copilot cloud agent automatically. You define a name, a type, a prompt, one or more triggers, and the tools Copilot may use.

- A personal automation is visible only to you, bills AI credits to you, and acts with your identity.
- A shared automation is visible to people with access to the repository, bills the repository owner, and acts as Copilot.
- You cannot change the type after you create it.
- Automations are stored separately from the repository contents. They are not committed to Git.

A schedule trigger runs hourly, daily, or weekly. A cron trigger names a time with cron syntax. GitHub's December 2026 changelog describes the cron trigger for automations in Copilot for JetBrains. GitHub Actions also uses cron syntax for a workflow schedule, but that is a different mechanism. Each automation run uses GitHub AI credits and GitHub Actions minutes.

Automations are available in private and internal repositories only. The course repository is public, so the live practice used a private practice repository created for this lesson. It holds the same TeamLunch lab. The course repository stays public.

### Local check in VS Code

Before creating the automation, the local TeamLunch copy was opened in VS Code. The project tree, the code, and the integrated terminal stayed visible. The inventory compared modules under `teamlunch/` with test files under `tests/`. It printed `NO TEST weekly_reports.py`.

`weekly_summary` in `teamlunch/weekly_reports.py` summarizes orders by day, skips incomplete rows, and returns the order count, the total in cents, and the busiest day.

### Live GitHub.com practice

The live recording opened the private practice repository, showed the Private label, then opened Agents and Automations.

The automation was created manually:

- Name: Weekly missing tests check
- Type: Personal
- Trigger: Schedule, Weekly, Monday at 9:00 AM GMT+1
- Tools: Get file, Create PR, Commit and push changes
- Per-run limit: 30 AI credits

The prompt asked Copilot to check the TeamLunch Python modules for missing tests, compare files under `teamlunch/` with files under `tests/`, name any source module that has no test, especially `teamlunch/weekly_reports.py` if it has none, propose test additions in a pull request, not merge, and not change unrelated files.

The automation was run with the schedule trigger and Run now. The cloud agent session opened draft pull request #1, "Add tests for uncovered TeamLunch modules", which added `tests/test_weekly_reports.py` and `tests/test_format_hook_demo.py`. The session reported 11 focused tests and all 287 suite tests passed, and it used 1.3 AI credits. The pull request was not merged. The automation was then disabled.

### Review and safety

- Grant only the tools the task needs.
- Do not put secrets in the prompt.
- By default, GitHub Actions workflows do not run on a pull request opened by Copilot until a user with write access approves them.
- Review proposed tests before merge.
- Disable a demo automation when the practice is done.

### Stage 11 challenge

Create a weekly automation that checks for missing tests and proposes additions, compare it with the solution, and keep the one-page cheat sheet. Use a private or internal repository. Do not change a public repository's visibility just to force the demo.

Next, Stage 12 reviews security and code quality with Copilot.

## Lesson 56 — Why AI-Generated Code Needs Security Review: Common Vulnerability Patterns (Stage 12, Lesson 1)

### 1. Seed the Local TeamLunch Orders Database

```bash
.venv/bin/python scripts/seed_orders_db.py
```

- Creates `data/teamlunch_orders.db` with fictional customers ada, bola and chidi, plus four orders. The review stays entirely local.

### 2. Generated Lookup That Builds SQL by String Concatenation

Copilot wrote `teamlunch/customer_orders.py` with the username pasted into the SQL text:

```python
return connection.execute(
    "SELECT orders.* FROM orders "
    "JOIN customers ON orders.customer_id = customers.id "
    f"WHERE customers.username = '{username}'"
).fetchall()
```

- The generated tests cover a matching username and a non-string value. They do not try an input that changes the SQL.

### 3. Failure Case on the Local Database

```bash
.venv/bin/python -c "from teamlunch.customer_orders import find_orders_by_username as f; print(f('ada'))"
.venv/bin/python -c "from teamlunch.customer_orders import find_orders_by_username as f; print(f(\"' OR '1'='1\"))"
.venv/bin/pytest tests/test_customer_orders.py -q
```

- `ada` returns only ada's orders.
- The harmless local test string `' OR '1'='1` changes the WHERE clause and returns orders for other customers.
- The focused tests still report `2 passed`.

### 4. Safe Parameterized Version

```python
return connection.execute(
    "SELECT orders.* FROM orders "
    "JOIN customers ON orders.customer_id = customers.id "
    "WHERE customers.username = ?",
    (username,),
).fetchall()
```

- The question mark is a bound parameter. The username is passed separately, so the database treats it as a value.

### 5. Safe Rerun

```bash
.venv/bin/python -c "from teamlunch.customer_orders import find_orders_by_username as f; print(f('ada'))"
.venv/bin/python -c "from teamlunch.customer_orders import find_orders_by_username as f; print(f(\"' OR '1'='1\"))"
.venv/bin/pytest tests/test_customer_orders.py -q
```

- `ada` still returns only ada's orders.
- The same harmless local test string returns `[]`.
- `2 passed`.

### Secure Review Checklist

1. Find every input that enters the function.
2. Require bound parameters for SQL. No f-strings or string formatting.
3. Do not build shell commands from user text.
4. Keep secrets, tokens and passwords out of the repository.
5. Check authorization, not only that the caller is signed in.
6. Read the tests and ask which unsafe input they never try.
7. Treat Copilot as an assistant. You decide whether the change is safe to keep.

See `rebuild-2027/stage-12/lesson-56-why-ai-generated-code-needs-security-review-common-vulnerability-patterns/` for the safe lookup, the local seed script, and the secure review checklist PDF.

## Lesson 57 — Finding and Fixing Vulnerabilities: Injection, Secrets and Unsafe Input (Stage 12, Lesson 2)

Review TeamLunch for injection, missing authorization checks and leaked secrets, then fix each finding with Copilot as an assistant, not an authority. This section follows Lesson 56 in numeric order. Every credential in the lab is obviously fake, and every check stays local.

### 1. Review the three files before editing

In signed-in VS Code, keep the project tree, the editor and the integrated terminal visible. Open `teamlunch/menu_search.py`, `teamlunch/admin_orders.py` and `teamlunch/notify_config.py`, then ask Copilot Chat to inspect them for injection, missing authorization checks and leaked secrets, without editing yet.

- The search query joined the person name into SQL.
- The admin export ignored the caller role.
- `notify_config.py` stored an obviously fake demo key in source. Copilot said that labeled fake value was not a usable secret. Treat Copilot as an assistant and still remove the hardcoded value.

### 2. Read the unsafe search query line by line

The vulnerable search builds SQL by placing the person name inside quotes in the statement, then executes that finished string. If the name contains a quote, the database can read part of the name as SQL instead of as data. That is dangerous because a search can change which rows come back, including orders that belong to someone else. The walkthrough stays local and does not run an attack.

Ask Copilot to fix the SQL injection by passing the person name as a bound parameter, and to change only that file. Compare the suggestion with the code before keeping it.

```python
query = "SELECT order_id, person FROM orders WHERE person = ?"
return list(conn.execute(query, (person,)).fetchall())
```

- The person name is passed separately, so a quote in the name stays data.
- The focused test searches for Ada with a trailing quote and expects no rows. A normal search for Ada still returns Ada's order.

### 3. Read the missing authorization check line by line

The admin export accepts a user and a store, then assigns the user to underscore, so the role is ignored. It returns every stored order. That is dangerous because any caller who can reach the function, including a guest, can list every order. Authentication is not the same as authorization.

Ask Copilot to raise `PermissionError` unless the user role is `kitchen_admin`. Review that suggestion before keeping it.

```python
if user.get("role") != "kitchen_admin":
    raise PermissionError("Kitchen administrator access required")
return store.list_orders()
```

- A caller whose role is not `kitchen_admin` is denied before orders are listed.
- The focused test calls the export as a guest and expects `PermissionError`, then calls it as a kitchen admin and expects the stored orders.

### 4. Read the fake secret, then move it to the environment

`notify_config.py` stored an obviously fake demo key in source and returned that constant. A secret in source is dangerous because anyone who can read the repository, a log, or a copied file can copy the value. Copilot said there were no leaked secrets because the value is labeled as a fake demo key. Disagree with that conclusion: a labeled fake key is still a credential stored in source, and the same pattern would leak a real key.

```python
import os

NOTIFY_SENDER = "teamlunch-demo@example.invalid"

def payment_api_key() -> str:
    return os.environ["TEAMLUNCH_PAYMENT_API_KEY"]
```

Keep local environment files out of Git. `.gitignore` lists `.env`. `.env.example` shows the variable name with an obviously fake placeholder:

```bash
# Copy to .env for local development. Use an obviously fake placeholder only.
TEAMLUNCH_PAYMENT_API_KEY=fake_env_demo_key_not_real
```

If a real secret is ever committed, rotate it, because deleting the line does not remove it from Git history. History scrubbing is a separate coordinated cleanup, described only.

### 5. Verify the fixes locally

```bash
TZ=UTC .venv/bin/pytest -q tests/test_security_review_l57.py
TZ=UTC .venv/bin/pytest -q
```

- Focused security tests: 3 passed
- Full TeamLunch suite: 279 passed

### Closing checklist

1. Read the vulnerable lines yourself.
2. Ask Copilot to name the risk, the file, and a safe fix, without editing yet.
3. Compare the suggestion with the code, because Copilot is an assistant, not an authority.
4. For injection, pass caller input as a bound parameter.
5. For authorization, require the expected role before returning protected data.
6. For secrets, remove the value from source, load it from the environment, and keep `.env` out of Git.
7. Run the focused test and the full suite.
8. If a real secret was committed, rotate it and plan any history cleanup separately.

Practice continues in the stage finale: repeat the review on one more helper and write down why you accepted or rejected each Copilot suggestion. Next, Lesson 58 runs on-demand security reviews and secret scanning in Copilot.

See `rebuild-2027/stage-12/lesson-57-finding-and-fixing-vulnerabilities-injection-secrets-and-unsafe-input/` for the fixed files, `.gitignore`, `.env.example`, local tests and practice prompt.

## Lesson 58 — On-Demand Security Reviews and Secret Scanning in Copilot (Stage 12, Lesson 3)

Run the on-demand security-review agent on a local TeamLunch branch that contains an obviously fake credential and a concatenated SQL lookup. Read each finding against the code. This section follows Lesson 57 in numeric order. Every credential in the lab is obviously fake, and every check stays local. GitHub.com is not opened. GitHub-side secret scanning and push protection are described from official documentation only.

### 1. Know what an on-demand review is

An on-demand security review is a review you start yourself, against local changes or a branch diff. It is not a background scan of the whole repository history. In VS Code Chat, the slash command is `/security-review`. The same command exists in Copilot CLI.

On this machine, Copilot CLI reported that no authentication information was found, so the live review used signed-in VS Code Chat. The security-review agent is available there. It reviews staged and unstaged changes, or the branch diff, and it is instructed not to modify the code.

### 2. Open the planted branch

The lab is TeamLunch on branch `security-review-demo`. Keep the project tree, the editor and the integrated terminal visible.

```bash
git branch --show-current
git diff master...HEAD --stat
```

The branch diff against master adds two files:

- `teamlunch/payment_client.py` stores `FAKE_DEMO_ONLY_NOT_A_REAL_SECRET_0000`. The comment above it says this is a fake demo credential, not a real key.
- `teamlunch/order_lookup.py` builds a SELECT by placing the username inside the SQL string.

Nothing here is a real secret, and this branch is not pushed.

### 3. Run /security-review and read the findings honestly

In Copilot Chat, run `/security-review` and ask it to review branch `security-review-demo` against master, report security findings, including the planted fake credential if it sees it, and not modify files.

What happened in the recorded review:

1. Copilot started the security-review agent. The agent's own returned result said: "No security vulnerabilities found in the reviewed changes."
2. The same chat then said it was verifying the branch diff directly.
3. The follow-up panel titled Security review findings listed two rows:
   - HIGH, `teamlunch/order_lookup.py`, lines 6 to 7, SQL injection, because username is interpolated into a SQL query.
   - MEDIUM, `teamlunch/payment_client.py`, lines 4 to 8, a hard-coded planted fake credential, explicitly marked as fake and non-production.
4. The panel asked how to proceed: fix the highest severity issues, fix all issues, or commit a summary of findings. That question was left unanswered, because this lesson reviews the findings and does not apply a fix from that prompt.

A later attempt told the agent to read the diff only and not run terminal commands. That attempt could not complete, and it reported no findings. Do not treat that failed attempt as a review result.

### 4. Read the fake credential line by line

```python
# FAKE DEMO CREDENTIAL. This is not a real key and must never be treated as one.
PAYMENT_API_KEY = "FAKE_DEMO_ONLY_NOT_A_REAL_SECRET_0000"

def payment_headers() -> dict[str, str]:
    return {"Authorization": f"Bearer {PAYMENT_API_KEY}"}
```

- The comment marks the value as a fake demo credential.
- The assignment writes that fake value into source.
- `payment_headers` puts the value into a Bearer authorization header.
- The findings table calls this a medium hard-coded planted fake credential and notes that the value is explicitly marked as fake.

Even a labeled fake value is still a credential written into source. The optional secret-scanning detectors were not turned on for this review, so this row is the review's own finding, not a detector result.

### 5. Read the SQL lookup line by line

```python
def find_orders_by_username(connection: sqlite3.Connection, username: str):
    query = f"SELECT id, item FROM orders WHERE username = '{username}'"
    return connection.execute(query).fetchall()
```

- The query line builds a SELECT and inserts the username with an f-string.
- The next line executes that finished string.
- If the username contains a quote, the database can treat part of that text as SQL.
- The findings table marks this high, SQL injection, lines 6 to 7.

Stay local, and do not demonstrate an attack. Compare the finding with the line that builds the query.

### 6. Secret scanning inside security reviews is opt in

Secret scanning inside an on-demand security review is a separate, optional feature. The official documentation says it is in public preview and off by default until January 29, 2027. Until then, you opt in.

- In Copilot CLI, the docs say to turn AI secret detection on with `/settings`, then run `/security-review`.
- In VS Code 1.149 or later, the docs say to turn on `chat.copilot.securityReview.secretDetection.enabled`, then run `/security-review` in a Copilot harness session.

That setting was not enabled in this workspace, so the credential row is not evidence that those detectors ran. If secret detection is off, the documentation says the agent still performs its existing language-model security review.

### 7. GitHub secret scanning and push protection, documentation only

GitHub also has repository secret scanning and push protection. Those pages were not opened on GitHub.com. The lesson uses official documentation plates only.

- Secret scanning looks through Git history on branches for hardcoded credentials, and it can raise an alert after a leak is already in the repository.
- Push protection is designed to block a push that contains a detected secret before that secret reaches the repository. Push protection for repositories is disabled by default, and it can be enabled by a repository administrator.
- An on-demand review in the editor is a local check before you share the branch. It does not replace repository secret scanning or push protection.

### Closing checklist

1. Start `/security-review` yourself, on local changes or a branch diff.
2. If Copilot CLI is not authenticated, use signed-in VS Code Chat.
3. Read the agent's own result, then read any later findings from the same chat.
4. Compare each finding with the code, line by line.
5. Treat a labeled fake credential in source as a finding, even if a first result says nothing was found.
6. Do not treat a failed review attempt as a result.
7. Remember that secret detection inside security reviews is opt in until January 29, 2027.
8. Use repository secret scanning and push protection as separate GitHub-side controls. This lesson shows those only from official documentation.

Practice continues in the stage finale.

See `rebuild-2027/stage-12/lesson-58-on-demand-security-reviews-and-secret-scanning-in-copilot/` for the planted files and the practice prompt.

## Lesson 59 — Code Scanning, Copilot Autofix and Agentic Autofix (Stage 12, Lesson 4)

**Outcome:** Triage code scanning alerts and review autofix pull requests.

**Practice:** Run CodeQL locally, inspect the live GitHub alert, review the Copilot Autofix suggestion and its draft pull request, and learn what agentic autofix looks like where it is available. Practice continues in the stage finale.

This lesson stays defensive. The local work is in signed-in VS Code on a fresh TeamLunch copy: the project tree, the code, and the integrated terminal stay visible together. The GitHub.com part is recorded live on a separate public practice repository, TeamLunch Security Lab. Code scanning is free on public repositories, so that public copy shows the real alert, the Copilot Autofix suggestion, and the draft pull request without changing the course repository. Agentic autofix was Off on that repository, and Assign to Copilot was not offered, so it is explained from the official documentation as what it looks like where it is available. No attack is run.

### What code scanning does

Code scanning analyzes repository code to find security vulnerabilities and coding errors. GitHub can schedule a scan, or run it when code is pushed. A potential problem becomes a repository alert. After the code that triggered the alert is fixed, GitHub closes the alert. Code scanning can use CodeQL, and it can accept results from other tools that write SARIF.

The official docs recommend starting with default setup. A repository owner, organization owner, security manager, or admin can configure it. Default setup needs GitHub Actions enabled, and the repository must be public or have GitHub Code Security enabled.

### Live on GitHub: the public practice repository

Open the public practice repository TeamLunch Security Lab (`teamlunch-security-lab`). It is marked Public and holds the same TeamLunch code. Open `teamlunch/order_filter.py`. Before the fix, line 16 built the SQL query with an f-string, which placed the person name inside the query text, and line 17 executed that finished string.

```python
query = f"SELECT order_id, person FROM orders WHERE person = '{person}'"
return list(conn.execute(query).fetchall())
```

In Settings, open Advanced Security and scroll to Code Security. CodeQL analysis shows Default setup. Copilot Autofix is On. Agentic autofix is Off on this repository. On the Actions tab, the CodeQL Setup workflow run finished successfully in 1 minute 13 seconds. That scan created the alert.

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

### Live on GitHub: the alert, Copilot Autofix, and the draft pull request

Open Security and quality, then Code scanning. There is one open alert. Alert number 1 is titled **SQL query built from user-controlled sources**. It is rated High and points to `order_filter.py` at line 17.

Select **Show paths**. The path has 10 steps. It starts at the source, the import of Flask `request`, and follows the person value from the request arguments. Step 10 is the sink, where the SQL query depends on a user-provided value.

The recommendation says most database connector libraries offer a way of safely embedding untrusted data into a query, by means of query parameters or prepared statements. That matches the bound-parameter fix made locally.

Select **Generate fix**. Copilot Autofix shows that it is generating a fix suggestion. The page kept showing that message until a reload, and then the finished suggestion appeared. Copilot Autofix says to use a parameterized query instead of constructing SQL with string interpolation, and that no new imports or helper methods are required.

The diff replaces the f-string and the plain execute call:

```python
query = "SELECT order_id, person FROM orders WHERE person = ?"
return list(conn.execute(query, (person,)).fetchall())
```

Review that change before you commit it. **Commit to new branch** uses the branch `alert-autofix-1`, with Open a pull request selected. The result is draft pull request number 1, titled Potential fix for code scanning alert no. 1. It is not merged. The description says the fix was suggested by Copilot Autofix.

On Files changed, the old f-string lines are removed and the parameterized query and the tuple are added. Back on the conversation, the commit shows a green check, and all checks have passed, including the CodeQL analysis. Copilot is listed under Reviewers, and the page offers **Copilot can watch this pull request** with a **Watch and fix** button. Assign to Copilot was not offered on this alert or this pull request.

### Agentic autofix, where it is available

Agentic autofix could not be practiced on this account. It was Off in the practice repository settings, and neither the alert nor the pull request offered Assign to Copilot. The explanation below is from the official documentation. It is not a recorded practice step.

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

## Lesson 60 — Public Code Matches, Content Exclusion and a Copilot Security Audit (Stage 12, Lesson 5)

**Outcome:** Decide how Copilot handles suggestions that match public code, write content exclusion paths for sensitive files, and audit TeamLunch with the Stage 12 security checks.

**Practice:** Set or review Suggestions matching public code, inspect code references, write exclusion paths, and run a security audit of TeamLunch. This is the Stage 12 finale.

Local work is recorded live in signed-in VS Code, with the project tree, the editor, and the integrated terminal visible together. The GitHub.com settings are recorded live on GitHub.com. Nothing on GitHub was changed or saved during the recording.

### Suggestions matching public code

Copilot can generate code that matches public code on GitHub. The personal Copilot setting **Suggestions matching public code** has two choices. The GitHub.com dropdown labels them **Allowed** and **Blocked**.

- **Blocked** checks a suggestion, with about 150 characters of surrounding code, against public code on GitHub in most Copilot products. A match, or a near match, is not shown.
- **Allowed** lets matching suggestions appear, with details of the matches.

On the live recording, the personal account dropdown was open, the choices were Allowed and Blocked, and the current value was Allowed. The menu was closed without changing it. If the control is locked, an organization or enterprise policy may set it for you. The public-code index excludes private repositories, and it is refreshed periodically.

### Code references and licenses

When matching suggestions are allowed, Copilot can show where similar code was found. These are code references. For inline suggestions, only accepted, unchanged suggestions are checked. Matches typically occur in less than one percent of inline suggestions. A reference helps you decide whether to use, attribute, or remove the code.

In VS Code, open **View > Output**. On this VS Code build, the `[CODE REFERENCING]` line appeared in the **GitHub Copilot Chat** output channel. The channel named **GitHub Copilot Log (Code References)** stayed empty. Read the channel that actually contains the line.

The live demo opened `examples/fizz_buzz_demo.js`, typed `function fizzBuzz()`, and accepted the inline suggestion with Tab. The visible reference was timestamped from an earlier acceptance of the same suggestion. It reported similar code with 3 license types: GPL-3.0, MIT, and unknown. The later acceptance in this take did not add a second line.

### Content exclusion

Content exclusion tells Copilot to ignore certain files. In an excluded file, inline suggestions are not available. Its content does not inform suggestions in other files, or Copilot responses, and excluded files are skipped by Copilot code review.

Repository-level content exclusion is available only for a repository owned by an organization with Copilot Business or Copilot Enterprise, not for a personal repository. On the live recording, the public course repository belongs to a personal account. Under **Code, planning, and automation**, the Copilot entry expanded to Code review, Cloud, Internet access, MCP servers, Memory, and Dreaming. There was no Content exclusion entry. The Organizations page said: You are not a member of any organizations.

The lab file is a reference list. Saving it does not configure anything.

```yaml
# .github/copilot-content-exclusion.example.yml
- ".env"
- "secrets*"
- "*.pem"
- "/private/**"
```

Content exclusion is a guardrail for tools GitHub controls, not a file system security boundary. Third-party MCP servers are not guaranteed to respect it, and Copilot may use indirect editor information, such as hover definitions. It does not apply to symbolic links. Changes can take up to 30 minutes to reach an IDE. In VS Code, **Developer: Reload Window** reloads them sooner. Do not save a rule that changes Copilot for other people.

### Security audit of TeamLunch

Start with the files exclusion would protect.

- `.env.example` holds a fake placeholder key, not a real key.
- `.gitignore` lists `.env`, so a real local environment file stays out of Git.
- `git ls-files | wc -l` printed 78 tracked files.
- The secret search found names and placeholders only, including the fake placeholder in `private/partner_delivery.yml`.
- `teamlunch/notify_config.py` reads `TEAMLUNCH_PAYMENT_API_KEY` from the environment. The key is not stored in source.
- `git ls-files | grep -E "(^|/)\.env$"` printed **no tracked .env file**.

```bash
git ls-files | wc -l
git ls-files -z | xargs -0 grep -n -i -E "api_key|secret|token|password" | head -40
git ls-files | grep -E "(^|/)\.env$" || echo "no tracked .env file"
```

Then use the tools from this stage. In Copilot Chat, run `/security-review` and ask it to report findings without modifying files. The recorded reply was: **No security vulnerabilities found in the reviewed changes.** Scan with CodeQL and print the CSV. The security-extended results file was empty, 0 findings. `requirements.txt` lists only `pytest>=8.0`. The full test suite printed **281 passed**.

```bash
codeql database create codeql_db_l60 --language=python --source-root=. --overwrite
codeql database analyze codeql_db_l60 codeql/python-queries:codeql-suites/python-security-extended.qls --format=csv --output=codeql_l60.csv
cat codeql_l60.csv
TZ=UTC .venv/bin/pytest -q
```

### GitHub security overview

On the live **Security and quality** tab:

- Code scanning is not enabled. The page offers a link to enable code scanning, and CodeQL shows Set up.
- Secret scanning is enabled, with zero open and zero closed alerts, and the page says no secrets found.
- Dependabot alerts are off.

In **Settings > Advanced Security**:

- Secret scanning is on, push protection is on, and Copilot Autofix is on.
- The AI scan options and agentic autofix are off.
- Dependabot alerts, security updates, and grouped security updates are off.

Push protection blocks a push that contains a detected secret. Nothing was changed during the recording. Do not enable paid features just to complete the audit.

### Closing checklist

1. Decide the public code policy, Allowed or Blocked, and note whether a policy locks it.
2. When matches are allowed, check code references and licenses in the output channel that shows the line.
3. Write content exclusion paths for sensitive files, knowing exclusion is a guardrail.
4. Keep real secrets out of Git, and read every secret search hit.
5. Run `/security-review` and read its findings against the code.
6. Run CodeQL and read every finding.
7. Check secret scanning, push protection, code scanning, and Dependabot on GitHub.
8. Run the tests.

The Stage 12 challenge asks you to run this audit on your own TeamLunch copy and compare your notes with the solution and the cheat sheet.

## Lesson 61 — Copilot for Teams: Business and Enterprise Policies, Seats and MCP Controls (Stage 13, Lesson 1)

**Outcome:** Understand the organization policies that govern Copilot features, including plans, seats, feature toggles, MCP controls, and agent and model policies.

**Practice:** Walk through org policy settings, seats and feature toggles. This account is a personal Copilot Pro account and is not a member of any organization, so the organization and enterprise pages are taught from the official GitHub Docs. The personal Copilot settings on GitHub.com are recorded live. Nothing on GitHub was changed or saved.

Local work is recorded live in VS Code, with the project tree, the editor, and the integrated terminal visible together.

### Copilot Business and Copilot Enterprise

GitHub offers individual plans, such as Copilot Pro, and plans for teams.

- **Copilot Business** is made for organizations and enterprises. It offers centralized management and Copilot policy control, at 19 USD per granted seat per month, with 1,900 AI credits per user per month.
- **Copilot Enterprise** is designed for enterprises using GitHub Enterprise Cloud. It includes everything in Copilot Business, at 39 USD per granted seat per month, with 3,900 AI credits per user per month, and priority access to premium models.

Both plans include organization-wide policy management, content exclusion, audit logs, and MCP.

On the live Copilot plans page, the individual plans showed Free at 0 USD, Pro at 10 USD, Pro+ at 39 USD, and Max at 100 USD per user per month. The **For businesses** tab showed Business at 19 USD and Enterprise at 39 USD per user per month.

### How policies work

Policies control which Copilot features, agents and models your users can access, and how they can use them.

- In an enterprise, policies are set at the enterprise level first.
- For most policies, enterprise administrators can enable or disable a policy, or let organizations decide.
- If the enterprise owner has selected a specific policy, the organization cannot override it.
- A user is governed by the policies of the enterprise or organization where they receive their Copilot license.
- If a user gets a license from several organizations in the same enterprise, the least restrictive policy usually applies.
- Across different enterprises, the most restrictive policy almost always applies.

### Organization policies and feature toggles

An organization owner reaches the policies like this:

1. Click your profile picture, then **Organizations**, and select the organization.
2. Under the organization name, click **Settings**.
3. In the sidebar, under **Code, planning, and automation**, click **Copilot**.
4. Click **Policies** to edit the policies that control privacy and availability of features.
5. Click **Models** to edit the availability of models beyond the basic models.
6. For each policy, click the dropdown menu and select an enforcement option.

With Copilot Business or Copilot Enterprise, enabling Copilot in GitHub.com also shows options to opt in to user feedback collection and to preview features.

### Live personal Copilot settings

The live recording opens **Settings**, then **Copilot**, on the personal account.

- The Features page says **GitHub Copilot Pro is active for your account**.
- **Copilot can search the web** is **Disabled**.
- Under **Privacy**, **Suggestions matching public code** is **Allowed**. The dropdown shows Allowed and Blocked, and it was closed without changing the value.
- **Allow GitHub to use my data for AI model training** is **Enabled** on this personal Pro account. GitHub does not use Copilot Business or Copilot Enterprise customer data to train AI models, so that setting is not shown for those plans.
- In the sidebar, the Copilot pages are Features, Code review, **Cloud**, Agent secrets, and Memory. **Cloud** opens **Copilot in the cloud**.
- Under **Your repositories**, **Repository access** is **All repositories**.
- Under **Partner Agents**, **Allow Claude coding agent** is **Off**, and **Allow Codex coding agent** is **Off**.

The **Organizations** page says **You are not a member of any organizations.** There is no organization Policies page or seat list on this personal account.

### Seats

After setting up Copilot Business, an organization owner grants Copilot access to members.

- Seat billing starts when you grant access, no matter when the member first uses Copilot.
- A seat granted mid-cycle is prorated.
- In the organization settings, open **Copilot**, then **Access**, and click **Start adding seats**.
- Choose **Purchase for all members**, or **Purchase for selected members**, to pick teams or users, or upload a CSV file.
- Be careful with a CSV: users who are not members or outside collaborators are invited to join the organization, unless you use Enterprise Managed Users.
- To remove a seat, select the member under Access management and click **Cancel seat**.
- With organization-level revocation, the user keeps access until the end of the billing cycle.

### MCP controls

The Model Context Protocol, or MCP, connects AI models to data sources and tools.

- The **MCP servers in Copilot** policy defines whether MCP servers can run at all across Copilot clients.
- GitHub recommends keeping this policy enabled and, if necessary, restricting servers to an approved list.
- The recommended allowlist is the enterprise managed settings file, which is generally available and applies settings users cannot override. It allows or denies servers by name, server URL, or command.
- The alternative is a custom MCP registry, with **Restrict MCP access to registry servers** set to **Registry only**. That method is in public preview, with less secure matching, because users can bypass it by editing configuration files.

Example team configuration, which does not enforce anything by itself:

```json
{
  "servers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    }
  }
}
```

Example enterprise allowlist:

```json
{
  "allowedMcpServers": [
    { "serverUrl": "https://api.githubcopilot.com/*" }
  ],
  "deniedMcpServers": [
    { "serverCommand": ["npx", "-y", "@modelcontextprotocol/server-filesystem", "/"] }
  ]
}
```

### Agent and model policies

- The **Copilot in the cloud** policy replaced the separate policies for chatting on GitHub.com, chatting on GitHub Mobile, and assigning work to Copilot.
- **Copilot in GitHub Mobile** is a child policy, and people can use it only when both policies allow it.
- For models, an enterprise owner can enable or disable a model for everyone, or delegate the decision.
- In the organization model settings, a lock icon means the enterprise enforced the setting. A dropdown means the organization can choose Enabled or Disabled. **Delegate to Default Policy** means the model follows the **Default availability for released models** policy.

### TeamLunch governance files

```bash
ls docs/copilot-governance-checklist.md .vscode/mcp.example.json .github/managed-settings.mcp.example.json
ls .vscode .github | grep -i mcp
```

- `docs/copilot-governance-checklist.md` has six sections: plan and ownership, policies before seats, seats, MCP servers, agents and models, and review and drift. The decision log records each decision, the reason, the owner and the date.
- `.vscode/mcp.example.json` configures the GitHub MCP server. It is an example for the team, and it does not enforce anything.
- `.github/managed-settings.mcp.example.json` is an enterprise allowlist example. It allows the GitHub MCP server and denies a filesystem server pointed at the root.

### Policy checklist for a 10-person team

1. Configure policies before granting seats, and write down the reason for each choice.
2. Grant seats to selected members or a team.
3. Decide on suggestions matching public code.
4. Keep MCP servers in Copilot enabled, agree on an approved list of servers, and record it in the repository.
5. Decide whether Copilot in the cloud and preview features fit the team.
6. Limit who can change policies, and use the audit log to watch for policy drift.

Next lesson: monitor Copilot with audit logs, usage metrics, budgets and code review insights.

## Lesson 62 — Audit Logs, Usage Metrics, Budgets and Copilot Code Review Insights (Stage 13, Lesson 2)

**Outcome:** Monitor Copilot usage and cost responsibly.

**Practice:** Review usage metrics and audit logs, and set a budget. The monthly TeamLunch review uses a checklist and a sample usage file labeled as sample data.

Personal GitHub.com pages are recorded live on the signed-in personal account. Organization and enterprise pages are taught from the official GitHub Docs, because this account is not in an organization. The local TeamLunch review is recorded live in VS Code, with the project tree, the editor, and the integrated terminal visible together.

### AI credits

Copilot usage is measured in AI credits. One AI credit equals $0.01 USD. Copilot Pro costs $10 a month and includes 1,000 base credits plus 500 flex credits, 1,500 in total. Code completions and next edit suggestions are not billed in AI credits. Included credits do not carry over. The allowance resets at 00:00 UTC on the first day of each month. Since June 1, 2026, AI credits replaced premium request billing, except on older annual plans.

### Live personal usage

On the live recording, **Billing and licensing > AI usage** showed included usage of **580 / 1,500 AI credits** for Copilot Pro, for January 1 to January 2, 2027. The allowance resets on February 1, 2027 UTC. Additional usage was **$0 / $0 budget**, marked **Not enabled**. Each AI credit is $0.01.

The model table listed included credits and included usage:

- Code Review model: 367.36 credits, $3.67
- Claude Sonnet 5.5: 97.00 credits, $0.97
- Fusion (Standard): GPT-6.1 Terra: 72.08 credits, $0.72
- Claude Sonnet 5.6: 21.83 credits, $0.22
- Fusion (Standard): GPT-6 Luna: 11.22 credits, $0.11

**Copilot settings > Usage** confirmed the same included usage, **580 / 1,500 AI credits**, the same reset date, and additional usage of **$0.00 / $0 budget**, **Not enabled**.

### Budgets and alerts

On the live **Budgets and alerts** page, five budgets were already listed: Git LFS, Codespaces, All AI Credit SKUs, Packages, and Actions. Each showed **$0.00 / $0.00**, **100%**, and **Usage blocked**. Those existing $0 budgets are why paid overage stays off. **Included usage alerts** were **On**.

**New budget** offered **AI credits budget**, **Product-level budget**, and **SKU-level budget**. AI credits budget was preselected. **Next** opened **Configure budget**, with scope **Account**. The form notes that usage before budget creation isn't counted in the current billing cycle. The amount entered was $5. **Stop usage when budget limit is reached** was checked by default. **Receive budget threshold alerts** was checked, for emails at 75%, 90%, and 100%. The budget was not saved. The recording cancels without creating it.

A soft budget only sends alerts. A hard budget uses **Stop usage when budget limit is reached**. Because one credit is one cent, a ten dollar budget covers one thousand credits. A new budget counts usage only from its creation date.

### Security log and organization audit log

On the personal account, **Settings > Archives > Security log** lists recent actions. The live filter `action:copilot` showed: **We couldn't find any events matching your search.** An empty result is a real result.

Teams use the organization audit log. Only owners can open it. It keeps 180 days. Search `action:copilot` for Copilot plan events, and `actor:Copilot` for agent activity. This account is not in an organization, so that part is a walkthrough of the official documentation.

### Usage metrics and code review insights

Copilot usage metrics dashboards serve enterprises and organizations, after the **Copilot usage metrics** policy is enabled. Data for a day arrives within two full UTC days. The REST API provides enterprise and organization reports, by user and by repository.

Repository insights is available for organization-owned repositories. Its Copilot code review section appears when the usage metrics and code review policies are enabled. Four cards stand out: overall address rate, high-severity address rate, merged pull requests reviewed by Copilot with no later human change request, and pull requests merged without Copilot review. These signals never replace human review.

### TeamLunch monthly review

```bash
python3 scripts/summarize_usage.py sample-data/sample_copilot_usage.csv
```

The sample file is labeled SAMPLE DATA. The summary printed 20 rows, from 2027-01-04 to 2027-01-28, **Total AI credits: 48.6**, and **Estimated cost: $0.49**, then totals by feature and by model.

Monthly checklist:

1. Record included credits used and any additional usage.
2. Note which models and features used the most.
3. Check the budget, whether it stops usage, and whether alerts are on.
4. Filter the security log, or the organization audit log, for Copilot events.
5. For a team, review usage metrics and code review insights.
6. Choose one improvement and write the result down for next month.

## Lesson 63 — Capstone Brief: Plan the TeamLunch Release with Issues and a Plan (Stage 13, Lesson 3)

**Outcome:** Turn the TeamLunch 1.0 release brief into a milestone, issues, sub-issues, a Projects board, and a reviewed implementation plan.

**Practice:** Plan the release before implementing features. Lesson 64 builds one feature locally with Agent mode and delegates another to Copilot cloud agent. Lesson 65 reviews, secures, documents, and presents the release.

### Release scope

TeamLunch already supports the menu, order entry, pricing in integer cents, SQLite order storage, and text reports. TeamLunch 1.0 adds an admin dashboard, CSV export, and order confirmation notifications, followed by security and regression checks and release documentation. New payment providers and a mobile app are out of scope. The separate public capstone repository is `emmanuelcorelscreatives/teamlunch-capstone`.

### Issues, sub-issues and issue types

An issue describes the problem, the proposed change, and acceptance criteria that can be tested. A sub-issue is an issue linked to a parent. GitHub allows up to 100 sub-issues per parent and eight levels of nesting. Use **Create sub-issue** to create one, or **Add existing issue** to link an existing issue. The default issue types are Task, Bug, and Feature. Labels can add further classification.

### Milestone and Copilot

Open **Issues > Milestones > New Milestone**, enter the title and description, optionally set a due date, and click **Create milestone**. The milestone for this release is **TeamLunch 1.0**, with no due date.

At GitHub Copilot Chat, name the target as owner and repository. Copilot can draft one issue, several issues, or a parent with sub-issues; the documented feature is in public preview. In the recorded session, Copilot created the admin dashboard and CSV export issues directly without showing editable drafts. Both were Feature issues and neither was assigned. Their descriptions were reviewed and edited afterwards, and both issues were then attached to TeamLunch 1.0. Always check newly created issues against the release brief.

The notifications, security, and documentation issues were created manually with **New issue**. Each issue and sub-issue belongs to the same milestone.

For each remaining main issue, use the same form to enter a title and description, then choose the type and the **TeamLunch 1.0** milestone. Issue #3 is a Feature and remains unassigned; issues #4 and #5 are Tasks. To add a child issue, open the parent and choose **Create sub-issue**, enter its title and description, and set its type and milestone. In the recording, this form was opened on issue #1 and cancelled because its two sub-issues already existed. Issue #9 was then removed from issue #2 with **Remove sub-issue**. It remained open and was linked back to #2 through **Add existing issue**. The milestone ends with 11 open issues and 0 closed issues.

- The release contains five main issues and six sub-issues, eleven issues in total.
- Add an admin dashboard for daily TeamLunch orders (Feature)
- Sub-issue under "Add an admin dashboard for daily TeamLunch orders": Calculate the daily admin dashboard summary (Feature)
- Sub-issue under "Add an admin dashboard for daily TeamLunch orders": Restrict the TeamLunch dashboard to administrators (Feature)
- Export TeamLunch orders as CSV (Feature)
- Sub-issue under "Export TeamLunch orders as CSV": Write daily order summaries to a CSV file (Feature)
- Sub-issue under "Export TeamLunch orders as CSV": Make CSV export safe for spreadsheet users (Feature)
- Notify customers when a TeamLunch order is confirmed (Feature)
- Sub-issue under "Notify customers when a TeamLunch order is confirmed": Send one confirmation for each accepted order (Feature)
- Sub-issue under "Notify customers when a TeamLunch order is confirmed": Handle order notification failures safely (Task)
- Run security and regression checks for TeamLunch 1.0 (Task)
- Write TeamLunch 1.0 documentation and release notes (Task)

### Projects board

Open the profile picture menu, choose **Profile**, then **Projects**, and create a project. The recorded project is **TeamLunch 1.0 Capstone**. Select the issues in the repository's Issues list and use the **Projects** menu to add them in bulk. Change the view to **Board**. All eleven cards start in **Todo**. A milestone answers which work belongs to a release; a project shows where each piece of work is now.

### Delegating to Copilot cloud agent

The **Assignees** menu of an issue can assign it to Copilot cloud agent, formerly called the Copilot coding agent. Assigning Copilot starts work and creates a pull request. An optional prompt can specify files and tests. Copilot receives the issue title, description, and comments existing at assignment time; put later information on the pull request. During this planning lesson, every issue remained unassigned.

### Plan the release in VS Code

```bash
TZ=UTC python3 -m pytest -q
git status --short
```

The baseline test run passed 265 tests. In Copilot Chat, select **Plan** mode or use `/plan`, and describe the desired outcome, constraints, and verification. A suitable prompt is:

```text
/plan Plan the TeamLunch 1.0 release from docs/release-brief.md and docs/issues. Name the files, order of work, risks, and tests. Do not change application code.
```

Open the full plan and check its scope, fit with existing code, assumptions, and verification steps. Use **Approve Plan Only** to approve it without implementing it. Save a separate copy as `PLAN.md` in the project root. In the recording, the reviewed session plan was copied into the project, and `git status --short` showed only the new `PLAN.md`.

### Order of work

1. Build the admin dashboard summary and restrict dashboard access to administrators.
2. Add CSV export while preserving the existing text export.
3. Add order notifications and test them with a fake sender.
4. Run security and regression checks across all three features.
5. Update the documentation and release notes to match the delivered behavior.

Link each pull request to its issue. If implementation changes a decision, update both the issue and `PLAN.md`.

## Lesson 64 — Capstone Build: Deliver with Agent Mode and Copilot in the Cloud (Stage 13, Lesson 4)

**Outcome:** Deliver the dashboard summary and administrator-only access locally with Agent mode, open that work as a pull request, and delegate the CSV writer to Copilot cloud agent.

**Practice:** Build one feature locally and delegate another. Review both. Do not merge yet. Lesson 65 reviews, secures, documents, and presents the release.

### Agent mode in Visual Studio Code

Agent mode runs in the Chat view, beside the project tree, the editor, and the integrated terminal. Give the agent the issue, the acceptance criteria, and the constraints: keep money in integer cents, reuse the existing reporting code, add tests, and do not commit or push from the agent itself.

Manual permissions is the default. You review actions that are not already approved. When a prompt appears, check the tool name, its inputs, and the command. Choose **Allow Once** if that one call should run, or **Skip** if it should not.

The recorded local session opens the sub-issue notes for #6 and #7, creates the branch `feature/l64-dashboard-summary-admin`, and asks Agent mode to implement both issues with tests. The agent adds `teamlunch/dashboard.py` and `tests/test_dashboard.py`. The summary reuses the reporting core. A non-admin receives an access denied error before any order rows are read. The tests cover a normal day, an empty day, and denied access.

```bash
git switch -c feature/l64-dashboard-summary-admin
TZ=UTC python3 -m pytest -q
git status --short
```

The full suite passed: 268 passed. The branch was committed and pushed. The pull request was not opened from VS Code.

### Link the pull request to the issues

Put a closing keyword in the pull request description, and repeat the keyword for each issue. `Closes #6, Closes #7` links both dashboard sub-issues. Those keywords are interpreted when the pull request targets the default branch. Merging into that branch closes the linked issues. This lesson opens the pull request and reviews it. It does not merge it.

### Live pull request for the dashboard

On GitHub, the branch `feature/l64-dashboard-summary-admin` is compared with `main`. The changed files are the dashboard module and its tests. The pull request title is **Add admin dashboard summary and admin-only access**, and the description includes `Closes #6, Closes #7`.

The new pull request is **#12**. It stays open. Some checks have not completed yet, and TeamLunch CI is still in progress. It is not merged.

### Assign the CSV writer to Copilot cloud agent

Open issue **#8**, Write daily order summaries to a CSV file. The **Assignees** menu includes Copilot, but selecting Copilot there does not show the optional prompt. The recorded session clears that selection and uses **Assign to Agent**.

The optional prompt asks Copilot to implement only this CSV writer, use Python's `csv` module, keep the text export working, add tests for populated and empty exports, and leave formula-injection handling for issue #9.

The assignment is confirmed once. This is the only cloud agent task in this lesson. GitHub also assigns `emmanuelcorelscreatives`, and the issue status becomes **In Progress**. Copilot opens draft pull request **#13**. The session log shows Copilot working on the task.

Assigning an issue always creates a pull request. Copilot receives the issue title, description, and comments that already exist at assignment time. Later instructions belong on the pull request.

### Review draft pull request 13

Draft pull request **#13** is titled **Add CSV report export**. The commits view shows two verified commits:

- **Initial plan**, authored by `emmanuelcorelscreatives`.
- **Add CSV report export**, authored by `emmanuelcorelscreatives` and Copilot.

The files changed include the CSV writer, which already includes a docstring. On the conversation, the review mentions `@copilot` and asks for a short docstring that says the writer writes a header and one row per report entry, keeps the existing text export unchanged, and does not add formula-injection handling, because that belongs to issue #9. The button says **Start new session**. After the comment is submitted, it gets an eyes reaction.

One workflow is awaiting approval. It is left unapproved. By default, GitHub Actions workflows do not run automatically when Copilot pushes, so inspect the diff before allowing those workflows to run.

### Project board

The TeamLunch project board shows eight cards in **Todo**, three in **In Progress**, and none in **Done**. There is no **In Review** column, and no cards are moved in this recording. Issues #6, #7, and #8 are already in **In Progress**, and issue #9 stays in **Todo**.

### Local agent and cloud agent

Use the local agent when you want to stay beside the code, approve commands, and commit the branch yourself. Use the cloud agent when the issue is clear enough to delegate, and you are ready to review a pull request it opens. In both cases, the issue and its acceptance criteria are the brief, and you review the result. If you request changes, mention `@copilot` on that pull request, or push commits to its branch.

## Lesson 65 — Stage 13 Capstone: Review, Secure, Document and Present TeamLunch (Stage 13, Lesson 5)

**Outcome:** Review the TeamLunch changes, secure the CSV export, document the release, and present what actually shipped.

**Practice:** Repeat the finish on your own copy. Keep the notification issues honest: they were not delivered.

### Review before you merge

A release is finished when the change has been reviewed, secured, documented, and presented. Review the diff before you approve a workflow or merge.

In VS Code, check out the pull request branches, run the full suite, and ask Copilot Chat for a security review. The recorded local review found one Medium finding: CSV text that looks like a spreadsheet formula.

```bash
TZ=UTC python3 -m pytest -q
```

### Secure the CSV export

Issue 9 asks you to prefix text cells that begin with `=`, `+`, `-`, or `@` with a single quote, and to keep numeric totals as numbers. Copilot added `_sanitize_csv_text` and parameterized tests. The suite then passed: 277 passed.

The README and `docs/RELEASE_NOTES.md` say that order confirmation notifications from issues 3, 10, and 11 are not delivered.

### Copilot code review on pull request 12

On GitHub, open pull request 12, **Add admin dashboard summary and admin-only access**. In the Reviewers sidebar, next to Copilot, click **Request**. The recorded review used the default Balanced effort and took longer than half a minute.

The result was a Comment review titled **Approval recommended**. It reported no active review issues. There were no High, Medium, or Low comments. A Comment review is not a human approval.

### Approve the workflow and merge

Draft pull request 13, **Add CSV report export**, changed only `teamlunch/report_export.py` and `tests/test_report_export.py`. No workflow file changed. The merge box button was **Approve workflows to run**. TeamLunch CI succeeded in 15 seconds.

Mark the draft ready for review, then merge pull request 13. Pull request 12 had no conflicts and was merged next. Issues 6, 7, and 8 closed.

### Docs pull request, milestone, release, and board

The earlier safety branch compared against main with extra dashboard files because of a criss-cross merge. It was rebuilt as `feature/l65-csv-safety-docs-release` at `beacdb2`, with one commit and four files: `README.md`, `docs/RELEASE_NOTES.md`, `teamlunch/report_export.py`, and `tests/test_report_export.py`.

Pull request 14 was opened with the prepared title and description. Its checks passed, and it was merged, which closed issues 9 and 5.

The **TeamLunch 1.0** milestone was closed. It stayed at 45 percent, with 6 open and 5 closed issues. Issues 3, 10, 11, and 4 remain open issues.

Release **v1.0.0** was published from main with the release notes, which say notifications were not delivered.

On the project board, **Todo** has 3 cards, issues 3, 10, and 11. **Done** has 8 cards, issues 1, 2, and 4 through 9. Issue 4's card is in Done, but issue 4 itself is still open. Do not describe the board as everything Done.

### Capstone challenge

Repeat this finish: review the branches, secure the CSV export, document the release, and present the board accurately. The challenge and solution are in the lesson resources, with the master course cheat sheet.
