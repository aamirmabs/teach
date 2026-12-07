# Week 3, Day 2 - Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Saturday, 9:00 AM (+ Optional 60-Minute Individualised Support)  
**Topic:** Cross-Platform File I/O (`pathlib.Path`, CSV, JSON), Defensive Error Handling (`try`/`except`/`else`/`finally`) & Report Preparation  
**Scaffolding Level:** Independent Lab Focus (~30% concise instruction / 70% independent coding & `pytest` verification)  
**Tooling:** **PyCharm** (exclusively)  
**Aligned Outcomes:** IC2, IC3, LO2, LO3 (*Programming techniques, file handling, and defensive error management*); primes Assessment 001 Part 4  
**AI Boundary Reminder (Category B):** Use AI to understand `FileNotFoundError` or `json.JSONDecodeError`, not to write your parsers.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W3_D2_CheatSheet_File_IO_CSV_JSON.md`**
   - *Purpose:* Atomic reference for reading/writing text, CSV, and JSON files safely across Windows, macOS, and Linux.
   - *Must Include:*
     - **Real-Life Analogy & Comparison Table ("ELI-Young-Adult"):** Plain text = notepad sticky note; **CSV** = flat spreadsheet table (rows & columns, great for tabular numbers); **JSON** = nested shipping manifest / API payload (handles nested dicts & lists cleanly).
     - **Cross-Platform `pathlib.Path` Standard:** `Path("data") / "sales.csv"` (never hardcode `C:\Users\...`), always using `with open(path, encoding="utf-8", newline="")`.
     - **Progressive Applications (Simple -> Complex):** (1) Read/write text file; (2) Read CSV with `csv.DictReader`; (3) Write cleaned CSV with `csv.DictWriter`; (4) Load/save nested JSON with `json.load()` / `json.dump(..., indent=2)`.
     - *"Common Drawbacks"* box: forgetting `encoding="utf-8"` on Windows; forgetting `newline=""` in CSV writer (blank rows on Windows); `csv.DictReader` returning all values as `str` (must cast to `float`/`int`).
2. **`W3_D2_CheatSheet_Error_Handling.md`**
   - *Purpose:* Atomic reference for defensive `try / except / else / finally` programming.
   - *Must Include:*
     - **Real-Life Analogy ("ELI-Young-Adult"):** `try/except` = a safety net + specific emergency plan (you handle a flat tyre differently from running out of fuel - never use a bare `except:` that hides every bug!).
     - **Progressive Applications (Simple -> Complex):** (1) Catching `ValueError` on `float(input())`; (2) Catching `FileNotFoundError` when loading a missing file; (3) Multi-exception handling (`except (ValueError, KeyError) as e:`); (4) Skipping & logging corrupt CSV rows while keeping valid rows.
     - *"Common Drawbacks"* box: bare `except:` swallowing syntax/typo bugs; putting too much code inside `try`.
3. **`W3_D2_Starter.zip`** *(De Facto Standard - Exclude `.venv/`)*
   - *Purpose:* Downloadable starter project with `requirements.txt` (`pytest`), `data/` folder containing sample messy `.csv` and `.json` files, `# TODO` stubs, and `test_*.py` suites.
4. **`W3_D2_Portfolio_Report_and_AI_Disclosure.md`** *(New - early Part 4 preparation)*
   - *Purpose:* One handout that shows students exactly how the written report, file names and AI disclosure will be judged, so they draft as they go rather than at the end.
   - *Must Include:*
     - **Report formatting standard:** title page, headers/footers, Table of Contents, consistent font and line spacing.
     - **File naming standard:** `DAT7417_<StudentID>_PortfolioReport.docx`, `DAT7417_<StudentID>_CodeAndDB.zip`, `DAT7417_<StudentID>_Screencast.mp4`.
     - **Part 4 reflection map (~1,000 words):** coding and testing practice; SQL vs NoSQL trade-offs; ethical and sustainable data handling; AI disclosure. Each section shows *when you can draft it* (coding and testing now; SQL vs NoSQL and ethics once you have read the NoSQL and Ethics pack released in Week 4 Day 2).
     - **AI Usage Disclosure Statement template:** tool used, what it was used for (permitted uses only), what you changed afterwards, and a signed confirmation that no prohibited use occurred.
     - **Worked example paragraph (150–200 words)** on coding and testing practice, with a sentence-by-sentence note on why it is evidence-based.
     - *"Common Drawbacks"* box: padding to reach the word count; claims without evidence from your own code or tests; undisclosed AI help; saving the report only as a screenshot.
