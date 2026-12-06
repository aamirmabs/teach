# DAT7417: Programming for Data Analytics (FDL) — Moodle Copy-Paste & Session Plan

**How to Use This Document:** Every section below is formatted for direct copy-paste into your Moodle course editor. Each of the **5 weeks** is structured into **2 Teaching Days**, and each day is broken down into **Part A (Before Break)** and **Part B (After Break)**. Quizzes have been removed; all hands-on exercises are consolidated into downloadable **Markdown (`.md`) Activity Sheets** for students.

---

# SECTION 1: GENERAL INFORMATION & ASSESSMENT (COPY-PASTE INTO MOODLE)

## Welcome to DAT7417: Programming for Data Analytics (FDL)

Welcome to **DAT7417: Programming for Data Analytics**, a 5-week Flexible and Distributed Learning (FDL) module designed to take you from foundational computational thinking to building tested, database-backed Python applications and data visualisations. No prior programming experience is assumed.

### How This Online Module Works
- **Weekly Rhythm:** Each week consists of **2 online teaching days**, each split into two focused parts (**Before Break** and **After Break**), supported by asynchronous guided independent study.
- **Hands-On Activities:** Every session includes a downloadable **Markdown (`.md`) Activity Sheet** containing all coding and design exercises.
- **Assessment:** Assessed via a single **100% Portfolio (Assessment 001)** built incrementally across Weeks 1–5.

### Generative AI Policy (Category B)
- **Permitted:** Debugging error messages, clarifying Python syntax, checking grammar/clarity in written reflections.
- **Prohibited:** Generating full scripts, database solutions, notebooks, or reflective commentary.
- **Requirement:** Completed **AI Usage Disclosure Statement** + **3–5 minute MP4 screencast** demonstrating running code, tests, and database queries.

**File Naming Convention:**
- `DAT7417_<StudentID>_PortfolioReport.docx`
- `DAT7417_<StudentID>_CodeAndDB.zip`
- `DAT7417_<StudentID>_Screencast.mp4`

---

# SECTION 2: 5-WEEK MOODLE COPY-PASTE BLOCKS

## WEEK 1: PROGRAM DESIGN & PYTHON SETUP

### Week 1, Day 1: Computational Thinking & Program Design
By the end of this session, you will be able to:
1. Explain the role of programming and computational thinking in data analytics workflows.
2. Decompose real-world analytical problems into clear, sequential steps using execution sheets.
3. Design structured solutions using standard flowcharts and language-agnostic pseudocode.
4. Formulate and justify a chosen design methodology for a computational problem (LO1).

- **Before Break (Part 1A):** Module orientation, everyday algorithmic analogies (making tea, baking a cake, water bottle problem), input–process–output thinking, and execution sheets.
- **After Break (Part 1B):** Standard flowchart symbols, writing structured pseudocode, translating health/business scenarios into diagrams, and justifying design choices.
- **Activities (Markdown Sheet):** `W1_D1_Program_Design_Activities.md`

### Week 1, Day 2: Python Environment Setup & First Scripts
By the end of this session, you will be able to:
1. Install and configure Python alongside a local IDE (PyCharm or VS Code) for data analytics development.
2. Write, execute, and debug basic Python scripts using variables, core data types, and arithmetic operators.
3. Capture user input and format readable console output using Python f-strings.
4. Apply PEP 8 naming conventions and clear code commenting from day one.

- **Before Break (Part 2A):** Installing Python & IDE, running `.py` scripts, variables, core data types, PEP 8 naming.
- **After Break (Part 2B):** `input()`, type casting, f-strings, string manipulation, simple business/unit calculations.
- **Activities (Markdown Sheet):** `W1_D2_Python_Basics_Activities.md`
- **Portfolio Milestone (Week 1):** Draft **Part 1 (Design Specification, 15%)**.

---

## WEEK 2: CONTROL FLOW & FUNCTIONS

### Week 2, Day 1: Decision Making & Conditional Logic
By the end of this session, you will be able to:
1. Construct boolean expressions using comparison and logical operators (`and`, `or`, `not`).
2. Implement branching logic using `if`, `elif`, `else`, and Python `match` statements.
3. Apply conditional logic to real-world health and business classification scenarios.
4. Trace and debug common logical errors in multi-branch decision structures.

- **Before Break (Part 1A):** Comparison/logical operators, `if`/`elif`/`else`, indentation, nested conditionals.
- **After Break (Part 1B):** `match`/`case` menus, threshold testing, health/business classifiers (blood pressure, triage, fraud flags).
- **Activities (Markdown Sheet):** `W2_D1_Conditionals_Activities.md`

### Week 2, Day 2: Iteration (`for` / `while` Loops) & Modular Functions
By the end of this session, you will be able to:
1. Automate repetitive data processing tasks using `for` loops and `range()`.
2. Implement sentinel-controlled and menu-driven loops using `while`, `break`, and `continue`.
3. Decompose programs into reusable, modular functions with parameters and return values.
4. Explain variable scope (local vs. global) and write clear docstrings for functions.

- **Before Break (Part 2A):** `for`/`while` loops, accumulators, avoiding infinite loops, interactive menu loops.
- **After Break (Part 2B):** `def`, parameters, `return` vs. `print`, scope, refactoring scripts into modular functions.
- **Activities (Markdown Sheet):** `W2_D2_Loops_Functions_Activities.md`
- **Portfolio Milestone (Week 2):** Build core control flow and modular functions for **Part 2 (40%)**.

---

## WEEK 3: DATA STRUCTURES, FILES & TESTING

