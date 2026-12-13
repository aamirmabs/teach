# Week 2, Day 1 - Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Monday, 14 December 2026, 5:00 PM (Purely Online via Zoom)  
**Topic:** Decisions and Repetition - Comparisons, `if` / `elif` / `else`, `and` / `or` / `not`, `for` with `range()`, `while` with Input Validation  
**Scaffolding Level:** Transitional (~50% guided walkthroughs / 50% independent practice)  
**Tooling:** **PyCharm** (exclusively). No `pytest` and no `.zip` today: code files are numbered standalone files with check values (the `.zip` + `pytest` pack starts in Week 2, Day 2, Part 2, when testing is taught).  
**Aligned Outcomes:** IC2, LO2 (*Systematic understanding of programming techniques using a high-level language*)  
**AI Boundary Reminder (Category B):** Students may use AI to explain a traceback or a logic bug, not to generate full solutions for activities.

---

## Design Answers (PEDAGOGY.md section 3)

1. **Least experienced student:** wrote their first line of Python in the previous class. Knows `print`, variables, the four value types, `+ - * /`, `//` and `%` (shown once, see the catch-up), `input()`, `int()` / `float()`, f-strings, `.strip()` / `.title()`, and how to read a three-step error. Has seen an `if` / `else` only as a read-only preview in the Week 1 opener program. Has **not** met `==`, indentation rules, `elif`, `for`, `while`, `range()`, `**`, `+=` or `break`.
2. **One idea per block:** comparisons and True / False; `if` / `elif` / `else`; `for` with `range()`; `while` with validation.
3. **New words:** all listed in the New-Term Register (section 3.1). Each is explained before it is named.
4. **First five minutes of every block:** a predict-and-run task (see the flow table).
5. **Real output and errors:** every snippet in section 3 was run in Python 3.12 and the quoted output and error messages are real.
6. **10,000-foot view:** Block 1 re-reads the Week 1 opener program, which already contained an `if`.
7. **Rejoin path:** numbered checkpoint files in `code-w2-s1` and `code-w2-s2`.
8. **Deferred:** `break`, `continue`, sentinel and menu loops, `while True`, nested conditions, truth tables, chained comparisons, `**`, `+=`. See the Deferred-Concepts Register (section 6).
9. **Windows and Mac:** run shortcuts (`Shift + F10` / `Ctrl + R`) and the Stop button (`Ctrl + F2` / `Cmd + F2`) are shown side by side. No-install fallback: the online editor link given in Week 1 (owner TODO, see section 8).
10. **Realistic timing:** see the flow table. Each Part ends with a 5-minute buffer. If the session still runs over, cut in this order: Medium task M3, the Hard tier, then the `and` / `or` / `not` Your Turn.
11. **Can-do list:** see section 7.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

Every topic gets **two** sheets, so a student can either look up syntax in seconds or read the idea in plain English:

- **Syntax cheat sheet (short):** syntax shown with every part labelled, then every variation from simplest to most advanced, each with a one-line "use this when" note and a verified example with its output. One or two pages.
- **Concept sheet (longer):** an analogy, a plain-English explanation of each variation and the situation it fits, worked examples, common traps, and 2 or 3 short practice exercises with answers in the solutions file.

1. **`W2_D1_CheatSheet_Conditionals_Syntax.md`** (repo file: `S1/supporting/01-cheatsheet-conditionals-syntax.md`)
   - *Labelled syntax:* `if`, `if` / `else`, `if` / `elif` / `else`, each drawn with the keyword, the condition, the colon and the indented block named.
   - *Variations, simple to advanced:* single `if`; `if` / `else`; `if` / `elif` / `else`; two conditions with `and`; two conditions with `or`; `not`; a range check written as two comparisons joined by `and`.
   - *Use this when:* one plain-English sentence per variation.
   - *Comparison table:* `==`, `!=`, `<`, `>`, `<=`, `>=`, each with a verified example and result.
   - *Traps:* `=` against `==`, missing colon, missing indentation, `elif` order, comparing text with a number.
