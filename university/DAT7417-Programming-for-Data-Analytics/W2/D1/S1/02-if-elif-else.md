---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W2 · D1 · S1 - if, elif and else"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Making Decisions
## if, elif and else

**Week 2, Day 1 · Part 1**

---

<!-- _class: default -->

## Where We Are Going (about 30 minutes)

1. Read the decision in the clinic program (3 min)
2. The parts of an `if` and an `else` (5 min)
3. Type one and break it on purpose (8 min)
4. More than two outcomes with `elif` (5 min)
5. Build the **BMI classifier** step by step (9 min)

Chat signals: `ran it`, `stuck`, `fixed it`.

---

<!-- _class: default -->

## The Clinic Decision, Now Named

```python
if total_revenue > 500:
    print("Great day! Revenue was", total_revenue)
else:
    print("Quiet day. Revenue was", total_revenue)
```

Python asks one question. The answer is `True` or `False`. Then it takes **one of two paths**.

Each path is called a **branch**. Only one branch runs.

---

<!-- _class: default -->

## The Same Idea in a Spreadsheet

In a spreadsheet cell you would write:

```text
=IF(B2>500, "Great day", "Quiet day")
```

- A traffic light does the same: **if** the light is green, go; **else** stop
- Python spells it with words and **indented lines** instead of brackets

Same decision, different spelling.

---

<!-- _class: default -->

## Anatomy of an `if` / `else`

```text
if total_revenue > 500:        <- if + question + colon
    print("Great day")         <- 4 spaces in: runs when True
else:                          <- else + colon
    print("Quiet day")         <- 4 spaces in: runs when False
```

The question after `if` is the **condition**. The colon `:` says "the indented lines below belong to me".

In PyCharm, press **Tab** once to indent. It works the same on Windows and Mac.

---

<!-- _class: default -->

## Words to Know

| Word | Plain English |
| --- | --- |
| **keyword** | a word Python keeps for itself: `if`, `elif`, `else` |
| **syntax** | the exact shape Python needs: words, colons and spaces |
| **condition** | the True / False question after `if` |
| **colon** | the `:` at the end of the line |
| **indentation** | the spaces that push a line to the right |
| **block** | the indented lines that belong to the line above |
| **branch** | one of the paths the program can take |

---

<!-- _class: invert -->

## Your Turn 1: Type a Decision (5 min)

1. Create `decision.py` and type exactly this:

```python
patients_seen = 18
if patients_seen > 15:
    print("Busy day")
else:
    print("Quiet day")
```

2. **Predict**, run, and type `ran it`
3. Change `18` to `10`, predict again, run again

*(Answers: `Busy day`, then `Quiet day`.)*

---

<!-- _class: default -->

## Watch Me Break It

Three edits to `decision.py`. Read the **last line** of each red message:

| Edit | Last line of the red text |
| --- | --- |
| remove the `:` after `15` | `SyntaxError: expected ':'` |
| remove the 4 spaces before `print` | `IndentationError: expected an indented block after 'if' statement on line 2` |
| write `patients_seen = 15` in the `if` | `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` |

Python even suggests the fix. Put your file back to normal.

---

<!-- _class: invert -->

## Your Turn 2: Fix-It (4 min)

1. Open `03_fixit_equals.py`
2. It has **3 problems**. A new one may appear after each fix
3. Run, read the **last line**, fix one problem, run again
4. Type `fixed it` in the chat

When it is fixed, it prints:

```text
Exactly 18 patients
More than 10
Fewer than 20
```

---

<!-- _class: default -->

## More Than Two Outcomes: `elif`

```python
revenue = 819.0
if revenue > 800:
    print("Great day")
elif revenue > 500:
    print("Good day")
else:
    print("Quiet day")
```

Python reads from the top and takes the **first** question that is true, then skips the rest. `819.0` is also bigger than `500`, but the first door that fits wins.

---

<!-- _class: invert -->

## Your Turn 3: Which Branch? (3 min)

Save the code above as `bands.py`. For each value, **predict** the message, then change `revenue` and run:

1. `819.0`
2. `600.0`
3. `360.0`

Type `ran it` when done.

*(Answers: `Great day`, `Good day`, `Quiet day`.)*

---

<!-- _class: invert -->

## Your Turn 4: Build It, Step 1 (3 min)

BMI bands from Week 1: under 18.5 **Underweight**, under 25.0 **Healthy**, under 30.0 **Overweight**, otherwise **Obese**.

Create `bmi_classifier.py`:

```python
weight_kg = float(input("Weight (kg): "))
height_m = float(input("Height (m): "))
bmi = weight_kg / (height_m * height_m)
print(f"BMI: {bmi:.1f}")
```

Run it with `72` and `1.75`. Check value: `BMI: 23.5`

---

<!-- _class: invert -->

## Your Turn 4: Step 2, First Branch (3 min)

Add these lines at the bottom:

```python
if bmi < 18.5:
    category = "Underweight"
print(f"Category: {category}")
```

**Predict** what happens for `72` and `1.75`, then run.

```text
NameError: name 'category' is not defined
```

The branch did not run, so `category` was never created. Add `else:` with `category = "Not underweight"` (indented) and run again.

---

<!-- _class: default -->

## Your Turn 4: Step 3, The Full Chain (3 min)

Replace the `if` part with:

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

Run it with the check values on the next slide.

---

<!-- _class: default -->

## Check Your Output

| Weight | Height | Output |
| --- | --- | --- |
| `72` | `1.75` | `BMI: 23.5 - Category: Healthy` |
| `50` | `1.8` | `BMI: 15.4 - Category: Underweight` |
| `80` | `1.75` | `BMI: 26.1 - Category: Overweight` |
| `95` | `1.7` | `BMI: 32.9 - Category: Obese` |

Behind? Open `04_checkpoint_bmi_classifier.py`.

---

<!-- _class: invert -->

## Your Turn 5: Predict the Bug (4 min)

Swap the two middle branches so `bmi < 30.0` comes **before** `bmi < 25.0`.

1. **Predict:** what does `72` and `1.75` print now?
2. Run it. Is there a red error?
3. Type your answer in the chat

Then open `05_fixit_bmi_order.py`, which has the same bug, and fix it.

---

<!-- _class: default -->

## Why the First Door Wins

```text
BMI: 23.5 - Category: Overweight
```

- No red text, but the answer is wrong
- `23.5` is under `30.0`, so the first true question wins
- The `Healthy` branch below is never reached

Rule: put the **smallest** limit first. Bugs with no error need **check values** to catch them.

---

<!-- _class: default -->

## Quick Check (type your answers in chat)

1. What does the colon at the end of an `if` line do?
2. In an `if` / `elif` / `else` chain, how many branches run?
3. Which one asks a question: `x = 5` or `x == 5`?
4. BMI is `26.1`. Which category?

*(Answers: it says the indented lines belong to the `if`; one, the first true; `x == 5`; `Overweight`.)*

---

<!-- _class: default -->

## What You Can Do Now

- Write `if`, `if` / `else` and `if` / `elif` / `else`
- Read a missing-colon or indentation error
- Build a program in small steps and check it
- Spot a wrong answer with no error using check values

Next: practice sprint. Support sheets: **Conditionals Syntax Cheat Sheet** and **Concept Sheet**.
