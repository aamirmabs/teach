# Week 1, Day 2 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Saturday, 9:00 AM (+ Optional 60-Minute Individualised Support)  
**Topic:** PyCharm Setup, Variables, Data Types, PEP 8, Arithmetic Operators, `input()`, Type Casting, f-Strings & String Cleaning  
**Scaffolding Level:** High (~70% guided walkthroughs & handholding / 30% independent practice)  
**Tooling:** **PyCharm** (exclusively)  
**Aligned Outcomes:** IC2, LO2

---

## PART 1: PYCHARM, VARIABLES, DATA TYPES & OPERATORS

### 1.1 PyCharm Orientation & Core Python Basics
- **PyCharm (`W1_D2_CheatSheet_PyCharm_Shortcuts.md`):** Project tree, editor, Run button, reading tracebacks (bottom line first).
- **Variables & Types (`W1_D2_CheatSheet_Variables_and_Types.md`):** `int`, `float`, `str`, `bool`, `type()`, PEP 8 `snake_case`. *Drawback:* Never overwrite built-ins (`str`, `int`, `list`).
- **Operators (`W1_D2_CheatSheet_Operators_Drawbacks.md`):** `+`, `-`, `*`, `/` (always `float`), `//`, `%`, `**`. *Drawbacks:* `"10" + "5" == "105"`, `10 / 2 == 5.0`.

### 1.2 Walkthrough 2A: `clinic_stats.py`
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

## PART 2: USER INPUT, TYPE CASTING, f-STRINGS & STRING CLEANING

### 2.1 `input()`, Casting, f-Strings & String Cleaning
- **Input & Casting (`W1_D2_CheatSheet_Input_and_Casting.md`):** `input()` always returns `str`; cast with `int()` or `float()`.
- **f-Strings (`W1_D2_CheatSheet_FStrings.md`):** `f"£{price:,.2f}"`, `f"{margin:.1%}"`, alignment `f"{item:<20}"`.
- **String Methods (`W1_D2_CheatSheet_String_Methods.md`):** `.strip()`, `.lower()`, `.upper()`, `.title()`, `.replace()`.

### 2.2 Walkthrough 2B: `profit_calc.py`
```python
product_name = input("Enter product name: ").strip().title()
revenue = float(input("Enter total revenue (£): "))
cost = float(input("Enter total cost (£): "))

profit = revenue - cost
margin_pct = (profit / revenue) * 100

print(f"\n{product_name}: Profit = £{profit:,.2f} ({margin_pct:.1f}% margin)")
```

---

## EXPANDED TIERED IN-SESSION ACTIVITIES (`W1_D2_Activities_Python_Basics.md`)

### Easy Tier (Variables, `input()`, Clean f-Strings)
1. **E1 — Student Profile Card (`profile_card.py`):** Prompt for full name, module code, and target score; clean name with `.strip().title()` and code with `.strip().upper()`; print a 3-line f-string card.
2. **E2 — Clinic Appointment Confirmation (`appt_confirm.py`):** Ask for patient name, doctor name, and appointment time; clean whitespace and print a polite formatted confirmation message.
3. **E3 — Simple Currency Converter (`gbp_to_eur.py`):** Ask for an amount in GBP (`float`), convert to EUR using rate `1.17`, and print both to 2 decimal places.

### Medium Tier (Formulas, Casting, Modulo/Floor Division)
1. **M1 — Temperature Converter (`temp_converter.py`):** Convert Celsius (`float`) to Fahrenheit (`F = (C * 9 / 5) + 32`) formatted to 1 decimal place.
2. **M2 — Business Unit Cost & Margin (`unit_cost.py`):** Ask for total batch cost (£), units produced (`int`), and selling price per unit (£); output cost per unit, profit per unit, and total batch profit.
3. **M3 — Water Bottle Packer (`bottle_packer.py`):** Translate Day 1's water bottle problem into Python using `//` and `%` to show how many full 500 ml bottles are filled and how many millilitres remain.

### Hard Tier (Multi-Input Formatting & Data Cleaning)
1. **H1 — Multi-Line Retail Receipt (`receipt.py`):** Capture 3 items (name, price, qty), clean names with `.strip().title()`, compute line totals, subtotal, 20% VAT, and grand total, and print an aligned receipt (`<20`, `>8.2f`).
2. **H2 — Messy Survey Cleaner (`clean_survey.py`):** Prompt for a messy string like `"  £1,250.50  "`, strip spaces, remove `"£"` and `","` using `.replace()`, cast to `float`, and compute a 15% service fee.
3. **H3 — Fuel Efficiency & Trip Cost (`trip_cost.py`):** Ask for distance (miles), car MPG, and fuel price per litre (£); convert gallons to litres (`1 UK gallon = 4.54609 L`) and print litres needed, total trip cost, and cost per mile.

---

## ADDITIONAL INDEPENDENT PRACTICE BANK (TAKE-HOME)
1. **Self-Study 1 — BMI Calculator in Python:** Convert Day 1's BMI pseudocode into `bmi_calc.py` (just the calculation + formatted f-string output to 1 decimal place; we add the `if` check in Week 2).
2. **Self-Study 2 — Time Converter:** Ask for a total number of minutes (e.g., `145`) and use `//` and `%` to print `"2 hours and 25 minutes"`.
3. **Self-Study 3 — Split the Bill:** Ask for total restaurant bill, tip percentage (e.g., `12.5`), and number of diners; print each person's share formatted to 2 decimal places.
4. **Self-Study 4 — Debug Challenge:** Fix a 6-line script containing 3 deliberate bugs (missing `f` in an f-string, uncast `input()` string addition, and a `NameError`).

---

## PORTFOLIO MILESTONE & BRIDGE TO WEEK 2
- **Portfolio Milestone (Week 1):** Draft **Part 1 of Assessment 001 (Design Specification, 15%)**.
- **Bridge to Week 2:** Read `W2_PreRead_Comparison_Operators.md` (`==`, `!=`, `<`, `>`, `<=`, `>=`) before next Monday 5:00 PM.
