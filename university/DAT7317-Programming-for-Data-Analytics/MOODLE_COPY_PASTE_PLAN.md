# DAT7417: Programming for Data Analytics (FDL) — Moodle Copy-Paste & Session Plan

**How to Use This Document:** Every section below is formatted for direct copy-paste into your Moodle course editor. Each of the **5 weeks** is structured into **2 Online Teaching Days** (**Day 1: Mondays at 5:00 PM**; **Day 2: Saturdays at 9:00 AM**, extendable by 60 minutes for individualised support), with each day split into **Part 1** and **Part 2**. Quizzes are omitted; all hands-on work is supported by downloadable **Markdown (`.md`)** cheat sheets, tiered problem statements (**Easy / Medium / Hard**), and end-of-session solution documents.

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
- **Software & Tooling:** Local Python development is carried out exclusively in **PyCharm**; cloud-based data analytics and visualisation (Week 4 onwards) use **Google Colab**.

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

### How Supporting Activities Work
- Every session provides a **Cheat Sheet / Quick Reference (`.md`)** and a **Problem Statement & Tiered Activities (`.md`)** sheet structured across **Easy**, **Medium**, and **Hard** levels.
- **Solution Documents (`.md`)** are released **after** you complete the activities—typically at the end of each session—so you can self-check your work.
- **Graduated Independence:** Week 1 features heavy walkthroughs and guided handholding. Scaffolding begins to diminish in Week 2, and Weeks 3–5 flip progressively toward independent, self-managed working time.

### Generative AI Policy (Category B)
- **Permitted:** Debugging error messages, clarifying Python syntax, checking grammar/clarity in written reflections.
- **Prohibited:** Generating full scripts, database solutions, notebooks, or reflective commentary.
- **Requirement:** Completed **AI Usage Disclosure Statement** + **3–5 minute MP4 screencast** demonstrating running code, tests, and database queries.

### Summative Assessment 001 — Portfolio (100%)
1. **Part 1 — Design Specification (15%, LO1):** Flowchart/pseudocode + 250–300 word justification of design choices.
2. **Part 2 — Python Application, SQLite Database & Tests (40%, LO2 & LO3):** Modular, PEP 8-compliant Python app in PyCharm connected to SQLite (CRUD + analytical queries) with a `pytest` unit test suite.
3. **Part 3 — Data Analysis & Visualisation (25%, LO3):** Google Colab notebook performing data cleaning, Pandas/NumPy EDA, and 4–6 Matplotlib/Seaborn visualisations.
4. **Part 4 — Reflective Commentary & Screencast (20%, LO1–LO3):** ~1,000-word reflection (coding/testing practice, SQL vs. NoSQL trade-offs, ethical/sustainable data handling, AI disclosure) + 3–5 minute MP4 walkthrough.

**Report Formatting & File Naming Standards:**
- Written report must include a title page, headers/footers, consistent font and line spacing, and a Table of Contents.
- `DAT7417_<StudentID>_PortfolioReport.docx`
- `DAT7417_<StudentID>_CodeAndDB.zip`
- `DAT7417_<StudentID>_Screencast.mp4`

---

# SECTION 2: 5-WEEK MOODLE COPY-PASTE BLOCKS

---

## WEEK 1: PROGRAM DESIGN & PYTHON SETUP
**Week 1 Introduction:** This opening week builds your problem-solving foundations before introducing Python syntax in **PyCharm**. Expect **high-touch walkthroughs and guided handholding** (~70% guided instruction, 30% practice) as you learn to decompose problems, draw flowcharts, write pseudocode, and run your first Python scripts.

### Week 1, Day 1 (Monday, 5:00 PM): Computational Thinking & Program Design
*[Note: All sessions for DAT7417 are delivered purely online.]*

