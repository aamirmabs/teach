# DAT7417: Programming for Data Analytics (FDL) — Moodle Copy-Paste & Session Plan

**How to Use This Document:** Every section below is formatted for direct copy-paste into your Moodle course editor. Each of the **5 weeks** is structured into **2 Online Teaching Days** (**Day 1: Mondays at 5:00 PM**; **Day 2: Saturdays at 9:00 AM**, extendable by 60 minutes for individualised support), with each day split into **Part 1** and **Part 2**. Quizzes are omitted; all hands-on work is supported by downloadable **Markdown (`.md`)** cheat sheets, starter `.zip` packs with automated `pytest` tests (from Week 2), tiered problem statements (**Easy / Medium / Hard**), and end-of-session solution documents. Detailed lesson plans for each session live in the matching `W<n>_D<n>_Granular_Lesson_Plan.md` files.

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
- **Software & Tooling:** Local Python development (Weeks 1–4) is carried out exclusively in **PyCharm**; SQL exploration in Week 4 Day 1 uses **DB Browser for SQLite**; cloud-based data analytics and visualisation (Week 5) use **Google Colab**.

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
- Every session provides atomic, topic-specific **Cheat Sheets / Quick References (`.md`)**, each with real-life analogies, progressive Simple-to-Complex examples and a *Common Drawbacks* section, plus a **Problem Statement & Tiered Activities (`.md`)** sheet structured across **Easy**, **Medium**, and **Hard** levels.
- From **Week 2, Day 1 (Part 2)** onward, coding activities come as a downloadable **Starter `.zip`** (function stubs, pre-written `test_*.py` files, `requirements.txt` and sample data). Unzip it, open the folder in PyCharm, click **Install requirements**, and use the green **Play** button next to a test file to check your work. No GitHub knowledge is needed.
- **Solution Documents (`.md`)** are released **after** you complete the activities—typically at the end of each session—so you can self-check your work.
- **Graduated Independence:** Week 1 features heavy walkthroughs and guided handholding (~70% guided). Scaffolding steps back in Week 2 (~50%), and Weeks 3–5 flip toward independent, self-managed working time (~30% instruction, 70% practice).

### Generative AI Policy (Category B)
- **Permitted:** Debugging error messages, clarifying Python/SQL syntax, checking grammar/clarity in written reflections.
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
2. Decompose real-world analytical problems into clear, sequential steps using IPO tables and execution sheets.
3. Design structured solutions using standard flowcharts and language-agnostic pseudocode.
4. Formulate and justify a chosen design methodology for a computational problem (LO1).

- **Part 1:** Module orientation, everyday algorithmic analogies (making tea, water bottle problem), input–process–output thinking, and execution sheets (Walkthrough: clinic waiting-time calculator).
- **Part 2:** Standard flowchart symbols, structured pseudocode, translating health/business scenarios into diagrams, justifying design choices (Walkthrough: BMI check), then tiered activities.
- **Presentations & Recording:** Week 1 Day 1 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Two step-by-step follow-along walkthroughs (heavy handholding), each paired with a hand-trace or diagram exercise.
- **Supporting Markdown Documents:**
  - `W1_D1_CheatSheet_IPO_and_Decomposition.md`
  - `W1_D1_CheatSheet_Execution_Sheets.md`
  - `W1_D1_CheatSheet_Flowcharts.md`
  - `W1_D1_CheatSheet_Pseudocode.md`
  - `W1_D1_Activities_Program_Design.md` (Problem statements: Easy / Medium / Hard + take-home practice)
  - `W1_D1_Solutions_Program_Design.md` *(Released at end of session)*
  - `W1_Setup_PyCharm_Guide.md` *(Complete before Day 2)*
- **Further Reading:** Lubanovic (2019), *Introducing Python*, Ch. 1; short reading on justifying design methodologies (LO1).

### Week 1, Day 2 (Saturday, 9:00 AM + Optional 60-Min Support): Python Setup in PyCharm & First Scripts
By the end of this session, you will be able to:
1. Install and configure Python 3 and **PyCharm** for local development, including a project-level virtual environment.
2. Write, execute, and debug basic Python scripts using variables, core data types, and arithmetic operators.
3. Capture user input, convert types, and format readable console output using f-strings and string methods.
4. Apply PEP 8 naming conventions and read a Python traceback from day one.