2. **`W2_D1_Concept_Conditionals_and_Booleans.md`** (repo file: `S1/supporting/02-concept-conditionals-and-booleans.md`)
   - *Analogy:* a spreadsheet `IF` cell and a traffic light. *Plain-English situations:* "if you only act in one case, use `if`; if there are two outcomes, use `if` / `else`; if there are several ranked outcomes, use `if` / `elif` / `else`". *Includes* the real error messages from section 3 and 3 practice exercises.
3. **`W2_D1_CheatSheet_Loops_Syntax.md`** (repo file: `S2/supporting/01-cheatsheet-loops-syntax.md`)
   - *Labelled syntax:* `for` with the keyword, the loop variable, `in`, `range(...)`, the colon and the body named; `while` with the keyword, the condition, the colon and the body named.
   - *Variations, simple to advanced:* `range(stop)`; `range(start, stop)`; `range(start, stop, step)`; counting down with a negative step; an accumulator inside a `for`; a `while` with a counter; a `while` that re-asks until the input is valid.
   - *Use this when:* "if you know how many times, use `for` with one number; if your start is not zero, add a start; if you need to jump, add a step; if you do not know how many times, use `while`".
   - *Traps:* off-by-one with `range()`, forgetting to set the accumulator first, forgetting to change the variable inside a `while`.
4. **`W2_D1_Concept_Loops_and_Repetition.md`** (repo file: `S2/supporting/02-concept-loops-and-repetition.md`)
   - *Analogy:* fill-down in a spreadsheet (`for`) and "keep asking until you get a sensible answer" (`while`). *Includes* the infinite loop and how to stop it in PyCharm, and 3 practice exercises.
5. **`W2_D1_Support_Loop_Control_Break_Continue.md`** *(self-study support sheet, deferred from the session)* (repo file: `S2/supporting/03-support-loop-control-break-continue.md`)
   - Syntax and concept in one sheet: `break`, `continue`, a sentinel value, and `while True` menus, with the same labelled-syntax and use-this-when format and 3 exercises (including the fraud screener task).
6. **Numbered code files** *(no `.zip`)* in `code-w2-s1/` (Part 1) and `code-w2-s2/` (Part 2), listed in section 1.
7. **`W2_D1_Activities_Control_Flow.md`** - 9 tiered tasks **E1-E3**, **M1-M3**, **H1-H3** plus 4 **Self-Study** tasks, each with a stated check value.
8. **`W2_D1_Solutions_Control_Flow.md`** *(Released at the end of the session)* - fixes for every bug, including the ones that gave no error.
9. **`W2_PreRead_Comparison_Operators.md`** *(Pre-session, from Week 1, Day 2)* and **`W2_D2_PreRead_Functions.md`** *(Bridge to Day 2)*.

---

## 1. How to Work With the Code Files (Numbered Standalone Files)

Today there is no `.zip` and no `pytest`. Students open numbered files from the code folders, run them, and compare the output with the check values in the file header or on the slide.

**`code-w2-s1/` (Part 1):**
- `01_opener_decision.py` - the Week 1 clinic opener, re-read
- `02_checkpoint_comparisons.py`
- `03_fixit_equals.py` - 3 problems (`=` against `==`, missing colon, missing indent)
- `04_checkpoint_bmi_classifier.py`
- `05_fixit_bmi_order.py` - the `elif` order bug (no error, wrong answer)
- `activities/` - `01_e1_grade_band.py`, `02_e3_even_or_odd.py`, `03_m1_bmi_fix.py`

**`code-w2-s2/` (Part 2):**
- `01_checkpoint_for_range.py`
- `02_fixit_off_by_one.py`
- `03_fixit_infinite_loop.py`
- `04_checkpoint_clinic_batch_intake.py`
- `activities/` - `01_e2_times_table.py`, `02_m2_pin_guard_fix.py`, `03_m3_sales_total_fix.py`, `04_selfstudy_bug_hunt.py`

E2 (the times table) sits in Part 2 because it needs a `for` loop. Students create their own scratch files (`scratch_w2.py`, `bmi_classifier.py`, `clinic_batch_intake.py`); these are not numbered. Every deck names the numbered file everywhere it is mentioned.

---

## 2. Chronological Lesson Flow (Day 1)

