# Week 2, Day 1 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Monday, 5:00 PM (Purely Online via Zoom)  
**Topic:** Control Flow — Conditionals (`if`/`elif`/`else`), Boolean Logic (`and`/`or`/`not`), `for` & `while` Loops, Input Validation  
**Scaffolding Level:** Transitional (~50% guided walkthroughs / 50% independent practice — reduced handholding from Week 1)  
**Tooling:** **PyCharm** (exclusively)  
**Aligned Outcomes:** IC2, LO2 (*Systematic understanding of programming techniques using a high-level language*)  
**AI Boundary Reminder (Category B):** Students may use AI to explain a traceback or logic bug, not to generate full solutions for activities.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W2_D1_CheatSheet_Conditionals_and_Booleans.md`**
   - *Purpose:* Atomic reference for branching logic and boolean expressions with progressive real-world application ladders.
   - *Must Include:* Comparison operator table (`==`, `!=`, `<`, `>`, `<=`, `>=`); truth tables (`and`, `or`, `not`); **Progressive Branching Logic Applications (Simple -> Complex)** (Single `if` -> `if/else` -> `if/elif/else` -> Nested/Compound); **Progressive Boolean Expression Applications (Simple -> Complex)** (Single comparison -> Two-condition `and`/`or` -> Range & `not` -> Parenthesised multi-condition); *"Common Drawbacks"* box (`=` vs `==`, missing `:`, unreachable `elif` ordering, `if x == 1 or 2:` bug).
2. **`W2_D1_CheatSheet_Loops_and_Range.md`**
   - *Purpose:* Atomic reference for definite (`for`) and indefinite (`while`) iteration with progressive application ladders.
   - *Must Include:* `range(start, stop, step)` reference and `break`/`continue`; **Progressive Loop Applications (Simple -> Complex)** (Simple counter -> Accumulator -> `while` input validation -> Sentinel/Menu loop + `break`); *"Common Drawbacks"* box (off-by-one `range()`, infinite `while` loop + stopping in PyCharm, `ValueError` on text input).
3. **`W2_D1_Part2_Starter.zip`** *(Introduced in Part 2 — De Facto Standard Moving Forward)*
   - *Purpose:* Downloadable starter project folder for Part 2 loop activities and take-home practice (no GitHub required).
   - *Must Include:* `requirements.txt` (`pytest`), starter `.py` files with `# TODO` stubs, and pre-written `test_*.py` checks. **Exclude `.venv/`.**
4. **`W2_D1_Activities_Control_Flow.md`**
   - *Purpose:* Consolidated student coding worksheet for Week 2, Day 1 (9 tiered problems **E1–E3**, **M1–M3**, **H1–H3** + 4 **Self-Study** tasks).
5. **`W2_D1_Solutions_Control_Flow.md`** *(Released at end of Day 1)*
   - *Purpose:* Self-checking PEP 8-compliant solutions unlocked at the end of Monday's session.
6. **`W2_D2_PreRead_Functions.md`** *(Bridge to Day 2)*
   - *Purpose:* 5-minute pre-read introducing `def`, parameters, and `return` vs `print()` ahead of Saturday's session.

---

## 1. How to Work With the Starter `.zip` & Automated Tests (Introduced in Part 2)

Starting in **Part 2 of Week 2, Day 1**, activities are provided as a downloadable **Starter `.zip` pack** (`W2_D1_Part2_Starter.zip`) so you can verify your code automatically in PyCharm without needing GitHub:

1. **Download & Unzip:** Download `W2_D1_Part2_Starter.zip` from Moodle and **extract** it to a normal folder on your computer.
2. **Open in PyCharm:** Go to **File -> Open** and select the extracted folder.
3. **Install `pytest` in `.venv`:** PyCharm automatically creates a project-level `.venv` and detects `requirements.txt`. Click the **"Install requirements"** banner at the top of the editor.
4. **Code & Run Tests:** Fill in the `# TODO` sections in the starter `.py` files, then click the **green Play button** next to the matching `test_*.py` file to run automated checks.

---

## 2. Chronological Lesson Flow (Day 1)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Read `W2_PreRead_Comparison_Operators.md`; open PyCharm (`DAT7417_W2`) | 1. Pre-Session Prep |
| **Part 1 — Block 1** | 20 mins | Conditionals (`if`/`elif`/`else`) & Boolean Logic + Open `Conditionals` Cheat Sheet | 2. Core Content + 3. Cheat Sheet |
| **Part 1 — Block 2** | 25 mins | **Walkthrough 3A:** Upgrade Week 1's `bmi_calc.py` with full WHO categories + deliberate `elif` ordering bug | 2. Core Content (Walkthrough) |
| **Part 1 — Block 3** | 25 mins | Independent Practice Sprint 1: Easy & Medium Conditionals (`E1`, `M1`) | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | — |
| **Part 2 — Block 4** | 20 mins | `for` Loops, `range()`, `while` Validation + Demo opening `W2_D1_Part2_Starter.zip` in PyCharm | 2. Core Content + 3. Cheat Sheet |
| **Part 2 — Block 5** | 25 mins | **Walkthrough 3B:** `clinic_batch_intake.py` (`while` validation + `for` summary) + deliberate infinite loop stop | 2. Core Content (Walkthrough) |
| **Part 2 — Block 6** | 40 mins | Independent Practice Sprint 2 (using `W2_D1_Part2_Starter.zip` + automated tests) + Live Q&A | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release `W2_D1_Solutions_Control_Flow.md` + Portfolio Milestone + Bridge to Day 2 | 4. Solutions + 5. Portfolio + 6. Bridge |

