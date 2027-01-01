# Lesson 34. Staying in Control: Tool Approvals, Permissions, Checkpoints and Undo

**Stage 7: Agent Mode, Plan and Checkpoints in the IDE** | **Course:** AI-Assisted Python: Build and Test Apps with GitHub Copilot (2027)

## Learning Goals
- Keep **Manual permissions**, and leave **Chat › Tools: Global: Auto Approve** off.
- Read an approval prompt before choosing **Allow Once**.
- Compare **Allow Once**, **Allow Exact Command in this Session**, and **Always Allow Exact Command**.
- See **Keep** and **Undo** after an Agent edit, and leave them unclicked when the next step is a checkpoint restore.
- Restore the last checkpoint, confirm the file, and rerun the focused tests.

## Practice
Continue from the reviewed Lesson 33 project. Focused billing tests report **19 passed**, and `teamlunch/billing.py` does not contain a Lesson 34 comment.

1. Open the TeamLunch project in Visual Studio Code so the project tree, the editor, and the integrated terminal are visible together. The integrated terminal prompt is `corels@ecacademy-lab`.
2. In the chat footer, open **Manual permissions**. Read **Manual permissions**, **Assisted permissions**, **Allow all**, and the **Sandbox** toggle. Keep Manual permissions.
3. Open Settings and search for global auto approve. Confirm **Chat › Tools: Global: Auto Approve** is unchecked. Leave it off. Its description says this always-allow setting disables manual approval and critical security protections.
4. In Agent mode, ask Agent to run the focused billing tests and not to edit files.
5. Read the approval prompt **Run in terminal: Check Python and pytest module availability**. The command is `python --version && python -m pytest --version`.
6. Open the menu beside **Allow Once**. It offers **Allow Exact Command in this Session** and **Always Allow Exact Command**. Choose **Allow Once**.
7. In the recording, that shell reports `python: command not found`. A second prompt asks to check Python 3 and pytest. Choose **Allow Once** again. Agent then reports that pytest could not run. That report is about the shell Agent used, not the activated project environment.
8. In the integrated terminal, run the focused tests yourself:

```bash
python -m pytest -q tests/test_billing.py
```

The recorded result is **19 passed in 0.01 seconds**.

9. Ask Agent to add one comment line to `teamlunch/billing.py` that says `Lesson 34 checkpoint demo`, and not to change any code. In the recording, Agent adds `# Lesson 34 checkpoint demo.` at the end of the file.
10. **Keep** and **Undo** stay visible in the editor and in the chat footer **1 file changed**. Leave both unclicked.
11. Open the Command Palette and run **Chat: Restore to Last Checkpoint**. The dialog says: **This will remove your last request and undo the edits made to billing.py. Do you want to proceed?** Choose **Yes**.
12. Confirm the comment is gone and the last request text is back in the chat input. Rerun the focused tests. The recorded result is **19 passed in 0.02 seconds**. The project is back in the reviewed state.

## Folders
- `challenge/teamlunch/` — the reviewed Lesson 33 project, ready for the approvals and checkpoint practice. Focused billing tests report 19 passed.
- `solution/teamlunch/` — the same reviewed state after the checkpoint restore. The Lesson 34 comment is not left in `billing.py`.
- `resources/approvals-permissions-checklist.pdf` — a one-page checklist for approvals, permissions, Keep/Undo, and checkpoint restore.

## Quick Verification
```bash
cd challenge/teamlunch
TZ=UTC python -m pytest -q tests/test_billing.py

cd ../../solution/teamlunch
TZ=UTC python -m pytest -q tests/test_billing.py
```
