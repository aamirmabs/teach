# DAT7417: How to Use Your Module Resources

## Overview

This module provides several types of resources for each session. This guide explains what each file type is and how to use it.

## Folder Structure

Each week is organised by day and session:

```
W2/
  D1/
    S1/
      code-w2-s1/          Code files for this session
      01-introduction.md   Deck (Marp source)
      01-introduction.html Exported deck (open in browser)
      supporting/          Cheat sheets and concept notes
    S2/
      code-w2-s2/
      ...
  D2/
    S1/
      ...
    S2/
      ...
```

## Resource Types

### 1. Code Files (numbered .py files)

- Located in `code-w<week>-s<session>/` folders.
- Numbered in the order they are used in class (e.g. `01_opener_decision.py`, `02_checkpoint_comparisons.py`).
- **How to use:** Download the session zip, extract it, open the folder in PyCharm. Run files with the green Play button.
- **Fix-it files** (e.g. `03_fixit_equals.py`) contain intentional bugs. Read the header comment for the goal. They should fail when you first run them; your job is to fix them.
- **Activities** (in the `activities/` subfolder) are exercises for you to complete. Some have TODO comments; some have matching `test_` files.

### 2. Session Zip Files

- One zip per session (e.g. `DAT7417_W2_D1_S1.zip`).
- Located inside the session's code folder.
- **How to use:**
  1. Download the zip.
  2. Extract it (Windows: right-click, Extract All; Mac: double-click).
  3. Open PyCharm, choose File > Open, and select the extracted folder.
  4. If a banner says requirements are missing, click Install requirements.
  5. Run files with the green Play button.

### 3. Decks (Marp presentations)

- Source files are `.md` (Markdown). Exported versions are `.html`.
- Open the `.html` file in any browser to view the slides.
- Decks name the code files you should open (e.g. "Open `02_checkpoint_comparisons.py`").

### 4. Support Sheets

- Located in the `supporting/` folder for each session.
- Include cheat sheets (syntax reference) and concept notes (explanations).
- Read these before or during the session to reinforce your understanding.

### 5. Activities and Solutions

- Activity files are in the `activities/` subfolder inside each code folder.
- Solution files (where provided) are separate documents in the week folder (e.g. `W2_D1_Activities_Control_Flow.md`).
- Try the activity first, then check the solution if you are stuck.

### 6. Starter Packs (D2 S2 only)

- The D2 S2 code folder includes a `pytest` starter pack.
- Each activity has a module file (e.g. `bmi_utils.py`) and a test file (e.g. `test_bmi_utils.py`).
- Write your functions in the module file, then run the test file to check your work.
- Run `pytest` in the terminal or use the green Play button next to a test.

## Tips

- **Everyone starts from the same template.** Download the zip and open it in PyCharm. Do not create files manually unless the deck tells you to.
- **Read the header comments** in code files. They tell you what the file does, what to fix, and what the expected output is.
- **Run before you read.** Execute the code first, then read the output, then read the code.
- **Fix-it files** may have multiple problems. Fix one at a time; a new problem may appear after each fix.

## Troubleshooting

| Problem | Solution |
|---------|----------|
| PyCharm shows "Python not found" | Install Python from python.org, then restart PyCharm |
| "Module not found: pytest" | Click the "Install requirements" banner, or run `pip install pytest` |
| File won't run | Make sure you opened the whole folder, not a single file |
| Red text / errors | Read the last line of the error message; it usually tells you what to fix |
| Fix-it file runs without error but answer is wrong | Re-read the header comment for the check values |