### Week 3, Day 1: Python Data Structures & File Handling
By the end of this session, you will be able to:
1. Select and manipulate appropriate Python collections (lists, tuples, and dictionaries) for structured data.
2. Iterate over nested data structures to filter, aggregate, and transform records.
3. Read from and write to text and CSV files safely using context managers (`with open(...)`).
4. Structure tabular records in memory ready for validation and persistence.

- **Before Break (Part 1A):** Lists, tuples, dictionaries, key-value lookups, choosing structures for analytics.
- **After Break (Part 1B):** Reading/writing `.txt` and `.csv` files with context managers and Python's `csv` module.
- **Activities (Markdown Sheet):** `W3_D1_DataStructures_Files_Activities.md` (+ Self-paced 15-min Git/GitHub quickstart).

### Week 3, Day 2: Defensive Coding, Error Handling & Automated Testing (`pytest`)
By the end of this session, you will be able to:
1. Protect programs against invalid inputs and runtime failures using `try`/`except`/`finally` blocks.
2. Implement structured input validation loops for robust user and file interaction.
3. Write and execute automated unit tests using `pytest` covering valid, boundary, and invalid cases.
4. Interpret test output to systematically debug and verify software reliability (LO2).

- **Before Break (Part 2A):** Exceptions (`ValueError`, `FileNotFoundError`, `KeyError`), `try`/`except`, input validation.
- **After Break (Part 2B):** `pytest` setup, `assert` tests, edge cases, running provided verification suites (`test_temperature_converter.py`, `test_inventory.py`).
- **Activities (Markdown Sheet):** `W3_D2_Validation_Pytest_Activities.md`
- **Portfolio Milestone (Week 3):** Complete core Python logic, file handling, and `pytest` unit tests for **Part 2 (40%)**.

---

## WEEK 4: DATA ANALYSIS & VISUALISATION

### Week 4, Day 1: Cloud Notebooks, NumPy & Pandas Data Cleaning
By the end of this session, you will be able to:
1. Set up and share reproducible analytical workflows in Google Colab notebooks.
2. Load, inspect, and summarize tabular datasets using NumPy arrays and Pandas DataFrames.
3. Diagnose common data quality issues (missing values, duplicates, inconsistent types, outliers).
4. Execute a repeatable data-cleaning pipeline and export a clean dataset.

- **Before Break (Part 1A):** Google Colab, NumPy vectorised ops, Pandas `read_csv`, `.info()`, `.describe()`.
- **After Break (Part 1B):** Filtering (`loc`/`iloc`), nulls (`isna`/`dropna`/`fillna`), duplicates, derived columns.
- **Activities (Markdown Sheet):** `W4_D1_Pandas_Cleaning_Activities.md`

### Week 4, Day 2: Exploratory Data Analysis & Visualisation (Matplotlib / Seaborn)
By the end of this session, you will be able to:
1. Select appropriate chart types for different analytical questions.
2. Create clear, publication-ready visualisations using Matplotlib and Seaborn.
3. Apply visual design best practices (titles, axis labels, legends, accessibility).
4. Interpret visual patterns and translate them into concise, evidence-based analytical insights (LO3).

- **Before Break (Part 2A):** Matplotlib & Seaborn fundamentals, subplots, unhidden Seaborn tutorial walkthrough.
- **After Break (Part 2B):** Correlation heatmaps, multi-variable comparisons, writing analytical commentary.
- **Activities (Markdown Sheet):** `W4_D2_EDA_Visualisation_Activities.md`
- **Portfolio Milestone (Week 4):** Complete **Part 3 (Data Analysis & Visualisation, 25%)** in Google Colab.

---

## WEEK 5: DATABASES, INTEGRATION & PORTFOLIO WRAP-UP

### Week 5, Day 1: Relational Databases, SQL & Python + SQLite Integration
By the end of this session, you will be able to:
1. Explain relational database fundamentals (tables, primary/foreign keys, schemas) for analytics.
2. Write core SQL queries (`SELECT`, `WHERE`, `ORDER BY`, `GROUP BY`, `JOIN`) to extract and aggregate data.
3. Connect Python applications to a SQLite database using `sqlite3` to perform CRUD operations safely.
4. Load SQL query results directly into Python/Pandas for integrated analytical workflows (LO3).

- **Before Break (Part 1A):** Relational schemas, keys, core SQL queries on a retail/movie/clinic SQLite database.
- **After Break (Part 1B):** Python `sqlite3`, parameterized queries, CRUD functions, `pd.read_sql_query()`.
- **Activities (Markdown Sheet):** `W5_D1_SQL_SQLite_Activities.md`

### Week 5, Day 2: NoSQL/Ethics Overview, Screencast Prep & Portfolio Assembly
By the end of this session, you will be able to:
1. Contrast relational (SQL) and document-based (NoSQL) database models for analytical use cases (LO3).
2. Identify key ethical and sustainable data-handling practices (GDPR, anonymisation, maintainable code).
3. Record a concise, professional 3–5 minute MP4 screencast demonstrating code, tests, and database queries.
4. Assemble, verify, and submit a complete, formatted DAT7417 Portfolio with AI disclosure.

- **Before Break (Part 2A):** SQL vs. JSON/NoSQL trade-offs (guided independent study debrief), GDPR/ethics, 1,000-word reflection framing.
- **After Break (Part 2B):** MP4 screencast checklist, report formatting & file-naming rules, Category B AI check, live drop-in clinic.
- **Activities (Markdown Sheet):** `W5_D2_Portfolio_Finalisation_Checklist.md`
- **Portfolio Milestone (Week 5):** Finalize **Part 2** (SQLite) and **Part 4** (reflection + screencast), then submit Assessment 001.
