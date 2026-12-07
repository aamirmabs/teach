# Week 3, Day 1 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Monday, 5:00 PM (Purely Online via Zoom)  
**Topic:** Python Data Structures — Lists, Tuples, Sets, Dictionaries, Nested Records & List Comprehensions  
**Scaffolding Level:** Independent Lab Focus (~30% concise instruction / 70% independent coding & `pytest` verification)  
**Tooling:** **PyCharm** (exclusively)  
**Aligned Outcomes:** IC2, LO2 (*Systematic understanding of programming techniques using a high-level language*)  
**AI Boundary Reminder (Category B):** Use AI to understand `KeyError` or mutation bugs, not to generate your solution functions.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W3_D1_CheatSheet_Lists_Tuples_Sets.md`**
   - *Purpose:* Atomic reference for sequence and set collections with real-life analogies and progressive applications.
   - *Must Include:*
     - **Real-Life Analogy & Comparison Table ("ELI-Young-Adult"):** `list` = editable playlist/shopping list; `tuple` = printed receipt/GPS coordinates (locked once created); `set` = festival wristband guest-list (no duplicates, fast membership check).
     - **Progressive Applications (Simple -> Complex):** (1) Indexing/slicing `items[0]`, `items[-1]`, `items[1:3]`; (2) `.append()`, `.remove()`, `len()`, `sum()`; (3) Deduplicating with `set(raw_list)` & set intersection/difference; (4) List comprehension `[p * 1.2 for p in prices if p > 0]`.
     - *"Common Drawbacks"* box: `IndexError` off-by-one; mutating a list while looping over it; `b = a` aliasing vs `b = a.copy()`.
2. **`W3_D1_CheatSheet_Dicts_and_Nested_Data.md`**
   - *Purpose:* Atomic reference for key-value lookups and lists of dictionaries (the exact shape of CSV/JSON records).
   - *Must Include:*
     - **Real-Life Analogy ("ELI-Young-Adult"):** `dict` = phone contacts app (look up a person's number instantly by name rather than scrolling from contact #1).
     - **Progressive Applications (Simple -> Complex):** (1) Creating & reading `student["score"]`; (2) Safe lookup with `.get("discount", 0)`; (3) Looping with `for k, v in data.items():` & counting frequencies; (4) Aggregating a list of dicts (e.g., total revenue per category).
     - *"Common Drawbacks"* box: `KeyError` when key is missing (use `.get()`); overwriting keys silently; confusing `for x in my_dict` (iterates keys, not values).
3. **`W3_D1_Starter.zip`** *(De Facto Standard — Exclude `.venv/`)*
   - *Purpose:* Downloadable starter project with `requirements.txt` (`pytest`), `# TODO` stubs, and pre-written `test_*.py` suites.
4. **`W3_D1_Activities_Data_Structures.md`** — 9 tiered problems (**E1–E3**, **M1–M3**, **H1–H3**) + 4 **Self-Study** tasks.
5. **`W3_D1_Solutions_Data_Structures.md`** *(Released at end of Day 1)* — PEP 8 solutions passing all `pytest` checks.
6. **`W3_D2_PreRead_Files_and_Exceptions.md`** *(Bridge to Day 2)* — 5-minute pre-read on `pathlib.Path`, `with open()`, and `try/except`.

---

## 1. How to Work With the Starter `.zip` & Automated Tests
1. Download and **extract** `W3_D1_Starter.zip` from Moodle.
2. Open the extracted folder in **PyCharm** (**File -> Open**).
3. Click the **"Install requirements"** banner so PyCharm installs `pytest` into your local project `.venv`.
4. Implement `# TODO` functions and click the **green Play button** on each `test_*.py` file to verify.

---

## 2. Chronological Lesson Flow (Day 1)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Read `W3_PreRead_Lists_and_Dicts.md`; unzip & open `W3_D1_Starter.zip` in PyCharm | 1. Pre-Session Prep |
| **Part 1 — Block 1** | 20 mins | Lists, Tuples, Sets (Analogies + Comparison Table) + Concise **Walkthrough 5A** (`clinic_roster.py`) | 2. Core Content + 3. Cheat Sheet |
| **Part 1 — Block 2** | 50 mins | Independent Lab Sprint 1: Easy & Medium List/Set Tasks (`E1–E3`, `M1`) + Live Q&A | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | — |
| **Part 2 — Block 3** | 20 mins | Dictionaries & Nested Records + Concise **Walkthrough 5B** (`inventory_lookup.py` + `KeyError` fix) | 2. Core Content + 3. Cheat Sheet |
| **Part 2 — Block 4** | 55 mins | Independent Lab Sprint 2: Remaining Medium & Hard Dict/Nested Tasks + Live Q&A | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release Solutions + Portfolio Milestone + Bridge to Day 2 | 4. Solutions + 5. Portfolio + 6. Bridge |

