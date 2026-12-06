# Week 4, Day 1 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Monday, 5:00 PM (Purely Online via Zoom)  
**Topic:** Relational Databases, SQL (`SELECT`, `WHERE`, `GROUP BY`, `JOIN`) & Python `sqlite3` CRUD  
**Pedagogical Pattern:** **Start at the End -> Work Backwards -> Build From Scratch** (inspect working DB & CSV-to-DB conversion -> query pre-populated sample DBs -> create tables & write parameterized CRUD)  
**Scaffolding Level:** Independent Lab Focus (~30% concise instruction / 70% independent coding & `pytest` verification)  
**Tooling:** **PyCharm** (exclusively)  
**Aligned Outcomes:** IC3, IC4, LO2, LO3 (*Database integration, SQL querying, and modular Python applications*)  
**AI Boundary Reminder (Category B):** Use AI to explain SQL syntax errors or `OperationalError`, not to write your SQL queries or CRUD modules.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W4_D1_CheatSheet_SQL_Queries.md`**
   - *Purpose:* Atomic reference for reading and aggregating relational data.
   - *Must Include:*
     - **ELI-Young-Adult Analogy & Comparison Table:** Flat CSV/Excel sheet (one giant cluttered tab where customer names repeat on every row) vs. **Relational Database** (linked workbook tabs connected by Primary Key / Foreign Key IDs).
     - **Progressive SQL Query Applications (Simple -> Complex):** (1) `SELECT name, bp FROM patients;`; (2) `WHERE bp >= 140 ORDER BY bp DESC LIMIT 5;`; (3) `SELECT dept, COUNT(*), AVG(bp) FROM patients GROUP BY dept HAVING COUNT(*) > 2;`; (4) `INNER JOIN` linking `orders` and `customers` on `customer_id`.
     - *"Common Drawbacks"* box: forgetting `WHERE` in `UPDATE`/`DELETE`; confusing `WHERE` (filters rows before grouping) with `HAVING` (filters groups after `GROUP BY`); single quotes `'text'` vs double quotes.
2. **`W4_D1_CheatSheet_Python_SQLite.md`**
   - *Purpose:* Atomic reference for connecting Python to SQLite safely using `sqlite3` and `pathlib.Path`.
   - *Must Include:*
     - **Progressive `sqlite3` Applications (Simple -> Complex):** (1) `with sqlite3.connect(db_path) as conn:` + `fetchall()`; (2) Parameterized query `cursor.execute("SELECT * FROM patients WHERE id = ?", (pid,))`; (3) `CREATE TABLE IF NOT EXISTS` + `INSERT` + `conn.commit()`; (4) Converting a flat `.csv` file into a SQLite table using `csv.DictReader` + `executemany()`.
     - *"Common Drawbacks"* box: SQL injection from f-strings in SQL (always use `?` placeholders); forgetting the trailing comma in a 1-element tuple `(pid,)`; forgetting `conn.commit()`.
3. **`W4_D1_Starter.zip`** *(De Facto Standard — Exclude `.venv/`)*
   - *Purpose:* Downloadable starter project with `requirements.txt` (`pytest`), **pre-populated sample databases** (`data/clinic.db`, `data/retail.db`) plus their source CSVs (`data/clinic_raw.csv`) so students start at the end and work backwards, `# TODO` stubs, and `test_*.py` suites.
4. **`W4_D1_Activities_SQL_SQLite.md`** — 9 tiered problems (**E1–E3**, **M1–M3**, **H1–H3**) + 4 **Self-Study** tasks.
5. **`W4_D1_Solutions_SQL_SQLite.md`** *(Released at end of Day 1)* — PEP 8 solutions passing all `pytest` checks.
6. **`W4_D2_PreRead_Google_Colab_and_Pandas.md`** *(Bridge to Day 2)* — 5-minute pre-read on opening **Google Colab** and loading a table into a Pandas DataFrame.

---

## 1. How to Work With the Starter `.zip` & Automated Tests
1. Download and **extract** `W4_D1_Starter.zip` from Moodle.
2. Open the extracted folder in **PyCharm** (**File -> Open**).
3. Click the **"Install requirements"** banner so PyCharm installs `pytest` into your local project `.venv`.
4. Implement `# TODO` SQL/Python functions (using `pathlib.Path` to locate `data/clinic.db` and `data/retail.db`) and click the **green Play button** on each `test_*.py` file.

---

