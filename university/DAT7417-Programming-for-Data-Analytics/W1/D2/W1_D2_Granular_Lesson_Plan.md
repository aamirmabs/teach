# Week 1, Day 2 - Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Saturday, 9:00 AM (+ Optional 60-Minute Individualised Support)  
**Topic:** PyCharm Setup, Variables, Data Types, PEP 8, Arithmetic Operators, `input()`, Type Casting, f-Strings & String Cleaning  
**Scaffolding Level:** High (~70% guided walkthroughs & handholding / 30% independent practice)  
**Tooling:** **PyCharm** (exclusively)  
**Aligned Outcomes:** IC2, LO2 (*Systematic understanding of programming techniques using a high-level language*)

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

All supporting handouts (exported as PDF for students) for Week 1, Day 2 are listed below with exact specifications of what must be written inside each file:

1. **`W1_D2_CheatSheet_PyCharm_Shortcuts.md`**
   - *Purpose:* Quick-start reference for navigating PyCharm without friction.
   - *Must Include:* Creating a new `.py` file, running the current file (`Shift+F10` / `Ctrl+R`), opening the Run console, commenting/uncommenting lines (`Ctrl+/`), and a 3-step guide to reading a red Python **Traceback** (read bottom line first -> check line number -> inspect typo/syntax).
2. **`W1_D2_CheatSheet_Variables_and_Types.md`**
   - *Purpose:* Atomic reference for core Python types and PEP 8 naming.
   - *Must Include:* Examples of `int`, `float`, `str`, `bool`, and `type()`; PEP 8 `snake_case` naming rules (valid vs. invalid identifiers); *"Common Drawbacks"* box (overwriting built-in names like `str`, `int`, `list`, `print`; case sensitivity `Total` vs `total`).
3. **`W1_D2_CheatSheet_Operators_Drawbacks.md`**
   - *Purpose:* Atomic reference for arithmetic operators and beginner pitfalls.
   - *Must Include:* Full operator table (`+`, `-`, `*`, `/`, `//`, `%`, `**`) with worked examples; operator precedence (PEMDAS) and using parentheses for clarity; *"Common Drawbacks"* box (`/` always returning `float` e.g. `10 / 2 == 5.0`, `"10" + "5" == "105"` string concatenation, `TypeError` when adding `str + int`, floating-point rounding quirks).
4. **`W1_D2_CheatSheet_Input_and_Casting.md`**
   - *Purpose:* Atomic reference for capturing user input and converting types safely.
   - *Must Include:* `input()` syntax; explicit casting with `int()`, `float()`, `str()`; side-by-side Wrong vs. Right examples; *"Common Drawbacks"* box (forgetting `input()` always returns `str`; `ValueError` when casting non-numeric text or decimals like `int("12.5")`).
5. **`W1_D2_CheatSheet_FStrings.md`**
   - *Purpose:* Dedicated quick reference solely for Python f-string formatting.
   - *Must Include:* Basic interpolation `f"Hello {name}"`; decimal precision `:.2f`; thousands separators `:,.2f`; percentage formatting `:.1%`; column alignment (`:<20`, `:>10`); *"Common Drawbacks"* box (forgetting the leading `f`, mismatched quotes inside braces, putting commas in the wrong order).
6. **`W1_D2_CheatSheet_String_Methods.md`**
   - *Purpose:* Atomic reference for cleaning messy text input.
   - *Must Include:* `.strip()`, `.lower()`, `.upper()`, `.title()`, `.replace()`, and method chaining (`input(...).strip().title()`); *"Common Drawbacks"* box (strings are immutable - calling `name.strip()` without reassigning `name = name.strip()` does nothing).
7. **`W1_D2_Activities_Python_Basics.md`**
   - *Purpose:* Consolidated student coding worksheet for Day 2.
   - *Must Include:* All 9 tiered coding problems (**E1–E3**, **M1–M3**, **H1–H3**) with sample inputs and expected console outputs, plus the 4 **Additional Independent Practice Bank** tasks (`Self-Study 1–4`).
8. **`W1_D2_Solutions_Python_Basics.md`** *(Released at end of Day 2)*
   - *Purpose:* Self-checking PEP 8-compliant Python solutions unlocked at the end of Saturday's session.
   - *Must Include:* Complete, commented `.py` solutions for E1–E3, M1–M3, H1–H3, and Self-Study 1–4.
9. **`W2_PreRead_Comparison_Operators.md`** *(Bridge to Week 2)*
   - *Purpose:* 5-minute pre-read introducing `==`, `!=`, `<`, `>`, `<=`, `>=` and boolean results (`True`/`False`) ahead of Week 2 Day 1 (Conditionals).

---

