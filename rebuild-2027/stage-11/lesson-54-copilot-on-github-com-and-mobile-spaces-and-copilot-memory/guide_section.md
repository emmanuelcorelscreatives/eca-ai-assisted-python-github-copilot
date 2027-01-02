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
