# Week 4, Day 2 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Saturday, 9:00 AM (+ Optional 60-Minute Individualised Support)  
**Topic:** From CSV / Excel to a Database — Schema Design, Keys & Constraints, Parameterized Python `sqlite3` CRUD, In-Memory `pytest` & Portfolio Integration  
**Scaffolding Level:** Independent Lab Focus (~30% concise instruction / 70% handout-driven practice)  
**Tooling:** **PyCharm** (exclusively); DB Browser for SQLite to inspect the result  
**Aligned Outcomes:** IC3, IC5, LO2, LO3 (*Combining database operations with programming logic*)  
**AI Boundary Reminder (Category B):** Use AI to explain an `sqlite3` error, not to generate your table design or CRUD functions.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W4_D2_CheatSheet_CSV_to_SQLite.md`**
   - *Purpose:* Atomic reference for turning a CSV or Excel sheet into SQLite tables.
   - *Must Include:*
     - **Real-Life Analogy & Comparison ("ELI-Young-Adult"):** moving house. The CSV is every box in one pile; the database is labelled rooms with an inventory. Side-by-side table: CSV vs Excel vs SQLite.
     - **Excel route:** save the sheet as CSV (UTF-8) first; then the same steps apply.
     - **Progressive Applications (Simple -> Complex):** (1) Import with DB Browser's CSV import to see the result -> (2) Python: read rows with `csv.DictReader` -> (3) `CREATE TABLE IF NOT EXISTS` and `executemany` with `?` -> (4) cast and validate types, skip bad rows and report them -> (5) split one wide CSV into two linked tables.
     - *"Common Drawbacks"* box: everything arrives as text; empty strings are not `NULL`; running the script twice duplicates rows; forgetting `commit`; wrong path when the script is run from another folder.
2. **`W4_D2_CheatSheet_Schema_Design_and_Keys.md`**
   - *Purpose:* Atomic reference for deciding what goes in which table.
   - *Must Include:* Analogy (a customer's address belongs in the customer card, not on every receipt); primary key, foreign key, `NOT NULL`, `UNIQUE`, `CHECK`; one-to-many sketch; a three-question test for splitting a table (is anything repeated? does a value describe something other than the row's subject? can I change it in one place?); `PRAGMA foreign_keys = ON` must be set on every connection. *"Common Drawbacks"* box: using a name as a key; storing several values in one cell; forgetting the foreign key pragma, so bad links are silently accepted.
3. **`W4_D2_CheatSheet_Python_SQLite_CRUD.md`**
   - *Purpose:* Atomic reference for create, read, update and delete from Python.
   - *Must Include:* the connect -> execute -> commit -> close pattern with `with sqlite3.connect(path) as conn` (commits on success but does not close the connection, so close it explicitly); `?` placeholders; `fetchone` / `fetchall`; `row_factory = sqlite3.Row`; a side-by-side of an unsafe f-string query vs a parameterized query with a two-line injection demonstration; `:memory:` for tests. **Progressive Applications:** insert one row -> read with a filter -> update by key -> delete by key -> wrap each in a function with a docstring. *"Common Drawbacks"* box: f-strings in SQL; forgetting that a single parameter needs a tuple `(value,)`; leaving connections open; testing against the real `.db` file.
4. **`W4_D2_Starter.zip`** *(De Facto Standard — Exclude `.venv/`)*
   - *Must Include:* `requirements.txt` (`pytest`); `data/` with `clinic_flat.csv` (one wide table) and `products_messy.csv` (some bad rows); `reference/finished_clinic.db` (the end state, for Start at the End); `csv_to_db.py` and `db_utils.py` with `# TODO` stubs; `test_csv_to_db.py` and `test_db_utils.py` using in-memory databases.
5. **`W4_D2_Activities_CSV_to_Database.md`** — 9 tiered problems (**E1–E3**, **M1–M3**, **H1–H3**) + 4 **Self-Study** tasks.
6. **`W4_D2_Solutions_CSV_to_Database.md`** *(Released at end of Day 2)*
7. **`W5_D1_PreRead_Google_Colab_and_Pandas.md`** *(Bridge to Week 5)* — 5-minute pre-read: what Google Colab is (a notebook in the browser), how to open it with your Google account, and what a Pandas DataFrame looks like (an Excel sheet you can program).

---

## 1. How to Work With the Starter `.zip` & Automated Tests
1. Download and **extract** `W4_D2_Starter.zip` from Moodle.
2. Open the folder in **PyCharm** (**File -> Open**) and click **Install requirements**.
3. Open `reference/finished_clinic.db` in DB Browser for SQLite to see the target.
4. Implement the `# TODO` functions, then click the **green Play button** on each `test_*.py` file. Tests use `sqlite3.connect(":memory:")`, so your real database is never touched.

---

## 2. Chronological Lesson Flow (Day 2)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Read `W4_D2_PreRead_CSV_to_Database.md`; unzip and open `W4_D2_Starter.zip` in PyCharm | 1. Pre-Session Prep |
| **Part 1 — Block 1** | 15 mins | **Start at the End:** `clinic_flat.csv` beside `finished_clinic.db`; schema design and keys (analogy + comparison) | 2. Core Content + 3. Cheat Sheet |
| **Part 1 — Block 2** | 20 mins | **Walkthrough 9A:** convert the CSV into the database with the supplied helper functions; run it twice to see the duplicate trap | 2. Core Content (Walkthrough) |
| **Part 1 — Block 3** | 40 mins | Independent practice: `E1–E3`, `M1`, `M2` (own CSV to tables) + live Q&A | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | — |
| **Part 2 — Block 4** | 20 mins | **Walkthrough 9B:** parameterized insert, read, update, delete, plus the SQL injection demo | 2. Core Content (Walkthrough) + 3. Cheat Sheet |
| **Part 2 — Block 5** | 45 mins | Independent practice: `M3`, `H1–H3` including in-memory `pytest` + live Q&A | 4. Tiered Activities |
| **Part 2 — Block 6** | 10 mins | Portfolio check: where your database and CRUD module fit in your Part 2 app | 5. Take-Home / Portfolio |
| **Wrap-Up** | 10 mins | Release Solutions + Portfolio Milestone + Bridge to Week 5 | 4. Solutions + 5. Portfolio + 6. Bridge |
| **Extended Support** | +60 mins | Optional clinic (schema design, `sqlite3` errors, portfolio integration) | Extended Support |