By the end of this session, you will be able to:
1. Explain the role of programming and computational thinking in data analytics workflows.
2. Decompose real-world analytical problems into clear, sequential steps using execution sheets.
3. Design structured solutions using standard flowcharts and language-agnostic pseudocode.
4. Formulate and justify a chosen design methodology for a computational problem (LO1).

- **Part 1:** Module orientation, everyday algorithmic analogies (making tea, baking a cake, water bottle problem), input–process–output thinking, and execution sheets.
- **Part 2:** Standard flowchart symbols, writing structured pseudocode, translating health/business scenarios into diagrams, and justifying design choices.
- **Presentations & Recording:** Week 1 Day 1 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Step-by-step live walkthrough turning a problem statement into a flowchart and pseudocode (heavy handholding).
- **Supporting Markdown Documents:**
  - `W1_D1_CheatSheet_Flowcharts_Pseudocode.md` (Quick reference)
  - `W1_D1_Activities_Program_Design.md` (Problem statements: Easy / Medium / Hard)
  - `W1_D1_Solutions_Program_Design.md` *(Released at end of session)*
- **Further Reading:** Lubanovic (2019), *Introducing Python*, Ch. 1; Short reading on justifying design methodologies (LO1).

### Week 1, Day 2 (Saturday, 9:00 AM + Optional 60-Min Support): Python Setup in PyCharm & First Scripts
By the end of this session, you will be able to:
1. Install and configure Python and **PyCharm** for local data analytics development.
2. Write, execute, and debug basic Python scripts using variables, core data types, and arithmetic operators.
3. Capture user input and format readable console output using Python f-strings.
4. Apply PEP 8 naming conventions and clear code commenting from day one.

- **Part 1:** Installing Python & **PyCharm**, running your first `.py` script, variables, core data types, and PEP 8 naming conventions.
- **Part 2:** `input()`, type casting, f-strings, string manipulation, and simple business/unit calculations.
- **Presentations & Recording:** Week 1 Day 2 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Full guided PyCharm installation and live-coding walkthrough (`first_script.py`).
- **Supporting Markdown Documents:**
  - `W1_D2_CheatSheet_PyCharm_PythonBasics.md` (Quick reference)
  - `W1_D2_Activities_Python_Basics.md` (Problem statements: Easy / Medium / Hard)
  - `W1_D2_Solutions_Python_Basics.md` *(Released at end of session)*
- **Further Reading:** Lubanovic (2019), *Introducing Python*, Ch. 2–3; PEP 8 Style Guide.
- **Portfolio Milestone (Week 1):** Draft **Part 1 (Design Specification, 15%)**.

---

## WEEK 2: CONTROL FLOW & FUNCTIONS
**Week 2 Introduction:** This week introduces decision-making, loops, and modular functions in **PyCharm**. Guided walkthroughs begin to **step back** (~50% guided instruction, 50% hands-on practice) so you gain confidence writing and debugging logic independently.

### Week 2, Day 1 (Monday, 5:00 PM): Decision Making & Conditional Logic
By the end of this session, you will be able to:
1. Construct boolean expressions using comparison and logical operators (`and`, `or`, `not`).
2. Implement branching logic using `if`, `elif`, `else`, and Python `match` statements.
3. Apply conditional logic to real-world health and business classification scenarios.
4. Trace and debug common logical errors in multi-branch decision structures.

- **Part 1:** Comparison/logical operators, `if`/`elif`/`else`, indentation rules, and nested conditionals.
- **Part 2:** `match`/`case` menu structures, threshold testing, and health/business classifiers (blood pressure, triage, fraud flags).
- **Presentations & Recording:** Week 2 Day 1 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Guided walkthrough of one multi-branch classifier, then independent problem solving.
- **Supporting Markdown Documents:**
  - `W2_D1_CheatSheet_Conditionals.md` (Quick reference)
  - `W2_D1_Activities_Conditionals.md` (Problem statements: Easy / Medium / Hard)
  - `W2_D1_Solutions_Conditionals.md` *(Released at end of session)*
