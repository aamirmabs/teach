# CONTENT-WRITING.md: how content is written

This is the single source of truth for the mechanics of writing decks, code files, support sheets and activities. It lives on the `soul` branch and is edited there only (see AGENTS.md section 10). Read `PEDAGOGY.md` first for the thinking behind these rules. Check `SLIDE-CAPACITY.md` for slide density limits before writing decks.

---

## 1. Voice

- British English spelling.
- Plain words, short sentences, active voice. Speak to the student as "you".
- **Never use em dashes.** Use a comma, colon, full stop or hyphen instead.
- Define a term at first use, and mark it in bold or code style the first time it appears.
- Student-facing files contain no internal notes, TODOs or agent commentary.

---

## 2. Deck anatomy

A teaching deck runs 13 to 19 slides for 20 to 30 minutes, in this order:

1. Title slide (`<!-- _class: title -->`)
2. **Where We Are Going:** the plan with minutes, and the chat signals
3. **Recall:** a link to something the student already knows
4. **See it:** the smallest working example with its output
5. **Your Turn** slides, alternating with explanation and **Predict** slides
6. **Break it** and **Read the error** (where relevant)
7. **Quick check**
8. **What You Can Do Now:** can-do list, what comes next, which support sheet to open

Use `_class: default` for explanation slides and `_class: invert` for Your Turn slides, so students can recognise a typing task by its dark background. Use the class names defined in the repo's current theme.

One concept per two slides at most. Code on a slide is short enough to read on a small screen.

---

## 3. Your Turn slides

- Title format: `Your Turn N: Task (X min)`, numbered within the deck.
- At most five numbered steps.
- Say what to type, what to predict, what the expected output is, and which chat signal to post.
- Fix-It slides say how many problems the file has and warn that a second problem may appear after the first is fixed.
- End with "Behind? Open `NN_file.py`" where a checkpoint exists.

---

## 4. Code files

Code that students open lives in `code-w<week>-s<session>/` inside the session folder.

**Early sessions (before students meet pytest):** use numbered standalone files as described below. Move to the downloadable `.zip` + `pytest` pack (see CURRICULUM-DESIGN-FRAMEWORK.md section 5) from the first session that needs automated checks. The transition point is when the session's learning objectives include writing or running tests.

- **Numbering:** every provided file is named `NN_name.py` with a two-digit prefix, in the order the files are opened in class. Example: `01_opener_read_me.py`, `02_checkpoint_hello.py`, `03_fixit_hello.py`.
- **One sequence per folder.** Numbers run across the whole folder in order of use, not per deck. A subfolder such as `activities/` has its own sequence starting at `01`.
- **Names say what the file is:** `checkpoint_<topic>`, `fixit_<topic>`, an opener, a final program, or an activity code such as `e1_`, `m2_`, `h3_`.
- **Files students create themselves** (for example `hello.py` or `scratch.py`) are not numbered, and are named in the deck.
- **Decks name the numbered file** everywhere they refer to it. When a file is added, renamed or reordered, update every deck that mentions it in the same commit.
- **Headers:** fix-it and starter files start with a comment saying what the task is and how many problems there are. Files whose line numbers are quoted on a slide must have no extra header lines.
- **Renaming with tools that cannot rename:** push the numbered copy and the updated decks, then give the owner a `git rm` script for the old files.
- Never use a bare `code/` folder.

---

## 5. Verification

- Run every snippet before it goes on a slide or into a file, using a Python version students will use.
- Copy real output and real error messages. Do not write them from memory.
- Check that line numbers quoted on slides match the actual file.
- Check Windows and Mac shortcut pairs, and make sure any fallback link works.

---

## 6. Support sheets

Support sheets are numbered to match the deck they support and sit in the session's `supporting/` folder.

Each sheet has: what it covers and why it matters, a plain analogy, examples from simple to complex, a section on common traps, and two or three short practice exercises with solutions in the solutions document. Advanced detail that was deferred from the deck goes here.

---

## 7. Activities and solutions

- Three tiers by task type: Easy (fill in and change), Medium (fix-it with check values), Hard (build from blank using support sheets).
- Every task states its expected output or check value.
- Solutions are released after the session and show the fix for each bug, including bugs that gave no error.
- Take-home tasks are listed in the activities sheet.

---

## 8. Images and placeholders

- Do not commit a placeholder for an image that does not exist. Use a text diagram, a table or a code block instead.
- A link or file the owner must supply is listed in the commit summary as an owner TODO.
- Image alt text must avoid words that trigger the image-sizing keywords (see AGENTS.md section 8).

---

## 9. Commits

- One commit per session or per clear unit of change, with a message that says what changed and why.
- The commit summary lists owner TODOs and anything not verified.
- Do not normalise line endings in a content commit.
- Rule documents are not edited on module branches (see AGENTS.md section 10).

---

## 10. Distribution (student zip packs)

Each session's code is shipped as a single zip that students extract and open in PyCharm (File > Open on the extracted folder). One zip per session, one top-level folder, no scattered files.

- **One folder per session.** Students open one folder and see every file for that session. This avoids asking students to create files manually and ensures everyone starts from the same template.
- **Top-level folder name:** `DAT7417_W<week>_<session>` (e.g. `DAT7417_W2_D1_S1`).
- **Contents:** all numbered code files, activities subfolder, supporting files, `requirements.txt` (pytest), and `00_README.txt` (under 15 lines).
- **Exclude:** solutions, decks, plans, `.venv`, `__pycache__`, `.pytest_cache`, `.idea`, `.DS_Store`, `.zip` (nested).
- **Build:** stdlib `zipfile`, deflate level 9, sorted entries, fixed timestamps for byte-identical output. Write the zip into the session's code folder (not `dist/`).
- **Verify:** every numbered file named in the decks/worksheets is present; every `.py` compiles except fix-it files (which fail as their headers state); `pytest --collect-only` passes on starter packs.

## 11. Pre-commit checklist

- [ ] No em dashes anywhere in new content
- [ ] Every code sample was run and every shown output is real
- [ ] Provided code files are numbered in order of use and decks name them correctly
- [ ] Every Your Turn slide has steps, expected output and a chat signal
- [ ] Every new term is explained before it is named
- [ ] Deferred items are recorded with the session where they return
- [ ] No unexplained placeholders
