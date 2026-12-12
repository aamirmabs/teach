# PEDAGOGY.md: how we decide what to teach and in what order

This is the single source of truth for how we think about learners and introduce concepts. It lives on the `soul` branch and is edited there only (see AGENTS.md section 10). Read it before writing any session. Pair it with `CONTENT-WRITING.md` (how to write it) and `CURRICULUM-DESIGN-FRAMEWORK.md` (module, week and day structure).

---

## 1. The core rule

Write for the student who has never done this before and is sitting in front of a screen on their own, on Zoom or in a lab. If that student can follow, everyone else can too. Fast learners are served by tiers and support sheets, not by compressing the core.

Content that feels too advanced or too compressed is almost always content written from the tutor's point of view. Write from the student's.

---

## 2. Know the learners

Before writing, picture at least these five people and check that every block works for all of them:

- **Absolute beginner on Windows:** has never opened an IDE, unsure what a file extension is.
- **Cautious Mac user:** shortcuts and menus differ from the slides, worried about breaking something.
- **Excel-confident learner:** understands cells and formulas, helped by spreadsheet analogies.
- **Small-screen Zoom learner:** one laptop screen shared between Zoom and the IDE, cannot see slides and code together.
- **Fast learner:** finishes early and is bored if the pace is slow.

Different backgrounds bring different mental models. Offer more than one way in: an everyday analogy, a spreadsheet link, a picture or diagram, and a worked example.

---

## 3. Questions to answer before writing a session

Write the answers at the top of the planning notes for the session. If you cannot answer one, stop and ask the owner.

1. Who is the least experienced student, and what exactly do they already know? List it. Do not assume.
2. What is the one new idea in each block? If there are two, split the block.
3. Which words are new? Where is each one first explained in plain language, before it is named?
4. What does the student type, predict or fix in the first five minutes of each block?
5. What does the student see on screen when it works, and when it does not? Run it and quote the real output and error.
6. Where is the 10,000-foot view, so students see what code looks like before they write any?
7. What can a student who falls behind load to rejoin without losing the thread?
8. Which details are deferred, where do they live (support sheet, Hard tier), and where do they come back?
9. What are the Windows and Mac differences, and what is the no-install fallback?
10. How long does each task really take a beginner, and what is cut first if the session runs over?
11. What can the student do at the end, written as "I can ..." sentences?

---

## 4. The sequence for introducing any concept

1. **Orient:** say where we are and why it matters, linked to something they already know.
2. **Analogy:** one everyday or spreadsheet comparison.
3. **Demonstrate:** the smallest working example, code and output together.
4. **Predict:** ask students to say what will happen before running it.
5. **Guided practice:** students type the same thing.
6. **One change:** students change one value and predict again.
7. **Break it:** cause a deliberate error, read it together, fix it.
8. **Name it:** now give the technical term for what they just did.
9. **Check:** a quick poll or chat question.

Do not give the term before the experience. Do not stack two new ideas in one example.

---

## 5. Order and size

- List every concept the session needs and put them in dependency order. If B needs A, A comes first and gets its own practice.
- One concept family per block. Aim for roughly 12 to 19 slides per 20 to 30 minutes, with a student action at least every 5 to 7 minutes.
- **Jargon rule:** no unexplained term. If a word is used twice, it was defined once, early.
- Prefer one running example across a whole session (one file that grows) over many unrelated ones.
- Students should spend most of a session typing, not listening.

---

## 6. Read before you write

Open the first technical session with a short program (about ten lines) that students only read. Ask what they notice: words, names, quotes, spaces, indentation. Then tell them the truth: it is mostly plain English with a little formatting. This lowers anxiety and gives them a map before the detail.

---

## 7. Practice design

- **Fade support:** worked example, then starter with blanks, then fix-it, then build from blank.
- **Tier by task type, not only difficulty:** Easy is fill in and change, Medium is fix broken code, Hard is build from blank using support sheets.
- Everyone is expected to finish Easy, most finish Medium, and Hard is stretch or self-study.
- Fix-it tasks are core, not extras. Include some bugs that give a wrong answer with no error, and give a check value so students can detect them.
- **Checkpoint files** let a student who falls behind rejoin. **Chat signals** such as `ran it`, `stuck` and `fixed it` let the tutor see the room.

---

## 8. Errors

- Introduce reading errors early, straight after the first run.
- Say it plainly: red text is the computer helping, not telling you off.
- Teach one routine: last line first, then the line number, then look at that line and the one above it.
- Use real messages from the Python version students use. Never invent them.
- Show cascades (fix one, the next appears) so students expect them.

---

## 9. Deferral and depth

- The deck gives the brief version: a couple of examples, then stop.
- The rest goes in a support sheet that has its own two or three exercises and solutions.
- Extra material also feeds the Hard tier.
- Keep a **deferred-concepts register**: each deferred item, its support sheet, and the session where it returns. Anything the assessment needs must return before it is assessed.

---

## 10. Online and hybrid delivery

- Large code, short lines and one idea per slide. Students switch between Zoom and the IDE, so slides must be glanceable.
- Show Windows and Mac shortcuts side by side.
- Provide a real no-install fallback and test the link before class.
- Plan a buffer at the end of each block for catch-up.

---

## 11. Self-review before commit

- Would the absolute beginner know what to do on every slide?
- Is there a student action at least every 7 minutes?
- Is every term explained before it is named?
- Does every code sample run, and does every shown output match a real run?
- Where does each deferred item come back?
