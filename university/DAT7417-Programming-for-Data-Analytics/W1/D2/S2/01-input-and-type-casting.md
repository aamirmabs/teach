---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D2 · S2 - Input & Type Casting"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Asking the User: `input()`
## Turning Typed Text into Numbers You Can Use

**Week 1, Day 2 · Part 2**

---

<!-- _class: default -->

## Where We Are Going (about 25 minutes)

1. Programs that **ask questions**
2. `input()` always gives back **text**
3. **Casting**: converting text into numbers
4. Break it on purpose and **read the error**
5. Start the **profit calculator**

Same chat signals as before: `ran it`, `stuck`, `fixed it`. Files in the `code-w1-s2` folder are numbered in the order we open them.

---

<!-- _class: default -->

## Recall: The Input Column From the Design Session

Your IPO tables had an **Input** column. So far, our programs had the values typed into the file itself.

With `input()`, the **person running the program** types the value while it runs. That is how real programs get their data.

---

<!-- _class: default -->

## See It: Your First `input()`

```python
name = input("Your name: ")
print("Welcome,", name)
```

When it runs:

```text
Your name: Asha
Welcome, Asha
```

In PyCharm, click inside the **Run panel**, type your answer, then press **Enter**.

---

<!-- _class: invert -->

## Your Turn 1: Ask a Question (3 min)

1. Create a new file called `ask.py`
2. Type the two lines above and run them
3. Click in the Run panel, type your name and press **Enter**
4. Type `ran it` in the chat

---

<!-- _class: default -->

## Predict: What Kind of Value Is It?

```python
age = input("Age: ")
print(type(age))
```

You type `25`. What does Python print?

**A:** `<class 'int'>` **B:** `<class 'str'>`

Vote in the chat.

**Answer: B.** `input()` **always** gives back text, even when you type digits.

---

<!-- _class: default -->

## Why This Matters

```python
price = input("Price: ")
print(price * 2)
```

You type `25`:

```text
2525
```

Text times 2 **repeats the text**. We wanted `50`, so we must turn the text into a number first.

---

<!-- _class: default -->

## Casting: Converting One Kind to Another

```python
price = float(input("Price: "))
print(price * 2)
```

You type `25`:

```text
50.0
```

| Function | Turns text into | Example |
| --- | --- | --- |
| `int(...)` | a whole number | `int("3")` gives `3` |
| `float(...)` | a decimal number | `float("25")` gives `25.0` |
| `str(...)` | text | `str(3)` gives `"3"` |

---

<!-- _class: invert -->

## Your Turn 2: A Clinic Bill (4 min)

Create `clinic_bill.py`:

```python
visits = int(input("Visits: "))
fee = float(input("Fee per visit: "))
total = visits * fee
print("Total:", total)
```

Run it with `4` visits and a fee of `45.50`. The answer should be `Total: 182.0`. Post your total in the chat.

---

<!-- _class: default -->

## Break It: Type a Word Instead of a Number

Run it again and type `abc` for visits:

```text
Traceback (most recent call last):
  File "clinic_bill.py", line 1, in <module>
    visits = int(input("Visits: "))
             ^^^^^^^^^^^^^^^^^^^^^^
ValueError: invalid literal for int() with base 10: 'abc'
```

1. **Last line:** Python cannot turn `abc` into a whole number
2. **Line number:** line 1
3. **Look at the line:** the `int(...)` is the part that failed

In Week 3 you will learn to handle bad input politely. For now, type numbers.

---

<!-- _class: invert -->

## Your Turn 3: Fix-It 4 (3 min)

1. Open `01_fixit_casting.py`
2. Run it. Read the red text using the three steps
3. Fix one problem at a time. There are two.
4. Type `fixed it` in the chat

---

<!-- _class: invert -->

## Your Turn 4: Start the Profit Calculator (4 min)

Create `profit_calc.py`:

```python
revenue = float(input("Total revenue (£): "))
cost = float(input("Total cost (£): "))
profit = revenue - cost
print("Profit:", profit)
```

Run it with `2500` and `1249.5`. Expected: `Profit: 1250.5`

Behind? Open `02_checkpoint_input.py`.

---

<!-- _class: default -->

## What You Can Do Now

- Ask the user for a value with `input()`
- Explain why `input()` gives text
- Convert text with `int()` and `float()`
- Read a `ValueError` and a `TypeError`

Next: making the output **look professional**.

Support sheet: **Input & Casting** (more casting examples and traps).
