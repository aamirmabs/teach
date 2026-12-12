# Week 2, Day 2 - Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Saturday, 9:00 AM (+ Optional 60-Minute Individualised Support)  
**Topic:** Functions (`def`), Parameters, `return` vs `print()`, Scope, Default Arguments, Docstrings, Basic Testing (`assert` / `pytest`) & Screencast Primer  
**Scaffolding Level:** Transitional (~50% guided walkthroughs / 50% independent practice)  
**Tooling:** **PyCharm** (exclusively); any screen recorder you already have (for example Zoom's local recording) for the primer  
**Aligned Outcomes:** IC2, IC3, LO2 (*Systematic understanding of programming techniques using a high-level language*); primes Assessment 001 Part 4  
**AI Boundary Reminder (Category B):** Students may use AI to explain scope or `NoneType` errors, not to write their functions or test suites.
**Code files:** Part 1 uses numbered standalone files in `code-w2-s1/` (functions are taught before testing). The downloadable `.zip` + `pytest` pack starts in **Part 2, Block 4**, when testing is first taught.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W2_D2_CheatSheet_Functions_and_Scope.md`**
   - *Purpose:* Atomic reference for defining, calling, and structuring reusable functions with progressive application ladders.
   - *Must Include:* Anatomy of `def`, docstrings, `return`; **Progressive Function Applications (Simple -> Complex)** (No-parameter helper -> Single input `return` -> Multiple params + defaults -> Modular composition / returning tuples); Scope visual reference; *"Common Drawbacks"* box (`print()` vs `return` `NoneType`, missing `()`, mutating globals).
2. **`W2_D2_CheatSheet_Basic_Testing.md`**
   - *Purpose:* Atomic reference for verifying functions with `assert` and `pytest` in PyCharm.
   - *Must Include:* Installing `pytest` via `requirements.txt` 1-click banner or PyCharm's **Python Packages** panel; **Progressive Testing Applications (Simple -> Complex)** (Inline `assert` -> Normal + boundary cases -> `round()` / `pytest.approx()` -> Dedicated `test_*.py` file); *"Common Drawbacks"* box (missing `test_` prefix, installing globally instead of `.venv`, testing `print()` instead of `return`).
3. **`W2_D2_Starter.zip`** *(De Facto Standard, first used in Part 2, Block 4)*
   - *Purpose:* Downloadable starter project folder containing `requirements.txt` (`pytest`), function stubs (`# TODO`), and pre-written `test_*.py` files for the Part 2 activities and self-study tasks. **Exclude `.venv/`.** Part 1 tasks are numbered standalone files in `code-w2-s1/` and are not in the `.zip`.
4. **`W2_D2_Screencast_Primer.md`** *(New - early Part 4 preparation)*
   - *Purpose:* One-page guide to recording a clear 3-5 minute screencast, practised now on a 60-second clip so the Week 5 recording is routine.
   - *Must Include:*
     - **Real-Life Analogy:** a screencast is a driving-test commentary. You show the car working while you say what you are doing and why.
     - **What the final screencast must show (3-5 min):** running the app, running `pytest` with a green result, running a database query (from Week 4), and one sentence on a design decision.
     - **60-second practice script (4 steps):** state your name and the function you wrote; run the program once; click the green Play button on `test_*.py`; say one thing you would improve.
     - **How to record:** use Zoom (start a meeting alone, share your screen, record to your computer) or any screen recorder you already own; Windows, macOS and Linux options listed side by side; test the microphone first.
     - **Technical checklist:** export as `.mp4`, keep text readable (increase PyCharm font size), close notifications, keep the file under the Moodle upload limit, name it `DAT7417_<StudentID>_Screencast.mp4` for the final version.
     - *"Common Drawbacks"* box: reading code aloud line by line instead of explaining intent; silent recordings; tiny fonts; recording the wrong monitor; running over five minutes.
5. **`W2_D2_Activities_Functions_and_Testing.md`**
   - *Purpose:* Consolidated student coding worksheet for Week 2, Day 2 (9 tiered problems **E1-E3**, **M1-M3**, **H1-H3** + 5 **Self-Study** tasks). Tasks that build on Day 1's Hard tier print the starting logic in the worksheet, so no student needs Day 1's Hard tasks first.
6. **`W2_D2_Solutions_Functions_and_Testing.md`** *(Released at end of Day 2)*
   - *Purpose:* Self-checking PEP 8-compliant solutions unlocked at the end of Saturday's session.
7. **`W3_PreRead_Lists_and_Dicts.md`** *(Bridge to Week 3)*
   - *Purpose:* 5-minute pre-read introducing Python `list` and `dict` literals ahead of Week 3 Day 1 (Data Structures).

---

## 1. How to Work With the Starter `.zip` & Automated Tests (Introduced in Part 2, Block 4)

Part 1 tasks use numbered standalone files with check values. From **Part 2, Block 4**, once `assert` and `pytest` have been taught, the remaining in-session and take-home coding tasks are bundled in **`W2_D2_Starter.zip`** (no GitHub required):

1. **Download & Unzip:** Download `W2_D2_Starter.zip` from Moodle and **extract** it to a normal folder on your computer.
2. **Open in PyCharm:** Go to **File -> Open** and select the extracted `W2_D2_Starter` folder.
3. **Install `pytest` in `.venv`:** PyCharm automatically creates a local project `.venv` and detects `requirements.txt`. Click the **"Install requirements"** banner at the top of the editor.
4. **Code & Verify:** Implement each `# TODO` function in the starter `.py` files, then click the **green Play button** next to the matching `test_*.py` file to run automated `pytest` verification.

---

## 2. Chronological Lesson Flow (Day 2)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Read `W2_D2_PreRead_Functions.md`; open PyCharm (`DAT7417_W2` project) | 1. Pre-Session Prep |
| **Part 1 - Block 1** | 20 mins | Functions (`def`), Parameters, `return` vs `print()` & Scope + Open `Functions` Cheat Sheet | 2. Core Content + 3. Cheat Sheet |
| **Part 1 - Block 2** | 25 mins | **Walkthrough 4A:** Refactor Day 1's `bmi_classifier.py` into `calc_bmi()` + `classify_bmi()` + deliberate `NoneType` bug | 2. Core Content (Walkthrough) |
| **Part 1 - Block 3** | 25 mins | Independent Practice Sprint 1: Easy & Medium Functions (`E1`, `M1`) as numbered files in `code-w2-s1/` | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | - |
| **Part 2 - Block 4** | 20 mins | Default Arguments, Docstrings & Basic Testing (`assert` / `pytest`) + Open `Basic_Testing` Cheat Sheet; first time opening `W2_D2_Starter.zip` in PyCharm | 2. Core Content + 3. Cheat Sheet |
| **Part 2 - Block 5** | 25 mins | **Walkthrough 4B:** Write `retail_utils.py` + run `test_retail_utils.py` via PyCharm's green Play button | 2. Core Content (Walkthrough) |
| **Part 2 - Block 6** | 30 mins | Independent Practice Sprint 2: Remaining Easy / Medium / Hard Tasks + Live Q&A | 4. Tiered Activities |
| **Part 2 - Block 7** | 15 mins | **Screencast Primer:** watch a 2-minute model clip, then record your own 60-second practice (finish at home if needed) | 5. Take-Home / Portfolio |
| **Wrap-Up** | 10 mins | Release Solutions + Week 2 Portfolio Milestone + Bridge to Week 3 | 4. Solutions + 5. Portfolio + 6. Bridge |
| **Extended Support** | +60 mins | Optional individualised troubleshooting (scope bugs, `.venv`/`pytest` setup, recording set-up, Medium/Hard tasks) | Extended Support |

---

## 3. Part 1 & Part 2 Granular Teaching Content

### Walkthrough 4A: `bmi_modular.py` (Part 1)
```python
def calculate_bmi(weight_kg, height_m):
    """Return BMI rounded to 1 decimal place."""
    return round(weight_kg / (height_m * height_m), 1)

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

### Screencast Primer Talking Points (Part 2, Block 7)
- **Why now:** Assessment 001 Part 4 includes a 3-5 minute screencast. Practising for one minute now means no first-time panic in Week 5.
- **Model clip (2 minutes):** shows the four-step practice script on `retail_utils.py`: introduce, run, run tests, one improvement.
- **Student task:** record 60 seconds using the primer's script and keep the clip for yourself (not submitted). Bring any recording problem to the Saturday clinic.

---

## 4. Expanded Tiered Activities (`W2_D2_Activities_Functions_and_Testing.md`)

### Easy Tier (Single-Purpose Functions with `return`)
1. **E1 - Clean Name Helper (`clean_name.py`):** Write `format_name(raw_name)` returning `.strip().title()` and verify with `test_clean_name.py`.
2. **E2 - Currency Converter Function (`fx_utils.py`):** Write `gbp_to_eur(amount, rate=1.17)` returning the converted value rounded to 2 decimal places.
3. **E3 - Pass/Fail Function (`exam_utils.py`):** Write `get_grade(score)` returning `"Distinction"`, `"Merit"`, `"Pass"`, or `"Fail"`.

### Medium Tier (Default Arguments, Validation Helpers & `assert` Tests)
1. **M1 - Positive Number Prompt (`input_helpers.py`):** Write `get_positive_float(prompt)` encapsulating the `while` validation loop from Walkthrough 3B so any script can reuse it.
2. **M2 - Clinic Triage Function (`triage_utils.py`):** Write `classify_triage(temp_c, pain_score)` from the rules printed in the worksheet (`Urgent` if temperature >= 39.0 or pain >= 8; `Standard` if temperature >= 37.5 or pain >= 5; otherwise `Low Priority`) and pass all 4 boundary tests.
3. **M3 - Unit Profit Calculator (`finance_utils.py`):** Write `calc_margin(revenue, cost)` returning both `profit` and `margin_pct` as a tuple (guarding against `revenue == 0`).

### Hard Tier (Multi-Function Composition & `pytest` Suite)
1. **H1 - Modular Retail Checkout (`checkout_app.py` + `test_checkout.py`):** Split discount calculation, delivery fee, and VAT into 3 pure functions, wire them into `main()`, and pass all 5 `pytest` tests.
2. **H2 - Fraud Screener Module (`fraud_utils.py` + `test_fraud.py`):** Build `is_suspicious(amount, is_intl)` and `risk_label(amount, is_intl)` passing edge-case tests (`1000`, `1000.01`, `5000`, `5000.01`).
3. **H3 - Savings Simulator Function (`savings_utils.py`):** Write `years_to_target(start, rate_pct, target, max_years=100)` returning the integer year count (or `-1` if unreachable within `max_years`). The worksheet prints the Day 1 simulation loop as a starting point.

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 - Refactor Week 1:** Convert any 2 scripts from Week 1 Day 2 (`temp_converter.py`, `bottle_packer.py`) into reusable functions with docstrings.
2. **Self-Study 2 - Leap Year Function + Tests:** Wrap Day 1's leap year logic into `is_leap_year(year)` returning `True`/`False` and test `1900`, `2000`, `2024`, `2025`.
3. **Self-Study 3 - Password Strength Checker:** Write `is_strong_password(pwd)` returning `True` only if length >= 8 and it contains at least one digit.
4. **Self-Study 4 - Scope & `None` Debug Challenge:** Fix a 12-line script with 3 deliberate bugs (a missing `return`, an unbound local variable, and a wrong default argument order).
5. **Self-Study 5 - Screencast Dress Rehearsal:** Re-record your 60-second clip until it is calm and clear. Check the font is readable and the microphone is audible.

---

## 6. Portfolio Milestone & Bridge to Week 3
- **Portfolio Milestone (Week 2):** Refactor your **Assessment 001** core calculations into modular, documented functions, add your first 3-5 `pytest` unit tests, and record your 60-second practice screencast.
- **Bridge to Week 3 (Monday, 5:00 PM):** Read `W3_PreRead_Lists_and_Dicts.md` (5 mins) as we transition to **~30% instruction / 70% independent lab work** on Python Data Structures.