| Block | Duration | Focus | Student action in the first 5 minutes | Vertical |
| --- | --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Read `W2_PreRead_Comparison_Operators.md`; open PyCharm (`DAT7417_W2` project) | Run `print(5 > 3)` | 1. Pre-Session Prep |
| **Part 1 - Block 1** | 20 mins | Catch-up on `//` and `%`; comparisons and True / False; `=` against `==`; short `and` / `or` / `not` | Predict three comparisons, then run | 2. Core Content + 3. Cheat Sheet |
| **Part 1 - Block 2** | 30 mins | `if` / `elif` / `else`; **Walkthrough 3A:** BMI classifier from the design session's pseudocode, with a deliberate `elif` order bug | Predict which branch runs for BMI 23.5 | 2. Core Content (Walkthrough) |
| **Part 1 - Block 3** | 20 mins | Practice Sprint 1: `E1` and `M1`; `E3` if time allows | Open `activities/01_e1_grade_band.py` | 4. Tiered Activities |
| **Part 1 buffer** | 5 mins | Catch-up, checkpoint files, questions | - | - |
| **Break** | 15 mins | Screen break | - | - |
| **Part 2 - Block 4** | 25 mins | `for` with `range()` in three forms; accumulator | Predict what `range(1, 6)` prints | 2. Core Content + 3. Cheat Sheet |
| **Part 2 - Block 5** | 25 mins | `while` with validation; the infinite loop and the Stop button; **Walkthrough 3B:** clinic batch intake | Predict how many times the prompt appears | 2. Core Content (Walkthrough) |
| **Part 2 - Block 6** | 25 mins | Practice Sprint 2: `M2`, then `E2` and `M3`, then Hard if time allows | Open `activities/02_m2_pin_guard_fix.py` | 4. Tiered Activities |
| **Part 2 buffer** | 5 mins | Catch-up, checkpoint files, questions | - | - |
| **Wrap-Up** | 10 mins | Release solutions; Part 1 reminder (the due date is in the Part 1 brief on Moodle); bridge to Day 2 | - | 4. Solutions + 5. Portfolio + 6. Bridge |

Total: 180 minutes plus 10 minutes of pre-session. Chat signals as in Week 1: `ran it`, `stuck`, `fixed it`.

---

## 3. Part 1 & Part 2 Granular Teaching Content

### 3.1 New-Term Register (every term is explained before it is named)

| Term | Plain-English explanation | First explained in |
| --- | --- | --- |
| quotient (`//`) | How many whole times one number fits into another. `3200 // 500` is `6` full bottles. | Part 1, Block 1 catch-up |
| remainder / modulo (`%`) | What is left over after the whole times. `3200 % 500` is `200` ml. `x % 2` is `0` for even numbers. | Part 1, Block 1 catch-up |
| check value | An input and the exact output you should get, so you can tell whether your code is right. | Part 1, Block 1 (first Your Turn) |
| comparison | A question about two values whose answer is `True` or `False`. | Part 1, Block 1 |
| boolean | The kind of value that is only `True` or `False` (seen in Week 1 as `bool`). | Part 1, Block 1 |
| `and` / `or` / `not` | `and`: both must be true. `or`: at least one must be true. `not`: flips the answer. | Part 1, Block 1 |
| keyword | A word Python reserves for its own use, such as `if`, `else`, `for`. You cannot use it as a variable name. | Part 1, Block 2 |
| syntax | The exact shape Python requires: the right words, colons and spaces in the right places. | Part 1, Block 2 |
| condition | The comparison that an `if` asks. | Part 1, Block 2 |
| colon | The `:` at the end of an `if`, `elif`, `else`, `for` or `while` line. It means "the indented lines below belong to this". | Part 1, Block 2 |
| indentation / block | The spaces at the start of a line that show which lines belong to the line above. | Part 1, Block 2 |
| branch | One of the paths a program can take. | Part 1, Block 2 |
| loop / iteration | Repeating the same lines; one pass through is one iteration. | Part 2, Block 4 |
| loop variable | The name (often `i`) that holds the current number on each pass. | Part 2, Block 4 |
| `in` | In a `for` line, it means "take each value from". | Part 2, Block 4 |
| range | A run of whole numbers that `for` steps through. | Part 2, Block 4 |
| accumulator | A variable that starts at `0` and collects a running total. | Part 2, Block 4 |
| validation | Checking a typed value is sensible and asking again if not. | Part 2, Block 5 |
| infinite loop | A loop whose condition never becomes `False`. | Part 2, Block 5 |