- **Further Reading:** Lubanovic (2019), *Introducing Python*, Ch. 4.

### Week 2, Day 2 (Saturday, 9:00 AM + Optional 60-Min Support): Iteration (`for` / `while` Loops) & Modular Functions
By the end of this session, you will be able to:
1. Automate repetitive data processing tasks using `for` loops and `range()`.
2. Implement sentinel-controlled and menu-driven loops using `while`, `break`, and `continue`.
3. Decompose programs into reusable, modular functions with parameters and return values.
4. Explain variable scope (local vs. global) and write clear docstrings for functions.

- **Part 1:** `for`/`while` loops, accumulators, avoiding infinite loops, and interactive menu loops.
- **Part 2:** Defining functions (`def`), parameters, `return` vs. `print`, scope, and refactoring scripts into modular functions.
- **Presentations & Recording:** Week 2 Day 2 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Brief refactoring demo, followed by independent coding and optional 60-min Saturday clinic.
- **Supporting Markdown Documents:**
  - `W2_D2_CheatSheet_Loops_Functions.md` (Quick reference)
  - `W2_D2_Activities_Loops_Functions.md` (Problem statements: Easy / Medium / Hard)
  - `W2_D2_Solutions_Loops_Functions.md` *(Released at end of session)*
- **Further Reading:** Lubanovic (2019), *Introducing Python*, Ch. 6 & 9.
- **Portfolio Milestone (Week 2):** Build core control flow and modular functions for **Part 2 (40%)**.

---

## WEEK 3: DATA STRUCTURES, FILES & TESTING
**Week 3 Introduction:** From Week 3 onward, the module **flips toward independent, self-managed practice** (~30% concise instruction, 70% active coding and debugging). You will manage structured records, read/write CSV files, harden your code with error handling, and verify reliability using `pytest` in **PyCharm**.

### Week 3, Day 1 (Monday, 5:00 PM): Python Data Structures & File Handling
By the end of this session, you will be able to:
1. Select and manipulate appropriate Python collections (lists, tuples, and dictionaries) for structured data.
2. Iterate over nested data structures to filter, aggregate, and transform records.
3. Read from and write to text and CSV files safely using context managers (`with open(...)`).
4. Structure tabular records in memory ready for validation and persistence.

- **Part 1:** Lists, tuples, dictionaries, key-value lookups, and choosing structures for analytics.
- **Part 2:** Reading/writing `.txt` and `.csv` files with context managers and Python's `csv` module.
- **Presentations & Recording:** Week 3 Day 1 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Short CSV-loading demo; majority of session spent on independent tiered tasks.
- **Supporting Markdown Documents:**
  - `W3_D1_CheatSheet_DataStructures_CSV.md` (Quick reference)
  - `W3_D1_Activities_DataStructures_Files.md` (Problem statements: Easy / Medium / Hard)
  - `W3_D1_Solutions_DataStructures_Files.md` *(Released at end of session)*
- **Further Reading:** Lubanovic (2019), *Introducing Python*, Ch. 7–8; Grus (2019), *Data Science from Scratch*, Ch. 2; Self-paced Git/GitHub quickstart.

### Week 3, Day 2 (Saturday, 9:00 AM + Optional 60-Min Support): Defensive Coding, Error Handling & Automated Testing (`pytest`)
By the end of this session, you will be able to:
1. Protect programs against invalid inputs and runtime failures using `try`/`except`/`finally` blocks.
2. Implement structured input validation loops for robust user and file interaction.
3. Write and execute automated unit tests using `pytest` in **PyCharm** covering valid, boundary, and invalid cases.
4. Interpret test output to systematically debug and verify software reliability (LO2).