- **Part 1:** PyCharm tour, variables, core data types, PEP 8 naming, arithmetic operators and their pitfalls (Walkthrough: `clinic_stats.py` with a deliberate `NameError`).
- **Part 2:** `input()`, type casting, f-strings, string cleaning, and simple business/unit calculations (Walkthrough: `profit_calc.py`), then tiered activities.
- **Presentations & Recording:** Week 1 Day 2 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Full guided PyCharm walkthrough and live-coding of two scripts.
- **Supporting Markdown Documents:**
  - `W1_D2_CheatSheet_PyCharm_Shortcuts.md`
  - `W1_D2_CheatSheet_Variables_and_Types.md`
  - `W1_D2_CheatSheet_Operators_Drawbacks.md`
  - `W1_D2_CheatSheet_Input_and_Casting.md`
  - `W1_D2_CheatSheet_FStrings.md`
  - `W1_D2_CheatSheet_String_Methods.md`
  - `W1_D2_Activities_Python_Basics.md` (Problem statements: Easy / Medium / Hard + self-study bank)
  - `W1_D2_Solutions_Python_Basics.md` *(Released at end of session)*
  - `W2_PreRead_Comparison_Operators.md` *(Bridge to Week 2)*
- **Further Reading:** Lubanovic (2019), *Introducing Python*, Ch. 2–3; PEP 8 Style Guide.
- **Portfolio Milestone (Week 1):** Draft **Part 1 (Design Specification, 15%)**.

---

## WEEK 2: CONTROL FLOW, FUNCTIONS & FIRST TESTS
**Week 2 Introduction:** This week introduces decision-making, loops, modular functions and your first automated tests in **PyCharm**. Guided walkthroughs begin to **step back** (~50% guided instruction, 50% hands-on practice). From Part 2 of Day 1 you will work from downloadable **Starter `.zip`** packs with built-in `pytest` checks.

### Week 2, Day 1 (Monday, 5:00 PM): Decision Making, Boolean Logic & Loops
By the end of this session, you will be able to:
1. Construct boolean expressions using comparison and logical operators (`and`, `or`, `not`).
2. Implement branching logic using `if`, `elif`, and `else` for health, retail and finance classification scenarios.
3. Automate repetitive tasks using `for` loops with `range()` and `while` loops with validation, `break` and `continue`.
4. Trace and debug common logic errors such as unreachable `elif` branches and infinite loops.

- **Part 1:** Comparison/logical operators, `if`/`elif`/`else`, and progressive branching examples (Walkthrough: BMI classifier with a deliberate `elif` ordering bug).
- **Part 2:** `for`/`while` loops, accumulators, input validation and sentinel loops; opening a Starter `.zip` in PyCharm and running automated tests (Walkthrough: clinic batch intake).
- **Presentations & Recording:** Week 2 Day 1 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Two walkthroughs, each with a deliberate bug to find, then independent practice sprints.
- **Supporting Markdown Documents:**
  - `W2_D1_CheatSheet_Conditionals_and_Booleans.md`
  - `W2_D1_CheatSheet_Loops_and_Range.md`
  - `W2_D1_Part2_Starter.zip`
  - `W2_D1_Activities_Control_Flow.md` (Problem statements: Easy / Medium / Hard + self-study bank)
  - `W2_D1_Solutions_Control_Flow.md` *(Released at end of session)*
  - `W2_D2_PreRead_Functions.md` *(Bridge to Day 2)*
- **Further Reading:** Lubanovic (2019), *Introducing Python*, Ch. 4–6.

### Week 2, Day 2 (Saturday, 9:00 AM + Optional 60-Min Support): Modular Functions, Basic Testing & Screencast Primer
By the end of this session, you will be able to:
1. Decompose programs into reusable functions with parameters, default arguments and return values.
2. Explain variable scope (local vs. global) and write clear docstrings.
3. Write and run automated `assert` and `pytest` tests covering normal and boundary cases.
4. Record a 60-second practice screencast showing a passing test run, as preparation for the Part 4 screencast.