Not used today: `**` (use `x * x`), `+=` (use `x = x + 1`), `break`, `continue`, `while True`. If a term is not in this register, it must not appear in a slide or file.

### 3.2 Block 1: Catch-up, Comparisons and True / False

- **Analogy:** a spreadsheet formula such as `=B2>=18` answers TRUE or FALSE. A comparison in Python is the same yes/no question.
- **Use this when:** you need to ask a yes/no question about a value before deciding what to do.
- **Nine-step sequence:** orient (link to the `bool` value from Week 1); analogy; demonstrate `print(18 >= 18)`; predict three comparisons; students type them; change one number and predict again; break it with `=`; name it "comparison" and "boolean"; check in chat.
- **Common traps:** `=` stores, `==` asks. Capitals matter in text (`"a" == "A"`). A text value cannot be compared with a number (below).

**Catch-up (5 min), the bottle packer from the design session, now explained:**
```python
print(3200 // 500)
print(3200 % 500)
print(17 // 5, 17 % 5)
print(20 % 2, 7 % 2)
```
```text
6
200
3 2
0 1
```
`//` asks "how many whole times does it fit?" and `%` asks "what is left over?". A remainder of `0` after `% 2` means the number is even.

**Comparisons (run and verified):**
```python
print(18 >= 18)
print(5 == 5.0)
print("a" == "A")
print(7 != 3)
patients = 18
print(patients > 10 and patients < 20)
print(not patients > 10)
```
```text
True
True
False
True
True
False
```
**Real errors:**
```text
    if x = 5:
       ^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?

TypeError: '>' not supported between instances of 'str' and 'int'
```
The second error comes from `print("5" > 3)`: `"5"` is text, `3` is a number.

### 3.3 Block 2: `if` / `elif` / `else` and Walkthrough 3A

- **Analogy:** a traffic light, or a spreadsheet nested `IF`. Python reads from the top and takes the **first** door whose condition is true, then ignores the rest.
- **Use this when:** one case matters, use `if`. Two outcomes, use `if` / `else`. Several ranked outcomes (like BMI bands), use `if` / `elif` / `else`.
- **Nine-step sequence:** orient (the BMI pseudocode from the design session); analogy; demonstrate a two-branch version; predict which branch runs; students type it; change the input and predict again; break it (swap `elif` order, remove the colon); name "branch", "condition", "indentation"; chat check.
- **Common traps:** missing colon, missing indentation, `elif` order (no error, wrong answer), and using `if` where `elif` was meant.

Python shows the structure through the colon and the indentation. Two more real errors:
```text
    if x == 5
             ^
SyntaxError: expected ':'

    print("five")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 2
```

**Walkthrough 3A: `bmi_classifier.py`** (`height_m * height_m` replaces `**`). Steps:
1. Type the three input lines and a `print(bmi)`; run with `72` and `1.75`. Output: a BMI near `23.5`.
2. Add `if bmi < 18.5:` with one branch only. Run with `72` and `1.75`: nothing is categorised. Ask why.
3. Add the `elif bmi < 25.0:` branch. Run: `Healthy`.
4. Add the remaining `elif` and `else`, then the final `print`.
5. Run the three check inputs (below), then introduce the bug.