5. **`W3_D2_Activities_Files_and_Errors.md`** - 9 tiered problems (**E1–E3**, **M1–M3**, **H1–H3**) + 4 **Self-Study** tasks.
6. **`W3_D2_Solutions_Files_and_Errors.md`** *(Released at end of Day 2)* - PEP 8 solutions passing all `pytest` checks.
7. **`W4_PreRead_SQL_and_SQLite.md`** *(Bridge to Week 4)* - 5-minute pre-read: what a table, row, column and primary key are (a spreadsheet with rules). It includes a pointer to `W4_D1_Setup_DB_Browser_for_SQLite.md` so the tool is installed before Monday. No coding.

---

## 1. How to Work With the Starter `.zip` & Automated Tests
1. Download and **extract** `W3_D2_Starter.zip` from Moodle.
2. Open the extracted folder in **PyCharm** (**File -> Open**).
3. Click the **"Install requirements"** banner so PyCharm installs `pytest` into your local project `.venv`.
4. Implement `# TODO` functions (using `pathlib.Path` relative to the project folder) and click the **green Play button** on each `test_*.py` file.

---

## 2. Chronological Lesson Flow (Day 2)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Read `W3_D2_PreRead_Files_and_Exceptions.md`; unzip & open `W3_D2_Starter.zip` | 1. Pre-Session Prep |
| **Part 1 - Block 1** | 20 mins | `pathlib.Path`, CSV & `try/except` (Analogies + Comparison) + Concise **Walkthrough 6A** (`csv_cleaner.py`) | 2. Core Content + 3. Cheat Sheet |
| **Part 1 - Block 2** | 50 mins | Independent Lab Sprint 1: Easy & Medium CSV + Error-Handling Tasks (`E1–E3`, `M1`) | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | - |
| **Part 2 - Block 3** | 20 mins | JSON I/O & Multi-Exception Patterns + Concise **Walkthrough 6B** (`config_json_io.py`) | 2. Core Content + 3. Cheat Sheet |
| **Part 2 - Block 4** | 40 mins | Independent Lab Sprint 2: Remaining Medium & Hard File/JSON Pipeline Tasks + Live Q&A | 4. Tiered Activities |
| **Part 2 - Block 5** | 15 mins | **Report Preparation Briefing:** walk through `W3_D2_Portfolio_Report_and_AI_Disclosure.md`; students start the coding and testing paragraph | 5. Take-Home / Portfolio |
| **Wrap-Up** | 10 mins | Release Solutions + Week 3 Portfolio Milestone + Bridge to Week 4 (SQL) | 4. Solutions + 5. Portfolio + 6. Bridge |
| **Extended Support** | +60 mins | Optional individualised troubleshooting (file paths, encoding, CSV/JSON bugs, report drafting, Portfolio Milestone) | Extended Support |

---

## 3. Part 1 & Part 2 Granular Teaching Content

### ELI-Young-Adult Comparison: Text vs. CSV vs. JSON

| Format | Real-Life Analogy | Best For | Python Built-In Module |
| --- | --- | --- | --- |
| `.txt` | Notepad sticky note | Simple logs, unstructured notes | Built-in `open()` |
| `.csv` | Flat spreadsheet table | Rows & columns of tabular records | `csv` (`DictReader`/`DictWriter`) |
| `.json` | Nested shipping manifest | Configs, API responses, nested lists/dicts | `json` (`load`/`dump`) |

