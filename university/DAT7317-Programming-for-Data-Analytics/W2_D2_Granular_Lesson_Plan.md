# Week 2, Day 2 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Saturday, 9:00 AM (+ Optional 60-Minute Individualised Support)  
**Topic:** Functions (`def`), Parameters, `return` vs `print()`, Scope, Default Arguments, Docstrings & Basic Testing (`assert` / `pytest`)  
**Scaffolding Level:** Transitional (~50% guided walkthroughs / 50% independent practice)  
**Tooling:** **PyCharm** (exclusively)  
**Aligned Outcomes:** IC2, LO2 (*Systematic understanding of programming techniques using a high-level language*)  
**AI Boundary Reminder (Category B):** Students may use AI to explain scope or `NoneType` errors, not to write their functions or test suites.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W2_D2_CheatSheet_Functions_and_Scope.md`**
   - *Purpose:* Atomic reference for defining, calling, and structuring reusable functions with progressive application ladders.
   - *Must Include:* Anatomy of `def`, docstrings, `return`; **Progressive Function Applications (Simple -> Complex)** (No-parameter helper -> Single input `return` -> Multiple params + defaults -> Modular composition / returning tuples); Scope visual reference; *"Common Drawbacks"* box (`print()` vs `return` `NoneType`, missing `()`, mutating globals).
2. **`W2_D2_CheatSheet_Basic_Testing.md`**
   - *Purpose:* Atomic reference for verifying functions with `assert` and `pytest` in PyCharm.
   - *Must Include:* Installing `pytest` via `requirements.txt` 1-click banner or PyCharm's **Python Packages** panel; **Progressive Testing Applications (Simple -> Complex)** (Inline `assert` -> Normal + boundary cases -> `round()` / `pytest.approx()` -> Dedicated `test_*.py` file); *"Common Drawbacks"* box (missing `test_` prefix, installing globally instead of `.venv`, testing `print()` instead of `return`).
3. **`W2_D2_Starter.zip`** *(De Facto Standard)*
   - *Purpose:* Downloadable starter project folder containing `requirements.txt` (`pytest`), function stubs (`# TODO`), and pre-written `test_*.py` files for all Day 2 activities and self-study tasks. **Exclude `.venv/`.**
4. **`W2_D2_Activities_Functions_and_Testing.md`**
   - *Purpose:* Consolidated student coding worksheet for Week 2, Day 2 (9 tiered problems **E1–E3**, **M1–M3**, **H1–H3** + 4 **Self-Study** tasks).
5. **`W2_D2_Solutions_Functions_and_Testing.md`** *(Released at end of Day 2)*
   - *Purpose:* Self-checking PEP 8-compliant solutions unlocked at the end of Saturday's session.
6. **`W3_PreRead_Lists_and_Dicts.md`** *(Bridge to Week 3)*
   - *Purpose:* 5-minute pre-read introducing Python `list` and `dict` literals ahead of Week 3 Day 1 (Data Structures).

---

## 1. How to Work With the Starter `.zip` & Automated Tests

All Day 2 in-session and take-home coding tasks are bundled in **`W2_D2_Starter.zip`** (no GitHub required):

1. **Download & Unzip:** Download `W2_D2_Starter.zip` from Moodle and **extract** it to a normal folder on your computer.
2. **Open in PyCharm:** Go to **File -> Open** and select the extracted `W2_D2_Starter` folder.
3. **Install `pytest` in `.venv`:** PyCharm automatically creates a local project `.venv` and detects `requirements.txt`. Click the **"Install requirements"** banner at the top of the editor.
4. **Code & Verify:** Implement each `# TODO` function in the starter `.py` files, then click the **green Play button** next to the matching `test_*.py` file to run automated `pytest` verification.

---

## 2. Chronological Lesson Flow (Day 2)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Read `W2_D2_PreRead_Functions.md`; download & open `W2_D2_Starter.zip` in PyCharm | 1. Pre-Session Prep |
| **Part 1 — Block 1** | 20 mins | Functions (`def`), Parameters, `return` vs `print()` & Scope + Open `Functions` Cheat Sheet | 2. Core Content + 3. Cheat Sheet |
| **Part 1 — Block 2** | 25 mins | **Walkthrough 4A:** Refactor Day 1's `bmi_classifier.py` into `calc_bmi()` + `classify_bmi()` + deliberate `NoneType` bug | 2. Core Content (Walkthrough) |
| **Part 1 — Block 3** | 25 mins | Independent Practice Sprint 1: Easy & Medium Functions (`E1`, `M1`) in `W2_D2_Starter` | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | — |
| **Part 2 — Block 4** | 20 mins | Default Arguments, Docstrings & Basic Testing (`assert` / `pytest`) + Open `Basic_Testing` Cheat Sheet | 2. Core Content + 3. Cheat Sheet |
| **Part 2 — Block 5** | 25 mins | **Walkthrough 4B:** Write `retail_utils.py` + run `test_retail_utils.py` via PyCharm's green Play button | 2. Core Content (Walkthrough) |
| **Part 2 — Block 6** | 40 mins | Independent Practice Sprint 2: Remaining Easy / Medium / Hard Tasks + Live Q&A | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release Solutions + Week 2 Portfolio Milestone + Bridge to Week 3 | 4. Solutions + 5. Portfolio + 6. Bridge |
| **Extended Support** | +60 mins | Optional individualised troubleshooting (scope bugs, `.venv`/`pytest` setup, Medium/Hard tasks) | Extended Support |

