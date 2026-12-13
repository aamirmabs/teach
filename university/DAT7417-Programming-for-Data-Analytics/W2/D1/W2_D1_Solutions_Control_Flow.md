# Week 2, Day 1 Solutions: Decisions and Loops

Released at the end of the session. Try each task first. Every solution below was run in Python 3.12 and the output shown is real. For each bug, the notes say what it was and how to spot it, including the bugs that gave no red text.

---

## In-session fix-it files

### `03_fixit_equals.py` (3 problems, Part 1)

```python
patients_seen = 18

if patients_seen == 18:
    print("Exactly 18 patients")

if patients_seen > 10:
    print("More than 10")

if patients_seen < 20:
    print("Fewer than 20")
```

```text
Exactly 18 patients
More than 10
Fewer than 20
```

1. `=` stores a value. The question needs `==`. Python says `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`
2. The second `if` had no colon: `SyntaxError: expected ':'`
3. The third `print` had no indentation: `IndentationError: expected an indented block after 'if' statement on line 9`

### `05_fixit_bmi_order.py` (1 problem, no red text)

Swap the two middle branches so the smaller limit comes first: `elif bmi < 25.0` before `elif bmi < 30.0`. `72` and `1.75` now gives `BMI: 23.5 - Category: Healthy`. Before the fix it gave `Overweight`, because `23.5` is under `30.0` and the first true question wins.

### `02_fixit_off_by_one.py` (2 problems, Part 2)

```python
total = 0
for i in range(1, 6):
    total = total + i
print(total)
```

```text
15
```

1. `total` was never set. Python says `NameError: name 'total' is not defined`
2. After that fix, `range(1, 5)` stops at 4 and the answer is `10`. No red text. Change it to `range(1, 6)`

### `03_fixit_infinite_loop.py` (1 problem, Part 2)

The loop stored the new answer in `answer`, so `num_patients` never changed. Write `num_patients = int(input(...))` inside the loop. `0` then `3` prints `Logged 3`.

---

## Easy Tier

### E1. Exam Grade Band

```python
score = int(input("Score (0-100): "))

if score >= 70:
    print("Distinction")
elif score >= 60:
    print("Merit")
elif score >= 50:
    print("Pass")
else:
    print("Fail")
```

`72` gives `Distinction`, `65` gives `Merit`, `50` gives `Pass`, `49` gives `Fail`. The blanks are `70`, `60` and `50`.

### E2. Multiplication Table

```python
n = int(input("Table for which number? "))

for i in range(1, 13):
    print(n, "x", i, "=", n * i)
```

For `7` the output runs from `7 x 1 = 7` to `7 x 12 = 84`. The first blank is `13` because the stop number is never included. The second blank is `i`.

### E3. Even or Odd

```python
number = int(input("Number: "))

if number % 2 == 0:
    print(number, "is Even")
else:
    print(number, "is Odd")
```

`7` gives `7 is Odd` and `20` gives `20 is Even`. The blank is `2`.

---

## Medium Tier

### M1. BMI Fix-It

Three problems:

1. `if bmi < 18.5` has no colon. `SyntaxError: expected ':'`
2. `catagory` in the last line is a typo. `NameError: name 'catagory' is not defined`
3. The `< 30.0` branch is above the `< 25.0` branch. **No red text**, but `72` and `1.75` gives `Overweight` instead of `Healthy`

```python
if bmi < 18.5:
    category = "Underweight"
elif bmi < 25.0:
    category = "Healthy"
elif bmi < 30.0:
    category = "Overweight"
else:
    category = "Obese"

print(f"BMI: {bmi:.1f} - Category: {category}")
```

`72`, `1.75` gives `BMI: 23.5 - Category: Healthy`. `50`, `1.8` gives `BMI: 15.4 - Category: Underweight`. `95`, `1.7` gives `BMI: 32.9 - Category: Obese`.

### M2. PIN Guard Fix-It

```python
correct_pin = "4821"
attempts = 0
pin = ""

while pin != correct_pin and attempts < 3:
    pin = input("PIN: ")
    attempts = attempts + 1

if pin == correct_pin:
    print("Access Granted")
else:
    print("Account Locked")
```

1. Nothing changed `attempts` inside the loop, so a wrong PIN was asked for ever. The fix is the line `attempts = attempts + 1`
2. With `attempts <= 3` there were **4** prompts, not 3. No red text. The fix is `attempts < 3`

`1`, `2`, `3` gives three prompts then `Account Locked`. `1`, `2`, `4821` gives `Access Granted`.

### M3. Sales Total Fix-It

```python
days = int(input("How many days? "))
total = 0
for day in range(1, days + 1):
    sales = float(input(f"Sales for day {day}: "))
    total = total + sales
print(f"Total sales: {total}")
```

1. `total` was not set before the loop: `NameError: name 'total' is not defined`
2. `range(1, days)` stops one day early. With the fix to the first problem alone, five days of `100` gave `Total sales: 400.0`. No red text. The fix is `range(1, days + 1)`

Five days of `100` gives `Total sales: 500.0`.

---

## Hard Tier

### H1. Retail Checkout

```python
total = float(input("Order total: "))
while total < 0:
    print("Total cannot be negative.")
    total = float(input("Order total: "))

if total > 100:
    final = total * 0.90
elif total < 50:
    final = total + 5.00
else:
    final = total

print(f"Final total: {final:.2f}")
```

