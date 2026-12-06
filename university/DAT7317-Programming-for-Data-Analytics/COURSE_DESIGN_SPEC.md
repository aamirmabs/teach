# DAT7417 (FDL) — Comprehensive Course Design & Reuse Specification

**Document Purpose:** Self-contained master design artefact for developing **DAT7417: Programming for Data Analytics** (Flexible and Distributed Learning / FDL, purely online, 5-week delivery). Captures the validated module specification, full context of legacy **DAT7307** modules (**Module A: ID 37488** and **Module B: ID 36475**), pedagogical constraints, finalized 5-week curriculum blueprint, and aligned 100% Portfolio assessment architecture.

---

## 1. Validated Module Specification Summary (DAT7417, 2025–26)

- **Module Code & Title:** DAT7417 — Programming for Data Analytics (Validated 2025–26)
- **Level & Credits:** HE7 (Postgraduate / Level 7), 20 Credits (10 ECTS)
- **Marking Scheme & Pass Mark:** Numeric (0–100), Pass Mark 50%
- **Delivery Mode:** Flexible and Distributed Learning (FDL) — purely online (45 scheduled online hours + 155 independent hours; 200 hours total).
- **Operational Delivery Window:** **5-week intensive block** (2 teaching days/week, each split into Before Break and After Break).
- **Target Audience:** Postgraduate data analytics students with little or no prior programming experience.

### Indicative Content (IC1–IC5)
1. **IC1 — Foundations of Program Design:** Problem decomposition, pseudocode, flowcharts, structured design.
2. **IC2 — Core Programming Concepts:** Sequence, selection and iteration, data types and data structures, functions and modular development.
3. **IC3 — Reliable and Professional Software Practice:** File handling, testing and debugging techniques, version control and code documentation.
4. **IC4 — Data-Focused Programming and Visualisation:** Working with files and datasets, introductory data visualisation, integrating programming logic with analytical tasks.
5. **IC5 — Databases and Data-Driven Solutions:** Relational and document database principles, SQL and NoSQL queries, combining database operations with programming logic, ethical and sustainable data handling.

> **Pedagogical Rule:** Indicative content does not require 100% live classroom coverage. Core topics (design, Python fundamentals, functions/data structures, `pytest` testing, Pandas/Seaborn EDA, SQLite + Python) are taught directly; secondary topics (NoSQL/document databases, Git version control, ethical/sustainable data handling) are delegated to guided independent study across the 155 FDL independent hours.

### Learning Outcomes (LO1–LO3)
- **LO1:** Formulate and justify design specifications using appropriate programming methodologies to address complex computational and analytical problems.
- **LO2:** Demonstrate a comprehensive and systematic understanding of programming and testing techniques through the design, implementation, and evaluation of software solutions using a high-level programming language.
- **LO3:** Apply programming and database query techniques to extract, manipulate, and interpret data from relational and document databases, critically evaluating insights derived from these processes.

### Summative Assessment (Assessment 001)
- **Type:** Portfolio (Coursework) — **100% Weighting**, assessing **LO1, LO2, and LO3**.

---

## 2. Context of Legacy Source Modules (for Reuse)

### Module A — DAT7307 (Course ID 37488)
- **Strengths to Reuse:** Week 1 code-free onboarding (analogies, execution sheets, flowcharts, pseudocode templates); Weeks 2–3 procedural Python & walkthroughs; Week 4 functions, data structures, NumPy, and **`pytest` unit test suites** (`test_temperature_converter.py`, `test_inventory.py`); Week 5 Pandas/Google Colab notebooks (`students.csv`); hidden Week 7 SQL (SQLite + Python CRUD); hidden Week 13 Seaborn; **Category B Generative AI** policy.
- **Pitfalls to Avoid:** Conflicting dates, 2024–25 rollover artefacts, flat Moodle layout.

### Module B — DAT7307 (Course ID 36475, Occ A)
- **Strengths to Reuse:** Clean Moodle collapsible subsections (Learning Outcomes, Presentations, Tutorials, Activities, Resources, Further Reading); 4 numbered measurable session Learning Outcomes; health & business domain scenarios; PEP 8 & input validation tasks; consolidated Portfolio + **MP4 screencast** + Python/SQLite `.zip` deliverable + file-naming/formatting standards.
- **Pitfalls to Avoid:** Steep Week 1 cognitive load; 10 separate dropboxes per session; Moodle quizzes (explicitly dropped for DAT7417 in favour of student-facing Markdown `.md` activity sheets).

---

## 3. Proposed 100% Portfolio Assessment Architecture (Assessment 001)

| Portfolio Component | Weight | Aligned LOs | Core Deliverables |
| --- | --- | --- | --- |
| **Part 1: Design Specification** | 15% | LO1 | Flowchart/pseudocode + 250–300 word justification of design choices. |
| **Part 2: Python App, SQLite DB & Tests** | 40% | LO2, LO3 | Modular, PEP 8-compliant Python app connected to SQLite (CRUD + analytical SQL) + `pytest` unit test suite. |
| **Part 3: Data Analysis & Visualisation** | 25% | LO3 | Google Colab notebook performing data cleaning, Pandas/NumPy EDA, and 4–6 Matplotlib/Seaborn visualisations. |
| **Part 4: Reflective Commentary & Screencast** | 20% | LO1–LO3 | ~1,000-word reflection (coding/testing, SQL vs. NoSQL, ethics/sustainability, Category B AI disclosure) + 3–5 min MP4 screencast. |