---

## 3. Part 1 & Part 2 Granular Teaching Content

### Walkthrough 4A: `bmi_modular.py` (Part 1)
```python
def calculate_bmi(weight_kg, height_m):
    """Return BMI rounded to 1 decimal place."""
    return round(weight_kg / (height_m ** 2), 1)

def classify_bmi(bmi):
    """Return WHO BMI category string."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25.0:
        return "Healthy"
    elif bmi < 30.0:
        return "Overweight"
    return "Obese"

bmi_val = calculate_bmi(72, 1.75)
print(f"BMI: {bmi_val} ({classify_bmi(bmi_val)})")
```
*Deliberate Bug Exercise:* Temporarily replace `return` with `print()` inside `calculate_bmi()` to trigger `TypeError: '<' not supported between instances of 'NoneType' and 'float'`.

### Walkthrough 4B: `retail_utils.py` & `test_retail_utils.py` (Part 2)
```python
def final_order_total(order_total, vat_rate=0.20):
    """Apply discount/delivery rules and return final total."""
    if order_total > 100:
        net = order_total * 0.90
    elif order_total < 50:
        net = order_total + 5.0
    else:
        net = order_total
    return round(net * (1 + vat_rate), 2)

assert final_order_total(120) == 129.60
assert final_order_total(30) == 42.00
```

---

## 4. Expanded Tiered Activities (`W2_D2_Activities_Functions_and_Testing.md`)

### Easy Tier (Single-Purpose Functions with `return`)
1. **E1 — Clean Name Helper (`clean_name.py`):** Write `format_name(raw_name)` returning `.strip().title()` and verify with `test_clean_name.py`.
2. **E2 — Currency Converter Function (`fx_utils.py`):** Write `gbp_to_eur(amount, rate=1.17)` returning the converted value rounded to 2 decimal places.
3. **E3 — Pass/Fail Function (`exam_utils.py`):** Write `get_grade(score)` returning `"Distinction"`, `"Merit"`, `"Pass"`, or `"Fail"`.

### Medium Tier (Default Arguments, Validation Helpers & `assert` Tests)
1. **M1 — Positive Number Prompt (`input_helpers.py`):** Write `get_positive_float(prompt)` encapsulating the `while` validation loop from Day 1 so any script can reuse it.
2. **M2 — Clinic Triage Function (`triage_utils.py`):** Refactor Day 1's triage logic into `classify_triage(temp_c, pain_score)` and pass all 4 boundary tests.
3. **M3 — Unit Profit Calculator (`finance_utils.py`):** Write `calc_margin(revenue, cost)` returning both `profit` and `margin_pct` as a tuple (guarding against `revenue == 0`).

### Hard Tier (Multi-Function Composition & `pytest` Suite)
1. **H1 — Modular Retail Checkout (`checkout_app.py` + `test_checkout.py`):** Split discount calculation, delivery fee, and VAT into 3 pure functions, wire them into `main()`, and pass all 5 `pytest` tests.
2. **H2 — Fraud Screener Module (`fraud_utils.py` + `test_fraud.py`):** Build `is_suspicious(amount, is_intl)` and `risk_label(amount, is_intl)` passing edge-case tests (`1000`, `1000.01`, `5000`, `5000.01`).
3. **H3 — Savings Simulator Function (`savings_utils.py`):** Write `years_to_target(start, rate_pct, target, max_years=100)` returning the integer year count (or `-1` if unreachable within `max_years`).

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 — Refactor Week 1:** Convert any 2 scripts from Week 1 Day 2 (`temp_converter.py`, `bottle_packer.py`) into reusable functions with docstrings.
2. **Self-Study 2 — Leap Year Function + Tests:** Wrap Day 1's leap year logic into `is_leap_year(year)` returning `True`/`False` and test `1900`, `2000`, `2024`, `2025`.
3. **Self-Study 3 — Password Strength Checker:** Write `is_strong_password(pwd)` returning `True` only if length >= 8 and it contains at least one digit.
4. **Self-Study 4 — Scope & `None` Debug Challenge:** Fix a 12-line script with 3 deliberate bugs (a missing `return`, an unbound local variable, and a wrong default argument order).

---

## 6. Portfolio Milestone & Bridge to Week 3
- **Portfolio Milestone (Week 2):** Refactor your **Assessment 001** core calculations into modular, documented functions and add your first 3–5 `pytest` unit tests.
- **Bridge to Week 3 (Monday, 5:00 PM):** Read `W3_PreRead_Lists_and_Dicts.md` (5 mins) as we transition to **~30% instruction / 70% independent lab work** on Python Data Structures.