- **Part 1:** Common exceptions (`ValueError`, `FileNotFoundError`, `KeyError`), `try`/`except`, and input validation helpers.
- **Part 2:** Running `pytest` in **PyCharm**, writing `assert` tests, testing edge cases, and running verification suites (`test_temperature_converter.py`, `test_inventory.py`).
- **Presentations & Recording:** Week 3 Day 2 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Brief `pytest` setup demo in PyCharm; independent test-writing and debugging.
- **Supporting Markdown Documents:**
  - `W3_D2_CheatSheet_Exceptions_Pytest.md` (Quick reference)
  - `W3_D2_Activities_Validation_Pytest.md` (Problem statements: Easy / Medium / Hard)
  - `W3_D2_Solutions_Validation_Pytest.md` *(Released at end of session)*
- **Further Reading:** Official `pytest` Documentation; McKinney (2022), *Python for Data Analysis*, Ch. 3.
- **Portfolio Milestone (Week 3):** Complete core Python logic, file handling, and `pytest` unit tests for **Part 2 (40%)**.

---

## WEEK 4: DATA ANALYSIS & VISUALISATION
**Week 4 Introduction:** This week transitions from local PyCharm scripts to cloud-based analytics in **Google Colab**. Working mostly independently (~30% instruction, 70% applied lab work), you will clean real-world datasets with NumPy and Pandas and communicate insights using Matplotlib and Seaborn.

### Week 4, Day 1 (Monday, 5:00 PM): Google Colab, NumPy & Pandas Data Cleaning
By the end of this session, you will be able to:
1. Set up and share reproducible analytical workflows in **Google Colab** notebooks.
2. Load, inspect, and summarize tabular datasets using NumPy arrays and Pandas DataFrames.
3. Diagnose common data quality issues (missing values, duplicates, inconsistent types, outliers).
4. Execute a repeatable data-cleaning pipeline and export a clean dataset.

- **Part 1:** Navigating **Google Colab**, NumPy vectorised operations, Pandas `read_csv`, `.info()`, and `.describe()`.
- **Part 2:** Filtering (`loc`/`iloc`), handling nulls (`isna`/`dropna`/`fillna`), removing duplicates, and creating derived columns.
- **Presentations & Recording:** Week 4 Day 1 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Concise Colab starter demo; independent data-cleaning lab.
- **Supporting Markdown Documents:**
  - `W4_D1_CheatSheet_Pandas_Cleaning.md` (Quick reference)
  - `W4_D1_Activities_Pandas_Cleaning.md` (Problem statements: Easy / Medium / Hard)
  - `W4_D1_Solutions_Pandas_Cleaning.md` *(Released at end of session)*
- **Further Reading:** McKinney (2022), *Python for Data Analysis* (3rd ed.), Ch. 4, 5 & 7.

### Week 4, Day 2 (Saturday, 9:00 AM + Optional 60-Min Support): Exploratory Data Analysis & Visualisation (Matplotlib / Seaborn)
By the end of this session, you will be able to:
1. Select appropriate chart types for different analytical questions.
2. Create clear, publication-ready visualisations using Matplotlib and Seaborn in **Google Colab**.
3. Apply visual design best practices (titles, axis labels, legends, colour accessibility).
4. Interpret visual patterns and translate them into concise, evidence-based analytical insights (LO3).

- **Part 1:** Matplotlib & Seaborn fundamentals, subplots, and distribution/category plots.
- **Part 2:** Correlation heatmaps, multi-variable comparisons, and writing concise analytical commentary.
- **Presentations & Recording:** Week 4 Day 2 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Short chart-design critique; independent EDA notebook build + optional 60-min Saturday clinic.
- **Supporting Markdown Documents:**
  - `W4_D2_CheatSheet_Seaborn_Matplotlib.md` (Quick reference)
  - `W4_D2_Activities_EDA_Visualisation.md` (Problem statements: Easy / Medium / Hard)
  - `W4_D2_Solutions_EDA_Visualisation.md` *(Released at end of session)*
