# Week 1, Day 2 - Activities: Python Basics in PyCharm
**Module:** DAT7417 | **Tool:** PyCharm (`DAT7417_W1` project)

Work through the tiers at your own pace. Start with **Easy** to build rhythm, then move to **Medium** and **Hard**. Solutions will be released at the end of the session.

---

## Easy Tier (Variables, `input()`, Clean f-Strings)

### E1 - Student Profile Card (`profile_card.py`)
Prompt for a student's full name, module code, and target score (integer). Clean the name with `.strip().title()` and the module code with `.strip().upper()`. Print a neat 3-line f-string card.
- *Sample input:* `"  asha khan "`, `" dat7417 "`, `85`
- *Expected output:*
  ```text
  Student: Asha Khan
  Module:  DAT7417
  Target:  85%
  ```

### E2 - Clinic Appointment Confirmation (`appt_confirm.py`)
Prompt for patient name, doctor name, and appointment time (e.g. `"14:30"`). Clean whitespace and print a polite formatted confirmation message.

### E3 - Simple Currency Converter (`gbp_to_eur.py`)
Prompt for an amount in GBP (`float`), convert to EUR using rate `1.17`, and print both values formatted to 2 decimal places (e.g. `£100.00 = €117.00`).

---

## Medium Tier (Formulas, Casting, Modulo & Floor Division)

### M1 - Temperature Converter (`temp_converter.py`)
Prompt for a temperature in Celsius (`float`), convert to Fahrenheit using `F = (C * 9 / 5) + 32`, and print to 1 decimal place.
- *Check:* `0°C → 32.0°F`, `100°C → 212.0°F`.

### M2 - Business Unit Cost & Margin (`unit_cost.py`)
Prompt for total batch cost (£), units produced (`int`), and selling price per unit (£). Output:
- Cost per unit (£, 2 decimals)
- Profit per unit (£, 2 decimals)
- Total batch profit (£, thousands comma + 2 decimals)

### M3 - Water Bottle Packer (`bottle_packer.py`)
Translate the water bottle problem from the design session into Python: prompt for total water in millilitres (`int`), then use `//` and `%` to print how many full `500 ml` bottles are filled and how many millilitres remain.
- *Check:* `3200 ml → 6 full bottles, 200 ml remaining`.

---

## Hard Tier (Multi-Input Formatting & Data Cleaning)

### H1 - Multi-Line Retail Receipt (`receipt.py`)
Capture 3 items (each with name, unit price, and integer quantity). Clean names with `.strip().title()`, compute line totals, subtotal, 20% VAT, and grand total, and print an aligned receipt using `:<20` and `:>8.2f`.

### H2 - Messy Survey Cleaner (`clean_survey.py`)
Prompt for a messy currency string such as `"  £1,250.50  "`. Strip spaces, remove `"£"` and `","` with `.replace()`, cast to `float`, and print the cleaned amount plus a 15% service fee (both to 2 decimal places).

### H3 - Fuel Efficiency & Trip Cost (`trip_cost.py`)
Prompt for distance (miles), car fuel efficiency (MPG), and fuel price per litre (£). Convert UK gallons to litres (`1 UK gallon = 4.54609 L`) and print litres needed (2 decimals), total trip cost (£, 2 decimals), and cost per mile (£, 2 decimals).

---

## Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 - BMI Calculator (`bmi_calc.py`):** Convert the BMI pseudocode from the design session into Python (calculation + formatted output to 1 decimal place).
2. **Self-Study 2 - Time Converter (`time_convert.py`):** Prompt for total minutes (e.g. `145`) and use `//` and `%` to print `"2 hours and 25 minutes"`.
3. **Self-Study 3 - Split the Bill (`split_bill.py`):** Prompt for total bill (£), tip percentage, and number of diners; print each person's share to 2 decimal places.
4. **Self-Study 4 - Debug Challenge:** Fix these 3 bugs in a new file:
   ```python
   price = input("Price: ")
   total = price + 10
   print("Total is £{totl:.2f}")
   ```
