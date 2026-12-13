# Week 2, Day 2 - Granular Lesson Plan
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Saturday, 9:00 AM (+ Optional 60-Minute Individualised Support)  
**Topic:** Functions (`def`), parameters, `return` against `print()`, scope, default arguments, docstrings, basic testing (`assert` / `pytest`) and a screencast primer  
**Scaffolding Level:** Transitional (about 50% guided / 50% independent)  
**Tooling:** PyCharm only; any screen recorder you already have (for example Zoom's local recording)  
**Aligned Outcomes:** IC2, IC3, LO2; primes Assessment 001 Part 4  
**AI Boundary (Category B):** AI may explain scope or `NoneType` errors, not write functions or tests.

---

## 0. Files in This Day

| Purpose | File |
| --- | --- |
| Pre-read for this day | `W2/D1/S2/supporting/04-preread-week2-functions.md` |
| Part 1 decks | `S1/01-warmup-and-first-functions.md`, `S1/02-return-scope-and-bmi-refactor.md`, `S1/03-practice-sprint-1-and-bridge.md` |
| Part 1 support sheets | `S1/supporting/01-cheatsheet-functions-syntax.md`, `S1/supporting/02-concept-functions-and-scope.md` |
| Part 1 code | `S1/code-w2d2-s1/` numbered `01` to `06`, plus `activities/01_e1_format_name.py`, `activities/02_m1_positive_float_fix.py` |
| Part 2 decks | `S2/01-defaults-docstrings-and-assert.md`, `S2/02-pytest-and-retail-walkthrough.md`, `S2/03-practice-sprint-2.md`, `S2/04-screencast-primer-and-wrap-up.md` |
| Part 2 support sheets | `S2/supporting/01-cheatsheet-basic-testing.md`, `S2/supporting/02-concept-testing-and-defaults.md`, `S2/supporting/03-support-screencast-primer.md`, `S2/supporting/04-preread-week3-lists-and-dicts.md` |
| Part 2 code | `S2/code-w2d2-s2/` (becomes `W2_D2_Starter.zip`, first used in Part 2, Block 4) |
| Worksheet and solutions | `W2_D2_Activities_Functions_and_Testing.md`, `W2_D2_Solutions_Functions_and_Testing.md` (solutions released at the end of the day) |

`W2_D2_Starter.zip` holds `requirements.txt` (`pytest`), stubs with `# TODO`, and pre-written `test_` files. It excludes `.venv/`. Part 1 uses numbered standalone files with printed check values, so no one needs `pytest` before Part 2.

---

## 1. Starter Zip Steps (Part 2, Block 4)

1. Download `W2_D2_Starter.zip` from Moodle and **extract** it
2. In PyCharm choose **File > Open** and select the `W2_D2_Starter` folder
3. Click **Install requirements** if the banner appears, or use the **Python Packages** panel
4. Write each `# TODO` function, then run the matching `test_` file with the green Play button

---

## 2. Lesson Flow

| Block | Time | Focus | Material |
| --- | --- | --- | --- |
| Pre-session | 10 min | Pre-read; open PyCharm | pre-read |
| Part 1, Block 1 | 25 min | Warm-up menu loop (`while True`, `break`); `def`, call, parameter, `return` | S1 deck 01 |
| Part 1, Block 2 | 25 min | `print` against `return`; scope; **Walkthrough 4A** BMI split; `None` bug | S1 deck 02 |
| Part 1, Block 3 | 20 min | Sprint 1: E1, M1; catch-up; bridge | S1 deck 03 |
| Break | 15 min | - | - |
| Part 2, Block 4 | 20 min | Defaults, docstrings, `assert`, float care | S2 deck 01 |
| Part 2, Block 5 | 25 min | Zip, `pytest`, **Walkthrough 4B** retail | S2 deck 02 |
| Part 2, Block 6 | 30 min | Sprint 2: E2, E3, M2, M3, H1 to H3, live Q&A | S2 deck 03 |
| Part 2, Block 7 | 15 min | Screencast primer, 60-second practice | S2 deck 04 |
| Wrap-up | 10 min | Solutions, Week 2 milestone, bridge to Week 3 | S2 deck 04 |
| Extended support | +60 min | Scope bugs, `.venv`/`pytest` setup, recording setup, Medium and Hard tasks | - |

---

## 3. Terms in Order of Introduction

`while True` and `break` (warm-up) -> function, `def`, call, parameter, argument, body -> `return`, `None` -> local, global, scope -> decomposition -> default argument, keyword argument -> docstring -> `assert`, `AssertionError` -> `pytest`, test function, boundary value -> tuple (as a returned pair, M3 only; Week 3 covers it fully) -> screencast.

Docstrings first appear in Part 2. Part 1 code uses `#` comments.

---

## 4. Task Map

| Task | Where | Tested by |
| --- | --- | --- |
| E1 `format_name` | Part 1, numbered file | printed check values |
| M1 `get_positive_float` | Part 1, numbered file (fix-it) | typed check values |
| E2, E3, M2, M3, H1, H2, H3 | Part 2, starter pack folders 02 to 08 | `pytest` |
| Self-study 2, 3 | pack folders 09, 10 | `pytest` |
| Self-study 4 | pack folder 11 | printed target output |
| Self-study 1, 5 | own files / recording | self-check |

Tasks that build on Day 1 print the starting logic in the worksheet (H3 prints the savings loop), so no student needs Day 1's Hard tasks first.

---

## 5. Portfolio Milestone and Bridge

- **Milestone (Week 2):** refactor the Assessment 001 core calculations into documented functions, add the first 3 to 5 `pytest` tests and record the 60-second practice screencast.
- **Bridge to Week 3:** read `S2/supporting/04-preread-week3-lists-and-dicts.md` (5 minutes). Week 3 moves to about 30% instruction and 70% independent lab work.

---

## 6. Open Items for the Owner

- Code folder names `code-w2d2-s1` and `code-w2d2-s2` avoid a clash with Day 1's `code-w2-s1` and `code-w2-s2`. `AGENTS.md` names the pattern `code-w<week>-s<session>`; a rule update on `soul` is needed.
- The starter pack numbers its folders, not its module files, because `pytest` needs importable module names.
- The `.zip` has not been opened in PyCharm. Do a dry run on Windows and macOS.
- New decks have not been measured with `tools/measure/`.