```python
weight_kg = float(input("Weight (kg): "))
height_m = float(input("Height (m): "))
bmi = weight_kg / (height_m * height_m)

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
Check values: `72`, `1.75` gives `BMI: 23.5 - Category: Healthy`; `50`, `1.8` gives `BMI: 15.4 - Category: Underweight`; `80`, `1.75` gives `BMI: 26.1 - Category: Overweight`; `95`, `1.7` gives `BMI: 32.9 - Category: Obese`.

*Deliberate bug (no error, wrong answer):* swap the `< 25.0` and `< 30.0` branches so `< 30.0` comes first. `72` and `1.75` now prints `BMI: 23.5 - Category: Overweight`. Students **predict** it before running, then explain why the first true branch wins.

### 3.4 Block 4: `for` with `range()`

- **Analogy:** fill-down in a spreadsheet. You set the rule once and Excel repeats it for every row.
- **Use this when:** if you know how many times to repeat, use `for` with one number. If your start is not zero, add a start. If you need to jump, add a step.
- **Nine-step sequence:** orient (repeating `print` lines by hand is boring); analogy; demonstrate `range(5)`; predict `range(1, 6)`; students type three forms; change the stop number and predict; break it (remove `total = 0`); name "loop", "loop variable", "range", "accumulator"; chat check.
- **Common traps:** the stop number is never included; the accumulator must be set before the loop; the loop variable keeps its last value after the loop ends.

```python
for i in range(5):
    print(i)
for i in range(1, 6):
    print(i)
for i in range(0, 20, 5):
    print(i)
for i in range(10, 0, -3):
    print(i)
```
Outputs: `0 1 2 3 4`, then `1 2 3 4 5`, then `0 5 10 15`, then `10 7 4 1` (each number on its own line).

*Accumulator:*
```python
total = 0
for i in range(1, 6):
    total = total + i
print(total)
```
Output `15`. With `range(1, 5)` the output is `10` (off-by-one, no error). With `total = 0` removed the real error is `NameError: name 'total' is not defined` on the `total = total + i` line.

### 3.5 Block 5: `while` with Validation and Walkthrough 3B

- **Analogy:** keep asking until you get a sensible answer, like a cashier who repeats "please enter your PIN" until it is valid.
- **Use this when:** you do not know in advance how many times to repeat.
- **Nine-step sequence:** orient (what if the user types `0` patients?); analogy; demonstrate the validation loop; predict how many times the prompt appears for inputs `0`, `-5`, `3`; students type it; change the rule from `<= 0` to `< 5`; break it (assign the new answer to `answer` instead of `num_patients`, causing an infinite loop); name "validation" and "infinite loop"; chat check.
- **Common traps:** forgetting to change the variable inside the loop; not knowing how to stop an infinite loop.

**Walkthrough 3B: `clinic_batch_intake.py`** (uses `x = x + 1` instead of `+=`). Steps:
1. Type the `input` and the `while` check; run with `0` then `3`.
2. Add `high_bp_count = 0` and the `for` loop reading each pressure.
3. Add the `if bp >= 140:` count line and the final `print`.
4. Run with `0`, `3`, `120`, `150`, `141`.
5. Introduce the infinite loop and stop it.

```python
num_patients = int(input("How many patients to log? "))
while num_patients <= 0:
    print("Please enter a positive number.")
    num_patients = int(input("How many patients to log? "))

high_bp_count = 0
for i in range(1, num_patients + 1):
    bp = int(input(f"Patient {i} systolic BP: "))
    if bp >= 140:
        high_bp_count = high_bp_count + 1

