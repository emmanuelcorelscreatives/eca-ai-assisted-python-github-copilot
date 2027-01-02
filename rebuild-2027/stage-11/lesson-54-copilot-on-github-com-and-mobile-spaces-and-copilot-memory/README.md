# Lesson 54 — Copilot on GitHub.com and Mobile, Spaces and Copilot Memory

**Stage 11, Lesson 4 of 5** — GitHub Copilot & AI-Assisted Python Development (2027)

## What You Learn
- Asking Copilot about a repository on GitHub.com, with the repository attached as context, and following up in the same conversation.
- Configuring a Copilot Space with instructions and a repository source, then asking the space a question.
- Checking Copilot Memory and Copilot Spaces on the Copilot settings page.
- How Copilot Chat works in GitHub Mobile, from the official GitHub documentation.

## Included Files
- `prompts.md` — the questions asked in the live GitHub.com practice and the space instructions.
- [Commands and explanations](../../../COMMANDS_AND_EXPLANATIONS.md) — Lesson 54 section.
- [PDF guide](../../resources/COMMANDS_AND_EXPLANATIONS.pdf).

## Practice on GitHub.com

### 1. Repository Question and Follow-Up
1. Open GitHub Copilot on GitHub.com, click **+**, choose **Repository**, and attach the course repository.
2. Ask: `What is the main purpose of this repository, and how is the code organized?`
3. In the same conversation, ask: `Where are the tests for the TeamLunch app, and how do I run them?`
4. Copilot points to each lab's `tests/` directory and these commands, run from that lab's `teamlunch/` directory:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

### 2. TeamLunch Space
1. Open **Spaces** and open the private **TeamLunch specs and issues** space.
2. Save instructions: `Explain TeamLunch code for beginners. Prefer pytest examples and point to the exact file.`
3. Add the course repository as a source. Note: **Spaces work best with specific files added**.
4. Click **Start chat** and ask: `Which files handle the weekly order digest?`
5. The recorded answer names `weekly_reports.py` and `weekly_csv_export.py`, and notes that `daily_digest.py` is the separate daily digest.

### 3. Memory Settings
Open **Settings**, then **Copilot**, then **Features**. In the recording, GitHub Copilot Pro is active, **Copilot Memory** is **User and repository memories allowed**, **Dreaming (Preview)** is disabled, and **Copilot Spaces** is enabled.

## Check the Answers
Copilot can explain the project, but the repository is the source of truth. Open any file an answer names and confirm it.

Next, Lesson 55 is the Stage 11 finale: Copilot Automations for recurring repository tasks.