## 2. Chronological Lesson Flow (Day 1)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Read `W4_PreRead_SQL_and_SQLite.md`; unzip & open `W4_D1_Starter.zip` in PyCharm | 1. Pre-Session Prep |
| **Part 1 — Block 1** | 25 mins | **Start at the End:** Compare `clinic_raw.csv` vs working `clinic.db` + Concise **Walkthrough 7A** (CSV-to-SQLite + `SELECT`/`WHERE`/`GROUP BY`/`JOIN`) | 2. Core Content + 3. Cheat Sheet |
| **Part 1 — Block 2** | 45 mins | Independent Lab Sprint 1: Querying pre-populated `clinic.db` & `retail.db` (`E1–E3`, `M1`) | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | — |
| **Part 2 — Block 3** | 20 mins | **Work Backwards to Building:** `CREATE TABLE` & Parameterized Python `sqlite3` CRUD + **Walkthrough 7B** (deliberate missing-`commit()` fix) | 2. Core Content + 3. Cheat Sheet |
| **Part 2 — Block 4** | 55 mins | Independent Lab Sprint 2: Creating tables, inserting/updating records & `pytest` verification (`M2–M3`, `H1–H3`) | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release Solutions + Portfolio Milestone (SQLite in Part 2) + Bridge to Day 2 (Google Colab & Pandas) | 4. Solutions + 5. Portfolio + 6. Bridge |

---

## 3. Part 1 & Part 2 Granular Teaching Content

### Walkthrough 7A: Querying Working `clinic.db` (Part 1)
```python
import sqlite3
from pathlib import Path

def high_bp_by_dept(db_path):
    """Return list of (dept, count) for patients with systolic BP >= 140."""
    query = """
        SELECT dept, COUNT(*)
        FROM patients
        WHERE systolic_bp >= 140
        GROUP BY dept
        ORDER BY COUNT(*) DESC
    """
    with sqlite3.connect(Path(db_path)) as conn:
        return conn.execute(query).fetchall()
```

### Walkthrough 7B: Parameterized Table Creation & Insert (Part 2)
```python
def add_patient(db_path, name, dept, systolic_bp):
    """Insert a patient safely using ? placeholders."""
    with sqlite3.connect(Path(db_path)) as conn:
        conn.execute(
            "INSERT INTO patients (name, dept, systolic_bp) VALUES (?, ?, ?)",
            (name, dept, systolic_bp),
        )
        conn.commit()
```

---

## 4. Expanded Tiered Activities (`W4_D1_Activities_SQL_SQLite.md`)

### Easy Tier (Querying Existing Sample Databases)
1. **E1 — Filter High-Value Orders (`query_orders.py`):** Query `retail.db` for orders `> £100` sorted highest-first.
2. **E2 — Count Patients by Department (`dept_counts.py`):** Use `GROUP BY` on `clinic.db` to return `(dept, patient_count)`.
3. **E3 — Safe Lookup by ID (`find_customer.py`):** Write a parameterized `SELECT` returning a customer row by `customer_id` (or `None`).

### Medium Tier (`JOIN` Queries & CSV-to-SQLite Conversion)
1. **M1 — Customer Revenue Join (`customer_totals.py`):** `INNER JOIN` `customers` and `orders` in `retail.db` to return total spend per customer name.
2. **M2 — CSV to SQLite Loader (`csv_to_db.py`):** Create a `products` table and load `data/products.csv` into a fresh SQLite database using `executemany()`.
3. **M3 — Safe Update & Delete (`manage_stock.py`):** Update a product's stock level by `product_id` and delete discontinued items safely using `?` placeholders.

### Hard Tier (Full Schema Design, CRUD & `pytest`)
1. **H1 — Build `clinic_v2.db` From Scratch (`build_clinic_db.py`):** Create linked `doctors` and `appointments` tables with Primary/Foreign Keys, insert sample rows, and query appointments per doctor.
2. **H2 — Fraud Flagging SQL + Python (`fraud_db.py`):** Query `retail.db` for international transactions `> £1000` OR any transaction `> £5000`, and log flagged IDs into a `flagged_audit` table.
3. **H3 — In-Memory `pytest` DB Suite (`test_crud.py`):** Write a `pytest` suite using `sqlite3.connect(":memory:")` to verify `CREATE`, `INSERT`, `SELECT`, and `DELETE` without touching disk files.

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 — `HAVING` Filter:** Find departments in `clinic.db` whose average systolic BP exceeds `135`.
2. **Self-Study 2 — Top 3 Products:** Return the top 3 best-selling products from `retail.db` using `JOIN`, `SUM`, `ORDER BY`, and `LIMIT 3`.
3. **Self-Study 3 — Export SQL Query to CSV:** Run a `SELECT` query and write the results directly to `report.csv`.
4. **Self-Study 4 — SQL Injection Fix:** Refactor a vulnerable f-string SQL query into safe `?` parameterized placeholders.

---

## 6. Portfolio Milestone & Bridge to Day 2
- **Portfolio Milestone:** Connect your **Assessment 001 (Part 2, 40%)** PyCharm app to a SQLite database with parameterized CRUD and passing `pytest` tests.
- **Bridge to Day 2 (Saturday, 9:00 AM):** Read `W4_D2_PreRead_Google_Colab_and_Pandas.md` (5 mins) as we switch to **Google Colab** for NumPy & Pandas Data Cleaning.
