---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W2 · D1 · S2 - Practice Sprint 2 and Bridge"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Practice Sprint 2
## Loops on Your Own

**Week 2, Day 1 · Part 2**

---

<!-- _class: default -->

## Where We Are Going (25 minutes)

1. **M2** PIN guard fix-it (8 min)
2. **E2** Multiplication table (5 min)
3. **M3** Sales total fix-it (7 min)
4. Hard tier, or catch-up (5 min)

All files are in `code-w2-s2/activities/`. Chat signals: `ran it`, `stuck`, `fixed it`.

---

<!-- _class: invert -->

## Your Turn 1: M2 PIN Guard (8 min)

1. Open `02_m2_pin_guard_fix.py`
2. It has **2 problems**. One makes it ask for ever, and one gives a wrong result with no error
3. If it asks for ever, **stop** it with the red square
4. Type `fixed it` when both check values pass

---

<!-- _class: default -->

## M2 Check Values

| PINs typed | Expected |
| --- | --- |
| `1`, `2`, `3` | exactly **3** prompts, then `Account Locked` |
| `1`, `2`, `4821` | `Access Granted` |

Hints:

- What counts the attempts? Is it **changing** inside the loop?
- If a **fourth** prompt appears, read the condition that limits the attempts

---

<!-- _class: invert -->

## Your Turn 2: E2 Times Table (5 min)

1. Open `01_e2_times_table.py`
2. Fill the **2 blanks** marked `____`
3. Run it with `7`. Type `ran it`

Check values: the first line is `7 x 1 = 7` and the last line is `7 x 12 = 84`.

Hint: the stop number is never included. What number should come **after** 12?

---

<!-- _class: invert -->

## Your Turn 3: M3 Sales Total (7 min)

1. Open `03_m3_sales_total_fix.py`
2. It has **2 problems**. One gives red text, one gives a wrong total
3. Check value: `5` days of `100` each gives `Total sales: 500.0`
4. Type `fixed it`

Hint: this is the same pair of mistakes as the 1 to 5 total. Look at the start of the total and at the `range()`.

---

<!-- _class: default -->

## Hard Tier: Build from Blank

Finished early? Build one of these in a new file, using the cheat sheets:

- **H1 Retail Checkout:** over 100 gets 10% off, under 50 adds 5.00 delivery. Re-ask for a negative total
- **H2 Triage Batch:** for N patients, count Urgent, Standard and Low Priority
- **H3 Savings Simulator:** how many years to reach a target balance

The full instructions and check values are in the Day 1 activities sheet.

---

<!-- _class: default -->

## Behind? Rejoin Here

- `for` and `range()`: open `01_checkpoint_for_range.py`
- Off-by-one fix-it: open `02_fixit_off_by_one.py`
- Infinite loop fix-it: open `03_fixit_infinite_loop.py`
- Clinic intake: open `04_checkpoint_clinic_batch_intake.py`

Use the 5-minute buffer after this deck to catch up.

---

<!-- _class: default -->

## Wrap-Up

- Solutions for every task are released now in the Day 1 solutions sheet
- Take-home: FizzBuzz, leap year, bug hunt and the fraud screener are in the activities sheet
- **Assessment 001:** keep working on your design. Think about where a **decision** and a **loop** will sit in your prototype. For example, a menu that repeats with input validation

Support sheets: **Loops Syntax**, **Loops Concept** and **Loop Control** (`break` and `continue`).

---

<!-- _class: default -->

## Bridge to Day 2

Saturday, 9:00 AM: **functions**.

- Read `W2_D2_PreRead_Functions.md` (5 minutes)
- A function is a named block of code you write once and use many times
- Day 2 also introduces `pytest`, so your code can check itself

You already use functions: `print()`, `input()` and `int()` are all functions.

---

<!-- _class: default -->

## What You Can Do Now

- Fix loops that never end or end too soon
- Use `for` with `range()` for tables and totals
- Validate input with `while`
- Read the last line of any red error first

See you on Saturday.