---

## 3. Part 1 & Part 2 Granular Teaching Content

### Walkthrough 3A: `bmi_classifier.py` (Part 1)
```python
weight_kg = float(input("Weight (kg): "))
height_m = float(input("Height (m): "))
bmi = weight_kg / (height_m ** 2)

if bmi < 18.5:
    category = "Underweight"
elif bmi < 25.0:
    category = "Healthy"
elif bmi < 30.0:
    category = "Overweight"
else:
    category = "Obese"

print(f"BMI: {bmi:.1f} — Category: {category}")
```
*Deliberate Bug Exercise:* Temporarily swap `bmi < 30.0` above `bmi < 25.0` and ask students why `bmi = 22.0` prints `"Overweight"`.

### Walkthrough 3B: `clinic_batch_intake.py` (Part 2)
```python
num_patients = int(input("How many patients to log? "))
while num_patients <= 0:
    print("Please enter a positive number.")
    num_patients = int(input("How many patients to log? "))

high_bp_count = 0
for i in range(1, num_patients + 1):
    bp = int(input(f"Patient {i} systolic BP: "))
    if bp >= 140:
        high_bp_count += 1

print(f"Logged {num_patients} patients | High BP alerts: {high_bp_count}")
```
*Deliberate Bug Exercise:* Comment out the second `num_patients = int(...)` inside `while` to demonstrate an infinite loop and practise stopping it in PyCharm.

---

## 4. Expanded Tiered Activities (`W2_D1_Activities_Control_Flow.md`)

### Easy Tier (Single Conditionals & Simple `for` Loops)
1. **E1 — Exam Grade Band (`grade_band.py`):** Prompt for a score (0–100) and output `"Distinction"` (>=70), `"Merit"` (>=60), `"Pass"` (>=50), or `"Fail"`.
2. **E2 — Multiplication Table (`times_table.py`):** Ask for an integer `n` and use a `for` loop with `range(1, 13)` to print its 1–12 multiplication table.
3. **E3 — Even or Odd Counter (`even_odd.py`):** Loop through numbers 1 to 20 and print each number tagged as `"Even"` or `"Odd"` using `%`.

### Medium Tier (Compound Booleans & `while` Input Validation)
1. **M1 — Online Retail Delivery (`retail_checkout.py`):** Translate Week 1 Day 1's H1 pseudocode into Python (`>100` gets 10% off, `<50` adds £5 delivery, else free delivery) with input validation rejecting negative totals.
2. **M2 — PIN Retry Lockout (`pin_guard.py`):** Give a user up to 3 attempts in a `while` loop to enter `"4821"`; print `"Access Granted"` on match (`break`) or `"Account Locked"` after 3 failures.
3. **M3 — Daily Sales Accumulator (`sales_tracker.py`):** Use a `while` loop reading daily sales until the user enters `0` (sentinel value); print total sales, number of days, and average daily sale.

### Hard Tier (Nested Logic, Validation & Data Summaries)
1. **H1 — Clinic Triage Batch Processor (`triage_batch.py`):** Ask for `N` patients (validated `> 0`); for each patient read `temperature_c` and `pain_score` (1–10), classify `"Urgent"` / `"Standard"` / `"Low Priority"`, and print a final count of each priority tier.
2. **H2 — Fraud Transaction Screener (`fraud_screen.py`):** Loop until the user types `"quit"`; read transaction amount and `"Y"/"N"` for international; flag `"Review"` if `(amount > 1000 and is_intl == "Y") or amount > 5000`; print total flagged value at the end.
3. **H3 — Compound Savings Simulator (`savings_sim.py`):** Prompt for starting balance, annual interest rate (%), and target balance; use a `while` loop to simulate year-by-year growth and report how many years it takes to reach the target (with a `break` safety cap at 100 years).

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 — FizzBuzz Analytics:** Print 1–50, replacing multiples of 3 with `"Data"`, multiples of 5 with `"Flow"`, and both with `"DataFlow"`.
2. **Self-Study 2 — Leap Year Checker:** Write a boolean expression determining if a given year is a leap year (`(year % 4 == 0 and year % 100 != 0) or year % 400 == 0`).
3. **Self-Study 3 — Menu-Driven Calculator:** Build a `while True` console menu (`1. Add`, `2. Subtract`, `3. Quit`) that repeats until the user selects `3`.
4. **Self-Study 4 — Bug Hunt:** Fix 3 bugs in a provided loop snippet (off-by-one `range(1, 10)`, `=` inside `if`, and uninitialized accumulator).

---

## 6. Portfolio Milestone & Bridge to Day 2
- **Portfolio Milestone:** Identify where decision logic and loops will sit in your **Assessment 001** prototype (e.g., menu loop + input validation).
- **Bridge to Day 2 (Saturday, 9:00 AM):** Read `W2_D2_PreRead_Functions.md` (5 mins) to see how we package repeated code blocks into reusable functions.
