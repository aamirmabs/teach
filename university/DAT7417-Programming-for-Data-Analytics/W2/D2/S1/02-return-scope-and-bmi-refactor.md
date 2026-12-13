---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W2 · D2 · S1 - return, Scope and the BMI Refactor"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Show It or Hand It Back?
## return, Scope and Splitting the BMI Classifier

**Week 2, Day 2 · Part 1**

---

<!-- _class: default -->

## Where We Are Going (about 25 minutes)

1. `print` against `return` (6 min)
2. Where a function's names live: scope (7 min)
3. **Walkthrough 4A:** split the BMI classifier into two functions (12 min)

Chat signals: `ran it`, `stuck`, `fixed it`.

---

<!-- _class: default -->

## A Function That Only Prints

```python
def greet(name):
    print("Hello,", name)


greet("Asha")
result = greet("Ben")
print(result)
```

```text
Hello, Asha
Hello, Ben
None
```

`None` is Python's word for nothing at all. A function with no `return` hands back `None`.

---

<!-- _class: default -->

## print Shows, return Hands Back

A cashier can **show** you the total on a screen, or **hand** you the receipt.

| | `print(x)` | `return x` |
| --- | --- | --- |
| Who sees it | the person at the screen | the line of code that called |
| Can you use it later | no | yes: store it, add to it, test it |
| Use it when | you want to display | you want to reuse the answer |

Rule of thumb: a function that works something out should **return** it. Print at the very end.

---

<!-- _class: invert -->

## Your Turn 1: Fix-It 1 (4 min)

1. Open `03_fixit_print_vs_return.py`
2. Run it. It prints `60.0` and then red text. Read the **last line**
3. Fix the **1 problem**. Check value: `Total with VAT: 70.0`
4. Type `fixed it`

Hint: the last line says `NoneType` plus an `int`. What did the function hand back?

*(Answer: change the `print` line inside the function to `return price + vat`.)*

---

<!-- _class: default -->

## Where Names Live: Scope

A meeting room has a whiteboard. What you write on it stays in that room.

- A name made **inside** a function is **local**: it exists only while that function runs
- A name made **outside** every function is **global**: any line can read it
- The idea is called **scope**: where a name can be seen

```python
def add_vat(price):
    total = price * 1.2
    return total


add_vat(50)
print("Price with VAT:", total)
```

---

<!-- _class: default -->

## What Python Says

```text
NameError: name 'total' is not defined
```

- `total` was written on the whiteboard inside `add_vat`
- When the function ended, the whiteboard was wiped
- The `return` carried the **value** out, but not the **name**

Catch the value instead: `total = add_vat(50)`

---

<!-- _class: invert -->

## Your Turn 2: Fix-It 3 (3 min)

1. Open `06_fixit_scope.py`
2. Run it and read the last line
3. Fix it. Check value: `Price with VAT: 60.0`
4. Type `fixed it`

---

<!-- _class: default -->

## A Trap: Changing a Global Inside a Function

```python
count = 0


def add_one():
    count = count + 1


add_one()
```

```text
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```

Writing `count = ...` inside the function makes a **new local** `count`, and the right-hand side reads it before it exists. The safe habit: pass values **in** with parameters, hand results **out** with `return`.

---

<!-- _class: default -->

## Walkthrough 4A: Why Split the BMI Classifier?

Last class, `bmi_classifier.py` did everything in one block.

- One function **works out** the BMI
- One function **names the category**
- Each does one job, so each can be checked on its own

This idea is called **decomposition**: break a big job into small named jobs. You met it in the design session.

---

<!-- _class: invert -->

## Your Turn 3: Walkthrough 4A, Step 1 (3 min)

Create `bmi_modular.py` and type:

```python
def calculate_bmi(weight_kg, height_m):
    return round(weight_kg / (height_m * height_m), 1)


print(calculate_bmi(72, 1.75))
```

Run it. Check value: `23.5`. Type `ran it`.

---

<!-- _class: invert -->

## Your Turn 3: Step 2, Name the Category (4 min)

Add above the `print` line:

```python
def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25.0:
        return "Healthy"
    elif bmi < 30.0:
        return "Overweight"
    else:
        return "Obese"
```

Then replace the `print` line with `print(classify_bmi(23.5))`. Check value: `Healthy`.

---

<!-- _class: invert -->

## Your Turn 3: Step 3, Join Them (4 min)

Replace the `print` line with:

```python
weight_kg = float(input("Weight (kg): "))
height_m = float(input("Height (m): "))
bmi = calculate_bmi(weight_kg, height_m)
print(f"BMI: {bmi} - Category: {classify_bmi(bmi)}")
```

Run it with the check values on the next slide. Behind? Open `04_checkpoint_bmi_modular.py`.

---

<!-- _class: default -->

## Check Your Output

| Weight | Height | Output |
| --- | --- | --- |
| `72` | `1.75` | `BMI: 23.5 - Category: Healthy` |
| `50` | `1.8` | `BMI: 15.4 - Category: Underweight` |
| `80` | `1.75` | `BMI: 26.1 - Category: Overweight` |
| `95` | `1.7` | `BMI: 32.9 - Category: Obese` |

The answers match last class, but now each job has a name.

---

<!-- _class: default -->

## Watch Me Break It: The `None` Bug

In `calculate_bmi`, I change `return round(...)` to `print(round(...))`:

```text
23.5
Traceback (most recent call last):
  ...
    if bmi < 18.5:
       ^^^^^^^^^^
TypeError: '<' not supported between instances of 'NoneType' and 'float'
```

1. **Last line:** `<` cannot compare `None` with a number
2. **Where:** inside `classify_bmi`, on the `if`
3. **Why:** `calculate_bmi` printed instead of returning, so `bmi` is `None`

---

<!-- _class: invert -->

## Your Turn 4: Fix-It 2 (4 min)

1. Open `05_fixit_bmi_none.py`
2. Run it and read the last line
3. Fix the **1 problem**. Check value: `BMI: 23.5 - Category: Healthy`
4. Type `fixed it`

---

<!-- _class: default -->

## What You Can Do Now

- Explain the difference between `print` and `return`
- Recognise `None` and the error it causes
- Say which names are local and which are global
- Split a program into small functions that each do one job

Next: practice sprint. Support sheets: **Functions Syntax Cheat Sheet** and **Concept Sheet**.
