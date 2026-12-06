# DAT7417: Programming for Data Analytics (FDL) — Moodle Copy-Paste & Session Plan

**How to Use This Document:** Every section below is formatted for direct copy-paste into your Moodle course editor. Each of the **5 weeks** is structured into **2 Online Teaching Days** (**Day 1: Mondays at 5:00 PM**; **Day 2: Saturdays at 9:00 AM**, extendable by 60 minutes for individualised support), with each day split into **Part 1** and **Part 2**. Quizzes are omitted; all hands-on work is supported by downloadable **Markdown (`.md`)** cheat sheets, starter `.zip` packs with automated `pytest` tests, tiered problem statements (**Easy / Medium / Hard**), and end-of-session solution documents.

---

# SECTION 1: GENERAL INFORMATION & ASSESSMENT (COPY-PASTE INTO MOODLE)

## Welcome to DAT7417: Programming for Data Analytics (FDL)

Welcome to **DAT7417: Programming for Data Analytics**, a 5-week purely online Flexible and Distributed Learning (FDL) module designed to take you from foundational computational thinking to building tested, database-backed Python applications and data visualisations. No prior programming experience is assumed.

### Module Contact & Live Online Sessions
- **Module Leader:** Aamir Abbas (`[INSERT EMAIL]`)
- **Delivery Mode:** 100% Online (FDL)
- **Day 1 (Mondays, 5:00 PM):** `[INSERT MONDAY ZOOM LINK]`
- **Day 2 (Saturdays, 9:00 AM):** `[INSERT SATURDAY ZOOM LINK]`
- **Extended Support Hours:** Saturday classes can be extended by **60 minutes** for additional individualised support if required.
- **Software & Tooling:** Local Python & SQLite development (Weeks 1–4 Day 1) is carried out exclusively in **PyCharm**; cloud-based data analytics and visualisation (Week 4 Day 2 onwards) use **Google Colab**.

### Module Essentials & Approved Reading List
- **Validated Module Specification (DAT7417):** `[INSERT MODULE SPEC LINK]`
- **Academic Calendar:** `[INSERT ACADEMIC CALENDAR LINK]`
- **Essential Reading (Approved Module Spec):**
  - Beaulieu, A. (2020). *Learning SQL: Generate, Manipulate, and Retrieve Data* (3rd ed.). O'Reilly Media.
  - DeBarros, A. (2022). *Practical SQL: A Beginner's Guide to Storytelling with Data* (2nd ed.). No Starch Press.
  - Gabrieli, W. (2023). *Master SQL for Data Analysis*. Packt Publishing.
  - McKinney, W. (2022). *Python for Data Analysis: Data Wrangling with pandas, NumPy, and Jupyter* (3rd ed.). O'Reilly Media.
- **Recommended Reading (Approved Module Spec):**
  - Grus, J. (2019). *Data Science from Scratch: First Principles with Python* (2nd ed.). O'Reilly Media.
  - Kline, K., Obe, R. O., & Hsu, L. S. (2022). *SQL in a Nutshell* (4th ed.). O'Reilly Media.
  - Lubanovic, B. (2019). *Introducing Python: Modern Computing in Simple Packages* (2nd ed.). O'Reilly Media.
  - Tanimura, C. (2021). *SQL for Data Analysis: Advanced Techniques for Transforming Data into Insights*. O'Reilly Media.

### Generative AI Policy (Category B)
- **Permitted:** Debugging error messages, clarifying Python/SQL syntax, checking grammar/clarity in written reflections.
- **Prohibited:** Generating full scripts, database solutions, notebooks, or reflective commentary.
- **Requirement:** Completed **AI Usage Disclosure Statement** + **3–5 minute MP4 screencast** demonstrating running code, tests, and database queries.

### Summative Assessment 001 — Portfolio (100%)
1. **Part 1 — Design Specification (15%, LO1):** Flowchart/pseudocode + 250–300 word justification of design choices.
2. **Part 2 — Python Application, SQLite Database & Tests (40%, LO2 & LO3):** Modular, PEP 8-compliant Python app in PyCharm connected to SQLite (CRUD + analytical queries) with a `pytest` unit test suite.
3. **Part 3 — Data Analysis & Visualisation (25%, LO3):** Google Colab notebook performing data cleaning, Pandas/NumPy EDA, and 4–6 Matplotlib/Seaborn visualisations.
4. **Part 4 — Reflective Commentary & Screencast (20%, LO1–LO3):** ~1,000-word reflection (coding/testing practice, SQL vs. NoSQL trade-offs, ethical/sustainable data handling, AI disclosure) + 3–5 minute MP4 walkthrough.

---

# SECTION 2: 5-WEEK MOODLE COPY-PASTE BLOCKS