### Walkthrough 6A: `csv_cleaner.py` (Part 1)
```python
import csv
from pathlib import Path

def load_valid_amounts(csv_path):
    """Return list of valid float amounts, skipping corrupt rows."""
    amounts = []
    with Path(csv_path).open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            try:
                amounts.append(float(row["amount"]))
            except (ValueError, KeyError):
                continue
    return amounts
```

### Walkthrough 6B: `config_json_io.py` (Part 2)
```python
import json
from pathlib import Path

def load_json_safe(json_path, default=None):
    """Load JSON file or return default if missing/corrupt."""
    try:
        with Path(json_path).open(encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {} if default is None else default
```

### Report Preparation Briefing (Part 2, Block 5)
- **Show the map:** the four sections of the Part 4 reflection and when each can be drafted.
- **Do one now:** write the first 150–200 words of the coding and testing paragraph using your own Week 2–3 `pytest` results as evidence.
- **AI disclosure habit:** keep a running note of every AI interaction (what you asked, what you changed). It becomes the disclosure statement.
- **File names:** adopt the `DAT7417_<StudentID>_...` pattern now for your working files.

---

## 4. Expanded Tiered Activities (`W3_D2_Activities_Files_and_Errors.md`)

### Easy Tier (Safe Casting & Basic File Reading)
1. **E1 - Safe Float Parser (`safe_parse.py`):** Write `to_float(text, default=0.0)` using `try/except ValueError`.
2. **E2 - Line Counter (`line_count.py`):** Count non-empty lines in a `.txt` file using `pathlib.Path`, returning `0` on `FileNotFoundError`.
3. **E3 - Read Config JSON (`read_config.py`):** Load `config.json` and return a requested key with a safe fallback.

### Medium Tier (CSV Parsing, Filtering & Exporting)
1. **M1 - Clean Sales CSV (`clean_sales.py`):** Read `messy_sales.csv`, drop rows with negative or non-numeric prices, and return the valid total.
2. **M2 - Export Summary CSV (`export_summary.py`):** Write a list of `{category, total}` dicts to `summary.csv` with `csv.DictWriter` (`newline=""`).
3. **M3 - Append Audit Log (`audit_log.py`):** Append timestamped event lines to `events.log` using mode `"a"` and `encoding="utf-8"`.

### Hard Tier (End-to-End Mini Data Pipelines)
1. **H1 - Clinic CSV-to-JSON Report (`clinic_pipeline.py`):** Read `patients.csv`, validate BP/temp with `try/except`, log bad row numbers, and save a structured JSON summary report.
2. **H2 - Multi-File Sales Merger (`merge_sales.py`):** Iterate over all `*.csv` files in a `data/` folder using `Path.glob("*.csv")` and combine valid revenue totals.
3. **H3 - Resilient CLI Loader (`safe_loader.py`):** Prompt for a filename in a `while` loop until a valid readable CSV is loaded (catching `FileNotFoundError` and `PermissionError`).

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 - CSV to JSON Converter:** Convert any flat `.csv` file into a pretty-printed `.json` array.
2. **Self-Study 2 - Corrupt Row Reporter:** Return `(valid_rows, error_count)` from a messy CSV.
3. **Self-Study 3 - Cross-Platform Path Builder:** Refactor 3 hardcoded Windows paths into `pathlib.Path` expressions.
4. **Self-Study 4 - Bare `except:` Refactor:** Replace a dangerous bare `except:` block with specific exception classes and test with `pytest`.

---

## 6. Portfolio Milestone & Bridge to Week 4
- **Portfolio Milestone (Week 3):** Connect your **Assessment 001** prototype to real CSV/JSON data files using `pathlib.Path` and `try/except` error handling, backed by passing `pytest` tests. Draft the coding and testing paragraph of **Part 4**.
- **Bridge to Week 4 (Monday, 5:00 PM):** Read `W4_PreRead_SQL_and_SQLite.md` (5 mins) and install **DB Browser for SQLite** using `W4_D1_Setup_DB_Browser_for_SQLite.md`. Monday is pure SQL in DB Browser on ready-made databases, and you will import a CSV into a table of your own.