print(f"Logged {num_patients} patients | High BP alerts: {high_bp_count}")
```
With inputs `0`, `3`, `120`, `150`, `141` the program prints the "positive number" message once, then `Logged 3 patients | High BP alerts: 2`.

*Infinite loop demonstration:* on the last line inside the `while`, write `answer = int(input(...))` instead of `num_patients = int(input(...))`. Type `0`, then `5`: the prompt keeps coming back because `num_patients` never changes. The program waits for typing on every pass, so nothing floods the screen. Stop it with the red **Stop** square in the Run panel (`Ctrl + F2` on Windows, `Cmd + F2` on Mac).

---

## 4. Expanded Tiered Activities (`W2_D1_Activities_Control_Flow.md`)

Tiers are by task type: Easy is fill in and change, Medium is fix broken code, Hard is build from blank using the syntax cheat sheets. Files in `code-w2-s1/activities/` belong to Part 1; files in `code-w2-s2/activities/` belong to Part 2.

### Easy Tier (starter files with blanks)
1. **E1 - Exam Grade Band (`01_e1_grade_band.py`, Part 1):** fill the blanks so a score gives `Distinction` (>= 70), `Merit` (>= 60), `Pass` (>= 50) or `Fail`. *Check:* `72` gives Distinction, `65` Merit, `50` Pass, `49` Fail.
2. **E2 - Multiplication Table (`01_e2_times_table.py`, Part 2):** fill the blanks in a `for` loop over `range(1, 13)`. *Check:* for `7`, the last line is `7 x 12 = 84`.
3. **E3 - Even or Odd (`02_e3_even_or_odd.py`, Part 1):** fill the blank with `% 2`. *Check:* `7` is Odd, `20` is Even.

### Medium Tier (fix-it files with check values)
1. **M1 - BMI Fix-It (`03_m1_bmi_fix.py`, Part 1):** 3 problems (a missing colon, `=` where `==` belongs in a second check, and the `elif` order). *Checks:* `72`, `1.75` gives Healthy; `50`, `1.8` gives Underweight; `95`, `1.7` gives Obese.
2. **M2 - PIN Guard (`02_m2_pin_guard_fix.py`, Part 2):** the loop never counts the attempts, so it never locks. *Check:* three wrong PINs print `Account Locked`; `4821` on the third try prints `Access Granted`.
3. **M3 - Sales Total (`03_m3_sales_total_fix.py`, Part 2):** the total is never set to `0` first and the `range()` stops one day early. *Check:* five days of `100` total `500`.

### Hard Tier (build from a blank file)
1. **H1 - Retail Checkout (`checkout.py`):** from the design session's pseudocode: over `100` gets 10% off, under `50` adds `5.00` delivery, otherwise unchanged; re-ask for a negative total. *Checks:* `120` gives `108.00`, `30` gives `35.00`, `75` gives `75.00`.
2. **H2 - Triage Batch (`triage_batch.py`):** ask for `N` patients (re-ask until `N > 0`); for each read temperature and pain score. `Urgent` if temperature >= 39.0 or pain >= 8; `Standard` if temperature >= 37.5 or pain >= 5; else `Low Priority`. Print each count at the end.
3. **H3 - Savings Simulator (`savings_sim.py`):** start balance, annual rate (%) and target; use a `while` whose condition includes `years < 100` to stop safely. *Check:* `1000`, `5`, `1200` gives `Years: 4, balance: 1,215.51`.

---

## 5. Additional Independent Practice Bank (Take-Home)

1. **Self-Study 1 - FizzBuzz Analytics:** print `1` to `50`, replacing multiples of 3 with `Data`, multiples of 5 with `Flow`, and multiples of both with `DataFlow`. *Check:* line 15 is `DataFlow`, line 9 is `Data`, line 10 is `Flow`. Uses `%`, `if` / `elif` and a `for` loop.
2. **Self-Study 2 - Leap Year Checker:** write the boolean expression that decides whether a year is a leap year, using `%`, `and` and `or`. *Check:* `1900` is not a leap year, `2000` is, `2024` is, `2025` is not.
3. **Self-Study 3 - Bug Hunt (`code-w2-s2/activities/04_selfstudy_bug_hunt.py`):** fix 3 bugs in the provided loop file (`range(1, 10)` that should reach 10, `=` where `==` belongs, and a total that is never updated inside the loop). Only the first gives red text.
4. **Self-Study 4 - Fraud Screener (from the loop-control support sheet):** loop until the user types `quit`; read an amount and `Y` / `N` for international; flag `Review` if `(amount > 1000 and international) or amount > 5000`; print the total flagged value. Uses `break` and `while True`, taught only in the support sheet.

---

## 6. Deferred-Concepts Register

| Deferred item | Where it lives | Returns in |
| --- | --- | --- |
| `break`, `continue`, sentinel loops, `while True` menus | `W2_D1_Support_Loop_Control_Break_Continue.md` (3 exercises, including the fraud screener) | Week 2, Day 2, Part 1 warm-up (menu loop) |
| Truth tables for `and` / `or` / `not`, chained comparisons | Concept sheet appendix | Week 3, Day 1 (filters) |
| `**` (power) and `+=` | Week 1 operators sheet and the Loops syntax sheet | Week 2, Day 2 (as first needed) |
| Nested conditions | Concept sheet appendix | Week 3, Day 1 |

---

## 7. Solutions Summary, Portfolio Milestone & Bridge to Day 2
- **Can-do list:** I can write a comparison and predict its `True` / `False` answer. I can choose between `if`, `if` / `else` and `if` / `elif` / `else`. I can use `for` with `range()` in three forms and a `while` that re-asks until the input is valid. I can read an `IndentationError` or a `SyntaxError` for a missing colon.
- **Solutions:** `W2_D1_Solutions_Control_Flow.md` is released at the end of the session and shows the fix for every bug, including the `elif` order and the off-by-one that gave no error.
- **Portfolio Milestone:** Part 1 (Design Specification): the due date is in the Part 1 brief on Moodle (deferred until the assignment brief is written); use the last 5 minutes for questions. For Part 2, note where a decision and a loop will sit in your prototype (for example, a menu loop with input validation).
- **Bridge to Day 2:** read `W2_D2_PreRead_Functions.md` (5 mins). The Starter `.zip` and `pytest` are introduced in Day 2, Part 2.

---

## 8. Quality Check (Framework Section 7 and Section 9)

### Rubric self-score

| # | Category | Score | Note |
| --- | --- | --- | --- |
| 1 | Constructive Alignment | 9 | LO2 and IC2 stated; Part 1 reminder and Part 2 link in the wrap-up |
| 2 | Selective Indicative & Study Balance | 8 | Deferred register with return sessions |
| 3 | Assessment & AI Integrity | 7 | AI reminder and milestone present; no screencast content until Day 2 |
| 4 | Chronological Flow & Pacing | 9 | Block table with student actions and buffers |
| 5 | Graduated Scaffolding Accuracy | 7 | Guided blocks are 100 of 180 minutes (about 55%); the practice sprints are 45 minutes plus 10 of buffer, so the split is nearer 55/45 than 50/50. Owner to confirm |
| 6 | Upfront Supporting Docs Manifest | 9 | Nine items, each with a content spec and its repo file |
| 7 | Atomic Cheat Sheets, Analogies & Apps | 8 | Five sheets written; sheet examples run in Python 3.12 |
| 8 | Walkthrough Depth & Clarity | 8 | Step lists and verified outputs for both walkthroughs |
| 9 | Tiered Variety, Starter `.zip` & Self-Study | 7 | 3 tasks per tier plus 4 self-study; no `.zip` by design until Day 2, Part 2 |
| 10 | Pre-Session Prep & Next-Session Bridge | 8 | Pre-read, solutions release, Day 2 bridge |
| | **Total** | **80 / 100** | High Bar threshold, no margin |

### First-Time Coder Readiness Checklist

- [x] Least experienced student named and listed
- [x] Dependency order and one idea per block
- [x] Every new term explained before it is named (register in 3.1)
- [x] Read-before-you-write: Block 1 re-reads the Week 1 opener program
- [x] IDE orientation: done in Week 1; Windows and Mac Stop and run shortcuts shown here
- [x] A student action at least every 5 to 7 minutes (predict task at the start of every block)
- [x] Nine-step sequence for every concept (section 3)
- [x] Fix-it tasks include bugs with no error (the `elif` order, the off-by-one range)
- [x] Checkpoint files for every block
- [x] Deferred detail in support sheets with a return session
- [ ] Tested no-install fallback: **owner TODO**, the link is still a placeholder from Week 1
- [x] Realistic timing with buffers and a cut order
- [x] Numbered code files, named in the decks and run in Python 3.12
- [x] No em dashes, every sample run

### Owner TODOs and rule gaps reported (not patched)

- Provide the no-install fallback link.
- Part 1 due date and the Part 1 brief link are deferred until the assignment is written.
- Confirm whether a 55/45 guided-to-practice split is acceptable for Week 2.
- The code folder name `code-w2-s1` appears under both D1 and D2, which conflicts with the "unique and searchable" rule in `AGENTS.md`.
- The rule files themselves do not yet contain the new checks: a short syntax cheat sheet plus a concept sheet per topic, and an explain-before-use term audit.
- Proposed rule for `soul`: lesson files must not name days or dates; only the module introduction and planning files may.
- New files use LF line endings and the repo uses CRLF; owner decision pending.
- The new Week 2 Day 1 decks have not yet been measured with `tools/measure/`.
