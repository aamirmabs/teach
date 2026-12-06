# Week 3, Day 2 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Saturday, 9:00 AM (+ Optional 60-Minute Individualised Support)  
**Topic:** Cross-Platform File I/O (`pathlib.Path`, CSV, JSON) & Defensive Error Handling (`try`/`except`/`else`/`finally`)  
**Scaffolding Level:** Independent Lab Focus (~30% concise instruction / 70% independent coding & `pytest` verification)  
**Tooling:** **PyCharm** (exclusively)  
**Aligned Outcomes:** IC2, IC3, LO2, LO3 (*Programming techniques, file handling, and defensive error management*)  
**AI Boundary Reminder (Category B):** Use AI to understand `FileNotFoundError` or `json.JSONDecodeError`, not to write your parsers.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W3_D2_CheatSheet_File_IO_CSV_JSON.md`** — Atomic reference for text, CSV, and JSON I/O with ELI-Young-Adult format comparison table, cross-platform `pathlib.Path`, progressive Simple -> Complex applications, and Windows `encoding="utf-8"` / `newline=""` drawbacks.
2. **`W3_D2_CheatSheet_Error_Handling.md`** — Atomic reference for `try`/`except`/`else`/`finally` with ELI-Young-Adult analogy, progressive Simple -> Complex applications, and bare `except:` drawbacks.
3. **`W3_D2_Starter.zip`** *(De Facto Standard — Exclude `.venv/`)* — `requirements.txt` (`pytest`), sample messy `.csv`/`.json` files in `data/`, `# TODO` stubs, and `test_*.py` suites.
4. **`W3_D2_Activities_Files_and_Errors.md`** — 9 tiered problems (**E1–E3**, **M1–M3**, **H1–H3**) + 4 **Self-Study** tasks.
5. **`W3_D2_Solutions_Files_and_Errors.md`** *(Released at end of Day 2)* — PEP 8 solutions passing all `pytest` checks.
6. **`W4_PreRead_SQL_and_SQLite.md`** *(Bridge to Week 4)* — 5-minute pre-read introducing relational tables, primary/foreign keys, and basic `SELECT` syntax ahead of Week 4 Day 1 (SQL & Python `sqlite3`).

---

## 1. How to Work With the Starter `.zip` & Automated Tests
1. Download and **extract** `W3_D2_Starter.zip` from Moodle.
2. Open the extracted folder in **PyCharm** (**File -> Open**).
3. Click the **"Install requirements"** banner so PyCharm installs `pytest` into your local project `.venv`.
4. Implement `# TODO` functions (using `pathlib.Path`) and click the **green Play button** on each `test_*.py` file.

---

## 2. Chronological Lesson Flow (Day 2)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Read `W3_D2_PreRead_Files_and_Exceptions.md`; unzip & open `W3_D2_Starter.zip` | 1. Pre-Session Prep |
| **Part 1 — Block 1** | 20 mins | `pathlib.Path`, CSV & `try/except` + Concise **Walkthrough 6A** (`csv_cleaner.py`) | 2. Core Content + 3. Cheat Sheet |
| **Part 1 — Block 2** | 50 mins | Independent Lab Sprint 1: Easy & Medium CSV + Error-Handling Tasks (`E1–E3`, `M1`) | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | — |
| **Part 2 — Block 3** | 20 mins | JSON I/O & Multi-Exception Patterns + Concise **Walkthrough 6B** (`config_json_io.py`) | 2. Core Content + 3. Cheat Sheet |
| **Part 2 — Block 4** | 55 mins | Independent Lab Sprint 2: Remaining Medium & Hard File/JSON Pipeline Tasks + Live Q&A | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release Solutions + Week 3 Portfolio Milestone + Bridge to Week 4 (SQL & SQLite) | 4. Solutions + 5. Portfolio + 6. Bridge |
| **Extended Support** | +60 mins | Optional individualised troubleshooting (file paths, encoding, CSV/JSON bugs, Portfolio Milestone) | Extended Support |

---

## 3. Portfolio Milestone & Bridge to Week 4
- **Portfolio Milestone (Week 3):** Connect your **Assessment 001** prototype to real CSV/JSON data files using `pathlib.Path` and `try/except` error handling, backed by passing `pytest` tests.
- **Bridge to Week 4 (Monday, 5:00 PM):** Read `W4_PreRead_SQL_and_SQLite.md` (5 mins) as we upgrade from flat CSV/JSON files to **Relational Databases (SQL & Python `sqlite3`)** in **PyCharm**.
