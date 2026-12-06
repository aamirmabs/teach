# Week 4, Day 1 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Monday, 5:00 PM (Purely Online via Zoom)  
**Topic:** SQL Only — `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`, `GROUP BY`, `HAVING` & `JOIN` on Ready-Made Databases  
**Scaffolding Level:** Independent Lab Focus (~30% concise instruction / 70% handout-driven query practice)  
**Tooling:** **DB Browser for SQLite** (free, open source; Windows, macOS, Linux) for queries; **PyCharm** only to open the starter folder and run the optional pre-written self-check tests. No Python database code today.  
**Aligned Outcomes:** IC5, LO3 (*Apply database query techniques to extract, manipulate, and interpret data from relational databases*)  
**AI Boundary Reminder (Category B):** Use AI to explain a SQL error message or a clause you do not understand, not to write the queries for the activity cards.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W4_D1_Setup_DB_Browser_for_SQLite.md`** *(Pre-session, send in Week 3)*
   - *Purpose:* Zero-friction install and first query.
   - *Must Include:* Download links for Windows (installer or zip), macOS (universal build) and Linux (AppImage, Snap or distribution package) from the official DB Browser for SQLite site; steps to open `data/clinic.db`; where the **Execute SQL** tab is and the run shortcut (`Ctrl+Enter` on Windows/Linux; `Cmd+Enter` on macOS where available, otherwise the Run button); how to copy the database before experimenting; a first query `SELECT * FROM patients LIMIT 5;`. **Fallbacks:** PyCharm Professional's database tool (free to students via the JetBrains educational licence; not available in Community) or a Google Colab notebook that runs the same `.sql` text with Python's built-in `sqlite3` (cells supplied). *"Common Drawbacks"* box: opening the wrong file type; forgetting to select the query text before running; editing the only copy of `clinic.db`; a trailing semicolon problem when running several queries at once.
2. **`W4_D1_CheatSheet_SQL_Select_Filter_Sort.md`**
   - *Purpose:* Atomic reference for reading data.
   - *Must Include:*
     - **Real-Life Analogy & Comparison ("ELI-Young-Adult"):** a table is a spreadsheet tab with rules; a query is a precise question to a very literal librarian. Side-by-side table: Excel filter/sort vs SQL `WHERE`/`ORDER BY`.
     - **Progressive Applications (Simple -> Complex):** (1) `SELECT * FROM patients;` -> (2) chosen columns and `AS` aliases -> (3) `WHERE` with `=`, `<>`, `>`, `BETWEEN`, `IN`, `LIKE` -> (4) `AND` / `OR` / `NOT` with brackets, `IS NULL` -> (5) `ORDER BY ... DESC`, `LIMIT`, `DISTINCT`.
     - *"Common Drawbacks"* box: double quotes vs single quotes for text; `= NULL` never matches (use `IS NULL`); `LIKE` wildcards `%` and `_`; missing commas between columns; `SELECT *` habit.
3. **`W4_D1_CheatSheet_SQL_Aggregate_and_Join.md`**
   - *Purpose:* Atomic reference for summarising and combining tables.
   - *Must Include:*
     - **Real-Life Analogy & Comparison:** `GROUP BY` = sorting a pile of receipts into one pile per shop, then totalling each pile; `JOIN` = matching a wristband number to the guest list. Table comparing `WHERE` (filters rows before grouping) vs `HAVING` (filters groups after) and `INNER JOIN` vs `LEFT JOIN`.
     - **Progressive Applications (Simple -> Complex):** (1) `COUNT(*)`, `SUM`, `AVG`, `MIN`, `MAX` -> (2) `GROUP BY` one column -> (3) `HAVING` -> (4) `INNER JOIN` two tables with table aliases -> (5) join three tables, then group the result.
     - *"Common Drawbacks"* box: selecting a column that is neither grouped nor aggregated; using `WHERE` where `HAVING` is needed; a join with no `ON` (every row paired with every row); ambiguous column names; double-counting after a join.
4. **`W4_D1_Starter.zip`** *(De Facto Standard — Exclude `.venv/`)*
   - *Purpose:* Everything needed for query practice in one folder.
   - *Must Include:*
     - `data/clinic.db` with `patients(patient_id PK, name, sex, birth_year, postcode_area)`, `clinicians(clinician_id PK, name, specialty)`, `appointments(appt_id PK, patient_id FK, clinician_id FK, appt_date, wait_minutes, fee, status)`.
     - `data/retail.db` with `customers(customer_id PK, name, city)`, `products(product_id PK, name, category, unit_price)`, `orders(order_id PK, customer_id FK, order_date, channel)`, `order_items(order_id FK, product_id FK, qty)`.
     - `data/source_csv/` holding the CSV files each database was built from, for the Start-at-the-End comparison.
     - `query_packs/` — printable **Question Cards**: Pack A (Read, Filter, Sort; 12 cards) and Pack B (Group and Join; 12 cards), each card showing the plain-English question, the columns expected, and the first three expected rows.
     - `answers/` — one empty `.sql` file per activity (`e1.sql` ... `h3.sql`).
     - `test_sql_answers.py` + `requirements.txt` (`pytest`) — pre-written, read-only self-check: each test runs the matching `answers/*.sql` file against the database and compares the rows. Students do not write Python.
5. **`W4_D1_Activities_SQL_Queries.md`** — 9 tiered problems (**E1–E3**, **M1–M3**, **H1–H3**) + 4 **Self-Study** tasks, cross-referenced to the Question Cards.
6. **`W4_D1_Solutions_SQL_Queries.md`** *(Released at end of Day 1)* — model `.sql` answers with a one-line explanation per clause.
7. **`W4_D2_PreRead_CSV_to_Database.md`** *(Bridge to Day 2)* — 5-minute pre-read: why data from Excel or a CSV usually needs a database (duplicates, links between tables), and what a primary key and foreign key are.

---

## 1. How to Work With the Starter `.zip` & Automated Tests
1. Download and **extract** `W4_D1_Starter.zip` from Moodle.
2. Open `data/clinic.db` in **DB Browser for SQLite** and go to **Execute SQL**. Write each answer there, then **copy it into the matching file in `answers/`**.
3. Optional self-check: open the folder in **PyCharm** (**File -> Open**), click **Install requirements**, then click the **green Play button** on `test_sql_answers.py`. A green tick means your rows match the expected rows.
4. Never edit the original `.db` files. Work on a copy if you want to experiment.

---

## 2. Chronological Lesson Flow (Day 1)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Install DB Browser for SQLite; open `clinic.db`; run `SELECT * FROM patients LIMIT 5;` | 1. Pre-Session Prep |
| **Part 1 — Block 1** | 15 mins | **Start at the End:** compare `source_csv/patients.csv` with `clinic.db` (tables, keys); analogy + comparison table | 2. Core Content |
| **Part 1 — Block 2** | 15 mins | **Walkthrough 8A:** `SELECT` -> `WHERE` -> `ORDER BY` / `LIMIT` live on `clinic.db` + open the Select cheat sheet | 2. Core Content (Walkthrough) + 3. Cheat Sheet |
| **Part 1 — Block 3** | 45 mins | Independent practice: Question Card Pack A + `E1–E3`, `M1` + live Q&A | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | — |
| **Part 2 — Block 4** | 15 mins | **Walkthrough 8B:** `GROUP BY` / `HAVING` on `appointments` + open the Aggregate and Join cheat sheet | 2. Core Content (Walkthrough) + 3. Cheat Sheet |
| **Part 2 — Block 5** | 15 mins | **Walkthrough 8C:** `JOIN` `appointments` to `patients`, then to `clinicians` | 2. Core Content (Walkthrough) |
| **Part 2 — Block 6** | 40 mins | Independent practice: Question Card Pack B + `M2–M3`, `H1–H3` on `retail.db` + live Q&A | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release Solutions + Portfolio Milestone + Bridge to Day 2 | 4. Solutions + 5. Portfolio + 6. Bridge |

Live instruction totals about 60 minutes of a roughly 170-minute session; everything else is practice.

---

## 3. Part 1 & Part 2 Granular Teaching Content

### Start at the End: One Database, Three Tables
Open `patients.csv` beside `clinic.db`. The CSV repeats the clinician's name on every appointment row; the database stores each clinician once and links with an ID. This is the whole reason databases exist.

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

### Walkthrough 8C: Join Tables (Part 2)
```sql
SELECT c.specialty, COUNT(*) AS visits, SUM(a.fee) AS income
FROM appointments AS a
INNER JOIN clinicians AS c ON a.clinician_id = c.clinician_id
GROUP BY c.specialty
ORDER BY income DESC;
```
*Deliberate Bug Exercise:* delete the `ON` line and observe the row explosion.

---

## 4. Expanded Tiered Activities (`W4_D1_Activities_SQL_Queries.md`)

### Easy Tier (Read, Filter, Sort on `clinic.db`)
1. **E1 — Patient Roll (`answers/e1.sql`):** List the name and birth year of every patient, sorted by name.
2. **E2 — Missed Appointments (`answers/e2.sql`):** List all appointments with `status = 'Missed'`, newest first.
3. **E3 — Long Waits (`answers/e3.sql`):** Show the five appointments with the longest `wait_minutes`.

### Medium Tier (Filter Combinations, Aggregates & First Join)
1. **M1 — Postcode Search (`answers/m1.sql`):** Find patients whose `postcode_area` starts with `N` and who were born between 1980 and 1995.
2. **M2 — Average Wait by Clinician (`answers/m2.sql`):** Return each clinician's ID and average wait, highest first.
3. **M3 — Busiest Product Categories (`answers/m3.sql`, `retail.db`):** Return each category with its number of products and its average `unit_price`.

### Hard Tier (Group, Join and Rank)
1. **H1 — Clinic Income by Specialty (`answers/h1.sql`):** Join `appointments` to `clinicians`, count only `'Attended'` visits, and rank specialties by total fee.
2. **H2 — Top Customers (`answers/h2.sql`, `retail.db`):** Join `customers`, `orders`, `order_items` and `products` to find the five customers with the highest total spend (`qty * unit_price`).
3. **H3 — Repeat Missers (`answers/h3.sql`):** List patients with two or more missed appointments, with their names and miss counts (`GROUP BY` + `HAVING` + `JOIN`).

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 — Your Own Questions:** Write five plain-English questions about `retail.db` and answer each with a query. Swap questions with a classmate on the forum.
2. **Self-Study 2 — Translate and Verify:** Take Question Card Pack A's last three cards and answer them again using a different clause order (for example `IN` instead of `OR`).
3. **Self-Study 3 — Spot the Bug:** Fix three broken queries supplied in `query_packs/broken_queries.sql` (missing `GROUP BY`, `WHERE` used instead of `HAVING`, join with no `ON`).
4. **Self-Study 4 — Sketch the Schema:** Draw boxes and arrows for the three `clinic.db` tables, marking primary keys and foreign keys.

---

## 6. Portfolio Milestone & Bridge to Day 2
- **Portfolio Milestone:** Decide which three analytical questions your **Assessment 001** database must be able to answer. These become your analytical SQL for **Part 2 (40%)**.
- **Bridge to Day 2 (Saturday, 9:00 AM):** Read `W4_D2_PreRead_CSV_to_Database.md` (5 mins). Bring one CSV or Excel file with real-feeling data (or use the supplied one) for your own database.