## 1. Chronological Lesson Flow (Day 2)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Open PyCharm (`DAT7417_W1` project); have Day 1 pseudocode ready | 1. Pre-Session Prep |
| **Part 1 - Block 1** | 15 mins | Guided PyCharm Tour + Open `PyCharm_Shortcuts` Cheat Sheet | 2. Core Content + 3. Cheat Sheet |
| **Part 1 - Block 2** | 25 mins | Variables, Types, PEP 8 & Operators + Open Atomic Cheat Sheets | 2. Core Content + 3. Cheat Sheet |
| **Part 1 - Block 3** | 25 mins | **Walkthrough 2A:** `clinic_stats.py` + Deliberate `NameError` Fix | 2. Core Content (Walkthrough) |
| **Break** | 15 mins | Screen break | - |
| **Part 2 - Block 4** | 25 mins | `input()`, Casting, **f-Strings** & String Cleaning + Atomic Cheat Sheets | 2. Core Content + 3. Cheat Sheet |
| **Part 2 - Block 5** | 25 mins | **Walkthrough 2B:** `profit_calc.py` (Interactive Margin Calculator) | 2. Core Content (Walkthrough) |
| **Part 2 - Block 6** | 35 mins | Tiered In-Session Activities (Easy / Medium / Hard) | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release Solutions + Week 1 Portfolio Milestone + Bridge to Week 2 | 5. Portfolio + 6. Bridge |
| **Extended Support** | +60 mins | Optional individualised troubleshooting (PyCharm, casting, Medium/Hard tasks) | Extended Support |

---

## 2. Part 1 - PyCharm, Variables, Data Types & Operators

### 2.1 Walkthrough 2A: `clinic_stats.py`
```python
clinic_name = "Northside Health"
patients_seen = 18
fee_per_patient = 45.50
hours_open = 8

total_revenue = patients_seen * fee_per_patient
avg_per_hour = total_revenue / hours_open
print("Clinic:", clinic_name, "| Revenue:", total_revenue, "| Avg/hr:", avg_per_hour)
```
*(Follow with deliberate `NameError` typo exercise.)*

---

## 3. Part 2 - User Input, Type Casting, f-Strings & String Cleaning

### 3.1 Walkthrough 2B: `profit_calc.py`
```python
product_name = input("Enter product name: ").strip().title()
revenue = float(input("Enter total revenue (£): "))
cost = float(input("Enter total cost (£): "))

profit = revenue - cost
margin_pct = (profit / revenue) * 100

print(f"\n{product_name}: Profit = £{profit:,.2f} ({margin_pct:.1f}% margin)")
```

---

## 4. Expanded Tiered In-Session Activities (`W1_D2_Activities_Python_Basics.md`)

### Easy Tier (Variables, `input()`, Clean f-Strings)
1. **E1 - Student Profile Card (`profile_card.py`):** Prompt for full name, module code, and target score; clean name with `.strip().title()` and code with `.strip().upper()`; print a 3-line f-string card.
2. **E2 - Clinic Appointment Confirmation (`appt_confirm.py`):** Ask for patient name, doctor name, and appointment time; clean whitespace and print a polite formatted confirmation message.
3. **E3 - Simple Currency Converter (`gbp_to_eur.py`):** Ask for an amount in GBP (`float`), convert to EUR using rate `1.17`, and print both to 2 decimal places.

### Medium Tier (Formulas, Casting, Modulo/Floor Division)
1. **M1 - Temperature Converter (`temp_converter.py`):** Convert Celsius (`float`) to Fahrenheit (`F = (C * 9 / 5) + 32`) formatted to 1 decimal place.
2. **M2 - Business Unit Cost & Margin (`unit_cost.py`):** Ask for total batch cost (£), units produced (`int`), and selling price per unit (£); output cost per unit, profit per unit, and total batch profit.
3. **M3 - Water Bottle Packer (`bottle_packer.py`):** Translate Day 1's water bottle problem into Python using `//` and `%` to show how many full 500 ml bottles are filled and how many millilitres remain.

### Hard Tier (Multi-Input Formatting & Data Cleaning)
1. **H1 - Multi-Line Retail Receipt (`receipt.py`):** Capture 3 items (name, price, qty), clean names with `.strip().title()`, compute line totals, subtotal, 20% VAT, and grand total, and print an aligned receipt (`<20`, `>8.2f`).
2. **H2 - Messy Survey Cleaner (`clean_survey.py`):** Prompt for a messy string like `"  £1,250.50  "`, strip spaces, remove `"£"` and `","` using `.replace()`, cast to `float`, and compute a 15% service fee.
3. **H3 - Fuel Efficiency & Trip Cost (`trip_cost.py`):** Ask for distance (miles), car MPG, and fuel price per litre (£); convert gallons to litres (`1 UK gallon = 4.54609 L`) and print litres needed, total trip cost, and cost per mile.

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 - BMI Calculator in Python:** Convert Day 1's BMI pseudocode into `bmi_calc.py` (calculation + formatted f-string output to 1 decimal place).
2. **Self-Study 2 - Time Converter:** Ask for total minutes (e.g., `145`) and use `//` and `%` to print `"2 hours and 25 minutes"`.
3. **Self-Study 3 - Split the Bill:** Ask for total restaurant bill, tip percentage, and number of diners; print each person's share to 2 decimal places.
4. **Self-Study 4 - Debug Challenge:** Fix a 6-line script containing 3 deliberate bugs (missing `f` in an f-string, uncast `input()` string addition, and a `NameError`).

---

## 6. Portfolio Milestone & Bridge to Week 2
- **Portfolio Milestone (Week 1):** Draft **Part 1 of Assessment 001 (Design Specification, 15%)**.
- **Bridge to Week 2:** Read `W2_PreRead_Comparison_Operators.md` before next Monday 5:00 PM.
