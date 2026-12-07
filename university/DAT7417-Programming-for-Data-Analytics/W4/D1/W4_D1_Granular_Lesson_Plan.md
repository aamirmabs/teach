# Week 4, Day 1 - Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Monday, 5:00 PM (Purely Online via Zoom)  
**Topic:** SQL Only - `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`, `GROUP BY`, `HAVING`, One Simple `INNER JOIN`, CSV Import & Keys  
**Scaffolding Level:** Independent Lab Focus (~30% concise instruction / 70% handout-driven query practice)  
**Tooling:** **DB Browser for SQLite** (free, open source; Windows, macOS, Linux) for everything live. **PyCharm** is used only to open the starter folder and run the optional self-check tests. No Python database code in the live session.  
**Aligned Outcomes:** IC5, LO3 (*Apply database query techniques to extract, manipulate, and interpret data from relational databases*)  
**AI Boundary Reminder (Category B):** Use AI to explain a SQL error message or a clause you do not understand, not to write the queries for the activity cards.  
**Scope Note:** Anything marked **Self-Study** below is still part of the syllabus. It is not taught live; students learn it from the supplied pack.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W4_D1_Setup_DB_Browser_for_SQLite.md`** *(Pre-session, send in Week 3)*
   - *Purpose:* Zero-friction install and first query.
   - *Must Include:* Download links for Windows, macOS and Linux from the official DB Browser for SQLite site; steps to open `data/clinic.db`; where the **Execute SQL** tab is and how to run a query; how to copy the database before experimenting; a first query `SELECT * FROM patients LIMIT 5;`. **Fallback:** a Google Colab notebook that runs the same SQL text with Python's built-in `sqlite3` (cells supplied). *Common Drawbacks* box: opening the wrong file type; forgetting to select the query text before running; editing the only copy of `clinic.db`.
2. **`W4_D1_CheatSheet_SQL_Select_Filter_Sort.md`**
   - *Must Include:* **Analogy:** a table is a spreadsheet tab with rules; a query is a precise question to a very literal librarian. Table: Excel filter/sort vs SQL `WHERE`/`ORDER BY`. **Progressive Applications (Simple -> Complex):** (1) `SELECT * FROM patients;` -> (2) chosen columns and `AS` aliases -> (3) `WHERE` with `=`, `>`, `BETWEEN`, `IN`, `LIKE` -> (4) `AND` / `OR` / `NOT`, `IS NULL` -> (5) `ORDER BY ... DESC`, `LIMIT`, `DISTINCT`. *Common Drawbacks* box: double vs single quotes; `= NULL` never matches; `LIKE` wildcards; missing commas.
3. **`W4_D1_CheatSheet_SQL_Aggregate_and_Join.md`**
   - *Must Include:* **Analogy:** `GROUP BY` = one pile of receipts per shop, then totalled; `JOIN` = matching a wristband number to the guest list. Table: `WHERE` (filters rows) vs `HAVING` (filters groups). **Progressive Applications:** (1) `COUNT(*)`, `SUM`, `AVG`, `MIN`, `MAX` -> (2) `GROUP BY` -> (3) `HAVING` -> (4) one `INNER JOIN` between two tables with aliases. A note points to the self-study pack for other joins. *Common Drawbacks* box: a column neither grouped nor aggregated; `WHERE` where `HAVING` is needed; a join with no `ON`.
4. **`W4_D1_CheatSheet_CSV_Import_and_Keys.md`**
   - *Purpose:* Straightforward CSV-to-table and the key ideas behind it.
   - *Must Include:* **Analogy:** moving house; the CSV is every box in one pile, the database is labelled rooms with an inventory. DB Browser steps: **File -> Import -> Table from CSV file**, tick *Column names in first line*, check the detected types, then **Write Changes**. Excel route: save as CSV (UTF-8) first. **Keys in 10 minutes:** a primary key identifies one row (like a student ID); a foreign key points to another table's primary key (like a clinician ID on an appointment); a worked example of splitting a repeated clinician name into its own table. *Common Drawbacks* box: everything arrives as text; empty cells are not always `NULL`; importing twice makes duplicates; using a name as a key.
5. **`W4_D1_Starter.zip`** *(De Facto Standard - Exclude `.venv/`)*
   - *Must Include:* `data/clinic.db` with `patients`, `clinicians`, `appointments`; `data/retail.db` with `customers`, `products`, `orders`, `order_items`; `data/source_csv/` (the CSV each database was built from, plus `library_loans.csv` for the import task); `query_packs/` with Question Cards Pack A (Read, Filter, Sort; 12 cards) and Pack B (Group and Join; 12 cards), each with the question, expected columns and first three expected rows; `answers/` with one empty `.sql` file per activity; optional `test_sql_answers.py` + `requirements.txt` (`pytest`) that runs each answer file against the database. Students do not write Python.
6. **`W4_D1_Activities_SQL_Queries.md`** - 9 tiered problems (**E1–E3**, **M1–M3**, **H1–H3**) + 4 **Self-Study** tasks.
7. **`W4_D1_Solutions_SQL_Queries.md`** *(Released at end of Day 1)* - model `.sql` answers with a one-line explanation per clause.
8. **Self-Study Support Packs** *(not taught live; part of the syllabus)*:
   - **`W4_D1_SelfStudy_More_Joins.md`** - `LEFT JOIN`, joining three tables, and join-then-group, each with analogy, worked example, 6 practice cards and answers.
   - **`W4_D1_SelfStudy_Constraints_and_Types.md`** - `NOT NULL`, `UNIQUE`, `CHECK`, data types, `CREATE TABLE`, and `PRAGMA foreign_keys = ON`, with try-it-yourself steps in DB Browser and a short quiz-style checklist.
   - **`W4_SelfStudy_Python_and_SQLite_Pack.md`** + **`W4_SelfStudy_Python_SQLite_Starter.zip`** *(optional extension)* - connect, `?` placeholders, insert/read/update/delete, why f-strings in SQL are dangerous (two-line demo), and three in-memory `pytest` examples. PyCharm only; stubs and tests included.
9. **`W4_D2_PreRead_Google_Colab_and_Pandas.md`** *(Bridge to Day 2)* - 5-minute pre-read: what Google Colab is (a notebook in the browser), how to open it with your Google account, and what a Pandas DataFrame looks like (an Excel sheet you can program).

---

## 1. How to Work With the Starter `.zip`
1. Download and **extract** `W4_D1_Starter.zip` from Moodle.
2. Open `data/clinic.db` in **DB Browser for SQLite** and go to **Execute SQL**. Write each answer there, then **copy it into the matching file in `answers/`**.
3. Optional self-check: open the folder in **PyCharm** (**File -> Open**), click **Install requirements**, then click the **green Play button** on `test_sql_answers.py`.
4. Never edit the original `.db` files. Work on a copy to experiment.

---

## 2. Chronological Lesson Flow (Day 1)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Install DB Browser; open `clinic.db`; run `SELECT * FROM patients LIMIT 5;` | 1. Pre-Session Prep |
| **Part 1 - Block 1** | 15 mins | **Start at the End:** `patients.csv` beside `clinic.db`; tables, primary and foreign keys in plain terms | 2. Core Content + 3. Cheat Sheet |
| **Part 1 - Block 2** | 15 mins | **Walkthrough 8A:** `SELECT` -> `WHERE` -> `ORDER BY` / `LIMIT` | 2. Core Content (Walkthrough) |
| **Part 1 - Block 3** | 45 mins | Independent practice: Question Card Pack A + `E1–E3`, `M1` + live Q&A | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | - |
| **Part 2 - Block 4** | 12 mins | **Walkthrough 8B:** `GROUP BY` / `HAVING` | 2. Core Content (Walkthrough) |
| **Part 2 - Block 5** | 12 mins | **Walkthrough 8C:** one `INNER JOIN` | 2. Core Content (Walkthrough) |
| **Part 2 - Block 6** | 12 mins | **Walkthrough 8D:** import a CSV into a table with the wizard | 2. Core Content (Walkthrough) |
| **Part 2 - Block 7** | 40 mins | Independent practice: Question Card Pack B + `M2–M3`, `H1–H3` + live Q&A | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release Solutions + Self-Study packs + Portfolio Milestone + Bridge to Day 2 | 4. Solutions + 5. Portfolio + 6. Bridge |

Live instruction totals about 65 minutes of a roughly 185-minute session.

---

## 3. Part 1 & Part 2 Granular Teaching Content

### Start at the End: One Database, Three Tables
Open `patients.csv` beside `clinic.db`. The CSV repeats the clinician's name on every appointment row; the database stores each clinician once and links with an ID.

| Format | Real-Life Analogy | Strength | Weakness |
| --- | --- | --- | --- |
| CSV / Excel sheet | One big shared spreadsheet | Easy to open and share | Repeats data; no rules; hard to link |
| SQLite database | A set of linked tabs with rules | No repeats; fast questions; one file | Needs SQL to ask questions |

### Walkthrough 8A: Read, Filter, Sort (Part 1)
```sql
SELECT name, birth_year
FROM patients
WHERE postcode_area = 'N7' AND sex = 'F'
ORDER BY birth_year DESC
LIMIT 5;
```
*Deliberate Bug Exercise:* change `'N7'` to `"N7"` or `= NULL` and discuss the result; fix both.

### Walkthrough 8B: Group and Summarise (Part 2)
```sql
SELECT status, COUNT(*) AS appointments, ROUND(AVG(wait_minutes), 1) AS avg_wait
FROM appointments
GROUP BY status
HAVING COUNT(*) > 10
ORDER BY avg_wait DESC;
```

### Walkthrough 8C: One Simple Join (Part 2)
```sql
SELECT c.specialty, COUNT(*) AS visits, SUM(a.fee) AS income
FROM appointments AS a
INNER JOIN clinicians AS c ON a.clinician_id = c.clinician_id
GROUP BY c.specialty
ORDER BY income DESC;
```
*Deliberate Bug Exercise:* delete the `ON` line and observe the row explosion.

### Walkthrough 8D: CSV to Table (Part 2)
Steps shown live in DB Browser: **File -> Import -> Table from CSV file** with `library_loans.csv`; tick *Column names in first line*; check each column type; import; run `SELECT * FROM library_loans LIMIT 5;`; then find the repeated values that would be better in a second table.

---

## 4. Expanded Tiered Activities (`W4_D1_Activities_SQL_Queries.md`)

### Easy Tier (Read, Filter, Sort on `clinic.db`)
1. **E1 - Patient Roll (`answers/e1.sql`):** List the name and birth year of every patient, sorted by name.
2. **E2 - Missed Appointments (`answers/e2.sql`):** List all appointments with `status = 'Missed'`, newest first.
3. **E3 - Long Waits (`answers/e3.sql`):** Show the five appointments with the longest `wait_minutes`.

### Medium Tier (Filter Combinations & Aggregates)
1. **M1 - Postcode Search (`answers/m1.sql`):** Find patients whose `postcode_area` starts with `N` and who were born between 1980 and 1995.
2. **M2 - Average Wait by Clinician (`answers/m2.sql`):** Return each clinician's ID and average wait, highest first.
3. **M3 - Product Categories (`answers/m3.sql`, `retail.db`):** Return each category with its number of products and average `unit_price`.

### Hard Tier (Join, Rank and Import)
1. **H1 - Clinic Income by Specialty (`answers/h1.sql`):** Join `appointments` to `clinicians`, count only `'Attended'` visits, and rank specialties by total fee.
2. **H2 - Import Your Own CSV:** Import `library_loans.csv` (or a CSV from your own portfolio idea) with the wizard, check the column types, sketch which columns would become keys, and write three queries about it.
3. **H3 - Repeat Missers (`answers/h3.sql`):** List patients with two or more missed appointments, with names and miss counts (one join + `GROUP BY` + `HAVING`).

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 - Your Own Questions:** Write five plain-English questions about `retail.db` and answer each with a query. Swap questions with a classmate on the forum.
2. **Self-Study 2 - Spot the Bug:** Fix three broken queries in `query_packs/broken_queries.sql` (missing `GROUP BY`, `WHERE` instead of `HAVING`, join with no `ON`).
3. **Self-Study 3 - More Joins:** Work through `W4_D1_SelfStudy_More_Joins.md`.
4. **Self-Study 4 - Constraints and Types:** Work through `W4_D1_SelfStudy_Constraints_and_Types.md`.

---

## 6. Portfolio Milestone & Bridge to Day 2
- **Portfolio Milestone:** Choose a CSV for the **SQL Database** component of **Assessment 001 Part 2**, import it, and write down five analytical questions it should answer.
- **Bridge to Day 2 (Saturday, 9:00 AM):** Read `W4_D2_PreRead_Google_Colab_and_Pandas.md` (5 mins) and sign in to Google Colab once to check you can create a notebook. Keep your `.db` file handy.
