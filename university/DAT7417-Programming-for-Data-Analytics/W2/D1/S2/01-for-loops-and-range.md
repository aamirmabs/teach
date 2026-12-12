---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W2 · D1 · S2 - for Loops and range()"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Repeating Work
## for Loops and range()

**Week 2, Day 1 · Part 2**

---

<!-- _class: default -->

## Where We Are Going (about 25 minutes)

1. Why repeat work? (3 min)
2. Your first `for` loop (5 min)
3. Start, stop and step with `range()` (7 min)
4. A running total (6 min)
5. Break it and fix it (4 min)

Chat signals: `ran it`, `stuck`, `fixed it`.

---

<!-- _class: default -->

## Why Repeat Work?

To show 5 patients you could type:

```python
print("Patient 1")
print("Patient 2")
print("Patient 3")
print("Patient 4")
print("Patient 5")
```

Now imagine 5000 patients. In a spreadsheet you would **fill down**: write the rule once and it repeats for every row. A **loop** does the same in Python. One pass through the loop is one **iteration**.

---

<!-- _class: default -->

## Anatomy of a `for` Loop

```text
for i in range(5):        <- for + loop variable + in + range + colon
    print(i)              <- indented block: runs once per pass
```

| Word | Plain English |
| --- | --- |
| **loop variable** | the name (here `i`) that holds the current number on each pass |
| **`in`** | "take each value from" |
| **range** | a run of whole numbers for the loop to step through |

The colon and the indentation work exactly like `if`.

---

<!-- _class: invert -->

## Your Turn 1: Your First Loop (4 min)

1. Create `loops.py` and type:

```python
for i in range(5):
    print(i)
```

2. **Predict:** how many lines? What is the first number? The last?
3. Run it. Type `ran it` in the chat

*(Answers: five lines, `0 1 2 3 4`. It starts at 0 and stops **before** 5.)*

---

<!-- _class: default -->

## Start, Stop and Step

The stop number is never included. Add a start, or a step, as you need:

| You write | You get | Use it when |
| --- | --- | --- |
| `range(5)` | `0 1 2 3 4` | you know how many times |
| `range(1, 6)` | `1 2 3 4 5` | you want to start from 1 |
| `range(0, 20, 5)` | `0 5 10 15` | you want to jump in steps |
| `range(10, 0, -3)` | `10 7 4 1` | you want to count down |

---

<!-- _class: invert -->

## Your Turn 2: Predict Three (4 min)

Change `loops.py` so it has three loops, each printing `i`:

```python
for i in range(1, 6):
    print(i)
for i in range(0, 20, 5):
    print(i)
for i in range(10, 0, -3):
    print(i)
```

**Predict** the numbers for each loop, then run. Type `ran it`.

Behind? Open `01_checkpoint_for_range.py`.

---

<!-- _class: default -->

## Check Your Output

```text
1 2 3 4 5
0 5 10 15
10 7 4 1
```

(each number is on its own line)

- The stop number is **never** included: `range(1, 6)` ends at 5
- A negative step counts **down**, so the start must be the bigger number

---

<!-- _class: default -->

## A Running Total

A shop till starts at zero and adds each item. A variable that collects a total like this is an **accumulator**.

```python
total = 0
for i in range(1, 6):
    total = total + i
print(total)
```

```text
15
```

Read `total = total + i` as: *the new total is the old total plus `i`.*

---

<!-- _class: invert -->

## Your Turn 3: Add Up 1 to 5 (4 min)

1. Type the accumulator code above into `loops.py`
2. **Predict** the answer, then run. Check value: `15`
3. Change `range(1, 6)` to `range(1, 11)`. **Predict** again, run again

Type `ran it` in the chat.

*(Answer for step 3: `55`.)*

---

<!-- _class: default -->

## Watch Me Break It

Two edits to the accumulator code:

| Edit | What happens |
| --- | --- |
| delete `total = 0` | red text: `NameError: name 'total' is not defined` |
| change `range(1, 6)` to `range(1, 5)` | **no** red text, but the answer is `10`, not `15` |

The second one is an **off-by-one** mistake: the loop stopped one number too soon. Only a check value catches it.

---

<!-- _class: invert -->

## Your Turn 4: Fix-It (4 min)

1. Open `02_fixit_off_by_one.py`
2. It has **2 problems**. One gives red text, one does not
3. Fix both. The check value is `15`
4. Type `fixed it` in the chat

Hint: read the **last line** of the red text first. Then ask what the loop should add up.

---

<!-- _class: default -->

## Quick Check (type your answers in chat)

1. How many numbers does `range(3)` make?
2. What is the last number of `range(2, 7)`?
3. What value does an accumulator start at?
4. How do you count from 10 down to 1?

*(Answers: three (`0 1 2`); `6`; `0`; `range(10, 0, -1)`.)*

---

<!-- _class: default -->

## What You Can Do Now

- Write a `for` loop with `range()` in three forms
- Count down with a negative step
- Build a running total with an accumulator
- Spot an off-by-one mistake using a check value

Next: loops that repeat until something is **right**.

Support sheets: **Loops Syntax Cheat Sheet** and **Concept Sheet**.
