# Lecturer guide: releasing tutorials

This template is public so that every student can use **Use this template**. Students work in their own private copies. Never put solutions in this repository.

## Release a new tutorial

1. Create a folder `tutorials/Tnn_short_name/` (for example `tutorials/T01_search/`) containing:
   - `QUESTIONS.md` with the questions
   - starter files (`.py` or `.ipynb`) with `TODO` parts
   - optional `check_*.py` files that print PASS or FAIL
   - `ANSWERS.md` with headings for each question and the AI use declaration table (copy it from `T00_getting_started/ANSWERS.md`)
2. Commit and push to `main` of this repository. You can also upload the folder on the GitHub website with **Add file › Upload files**.
3. Tell students on eQIU:

```powershell
git switch main
git pull
python tools\get_tutorial.py Tnn_short_name
git switch -c tnn
```

`get_tutorial.py` copies only files the student does not have, so later corrections to `QUESTIONS.md` reach students only if they delete their copy first. Announce corrections on eQIU.

## Marking

- Each submission is a pull request in the student's private repository, with you requested as reviewer.
- Use **Files changed** to comment on lines, then **Review changes › Approve** or **Request changes**.
- The commit history shows how the work developed.

## Copilot

`.github/copilot-instructions.md` asks Copilot Chat in VS Code to explain before coding, give hints first for tutorial questions, and remind students to declare AI use. Students can still ask for full solutions, so assess understanding through the written explanations and short in-class questions.