- **Further Reading:** McKinney (2022), *Python for Data Analysis* (3rd ed.), Ch. 9; Grus (2019), *Data Science from Scratch*, Ch. 3.
- **Portfolio Milestone (Week 4):** Complete **Part 3 (Data Analysis & Visualisation, 25%)** in Google Colab.

---

## WEEK 5: DATABASES, INTEGRATION & PORTFOLIO WRAP-UP
**Week 5 Introduction:** In this final, independently driven week (~30% instruction, 70% integration and clinic time), you will connect your **PyCharm** Python applications to a **SQLite** database, review NoSQL and ethical data-handling principles, and package your **100% Portfolio** and MP4 screencast for submission.

### Week 5, Day 1 (Monday, 5:00 PM): Relational Databases, SQL & Python + SQLite Integration
By the end of this session, you will be able to:
1. Explain relational database fundamentals (tables, primary/foreign keys, schemas) for analytics.
2. Write core SQL queries (`SELECT`, `WHERE`, `ORDER BY`, `GROUP BY`, `JOIN`) to extract and aggregate data.
3. Connect Python applications to a SQLite database using `sqlite3` to perform CRUD operations safely.
4. Load SQL query results directly into Python/Pandas for integrated analytical workflows (LO3).

- **Part 1:** Relational schemas, keys, and core SQL queries on a retail/movie/clinic SQLite database.
- **Part 2:** Python `sqlite3`, parameterized queries, CRUD functions, and `pd.read_sql_query()`.
- **Presentations & Recording:** Week 5 Day 1 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Focused `sqlite3` CRUD demo; independent SQL and integration lab.
- **Supporting Markdown Documents:**
  - `W5_D1_CheatSheet_SQL_SQLite.md` (Quick reference)
  - `W5_D1_Activities_SQL_SQLite.md` (Problem statements: Easy / Medium / Hard)
  - `W5_D1_Solutions_SQL_SQLite.md` *(Released at end of session)*
- **Further Reading:** Beaulieu (2020), *Learning SQL* (3rd ed.); DeBarros (2022), *Practical SQL* (2nd ed.); Gabrieli (2023), *Master SQL for Data Analysis*; Tanimura (2021), *SQL for Data Analysis*; Kline, Obe & Hsu (2022), *SQL in a Nutshell* (4th ed.).

### Week 5, Day 2 (Saturday, 9:00 AM + Optional 60-Min Support): NoSQL/Ethics Overview, Screencast Prep & Portfolio Assembly
By the end of this session, you will be able to:
1. Contrast relational (SQL) and document-based (NoSQL) database models for analytical use cases (LO3).
2. Identify key ethical and sustainable data-handling practices (GDPR, anonymisation, maintainable code).
3. Record a concise, professional 3–5 minute MP4 screencast demonstrating code, tests, and database queries.
4. Assemble, verify, and submit a complete, formatted DAT7417 Portfolio with AI disclosure.

- **Part 1:** SQL vs. JSON/NoSQL trade-offs (independent study debrief), GDPR/ethical data handling, and framing the 1,000-word reflective commentary.
- **Part 2:** MP4 screencast checklist, report formatting & file-naming rules, Category B AI disclosure check, and live portfolio drop-in clinic (plus optional 60-min extension).
- **Presentations & Recording:** Week 5 Day 2 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Short screencast walkthrough example; open individualised portfolio troubleshooting.
- **Supporting Markdown Documents:**
  - `W5_D2_CheatSheet_NoSQL_Ethics_Reflection.md` (Quick reference)
  - `W5_D2_Portfolio_Finalisation_Checklist.md` (Pre-submission verification checklist)
- **Further Reading:** Curated 15-min NoSQL/JSON intro video; Short GDPR & Ethical Data Handling Guide.
- **Portfolio Milestone (Week 5):** Finalize **Part 2** (SQLite) and **Part 4** (reflection + screencast), then submit Assessment 001.
