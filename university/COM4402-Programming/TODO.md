# COM4402 – To-do and fix plan

Working branch: `first-round-fixes` (main untouched). Last updated 2026-12-06.

## A. To-do (Aamir, later rounds)

### Import existing material
- [ ] Week 5: import the extra problem sets and the additional workshop into `W5/`
      (currently outside this repo and not yet in Notion).
- [ ] Viva preparation content: import (already prepared elsewhere).
- [ ] Generative AI guidance for students: add later.
- [ ] Coursework A and B briefs: add to `assignments/`.

### Dates
- [ ] Fix dates across the module for this year's delivery: coursework release and
      submission weeks, Moodle deadlines, office hours, any dates in templates.

### New content to write
- [ ] `try` / `except`: add teaching on exceptions (W4 problem sets already ask
      students to `raise ValueError`).
- [ ] Handling bad input: short segment on validating `int(input())` (suggested Week 3).
- [ ] pytest guidance document: how to run the tests in PyCharm (shown live in
      class, but students need a written guide).
- [ ] Solutions for all problem sets (tutors' request).
- [ ] Pseudocode practice problems for W1 D2 S2.

## B. Fix plan (next round, to be done on this branch)

1. **Flowchart deadline:** `assignments/FlowchartTemplate.docx` 21 December 2025
   -> Sunday 20 December 2026, 3:00 PM.
2. **Coursework A wording:** intro deck focus "Initial Python" -> "Programmatic thinking".
3. **Remove Git/GitHub (no commits required in this module):**
   - `W1/D1/S1/03-tutorial-guide.md`: drop Parts 3-8 (GitHub account, enable Git,
     commits, share, verify, clone at home) and Git from goals, roadmap, footer, summary.
   - `W1/D1/S1/04-tutorial-worksheet.md`: same parts, retitle to PyCharm setup.
   - `W1/D2/S1/01-flowchart-tools.md` and `W1/D2/S1/02-flowcharts-continued.md`:
     drop "keep files in your GitHub repo" and "commit/push" checklist items.
   - Delete the Git screenshots used only by those slides.
4. **Remove live quizzes:** intro deck "Automated checks (Kahoot/Menti, MS Forms,
   GitHub Classroom)".
5. **Move flowcharts to session 2:** `W1/D1/S1/05-flowcharts-intro.md` and its three
   images -> `W1/D1/S2/01-flowcharts-intro.md`; practice becomes
   `02-flowcharts-practice.md`; fix the image path in `W1/D2/S1/02-flowcharts-continued.md`.
6. **Clear `W1/D1/S1/code-w1-s1/`:** delete `main.py`, `source_code.py`,
   `test_atm_refactor.py` and the folder.
7. **Setup guide folder caveat:** university labs use the `M:\code\` drive; at home,
   students choose their own folder.
8. **Broken images:** `03-tutorial-guide.md` points to seven `images/*.png` files
   that are not in the repo (01-bgFolderSetup, 01-2-bgHelloWorld, 02-bgFirstFile,
   03 to 07 Git images). After step 3 only the first three remain needed; add them
   back or drop the image tags.
9. Update `AGENTS.md` / `README.md` examples if file names change.