`120` gives `Final total: 108.00`. `30` gives `Final total: 35.00`. `75` gives `75.00`. `100` gives `100.00` and `50` gives `50.00`, because the two limits are strict. `49.99` gives `54.99`. `-5` then `75` shows the message once, then `Final total: 75.00`.

### H2. Triage Batch

```python
num_patients = int(input("How many patients? "))
while num_patients <= 0:
    print("Please enter a positive number.")
    num_patients = int(input("How many patients? "))

urgent = 0
standard = 0
low = 0
for i in range(1, num_patients + 1):
    temp = float(input(f"Patient {i} temperature: "))
    pain = int(input(f"Patient {i} pain score (1-10): "))
    if temp >= 39.0 or pain >= 8:
        urgent = urgent + 1
    elif temp >= 37.5 or pain >= 5:
        standard = standard + 1
    else:
        low = low + 1

print(f"Urgent: {urgent} | Standard: {standard} | Low Priority: {low}")
```

First check set gives `Urgent: 2 | Standard: 1 | Low Priority: 1`. The second set gives `Urgent: 1 | Standard: 2 | Low Priority: 1`. The `Urgent` test is first, so a patient who is both urgent and standard is counted once.

### H3. Savings Simulator

```python
balance = float(input("Starting balance: "))
rate = float(input("Annual rate (%): "))
target = float(input("Target balance: "))

years = 0
while balance < target and years < 100:
    balance = balance * (1 + rate / 100)
    years = years + 1

if balance < target:
    print("Target not reached within 100 years")
else:
    print(f"Years: {years}, balance: {balance:,.2f}")
```

`1000`, `5`, `1200` gives `Years: 4, balance: 1,215.51`. `1000`, `0`, `1200` gives `Target not reached within 100 years`. `1000`, `5`, `1000` gives `Years: 0, balance: 1,000.00`.

---

## Take-Home Practice

### Self-Study 1. FizzBuzz Analytics

```python
for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("DataFlow")
    elif i % 3 == 0:
        print("Data")
    elif i % 5 == 0:
        print("Flow")
    else:
        print(i)
```

Line 9 is `Data`, line 10 is `Flow` and line 15 is `DataFlow`. The test for **both** must come first, or `15` would stop at the first branch and print `Data`.

### Self-Study 2. Leap Year Checker

```python
year = int(input("Year: "))
is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
print(year, is_leap)
```

`1900 False`, `2000 True`, `2024 True`, `2025 False`.

### Self-Study 3. Bug Hunt

1. `if square = 100:` needs `==`. `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`
2. `range(1, 10)` stops at 9, so `10 squared is 100` never prints. **No red text**
3. `total` is never updated, so it prints `Total: 0`. **No red text**. Add `total = total + square` inside the loop

```python
total = 0
for n in range(1, 11):
    square = n * n
    print(n, "squared is", square)
    if square == 100:
        print("A perfect hundred")
    total = total + square
print("Total:", total)
```

The last three lines are `10 squared is 100`, `A perfect hundred` and `Total: 385`.

### Self-Study 4. Fraud Screener

```python
flagged_total = 0
while True:
    text = input("Amount (or quit): ")
    if text == "quit":
        break
    amount = float(text)
    international = input("International (Y/N)? ")
    if (amount > 1000 and international == "Y") or amount > 5000:
        print("Review")
        flagged_total = flagged_total + amount
print(f"Flagged total: {flagged_total}")
```

`500` `N`, `1500` `Y`, `6000` `N`, `quit` prints `Review` twice and then `Flagged total: 7500.0`. The input is read as text first, so `quit` can be tested before `float()` is applied.

---

## Support Sheet Exercises

### Conditionals concept sheet

1. Prints `B`. `12` is not over `20`, but it is over `10`, and Python stops at the first true branch.
2. The `if` line. `if x = 5:` stores a value, so write `if x == 5:`.
3. A ticket price:

```python
age = int(input("Age: "))
if age < 5:
    print("Free")
elif age < 16:
    print("4 pounds")
else:
    print("8 pounds")
```

Age `4` gives `Free`, `10` gives `4 pounds`, `30` gives `8 pounds`.

### Loops concept sheet

1. Prints `2`, `5`, `8`, each on its own line. The range starts at 2, jumps by 3 and stops before 10.
2. `range(1, 5)` stops at 4. Use `range(1, 6)`.
3. A number from 1 to 10:

```python
number = int(input("Number from 1 to 10: "))
while number < 1 or number > 10:
    print("Out of range.")
    number = int(input("Number from 1 to 10: "))
print("Accepted", number)
```

`0`, `11`, `7` shows `Out of range.` twice, then `Accepted 7`.

### Loop-control support sheet

1. Prints `1`, `2`, `4`, `5`. `continue` skips only the pass where `i` is 3.
2. Sales until `0`:

```python
total = 0
days = 0
while True:
    sales = float(input("Sales (0 to stop): "))
    if sales == 0:
        break
    total = total + sales
    days = days + 1
print(f"Total: {total} over {days} days")
```

`100`, `250`, `0` prints `Total: 350.0 over 2 days`.

3. The fraud screener is the same as Self-Study 4 above.
