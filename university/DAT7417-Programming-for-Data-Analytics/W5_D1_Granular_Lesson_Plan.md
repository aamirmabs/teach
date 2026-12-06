# Week 5, Day 1 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Monday, 5:00 PM (Purely Online via Zoom)  
**Topic:** Google Colab, NumPy Basics & Pandas Data Cleaning (including loading from SQLite)  
**Scaffolding Level:** Independent Lab Focus (~30% concise instruction / 70% independent notebook practice)  
**Tooling:** **Google Colab** (browser; no local install)  
**Aligned Outcomes:** IC4, IC5, LO3 (*Extract, manipulate and interpret data; critically evaluate insights*)  
**AI Boundary Reminder (Category B):** Use AI to explain a Pandas error message, not to write your cleaning pipeline or notebook.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W5_D1_CheatSheet_Colab_and_NumPy.md`**
   - *Purpose:* Atomic reference for working in a notebook and for vectorised arithmetic.
   - *Must Include:*
     - **Real-Life Analogy & Comparison ("ELI-Young-Adult"):** a notebook is a lab book where each cell is one experiment; a NumPy array is a spreadsheet column you can calculate on all at once. Table: Python `list` vs NumPy `array`.
     - **Colab basics:** code and text cells, run a cell, restart runtime, upload a file through the Files panel, save a copy to Drive, and why files uploaded to a session disappear when it ends.
     - **Progressive Applications (Simple -> Complex):** (1) create an array and use `.mean()` -> (2) arithmetic on a whole array (VAT on every price) -> (3) boolean masks -> (4) `np.where` for categories -> (5) `np.nan` and why `nan` breaks sums.
     - *"Common Drawbacks"* box: running cells out of order; forgetting to re-run after restart; arrays holding one type; confusing `np.nan` with `0`.
2. **`W5_D1_CheatSheet_Pandas_Cleaning.md`**
   - *Purpose:* Atomic reference for loading, inspecting and cleaning a DataFrame.
   - *Must Include:*
     - **Real-Life Analogy & Comparison:** a DataFrame is an Excel sheet you can program; cleaning is tidying a messy sign-up form. Table: Excel action vs Pandas call.
     - **Progressive Applications (Simple -> Complex):** (1) `pd.read_csv()`, `.head()`, `.info()`, `.describe()` -> (2) `pd.read_sql_query()` from your SQLite file -> (3) `.isna().sum()`, `dropna`, `fillna` -> (4) `drop_duplicates`, `.str.strip().str.title()`, `astype`, `pd.to_datetime` -> (5) filtering with `loc`, derived columns, `to_csv`.
     - *"Common Drawbacks"* box: chained assignment warnings; forgetting to assign the result back (`df = df.dropna()`); dropping rows without checking how many; `fillna(0)` hiding missing data; dates left as text.
3. **`W5_D1_Starter_Colab.zip`** *(Exclude `.venv/`)*
   - *Must Include:* `starter_notebook.ipynb` with `# TODO` cells and self-check `assert` cells (Colab-friendly equivalent of the `pytest` standard), `data/messy_students.csv`, `data/clinic.db`, and a short README on uploading files to Colab.
4. **`W5_D1_Activities_Pandas_Cleaning.md`** — 9 tiered problems (**E1–E3**, **M1–M3**, **H1–H3**) + 4 **Self-Study** tasks.
5. **`W5_D1_Solutions_Pandas_Cleaning.ipynb`** *(Released at end of Day 1)*
6. **`W5_D2_PreRead_Matplotlib_Seaborn.md`** *(Bridge to Day 2)* — 5-minute pre-read on chart types plus the **guided independent-study pack** for NoSQL and ethics (three short readings and five reflection prompts; about 45 minutes in total over the week).

---

## 1. How to Work With the Starter `.zip` & Automated Tests
1. Download and **unzip** `W5_D1_Starter_Colab.zip`.
2. Open **colab.research.google.com**, choose **File -> Upload notebook**, and select `starter_notebook.ipynb`.
3. Open the **Files** panel, upload the files from `data/`, then run the cells from the top.
4. Self-check cells print a tick or a clear message. A failing `assert` shows what to fix.
5. **Fallback:** a Colab notebook needs only a browser, so a student with a local setup problem can still take part.

---

