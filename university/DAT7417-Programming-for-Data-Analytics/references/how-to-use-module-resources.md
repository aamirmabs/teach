# DAT7417: How to Use Your Module Resources

## Overview

This module provides several types of resources for each session. This guide explains what each resource is and how to use it. You will find these resources on Moodle in your module section.

## Resource Types

### 1. Code Files (numbered .py files)

- Files with names like `01_opener_decision.py`, `02_checkpoint_comparisons.py`.
- **How to use:** Download the session zip, extract it, open the folder in PyCharm. Run files with the green Play button.
- **Fix-it files** (e.g. `03_fixit_equals.py`) contain intentional bugs. Read the header comment for the goal. They should fail when you first run them; your job is to fix them.
- **Activities** (files starting with `e`, `m`, or `h`) are exercises for you to complete. Some have TODO comments; some have matching `test_` files.

### 2. Session Zip Files

- One zip per session (e.g. `DAT7417_W2_D1_S1.zip`).
- **How to use:**
  1. Download the zip from Moodle.
  2. Extract it (Windows: right-click, Extract All; Mac: double-click).
  3. Open PyCharm, choose File > Open, and select the extracted folder.
  4. If a banner says requirements are missing, click Install requirements.
  5. Open a numbered file and run it with the green Play button.

### 3. Decks (presentation slides)

- Files ending in `.html`. Open them in any browser to view the slides.
- Decks name the code files you should open (e.g. "Open `02_checkpoint_comparisons.py`").
- Some decks have a matching `.md` file (source). You do not need the `.md` file; just open the `.html`.

### 4. Support Sheets

- Short reference documents (cheat sheets and concept notes).
- Read these before or during the session to reinforce your understanding.
- They are available as separate files on Moodle.

### 5. Activities and Solutions

- Activity files are exercises for you to complete.
- Solution files (where provided) are separate documents. Try the activity first, then check the solution if you are stuck.

### 6. Starter Packs (Week 2, Session 2 only)

- Includes a `pytest` starter pack with module files and test files.
- Write your functions in the module file (e.g. `bmi_utils.py`), then run the test file (e.g. `test_bmi_utils.py`) to check your work.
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