---

## 3. Part 1 & Part 2 Granular Teaching Content

### ELI-Young-Adult Comparison: Choosing the Right Collection

| Structure | Syntax | Real-Life Analogy | Ordered? | Editable? | Duplicates? | Best Used For |
| --- | --- | --- | --- | --- | --- | --- |
| `list` | `[10, 20]` | Spotify playlist / shopping list | Yes | Yes | Yes | Sequences that grow, shrink, or get sorted |
| `tuple` | `(51.5, -0.1)` | Printed receipt / GPS coordinates | Yes | No | Yes | Fixed records that must not be accidentally changed |
| `set` | `{"A", "B"}` | Festival wristband guest-list | No | Yes | No | Removing duplicates & fast membership checks |
| `dict` | `{"id": 1}` | Phone contacts app (name -> number) | Yes (3.7+) | Yes | Keys: No | Instant key-value lookups & structured records |

### Walkthrough 5A: `clinic_roster.py` (Part 1)
```python
def unique_patients(raw_ids):
    """Return sorted list of unique patient IDs."""
    return sorted(set(raw_ids))
```

### Walkthrough 5B: `inventory_lookup.py` (Part 2)
```python
def revenue_by_category(sales):
    """Aggregate total revenue per category from a list of sale dicts."""
    totals = {}
    for row in sales:
        cat = row["category"]
        totals[cat] = totals.get(cat, 0.0) + row["amount"]
    return totals
```
*Deliberate Bug Exercise:* Replace `totals.get(cat, 0.0)` with `totals[cat]` to trigger `KeyError` on the first unseen category.

---

## 4. Expanded Tiered Activities (`W3_D1_Activities_Data_Structures.md`)

### Easy Tier (Core List, Set & Dict Operations)
1. **E1 — Clean Score Summary (`score_stats.py`):** Return `(min_score, max_score, avg_score)` as a tuple from a list of floats.
2. **E2 — Unique Tags (`tag_cleaner.py`):** Given a list of messy category strings, return a sorted list of unique lowercase tags using `set`.
3. **E3 — Safe Price Lookup (`price_lookup.py`):** Look up an item in a price `dict` using `.get()`, returning `0.0` if missing.

### Medium Tier (Frequency Counting, Filtering & Comprehensions)
1. **M1 — Word Frequency Counter (`word_freq.py`):** Return a `dict` counting occurrences of each word in a list.
2. **M2 — Positive Sales Comprehension (`sales_filter.py`):** Use a list comprehension to return all sales `> 0` with 20% VAT applied.
3. **M3 — Shared Customers (`customer_overlap.py`):** Given two lists of customer emails (online vs. in-store), use `set` operations to return `(both, online_only)`.

### Hard Tier (Nested Lists of Dicts & Real Analytics Patterns)
1. **H1 — Clinic Triage Summary (`triage_summary.py`):** Given a list of patient dicts (`name`, `temp`, `pain`), group patient names into a dict `{"Urgent": [...], "Standard": [...], "Low": [...]}`.
2. **H2 — Top-Selling Category (`top_category.py`):** Aggregate a list of order dicts (`category`, `price`, `qty`) and return the `(category, total_revenue)` tuple with the highest revenue.
3. **H3 — Deduplicate Records (`dedup_records.py`):** Given a list of transaction dicts, remove duplicate `tx_id` entries while preserving the first occurrence's order.

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 — Invert a Dictionary:** Swap keys and values in a unique-value `dict`.
2. **Self-Study 2 — Flatten Nested Lists:** Convert `[[1, 2], [3, 4], [5]]` into `[1, 2, 3, 4, 5]` using a list comprehension.
3. **Self-Study 3 — Merge Two Inventories:** Combine two `{item: qty}` dicts by summing quantities for shared keys.
4. **Self-Study 4 — Aliasing Bug Hunt:** Fix a script where mutating a copied list accidentally corrupts the original dataset.

---

## 6. Portfolio Milestone & Bridge to Day 2
- **Portfolio Milestone:** Model your **Assessment 001** records as clean lists of dictionaries (or typed tuples) ready for file loading.
- **Bridge to Day 2 (Saturday, 9:00 AM):** Read `W3_D2_PreRead_Files_and_Exceptions.md` (5 mins).