- **Part 1:** `def`, parameters, `return` vs. `print()`, scope, and refactoring a script into functions (Walkthrough: modular BMI with a deliberate `NoneType` bug).
- **Part 2:** Default arguments, docstrings, `assert` and `pytest` in PyCharm (Walkthrough: retail utilities and tests), then a short **screencast primer**: what a good 3–5 minute screencast shows and how to record one.
- **Presentations & Recording:** Week 2 Day 2 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Two walkthroughs plus a 5-minute screencast demonstration; independent sprints and optional 60-min Saturday clinic.
- **Supporting Markdown Documents:**
  - `W2_D2_CheatSheet_Functions_and_Scope.md`
  - `W2_D2_CheatSheet_Basic_Testing.md`
  - `W2_D2_Starter.zip`
  - `W2_D2_Screencast_Primer.md`
  - `W2_D2_Activities_Functions_and_Testing.md` (Problem statements: Easy / Medium / Hard + self-study bank)
  - `W2_D2_Solutions_Functions_and_Testing.md` *(Released at end of session)*
  - `W3_PreRead_Lists_and_Dicts.md` *(Bridge to Week 3)*
- **Further Reading:** Lubanovic (2019), *Introducing Python*, Ch. 9; official `pytest` documentation.
- **Portfolio Milestone (Week 2):** Build core control flow, modular functions and your first 3–5 `pytest` tests for **Part 2 (40%)**; record your practice screencast.

---

## WEEK 3: DATA STRUCTURES, FILES, ERROR HANDLING & REPORT PREP
**Week 3 Introduction:** From Week 3 onward, the module **flips toward independent, self-managed practice** (~30% concise instruction, 70% active coding and debugging). You will manage structured records, read and write CSV and JSON files, harden your code with error handling, and start drafting your written report.

### Week 3, Day 1 (Monday, 5:00 PM): Python Data Structures
By the end of this session, you will be able to:
1. Choose between lists, tuples, sets and dictionaries for a given data problem.
2. Index, slice, deduplicate and filter collections, including with list comprehensions.
3. Iterate over and aggregate lists of dictionaries (the shape of CSV and JSON records).
4. Avoid common traps such as `KeyError`, `IndexError` and accidental aliasing.

- **Part 1:** Lists, tuples and sets with real-life analogies and a comparison table (Walkthrough: unique patient roster).
- **Part 2:** Dictionaries and nested records (Walkthrough: revenue by category with a deliberate `KeyError`).
- **Presentations & Recording:** Week 3 Day 1 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Two concise walkthroughs; most of the session is independent tiered lab work.
- **Supporting Markdown Documents:**
  - `W3_D1_CheatSheet_Lists_Tuples_Sets.md`
  - `W3_D1_CheatSheet_Dicts_and_Nested_Data.md`
  - `W3_D1_Starter.zip`
  - `W3_D1_Activities_Data_Structures.md` (Problem statements: Easy / Medium / Hard + self-study bank)
  - `W3_D1_Solutions_Data_Structures.md` *(Released at end of session)*
  - `W3_D2_PreRead_Files_and_Exceptions.md` *(Bridge to Day 2)*
- **Further Reading:** Lubanovic (2019), *Introducing Python*, Ch. 7–8; Grus (2019), *Data Science from Scratch*, Ch. 2.

### Week 3, Day 2 (Saturday, 9:00 AM + Optional 60-Min Support): File I/O, Error Handling & Report Preparation
By the end of this session, you will be able to:
1. Read and write text, CSV and JSON files using cross-platform `pathlib.Path` and context managers.
2. Protect programs against bad input and missing files using `try`/`except`/`else`/`finally`.
3. Skip and log corrupt records while keeping valid ones, and verify behaviour with `pytest`.
4. Apply the report formatting, file-naming and AI-disclosure requirements to your Part 4 draft.

- **Part 1:** `pathlib.Path`, CSV with `csv.DictReader`/`DictWriter`, and `try`/`except` (Walkthrough: CSV cleaner).
- **Part 2:** JSON input/output and multi-exception handling (Walkthrough: safe JSON loader), then a short **report preparation briefing**: formatting, file names, the AI Usage Disclosure Statement, and drafting the coding and testing section of the reflection.
- **Presentations & Recording:** Week 3 Day 2 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Two concise walkthroughs; independent file-pipeline lab and optional 60-min Saturday clinic.
- **Supporting Markdown Documents:**
  - `W3_D2_CheatSheet_File_IO_CSV_JSON.md`
  - `W3_D2_CheatSheet_Error_Handling.md`
  - `W3_D2_Starter.zip`
  - `W3_D2_Portfolio_Report_and_AI_Disclosure.md`
  - `W3_D2_Activities_Files_and_Errors.md` (Problem statements: Easy / Medium / Hard + self-study bank)
  - `W3_D2_Solutions_Files_and_Errors.md` *(Released at end of session)*
  - `W4_PreRead_SQL_and_SQLite.md` *(Bridge to Week 4)*
