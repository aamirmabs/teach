---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W2 · D1 · S1 - Comparisons and True / False"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Yes or No Questions
## Comparisons and True / False

**Week 2, Day 1 · Part 1**

---

<!-- _class: default -->

## Where We Are Going (about 20 minutes)

1. **Run** the clinic program again (2 min)
2. Two tools we used quickly: `//` and `%` (4 min)
3. **Comparisons**: questions with a True or False answer (6 min)
4. `and`, `or` and `not` (4 min)
5. Break it and read the error (2 min)

Chat signals: `ran it` when your code runs, `stuck` if you need help, `fixed it` when a bug is gone.

---

<!-- _class: invert -->

## Your Turn 1: Run It Again (2 min)

1. Open `01_opener_decision.py` from the `code-w2-s1` folder
2. **Predict:** will it print a great day or a quiet day?
3. Run it. Type `ran it` in the chat
4. Change `fee_per_patient` to `20.00`, predict again, run again

A **check value** is the output a slide tells you to expect. Compare it with yours.

---

<!-- _class: default -->

## Check Your Output

First run:

```text
Welcome to Northside Health
Great day! Revenue was 819.0
```

With `fee_per_patient = 20.00`:

```text
Welcome to Northside Health
Quiet day. Revenue was 360.0
```

The line `if total_revenue > 500:` asks a question. Today you learn to ask your own.

---

<!-- _class: default -->

## Two Tools We Used Quickly

Share 17 sweets between 5 children.

- Each child gets **3** whole sweets, and **2** sweets are left over
- `17 // 5` gives `3`: how many whole times it fits
- `17 % 5` gives `2`: what is left over

The bottle packer from the design session: `3200 // 500` is **6** full bottles and `3200 % 500` is **200** ml left over.

Names: `//` gives the **quotient**. `%` gives the **remainder** and is called **modulo**.

---

<!-- _class: invert -->

## Your Turn 2: Whole and Left Over (3 min)

In `scratch_w2.py`, type these four lines:

```python
print(17 // 5)
print(17 % 5)
print(3200 // 500)
print(3200 % 500)
```

**Predict** each line, then run. Type `ran it` in the chat.

*(Answers: `3`, `2`, `6`, `200`.)*

---

<!-- _class: default -->

## A Handy Trick: Even or Odd

Divide by 2 and look at what is left over:

```python
print(20 % 2)
print(7 % 2)
```

```text
0
1
```

- Left over `0` means the number is **even**
- Left over `1` means the number is **odd**

We use this in a task later today.

---

<!-- _class: default -->

## Questions with a True or False Answer

In a spreadsheet, `=B2>=18` shows TRUE or FALSE. A **comparison** in Python is the same question. The answer is a **boolean**: `True` or `False` (the `bool` type from Week 1).

| Symbol | Asks | Example | Answer |
| --- | --- | --- | --- |
| `==` | is it equal? | `18 == 18` | `True` |
| `!=` | is it different? | `18 != 18` | `False` |
| `>` | is it bigger? | `18 > 10` | `True` |
| `<` | is it smaller? | `18 < 10` | `False` |
| `>=` | bigger or equal? | `18 >= 18` | `True` |
| `<=` | smaller or equal? | `18 <= 17` | `False` |

---

<!-- _class: invert -->

## Your Turn 3: Predict Four (3 min)

In `scratch_w2.py`, replace the old lines with:

```python
print(18 >= 18)
print(5 == 5.0)
print("a" == "A")
print(7 != 3)
```

1. **Predict** all four answers first
2. Run it. Type `ran it` in the chat

---

<!-- _class: default -->

## Check Your Output

```text
True
True
False
True
```

- `5 == 5.0` is `True`: same value, written two ways
- `"a" == "A"` is `False`: capital letters count

Behind? Open `02_checkpoint_comparisons.py`. It has this code and the next task.

---

<!-- _class: default -->

## `=` Stores, `==` Asks

| You write | It means | Result |
| --- | --- | --- |
| `patients = 18` | **store** 18 in the name `patients` | nothing is printed |
| `patients == 18` | **ask**: is `patients` equal to 18? | `True` |

Mixing them up is the most common early mistake. You will meet the red error in the next deck and fix it.

---

<!-- _class: default -->

## `and`, `or` and `not`

With `patients = 18`:

| Word | Plain English | Example | Answer |
| --- | --- | --- | --- |
| `and` | **both** must be true | `patients > 10 and patients < 20` | `True` |
| `or` | **at least one** must be true | `patients < 5 or patients > 15` | `True` |
| `not` | **flips** the answer | `not (patients > 10)` | `False` |

Brackets keep the question together so it reads clearly.

---

<!-- _class: invert -->

## Your Turn 4: Predict Four More (3 min)

Add these lines to `scratch_w2.py`:

```python
patients = 18
print(patients > 10 and patients < 20)
print(patients < 5 or patients > 15)
print(patients > 10 and patients > 30)
print(not (patients > 10))
```

**Predict**, then run. Type `ran it`.

*(Answers: `True`, `True`, `False`, `False`.)* Behind? `02_checkpoint_comparisons.py`.

---

<!-- _class: default -->

## Watch Me Break It, Then Read the Error

```python
print("5" > 3)
```

```text
TypeError: '>' not supported between instances of 'str' and 'int'
```

1. **Last line first:** `>` cannot compare `str` (text) with `int` (a number)
2. **Line number:** it is the line we just typed
3. **Look at the line:** `"5"` has quotes, so it is text, not a number

Red text is the computer helping, not telling you off.

---

<!-- _class: default -->

## Quick Check (type your answers in chat)

1. What does `print(10 % 3)` show?
2. What does `print(7 // 2)` show?
3. What does `print(5 > 3 and 5 > 8)` show?
4. Which one is a **question**: `x = 5` or `x == 5`?

*(Answers: `1`, `3`, `False`, `x == 5`.)*

---

<!-- _class: default -->

## What You Can Do Now

- Use `//` for whole times and `%` for what is left over
- Write a comparison and predict `True` or `False`
- Combine questions with `and`, `or` and `not`
- Read a `TypeError` from comparing text with a number

Next: using these questions to make the program **choose**.

Support sheets: **Conditionals Syntax Cheat Sheet** and **Concept Sheet**.