## WEEK 1: PROGRAM DESIGN & PYTHON SETUP (~70% Guided / 30% Practice)
- **Day 1 (Mon 5:00 PM):** Computational Thinking, IPO Tables, Execution Sheets, Flowcharts, Pseudocode & LO1 Justification (`W1_D1_Granular_Lesson_Plan.md`).
- **Day 2 (Sat 9:00 AM + 60m):** PyCharm Setup, Variables, Data Types, PEP 8, Operators, `input()`, Casting, f-Strings & String Cleaning (`W1_D2_Granular_Lesson_Plan.md`).
- **Portfolio Milestone:** Draft **Part 1 (Design Specification, 15%)**.

## WEEK 2: CONTROL FLOW & FUNCTIONS (~50% Guided / 50% Practice)
- **Day 1 (Mon 5:00 PM):** Conditionals (`if`/`elif`/`else`), Boolean Logic, `for` & `while` Loops, Input Validation + Starter `.zip` (`W2_D1_Granular_Lesson_Plan.md`).
- **Day 2 (Sat 9:00 AM + 60m):** Modular Functions (`def`), `return` vs `print()`, Scope, Docstrings & Basic `pytest` (`W2_D2_Granular_Lesson_Plan.md`).
- **Portfolio Milestone:** Build core control flow, modular functions, and initial `pytest` tests for **Part 2 (40%)**.

## WEEK 3: DATA STRUCTURES, FILES & ERROR HANDLING (~30% Instruction / 70% Independent Lab)
- **Day 1 (Mon 5:00 PM):** Lists, Tuples, Sets, Dictionaries, Nested Records & List Comprehensions (`W3_D1_Granular_Lesson_Plan.md`).
- **Day 2 (Sat 9:00 AM + 60m):** Cross-Platform File I/O (`pathlib.Path`, CSV, JSON) & Defensive Error Handling (`try`/`except`) (`W3_D2_Granular_Lesson_Plan.md`).
- **Portfolio Milestone:** Connect **Part 2** prototype to CSV/JSON files with `try/except` and `pytest`.

## WEEK 4: DATABASES (SQL / SQLITE) & PANDAS DATA CLEANING (~30% Instruction / 70% Independent Lab)
**Week 4 Introduction:** On Monday we stay in **PyCharm** to upgrade from flat CSV/JSON files to **Relational Databases (SQL & Python `sqlite3`)**—giving you a full week+ to integrate SQLite into your Portfolio. On Saturday we transition to **Google Colab** for **NumPy & Pandas Data Cleaning**.

### Week 4, Day 1 (Monday, 5:00 PM — PyCharm): Relational Databases, SQL & Python `sqlite3`
- **Part 1 (Start at the End -> Query Existing DBs):** Compare a flat CSV/Excel table to a working relational `clinic.db` (and show CSV-to-SQLite conversion); run `SELECT`, `WHERE`, `ORDER BY`, `GROUP BY`, and `JOIN` on pre-populated sample databases.
- **Part 2 (Build Tables & Parameterized CRUD):** Design and `CREATE TABLE`, insert/update/delete via parameterized Python `sqlite3` (`?` placeholders), and verify with `pytest`.
- **Portfolio Milestone:** Integrate SQLite database + `pytest` tests into **Part 2 (40%)**.

### Week 4, Day 2 (Saturday, 9:00 AM + 60m — Google Colab): Google Colab, NumPy & Pandas Data Cleaning
- **Part 1:** Navigating **Google Colab**, NumPy vectorised operations, loading CSVs and SQLite tables (`pd.read_sql_query()`), `.info()`, and `.describe()`.
- **Part 2:** Filtering (`loc`/`iloc`), handling nulls (`isna`/`dropna`/`fillna`), removing duplicates, derived columns, and exporting a clean dataset.
- **Portfolio Milestone:** Clean and prepare your **Part 3 (25%)** dataset in Google Colab.

## WEEK 5: DATA VISUALISATION, NOSQL/ETHICS & PORTFOLIO ASSEMBLY (~30% Instruction / 70% Independent Lab)
**Week 5 Introduction:** In this final week, you will build publication-ready visualisations in **Google Colab** on Monday, then wrap up NoSQL/Ethics, your 3–5 minute MP4 screencast, and final Portfolio submission on Saturday.

### Week 5, Day 1 (Monday, 5:00 PM — Google Colab): Exploratory Data Analysis & Visualisation (Matplotlib / Seaborn)
- **Part 1:** Chart selection, Matplotlib & Seaborn fundamentals, subplots, distribution and category plots.
- **Part 2:** Correlation heatmaps, multi-variable comparisons, visual accessibility, and writing concise analytical commentary.
- **Portfolio Milestone:** Complete **Part 3 (Data Analysis & Visualisation, 25%)**.

### Week 5, Day 2 (Saturday, 9:00 AM + 60m): NoSQL/Ethics Debrief, Screencast Prep & Portfolio Assembly
- **Part 1:** SQL vs. JSON/NoSQL trade-offs, GDPR/ethical data handling, and framing the ~1,000-word reflective commentary.
- **Part 2:** MP4 screencast checklist, report formatting & file-naming rules, Category B AI disclosure check, and live portfolio drop-in clinic (+60m support).
- **Portfolio Milestone:** Finalize and submit **Assessment 001 (100%)**.