- **Further Reading:** Lubanovic (2019), *Introducing Python*, Ch. 8; official `pytest` and `pathlib` documentation.
- **Portfolio Milestone (Week 3):** Connect your **Part 2** prototype to CSV/JSON files with error handling and `pytest`; draft the coding and testing paragraph of **Part 4**.

---

## WEEK 4: SQL & DATABASE-BACKED PYTHON
**Week 4 Introduction:** This week is about databases, so that SQLite can become a real part of your portfolio. Monday is purely SQL, run against ready-made databases. Saturday takes you from a CSV file to a database you design yourself, then connects it to Python. Both sessions start from a finished, working database and work backwards. Instruction is ~30%; the rest is handout-driven practice.

### Week 4, Day 1 (Monday, 5:00 PM): SQL Queries on Working Databases
By the end of this session, you will be able to:
1. Explain how a relational database differs from a flat CSV or Excel sheet (tables, primary keys, foreign keys).
2. Retrieve, filter and sort data using `SELECT`, `WHERE`, `ORDER BY` and `LIMIT`.
3. Summarise data using aggregate functions with `GROUP BY` and `HAVING`.
4. Combine tables using `JOIN` and translate a plain-English question into a query (LO3).

- **Part 1 (Start at the End):** Look at a working `clinic.db` next to its source CSV, then read, filter and sort data with handout query packs.
- **Part 2:** `GROUP BY`, `HAVING` and `JOIN` on `clinic.db` and `retail.db`, with more handout practice.
- **Presentations & Recording:** Week 4 Day 1 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Short guided query walkthroughs in DB Browser for SQLite; the remaining time is independent query practice.
- **Supporting Markdown Documents:**
  - `W4_D1_Setup_DB_Browser_for_SQLite.md`
  - `W4_D1_CheatSheet_SQL_Select_Filter_Sort.md`
  - `W4_D1_CheatSheet_SQL_Aggregate_and_Join.md`
  - `W4_D1_Starter.zip` (sample databases and query handout packs)
  - `W4_D1_Activities_SQL_Queries.md` (Problem statements: Easy / Medium / Hard + self-study bank)
  - `W4_D1_Solutions_SQL_Queries.md` *(Released at end of session)*
  - `W4_D2_PreRead_CSV_to_Database.md` *(Bridge to Day 2)*
- **Further Reading:** Beaulieu (2020), *Learning SQL* (3rd ed.); DeBarros (2022), *Practical SQL* (2nd ed.); Kline, Obe & Hsu (2022), *SQL in a Nutshell* (4th ed.).

### Week 4, Day 2 (Saturday, 9:00 AM + Optional 60-Min Support): From CSV to Database & Python `sqlite3`
By the end of this session, you will be able to:
1. Convert a CSV file into a SQLite table and justify your choice of columns, types and keys.
2. Design two or three linked tables using primary and foreign keys.
3. Perform create, read, update and delete operations from Python using parameterized `sqlite3` queries.
4. Test database code with `pytest` using an in-memory database and integrate it into your portfolio app (LO2, LO3).

- **Part 1 (Start at the End):** Compare a CSV with the finished database built from it, convert it with Python, then design your own tables from a second CSV.
- **Part 2:** Parameterized CRUD functions, SQL-injection awareness, in-memory `pytest` checks, and wiring the database into your Part 2 application.
- **Presentations & Recording:** Week 4 Day 2 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Two focused walkthroughs, then handout-driven practice and an optional 60-min Saturday clinic.
- **Supporting Markdown Documents:**
  - `W4_D2_CheatSheet_CSV_to_SQLite.md`
  - `W4_D2_CheatSheet_Schema_Design_and_Keys.md`
  - `W4_D2_CheatSheet_Python_SQLite_CRUD.md`
  - `W4_D2_Starter.zip`
  - `W4_D2_Activities_CSV_to_Database.md` (Problem statements: Easy / Medium / Hard + self-study bank)
  - `W4_D2_Solutions_CSV_to_Database.md` *(Released at end of session)*
  - `W5_D1_PreRead_Google_Colab_and_Pandas.md` *(Bridge to Week 5)*
- **Further Reading:** Beaulieu (2020), *Learning SQL* (3rd ed.); DeBarros (2022), *Practical SQL* (2nd ed.); official Python `sqlite3` documentation.
- **Portfolio Milestone (Week 4):** Integrate your SQLite database, parameterized CRUD and `pytest` tests into **Part 2 (40%)**.

