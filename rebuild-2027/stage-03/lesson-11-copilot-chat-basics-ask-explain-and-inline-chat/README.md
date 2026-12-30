# Lesson 11. Copilot Chat Basics: Ask, Explain and Inline Chat

Emmanuel Corels Academy

Stage 3: Copilot Chat: Context, Prompting and Understanding Code

Ask sharp, verifiable questions in the Copilot Chat view (**Ask mode** + `/explain`), use **Inline Chat** (`Ctrl+I` / `Cmd+I`) for quick local explanations without leaving the editor, and read every Copilot Chat answer critically against the source code and Python runtime. Then run pytest (80 passed).

[Course repository](https://github.com/emmanuelcorelscreatives/eca-ai-assisted-python-github-copilot)

- [Copilot Chat Basics Reference Card (1-page PDF)](resources/copilot-chat-basics-card.pdf)
- [TeamLunch: code from Lesson 10's solution (80 tests)](teamlunch/)
- [Commands and Explanations for Lesson 11](../../../COMMANDS_AND_EXPLANATIONS.md#lesson-11-copilot-chat-basics-ask-explain-and-inline-chat)

## Codebase used

This lesson continues directly on the **TeamLunch** codebase from Lesson 10's solution state (no new lab files are added in Lesson 11; Stage 3 practice continues in the Stage 3 finale).

- `teamlunch/settlement.py` — `split_by_weights(total_cents, weights)` (explored in Copilot Chat Ask mode)
- `teamlunch/menu.py` — `list_menu(category=None, menu=None)` line 42 comprehension (explored with Inline Chat `Ctrl+I`)

## Commands used to verify Chat's claims

```bash
python -c "from teamlunch.settlement import split_by_weights; print(split_by_weights(100, [1, 2, 3]))"
python -c "from teamlunch.settlement import split_by_weights; print(split_by_weights(True, [True, True]))"
python -c "from teamlunch.settlement import split_by_weights; print(split_by_weights(False, [1, 2]))"
python -c "from teamlunch.settlement import split_by_weights; split_by_weights(100.5, [1, 2, 3])"
python -c "from teamlunch.menu import MenuItem, list_menu; print(list_menu('vegan', [MenuItem('soup', 'Soup', 900)]))"
python -m pytest -q
git status
```

Run these commands from the `teamlunch/` folder of this lesson, with its virtual environment active.
