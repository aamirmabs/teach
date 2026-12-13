# Week 2, Day 1 Activities: Decisions and Loops

Nine tiered tasks and four take-home tasks. Every task gives a **check value**: an input and the exact output you should see. Run your code with the check values before you say it is done.

**How to work**

- Easy: fill in the blanks and change the code
- Medium: fix broken code. A new problem may appear after each fix, and some problems give no red error at all
- Hard: build from a blank file, using the cheat sheets
- Chat signals: `ran it`, `stuck`, `fixed it`
- AI use (Category B): you may ask an AI tool to explain an error message or a bug. Do not ask it to write your solution
- Solutions are released after the session in `W2_D1_Solutions_Control_Flow.md`

Code files are in `S1/code-w2-s1/activities/` (Part 1) and `S2/code-w2-s2/activities/` (Part 2).

---

## Easy Tier (fill in and change)

### E1. Exam Grade Band (`01_e1_grade_band.py`, Part 1)
Fill the 3 blanks so a score gives `Distinction` (70 or more), `Merit` (60 or more), `Pass` (50 or more) or `Fail`.

| Input | Output |
| --- | --- |
| `72` | `Distinction` |
| `65` | `Merit` |
| `50` | `Pass` |
| `49` | `Fail` |

### E2. Multiplication Table (`01_e2_times_table.py`, Part 2)
Fill the 2 blanks so a `for` loop prints the 1 to 12 table for a number. For `7`, the first line is `7 x 1 = 7` and the last line is `7 x 12 = 84`.

### E3. Even or Odd (`02_e3_even_or_odd.py`, Part 1)
Fill the blank so the program says whether a number is even or odd. `7` gives `7 is Odd`. `20` gives `20 is Even`.

---

## Medium Tier (fix-it files)

### M1. BMI Fix-It (`03_m1_bmi_fix.py`, Part 1)
3 problems, one with no red error. Check values:

| Weight | Height | Output |
| --- | --- | --- |
| `72` | `1.75` | `BMI: 23.5 - Category: Healthy` |
| `50` | `1.8` | `BMI: 15.4 - Category: Underweight` |
| `95` | `1.7` | `BMI: 32.9 - Category: Obese` |

### M2. PIN Guard Fix-It (`02_m2_pin_guard_fix.py`, Part 2)
2 problems. One makes the program ask for ever, so stop it with the red Stop square. The other gives a wrong result with no error. Three wrong PINs must give exactly 3 prompts and then `Account Locked`. `1`, `2`, `4821` must give `Access Granted`.

### M3. Sales Total Fix-It (`03_m3_sales_total_fix.py`, Part 2)
2 problems. One gives red text and one gives a wrong total. Five days of `100` must give `Total sales: 500.0`.

---

## Hard Tier (build from a blank file)

### H1. Retail Checkout (`checkout.py`)
Ask for an order total. If it is negative, say `Total cannot be negative.` and ask again. Over 100 gets 10% off. Under 50 adds 5.00 delivery. Anything else is unchanged. Print `Final total:` and the amount with 2 decimal places.

| Input | Output |
| --- | --- |
| `120` | `Final total: 108.00` |
| `30` | `Final total: 35.00` |
| `75` | `Final total: 75.00` |
| `100` | `Final total: 100.00` |
| `50` | `Final total: 50.00` |
| `49.99` | `Final total: 54.99` |
| `-5` then `75` | the message once, then `Final total: 75.00` |

### H2. Triage Batch (`triage_batch.py`)
Ask how many patients (ask again until it is above 0). For each patient read a temperature (decimal) and a pain score (whole number). Classify:

- `Urgent` if the temperature is 39.0 or more, or the pain score is 8 or more
- `Standard` if not urgent and the temperature is 37.5 or more, or the pain score is 5 or more
- `Low Priority` otherwise

Print one final line in the shape `Urgent: 2 | Standard: 1 | Low Priority: 1`, using your own counts.

Check values:

- 4 patients with (temperature, pain) of `39.5` `3`, `37.0` `8`, `37.6` `2`, `36.5` `4` gives `Urgent: 2 | Standard: 1 | Low Priority: 1`
- 4 patients with `39.0` `1`, `37.5` `1`, `36.0` `5`, `36.0` `4` gives `Urgent: 1 | Standard: 2 | Low Priority: 1`

### H3. Savings Simulator (`savings_sim.py`)
Ask for a starting balance, an annual rate in percent and a target balance. Use a `while` loop to add one year of interest at a time, and stop at the target or after 100 years. Print `Years: 4, balance: 1,215.51` style output, or `Target not reached within 100 years`.

| Balance, rate, target | Output |
| --- | --- |
| `1000`, `5`, `1200` | `Years: 4, balance: 1,215.51` |
| `1000`, `0`, `1200` | `Target not reached within 100 years` |
| `1000`, `5`, `1000` | `Years: 0, balance: 1,000.00` |

Hint: the cheat sheet shows the `while` condition. Join two conditions with `and`.

---

## Take-Home Practice

### Self-Study 1. FizzBuzz Analytics
Print the numbers 1 to 50. Replace multiples of 3 with `Data`, multiples of 5 with `Flow`, and multiples of both with `DataFlow`. Line 9 is `Data`, line 10 is `Flow`, line 15 is `DataFlow`.

### Self-Study 2. Leap Year Checker
Write one boolean expression that is `True` for a leap year. A leap year divides by 4, except years that divide by 100, unless they also divide by 400. `1900` is `False`, `2000` is `True`, `2024` is `True`, `2025` is `False`.

### Self-Study 3. Bug Hunt (`S2/code-w2-s2/activities/04_selfstudy_bug_hunt.py`)
3 problems, and only the first gives red text. The finished program prints the squares of 1 to 10, adds `A perfect hundred` after `10 squared is 100`, and ends with `Total: 385`.

### Self-Study 4. Fraud Screener
Uses `while True` and `break`, taught in the support sheet `03-support-loop-control-break-continue.md`. Keep asking for an amount until the user types `quit`. For each amount, ask `Y` or `N` for international. Flag `Review` if the amount is over 1000 **and** international, or if the amount is over 5000. Print the flagged total at the end. `500` `N`, `1500` `Y`, `6000` `N`, `quit` gives `Flagged total: 7500.0`.

---

## Support Sheet Exercises

The three concept and support sheets each end with practice exercises. Their answers are in the solutions sheet.
