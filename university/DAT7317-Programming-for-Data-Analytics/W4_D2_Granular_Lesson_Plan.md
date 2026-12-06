# Week 4, Day 2 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Saturday, 9:00 AM (+ Optional 60-Minute Individualised Support)  
**Topic:** Google Colab, NumPy Vectorisation & Pandas Data Cleaning (Loading from CSV & SQLite)  
**Scaffolding Level:** Independent Lab Focus (~30% concise instruction / 70% independent notebook lab work)  
**Tooling:** **Google Colab** (exclusively from Week 4 Day 2 onward for analytics)  
**Aligned Outcomes:** IC4, LO3 (*Data wrangling, cleaning, and reproducible analytics workflows*)  
**AI Boundary Reminder (Category B):** Use AI to understand Pandas `KeyError` or `SettingWithCopyWarning`, not to generate your cleaning notebook.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W4_D2_CheatSheet_Colab_and_NumPy.md`**
   - *Purpose:* Atomic reference for navigating Google Colab and basic NumPy vectorised operations.
   - *Must Include:* Uploading files / mounting Drive in Colab; running cells (`Shift+Enter`); **ELI-Young-Adult Analogy** (Python loop = checking items one by one at a checkout; NumPy array = scanning the whole basket at once); progressive Simple -> Complex NumPy examples (`np.array`, `.mean()`, `.std()`, boolean masking `arr[arr > 0]`); *"Common Drawbacks"* box (Colab runtime resets wiping uploaded files; running cells out of order).
2. **`W4_D2_CheatSheet_Pandas_Cleaning.md`**
   - *Purpose:* Atomic reference for inspecting, filtering, and cleaning tabular datasets in Pandas.
   - *Must Include:*
     - **ELI-Young-Adult Analogy & Comparison Table:** Python `list` of `dict`s (manual loops) vs. **Pandas DataFrame** (programmable Excel super-table with instant column math).
     - **Progressive Cleaning Applications (Simple -> Complex):** (1) `pd.read_csv()` & `pd.read_sql_query("SELECT * FROM patients", conn)` + `.head()`, `.info()`, `.describe()`; (2) Selecting & filtering (`df.loc[df["age"] >= 18, ["name", "bp"]]`); (3) Handling missing values & duplicates (`.isna().sum()`, `.dropna()`, `.fillna()`, `.drop_duplicates()`); (4) Type conversion (`pd.to_numeric(..., errors="coerce")`), string cleaning (`df["dept"].str.strip().str.title()`), and derived columns.
     - *"Common Drawbacks"* box: forgetting `inplace=True` vs reassigning `df = df.dropna()` (prefer reassignment); `SettingWithCopyWarning` (use `.copy()`); mixing `|`/`&` with Python `or`/`and` in boolean filters.
3. **`W4_D2_Starter_Colab.zip`**
   - *Purpose:* Downloadable pack containing a starter `.ipynb` notebook (uploadable directly to Google Colab) plus messy sample datasets (`messy_clinic.csv`, `retail.db`) and inline `assert` self-check cells.
4. **`W4_D2_Activities_Pandas_Cleaning.md`** — 9 tiered problems (**E1–E3**, **M1–M3**, **H1–H3**) + 4 **Self-Study** tasks.
5. **`W4_D2_Solutions_Pandas_Cleaning.ipynb`** *(Released at end of Day 2)* — Completed, commented Colab notebook passing all self-check `assert` cells.
6. **`W5_PreRead_Matplotlib_Seaborn.md`** *(Bridge to Week 5)* — 5-minute pre-read on choosing the right chart type (bar, histogram, scatter, boxplot, heatmap) ahead of Week 5 Day 1.

---

## 1. How to Work With the Colab Starter Pack & Self-Check Cells
1. Download and **extract** `W4_D2_Starter_Colab.zip` from Moodle.
2. Open [Google Colab](https://colab.research.google.com/), click **File -> Upload notebook**, and upload the starter `.ipynb`.
3. Upload `messy_clinic.csv` and `retail.db` to Colab's left-hand **Files** panel.
4. Complete each `# TODO` cell and run the **Self-Check `assert`** cell below it to verify your DataFrame shape, null counts, and summary values.

---