## 2. Chronological Lesson Flow (Day 1)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Read `W5_D1_PreRead_Google_Colab_and_Pandas.md`; sign in to Colab; upload the starter notebook | 1. Pre-Session Prep |
| **Part 1 — Block 1** | 20 mins | Colab tour, NumPy arrays and vectorised arithmetic (analogy + list vs array table) + **Walkthrough 10A** | 2. Core Content + 3. Cheat Sheet |
| **Part 1 — Block 2** | 50 mins | Independent lab: `E1–E3`, `M1` + live Q&A | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | — |
| **Part 2 — Block 3** | 20 mins | Load CSV and SQLite into DataFrames; inspect; nulls and duplicates + **Walkthrough 10B** | 2. Core Content + 3. Cheat Sheet |
| **Part 2 — Block 4** | 55 mins | Independent lab: `M2–M3`, `H1–H3` on your portfolio data + live Q&A | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release Solutions + Portfolio Milestone + Bridge to Day 2 | 4. Solutions + 5. Portfolio + 6. Bridge |

---

## 3. Part 1 & Part 2 Granular Teaching Content

### Comparison: `list` vs NumPy `array`

| Feature | Python `list` | NumPy `array` |
| --- | --- | --- |
| Analogy | Shopping list you can mix anything into | Spreadsheet column of one type |
| `prices * 1.2` | Repeats the list (not what you want) | Multiplies every value |
| Best for | General collections | Number crunching |

### Walkthrough 10A: Vectorised Arithmetic (Part 1)
```python
import numpy as np

prices = np.array([12.5, 40.0, 7.25, 99.99])
with_vat = np.round(prices * 1.20, 2)
expensive = prices[prices > 20]
labels = np.where(prices > 20, "High", "Low")
print(with_vat, expensive, labels)
```

### Walkthrough 10B: Load, Inspect, Clean (Part 2)
```python
import sqlite3
import pandas as pd

df = pd.read_csv("messy_students.csv")
df.info()
print(df.isna().sum())

df = df.drop_duplicates()
df["name"] = df["name"].str.strip().str.title()
df["score"] = pd.to_numeric(df["score"], errors="coerce")
df["score"] = df["score"].fillna(df["score"].median())

conn = sqlite3.connect("clinic.db")
appts = pd.read_sql_query("SELECT * FROM appointments", conn)
conn.close()
```
*Deliberate Bug Exercise:* remove `errors="coerce"` and read the `ValueError`; then explain why `fillna(0)` would bias the average.

---

## 4. Expanded Tiered Activities (`W5_D1_Activities_Pandas_Cleaning.md`)

### Easy Tier (Arrays and First DataFrame)
1. **E1 — Price Uplift:** Apply 20% VAT to a NumPy array of prices and print the largest value.
2. **E2 — First Look:** Load `messy_students.csv` and report row count, column types and missing values per column.
3. **E3 — Tidy Text:** Strip whitespace and standardise capitalisation in the `name` and `course` columns.

### Medium Tier (Nulls, Duplicates, Types)
1. **M1 — Missing Scores:** Convert `score` to numeric, count the bad entries, and fill them with the median. Justify the choice in one sentence.
2. **M2 — Duplicate Hunt:** Find duplicate student IDs, keep the latest record, and report how many rows were removed.
3. **M3 — Dates and Derived Column:** Convert `enrolled` to dates and add `days_enrolled` using a fixed reference date.

### Hard Tier (Pipelines on Real Data)
1. **H1 — SQL to DataFrame:** Load `appointments` and `patients` with `pd.read_sql_query()`, merge them, and report the average wait by postcode area.
2. **H2 — Cleaning Function:** Wrap your cleaning steps in `clean_students(df)` returning a new DataFrame, then run the supplied self-check cells.
3. **H3 — Your Portfolio Dataset:** Clean the dataset for your **Part 3** notebook, keep a short markdown log of every change, and export `clean_data.csv`.

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 — Outlier Check:** Use `.describe()` and a boxplot-free rule (for example values beyond 1.5 times the interquartile range) to list suspicious rows.
2. **Self-Study 2 — Before and After:** Show row counts and missing-value counts before and after cleaning in a small table.
3. **Self-Study 3 — Excel Comparison:** Reproduce one cleaning step in Excel and one in Pandas, then note which is easier to repeat.
4. **Self-Study 4 — Fix the Notebook:** Repair a notebook whose cells run out of order and re-run it cleanly from the top.

---

## 6. Portfolio Milestone & Bridge to Day 2
- **Portfolio Milestone (Week 5, Day 1):** Finish cleaning the dataset for **Assessment 001 Part 3 (25%)** in Colab and keep your change log; it is evidence for your reflection.
- **Bridge to Day 2 (Saturday, 9:00 AM):** Read `W5_D2_PreRead_Matplotlib_Seaborn.md` (5 mins) and complete the NoSQL and ethics reading pack during the week. Bring one question about your data to the visualisation session.
