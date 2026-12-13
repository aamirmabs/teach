---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D2 · S1 - Variables"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Variables
## Giving Names to Information

**Week 1, Day 2 · Part 1**

---

<!-- _class: default -->

## Where We Are Going (about 25 minutes)

1. What a **variable** is
2. **Storing** and **changing** a value
3. **Text** and **numbers** look different
4. The four kinds of value Python knows
5. Choosing good **names**
6. Start building `clinic_stats.py`

You will type in every section. Chat signals: `ran it`, `stuck`, `fixed it`.

---

<!-- _class: default -->

## Recall: Names From the Design Session

In the design session you wrote names like `total_ml`, `visits` and `fee` in your IPO tables. Those names were **variables**.

**Spreadsheet link:** if cell B2 holds `18`, you can name it `patients_seen` and write formulas that read like sentences.

A **variable** is a name attached to a value. Python lets you create one in a single line.

---

<!-- _class: default -->

## See It: Your First Variable

```python
patients_seen = 18
print(patients_seen)
```

Output:

```text
18
```

- The `=` sign means **store**, not "equals" as in maths
- Read it as: *`patients_seen` becomes `18`*
- Python works out the right-hand side, then stores it under the name on the left

---

<!-- _class: invert -->

## Your Turn 1: Type It, Then Change It (3 min)

1. Create a new file called `clinic_stats.py`
2. Type the two lines from the last slide and run them
3. Change `18` to `25`. **Predict** the output, then run it
4. Type `ran it` in the chat

---

<!-- _class: default -->

## Predict: Which Number Prints?

```python
patients_seen = 18
patients_seen = 25
print(patients_seen)
```

**A:** `18` **B:** `25` **C:** both

Vote in the chat.

**Answer: B.** Python reads from the top, one line at a time. The new value replaces the old one.

---

<!-- _class: default -->

## Text and Numbers Look Different

```python
clinic_name = "Northside Health"
patients_seen = 18
```

- **Quotes** tell Python: this is text
- **No quotes** tell Python: this is a number it can do maths with

---

<!-- _class: default -->

## Four Kinds of Value

| Kind | Python's word | Example |
| --- | --- | --- |
| Whole number | `int` | `18` |
| Decimal number | `float` | `45.50` |
| Text | `str` (string) | `"Northside Health"` |
| True or False | `bool` | `True` |

The words in the middle column are what Python calls them. You will hear them often.

---

<!-- _class: default -->

## Ask Python: `type()`

```python
print(type(18))
print(type(45.50))
print(type("Northside Health"))
print(type(True))
```

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

---

<!-- _class: invert -->

## Your Turn 2: Four Variables (4 min)

Replace the contents of `clinic_stats.py` with:

```python
clinic_name = "Northside Health"
patients_seen = 18
fee_per_patient = 45.50
is_open = True

print(type(clinic_name))
print(type(patients_seen))
print(type(fee_per_patient))
print(type(is_open))
```

Run it. In the chat, tell me the type of `fee_per_patient`.

---

<!-- _class: default -->

## Quotes Change the Meaning

```python
print(type(18))
print(type("18"))
```

```text
<class 'int'>
<class 'str'>
```

`18` is a number. `"18"` is text that happens to look like a number. Python treats them very differently, and this matters in a few minutes.

---

<!-- _class: default -->

## Choosing Good Names

- Use letters, numbers and underscores
- No spaces, and do not start with a number
- Capitals matter: `Clinic` and `clinic` are different names
- Style: lowercase words joined by underscores, like `patients_seen` (called *snake_case*)

| Good | Not allowed or unclear |
| --- | --- |
| `total_fee` | `total fee` (space) |
| `patient_2` | `2nd_patient` (starts with a number) |
| `fee_per_patient` | `x` (what is it?) |

---

<!-- _class: invert -->

## Your Turn 3: Fix-It 2 (4 min)

1. Open `04_fixit_names.py`
2. Run it. Read the red text using the three steps
3. Fix one problem at a time and run again. There are three.
4. Type `fixed it` in the chat

---

<!-- _class: default -->

## Quick Check (Answer in the Chat)

1. After `age = 30` then `age = 31`, what does `print(age)` show?
2. What does `type("45.50")` give: `int`, `float` or `str`?
3. Which name is allowed: `total_fee`, `total fee` or `1st_fee`?

**Answers:** 1) `31`  2) `str` because of the quotes  3) `total_fee`

---

<!-- _class: invert -->

## Your Turn 4: Save Your Checkpoint (3 min)

Make `clinic_stats.py` match this, then run it:

```python
clinic_name = "Northside Health"
patients_seen = 18
fee_per_patient = 45.50
is_open = True

print("Clinic:", clinic_name)
print("Patients seen:", patients_seen)
print("Fee per patient:", fee_per_patient)
print("Open today:", is_open)
```

Behind? Open `05_checkpoint_variables.py`.

Notice Python prints `45.5`, not `45.50`. We will fix how numbers look later today.

---

<!-- _class: default -->

## What You Can Do Now

- Create a variable with `=` and change it later
- Tell text, whole numbers, decimals and True/False apart
- Check a value's kind with `type()`
- Choose a clear, allowed name

Next: using these variables for **maths**.

Support sheet: **Variables, Types & Naming Style** (more naming rules and PEP 8).