---

## 3. Part 1 & Part 2 Granular Teaching Content

### Comparison: Where Should the Data Live?

| Option | Real-Life Analogy | Best For | Watch Out For |
| --- | --- | --- | --- |
| Excel / CSV | Shared notebook | Quick looks, small data | Repeats, typos, no rules |
| SQLite database | Filing cabinet with labelled drawers | Linked, rule-checked data in one file | Needs a design step |
| JSON file | Packing list | Nested settings and documents | Awkward for summaries |

### Walkthrough 9A: CSV to Table (Part 1)
```python
import csv
import sqlite3
from pathlib import Path

def load_products(csv_path, db_path):
    """Create the products table and load valid rows; return (loaded, skipped)."""
    conn = sqlite3.connect(db_path)
    conn.execute("""CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        unit_price REAL NOT NULL CHECK (unit_price >= 0))""")
    loaded, skipped = 0, 0
    with Path(csv_path).open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            try:
                conn.execute("INSERT OR REPLACE INTO products VALUES (?, ?, ?, ?)",
                             (int(row["product_id"]), row["name"].strip(),
                              row["category"].strip().title(), float(row["unit_price"])))
                loaded += 1
            except (ValueError, KeyError, sqlite3.IntegrityError):
                skipped += 1
    conn.commit()
    conn.close()
    return loaded, skipped
```
*Deliberate Bug Exercise:* change `INSERT OR REPLACE` to plain `INSERT` and run twice to meet `IntegrityError`; explain why re-runs must be safe.

### Walkthrough 9B: Parameterized CRUD (Part 2)
```python
import sqlite3

def add_product(conn, name, category, unit_price):
    cur = conn.execute("INSERT INTO products (name, category, unit_price) VALUES (?, ?, ?)",
                       (name, category, unit_price))
    conn.commit()
    return cur.lastrowid

def get_product(conn, product_id):
    return conn.execute("SELECT * FROM products WHERE product_id = ?", (product_id,)).fetchone()

def update_price(conn, product_id, new_price):
    cur = conn.execute("UPDATE products SET unit_price = ? WHERE product_id = ?", (new_price, product_id))
    conn.commit()
    return cur.rowcount

def delete_product(conn, product_id):
    cur = conn.execute("DELETE FROM products WHERE product_id = ?", (product_id,))
    conn.commit()
    return cur.rowcount
```
*Injection demo:* build a query with an f-string and the input `x' OR '1'='1`, then run the `?` version with the same input.

---

## 4. Expanded Tiered Activities (`W4_D2_Activities_CSV_to_Database.md`)

### Easy Tier (First Table and First Rows)
1. **E1 — Table From a Header (`csv_to_db.py`):** Write `create_products_table(conn)` that matches the provided schema card.
2. **E2 — Insert One Row (`db_utils.py`):** Implement `add_product()` with `?` placeholders and return the new ID.
3. **E3 — Count Rows (`db_utils.py`):** Implement `count_products(conn)` and check it with the supplied test.

### Medium Tier (Load, Validate, Update)
1. **M1 — Load a Clean CSV (`csv_to_db.py`):** Implement `load_products(csv_path, conn)` returning `(loaded, skipped)` for `products_messy.csv`.
2. **M2 — Two Linked Tables (`csv_to_db.py`):** Split `clinic_flat.csv` into `clinicians` and `appointments` with a foreign key; confirm with `PRAGMA foreign_key_check`.
3. **M3 — Update and Delete (`db_utils.py`):** Implement `update_price()` and `delete_product()` returning `rowcount`, and test a missing ID.

### Hard Tier (Design, Safety and Integration)
1. **H1 — Your Own Schema:** Take a CSV from your own portfolio idea (or the supplied `library_loans.csv`), design two or three tables, and justify each key in 80 words.
2. **H2 — Safe Search (`db_utils.py`):** Implement `search_products(conn, category, max_price)` with parameters only, and add a test that passes an injection-style string.
3. **H3 — CRUD Module for Your Portfolio:** Create `inventory_db.py` with a function per operation plus `pytest` tests on `:memory:`, and call it from a small menu.

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 — Excel Round Trip:** Save a small Excel sheet as CSV (UTF-8), load it, and compare the row count with the original.
2. **Self-Study 2 — GUI vs Code:** Import the same CSV with DB Browser's import wizard and compare the column types with your Python version.
3. **Self-Study 3 — Idempotent Loader:** Make your loader safe to run twice and prove it with a test.
4. **Self-Study 4 — Constraint Hunt:** Add a `CHECK` constraint, try to break it with an insert, and note the error message.

---

## 6. Portfolio Milestone & Bridge to Week 5
- **Portfolio Milestone (Week 4):** Integrate your SQLite database, parameterized CRUD functions and `pytest` tests into **Assessment 001 Part 2 (40%)**, including at least three analytical SQL queries from Monday.
- **Bridge to Week 5 (Monday, 5:00 PM):** Read `W5_D1_PreRead_Google_Colab_and_Pandas.md` (5 mins) and sign in to Google Colab once to check you can create a notebook. Keep your `.db` file handy.
