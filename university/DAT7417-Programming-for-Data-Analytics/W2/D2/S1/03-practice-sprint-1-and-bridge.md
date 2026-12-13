---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W2 · D2 · S1 - Practice Sprint 1 and Bridge"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Practice Sprint 1
## Functions on Your Own

**Week 2, Day 2 · Part 1**

---

<!-- _class: default -->

## Where We Are Going (20 minutes)

1. **E1** Clean a name (5 min)
2. **M1** Positive number prompt fix-it (10 min)
3. Catch-up and questions (5 min)

Both files are in `code-w2d2-s1/activities/`. Chat signals: `ran it`, `stuck`, `fixed it`.

---

<!-- _class: invert -->

## Your Turn 1: E1 Clean a Name (5 min)

1. Open `01_e1_format_name.py`
2. Replace the **2 blanks** marked `____` with the string methods from last week
3. Run it. Type `ran it`

Check values:

```text
Asha Khan
Ben O'Neil
```

Hint: you want to remove the spaces first, then give each word a capital letter.

---

<!-- _class: invert -->

## Your Turn 2: M1 Positive Number Prompt (10 min)

1. Open `02_m1_positive_float_fix.py`
2. It has **2 problems**. One makes it ask for ever, and one means the answer never reaches the line that called the function
3. If it asks for ever, **stop** it with the red square
4. Type `fixed it` when the check values pass

---

<!-- _class: default -->

## M1 Check Values

Type `-5`, then `0`, then `12.5`:

```text
Please enter a positive number.
Please enter a positive number.
Double: 25.0
```

Hints:

- Inside the `while`, is the typed answer being **stored** in `value`?
- At the end of the function, does it **show** the answer or **hand it back**?

---

<!-- _class: default -->

## Behind? Rejoin Here

- First function: open `02_checkpoint_first_function.py`
- `print` against `return`: open `03_fixit_print_vs_return.py`
- BMI split in two: open `04_checkpoint_bmi_modular.py`
- Scope: open `06_fixit_scope.py`

Use the last 5 minutes to catch up.

---

<!-- _class: default -->

## Bridge to Part 2

After the break we add three things to functions:

- **Default arguments**: a value a parameter uses when you do not give one
- **Docstrings**: a short description written inside a function
- **Tests**: code that checks your function for you

Before Part 2: download `W2_D2_Starter.zip` from Moodle and **extract** it. On Windows, right-click and choose Extract All.

---

<!-- _class: default -->

## What You Can Do Now

- Write and call a function with parameters
- Return a value instead of printing it
- Read a `NameError` or `TypeError` caused by scope or a missing `return`
- Split a program into small functions

Break time.