---

## WEEK 5: DATA ANALYSIS, VISUALISATION & SUBMISSION
**Week 5 Introduction:** In this final week (~30% instruction, 70% independent practice), you move from PyCharm to **Google Colab** to clean, analyse and visualise data, then wrap up with a short NoSQL and ethics overview. The Saturday support hour doubles as a portfolio clinic. Report preparation and the screencast primer were covered in Weeks 2 and 3, so use the portfolio checklist to finish.

### Week 5, Day 1 (Monday, 5:00 PM): Google Colab, NumPy & Pandas Data Cleaning
By the end of this session, you will be able to:
1. Set up and run reproducible analysis workflows in **Google Colab** notebooks.
2. Load tabular data from CSV files and from your SQLite database into Pandas DataFrames.
3. Diagnose data quality issues (missing values, duplicates, inconsistent types, outliers).
4. Build and export a repeatable cleaning pipeline (LO3).

- **Part 1:** Navigating Colab, NumPy vectorised operations, `pd.read_csv()`, `pd.read_sql_query()`, `.info()` and `.describe()`.
- **Part 2:** Filtering with `loc`/`iloc`, handling nulls and duplicates, string and type cleaning, derived columns, and exporting a clean dataset.
- **Presentations & Recording:** Week 5 Day 1 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** Concise Colab starter demo; independent cleaning lab.
- **Supporting Markdown Documents:**
  - `W5_D1_CheatSheet_Colab_and_NumPy.md`
  - `W5_D1_CheatSheet_Pandas_Cleaning.md`
  - `W5_D1_Starter_Colab.zip` (starter notebook and messy sample data)
  - `W5_D1_Activities_Pandas_Cleaning.md` (Problem statements: Easy / Medium / Hard + self-study bank)
  - `W5_D1_Solutions_Pandas_Cleaning.ipynb` *(Released at end of session)*
  - `W5_D2_PreRead_Matplotlib_Seaborn.md` *(Bridge to Day 2)*
- **Further Reading:** McKinney (2022), *Python for Data Analysis* (3rd ed.), data cleaning and loading chapters; Grus (2019), *Data Science from Scratch*.
- **Portfolio Milestone (Week 5, Day 1):** Clean the dataset for **Part 3 (25%)** in Colab.

### Week 5, Day 2 (Saturday, 9:00 AM + Optional 60-Min Portfolio Clinic): NoSQL & Ethics Overview, Visualisation
By the end of this session, you will be able to:
1. Contrast relational (SQL) and document (JSON/NoSQL) data models for different analytical needs (LO3).
2. Identify key ethical and sustainable data-handling practices (GDPR, anonymisation).
3. Choose appropriate chart types and build clear, accessible Matplotlib and Seaborn visualisations in Colab.
4. Write concise, evidence-based commentary on what your charts show (LO3).

- **Part 1:** Short NoSQL and ethics overview. This is mainly a debrief of the guided independent-study reading, and it feeds your Part 4 reflection.
- **Part 2:** Matplotlib and Seaborn fundamentals, distribution and category plots, correlation heatmaps, accessibility and analytical commentary, then independent visualisation practice.
- **Presentations & Recording:** Week 5 Day 2 Slides + `[INSERT SESSION RECORDING LINK]`
- **Tutorials & Walkthroughs:** One short chart-design critique and one visualisation walkthrough; the optional 60-minute extension is an individual portfolio clinic.
- **Supporting Markdown Documents:**
  - `W5_D2_CheatSheet_NoSQL_and_Ethics_Overview.md`
  - `W5_D2_CheatSheet_Matplotlib_Seaborn.md`
  - `W5_D2_Starter_Colab.zip`
  - `W5_D2_Activities_EDA_Visualisation.md` (Problem statements: Easy / Medium / Hard + self-study bank)
  - `W5_D2_Solutions_EDA_Visualisation.ipynb` *(Released at end of session)*
  - `W5_D2_Portfolio_Finalisation_Checklist.md` (Pre-submission verification checklist)
- **Further Reading:** McKinney (2022), *Python for Data Analysis* (3rd ed.), plotting and visualisation chapter; short GDPR and ethical data-handling guide; curated introduction to JSON/NoSQL.
- **Portfolio Milestone (Week 5):** Complete **Part 3 (25%)**, finalise **Part 2** and **Part 4** (reflection and screencast), and submit **Assessment 001**.