## 2. Chronological Lesson Flow (Day 2)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Read `W4_D2_PreRead_Google_Colab_and_Pandas.md`; upload starter notebook to Google Colab | 1. Pre-Session Prep |
| **Part 1 — Block 1** | 20 mins | Google Colab, NumPy & Pandas Inspection (`read_csv` + `pd.read_sql_query`) + Concise **Walkthrough 8A** | 2. Core Content + 3. Cheat Sheet |
| **Part 1 — Block 2** | 50 mins | Independent Lab Sprint 1: Inspection, Filtering & NumPy Tasks (`E1–E3`, `M1`) | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | — |
| **Part 2 — Block 3** | 20 mins | Pandas Cleaning Pipeline (Nulls, Duplicates, String Cleaning, Derived Columns) + Concise **Walkthrough 8B** | 2. Core Content + 3. Cheat Sheet |
| **Part 2 — Block 4** | 55 mins | Independent Lab Sprint 2: Cleaning Pipelines & SQLite-to-Pandas Tasks (`M2–M3`, `H1–H3`) + Live Q&A | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release Solutions + Week 4 Portfolio Milestone + Bridge to Week 5 (Visualisation) | 4. Solutions + 5. Portfolio + 6. Bridge |
| **Extended Support** | +60 mins | Optional individualised troubleshooting (Colab file uploads, Pandas filters, Portfolio Part 2/3 clinic) | Extended Support |

---

## 3. Part 1 & Part 2 Granular Teaching Content

### Walkthrough 8A: Loading from SQLite into Pandas (Part 1)
```python
import sqlite3
import pandas as pd

with sqlite3.connect("retail.db") as conn:
    df = pd.read_sql_query("SELECT * FROM orders", conn)

print(df.shape)
print(df.isna().sum())
```

### Walkthrough 8B: Repeatable Cleaning Pipeline (Part 2)
```python
clean_df = (
    df.drop_duplicates()
      .assign(
          category=lambda d: d["category"].str.strip().str.title(),
          amount=lambda d: pd.to_numeric(d["amount"], errors="coerce"),
      )
      .dropna(subset=["amount"])
)
clean_df.to_csv("clean_orders.csv", index=False)
```

---

## 4. Expanded Tiered Activities (`W4_D2_Activities_Pandas_Cleaning.md`)

### Easy Tier (Inspection, Selection & NumPy)
1. **E1 — Dataset Health Check:** Load `messy_clinic.csv`, print shape, column dtypes, and missing value counts per column.
2. **E2 — NumPy Vectorised Margin:** Given two NumPy arrays (`revenues`, `costs`), compute profit and percentage margin without a `for` loop.
3. **E3 — Basic Filtering:** Filter patients with `systolic_bp >= 140` and return only `["patient_id", "dept", "systolic_bp"]`.

### Medium Tier (Cleaning Nulls, Duplicates & Strings)
1. **M1 — Clean Messy Strings & Duplicates:** Strip whitespace, title-case `dept`, and drop duplicate `patient_id` rows.
2. **M2 — Impute Missing Values:** Fill missing `bmi` values with the column median and verify `.isna().sum() == 0`.
3. **M3 — SQLite to Pandas Summary:** Load `orders` from `retail.db` via `pd.read_sql_query()` and compute `.groupby("category")["amount"].agg(["count", "sum", "mean"])`.

### Hard Tier (End-to-End Cleaning Pipelines)
1. **H1 — Messy Currency Column Cleaner:** Strip `"£"` and `","` from a string price column, convert with `pd.to_numeric(..., errors="coerce")`, drop invalid rows, and export `clean_sales.csv`.
2. **H2 — Outlier Flagging:** Use IQR (`Q1`, `Q3`) or `mean ± 2*std` to add a boolean `is_outlier` column and report how many rows were flagged.
3. **H3 — Multi-Table Pandas Merge:** Load `customers` and `orders` from `retail.db` and merge them with `pd.merge(..., on="customer_id", how="left")` to find customers with zero orders.

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 — Derived Age Bands:** Use `pd.cut()` to bucket ages into `"18-29"`, `"30-49"`, `"50+"`.
2. **Self-Study 2 — Date Parsing:** Convert a string date column with `pd.to_datetime()` and extract `.dt.month_name()`.
3. **Self-Study 3 — Pivot Table:** Build a `df.pivot_table()` summarising average spend by `region` and `category`.
4. **Self-Study 4 — Debug Challenge:** Fix 3 Pandas bugs (`and` instead of `&`, missing parentheses in compound filter, and forgotten reassignment after `.dropna()`).

---

## 6. Portfolio Milestone & Bridge to Week 5
- **Portfolio Milestone (Week 4):** Complete the data-cleaning and summary EDA section of **Part 3 (25%)** in Google Colab (using your SQLite DB or CSV).
- **Bridge to Week 5 (Monday, 5:00 PM):** Read `W5_PreRead_Matplotlib_Seaborn.md` (5 mins) for **Exploratory Data Analysis & Visualisation**.
