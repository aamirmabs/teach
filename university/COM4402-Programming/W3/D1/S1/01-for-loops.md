---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Python `for` Loops"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# COM4402 – Python `for` Loops

## Repetition, Iteration & Processing Collections

---

<!-- _class: ugm-funky -->

## Welcome Back – After the Break

In the last few weeks before Christmas, we covered:

- **Input & output** with `input()` and `print()`
- **Data types**: `int`, `float`, `str`
- **String handling**:
  - Type casting with `int()`, `float()`, `str()`
  - Concatenation, commas in `print()`, f-strings
  - Escape characters (`\n`, `\"`, `\\`)
  - String methods: `.upper()`, `.lower()`, `.strip()`, `.replace()`
- **Decision making**:
  - `if`, `elif`, `else`
  - Nested `if` statements
  - Simple multi-way branching with `match/case`

---

## Quick Recap – Input, Types & Decisions

```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age >= 18:
    print(f"Hello {name}, you are an adult.")
else:
    print(f"Hello {name}, you are under 18.")
```

Key reminders:

- `input()` returns a **string**
- Use `int()` / `float()` when you need numbers
- `if/elif/else` chooses **one path** based on a condition

---

## Quick Recap – Strings

```python
text = " hello, world! "

print(text.upper())      # " HELLO, WORLD! "
print(text.strip())      # "hello, world!"
print(text.replace("world", "Python"))  # " hello, Python! "
```

We can:

- Clean input (`.strip()`)
- Change case (`.upper()`, `.lower()`)
- Modify content (`.replace()`)

Today we’ll **repeat** actions over many values.

---

<!-- _class: ugm-funky -->

## Today’s Goals – `for` Loops

By the end of this session, you should be able to:

- Explain, using an analogy, what a **`for` loop** does
- Use `for` loops to **repeat actions a fixed number of times**
- Use `range()` to control loop counts
- Loop over **lists** and **strings**
- Combine `for` loops with **`if` statements**

---

## Analogy – Checking Lockers in a Corridor

Imagine a corridor of lockers labelled: `Locker 1, Locker 2, Locker 3, ..., Locker 10`

Task: check each locker and write down if it’s:

- **Empty**
- Contains a **book**
- Contains a **bag**

You don’t want to write:

> Check locker 1, then check locker 2, then check locker 3, …

You want a rule:

> “For each locker from 1 to 10: open it and check what’s inside.”

That is exactly what a **`for` loop** does: it applies the **same action** to **each item** in a sequence.

---

## First Look: A Simple `for` Loop

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Python version of “count lockers 1 to 5”:

```python
for number in range(1, 6):
    print("Checking locker", number)
```

Output:

```text
Checking locker 1
Checking locker 2
Checking locker 3
Checking locker 4
Checking locker 5
```

</div>

<!-- column 2 -->
<div>

Key points:

- `for number in range(1, 6):`
  - Think: “for each number from 1 up to (but not including) 6”
- The indented block runs **once for each value**

</div>

</div>

---

<!-- _class: ugm-invert -->

## Step 1 – Understanding `range()`

`range()` generates a sequence of numbers.

```python
range(5)        # 0, 1, 2, 3, 4
range(1, 5)     # 1, 2, 3, 4
range(1, 10, 2) # 1, 3, 5, 7, 9
```

- `range(stop)` → 0 to `stop - 1`
- `range(start, stop)` → `start` to `stop - 1`
- `range(start, stop, step)` → jump by `step`

**Try in Python:**

```python
for i in range(5):
    print(i)
```

---

## Step 2 – Repeating an Action N Times

Example: print “Hello” 3 times.

```python
for i in range(3):
    print("Hello")
```

Example: ask for 5 numbers and print them:

```python
for i in range(5):
    number = int(input("Enter a number: "))
    print("You entered:", number)
```

Here:

- The `for` loop controls **how many times** we repeat
- Inside the loop, we can use **input, if, strings, math**

---

<!-- _class: ugm-funky -->

## Activity 1 – Simple Repetition

Write a program that:

1. Asks: `"How many times should I say hello?"`
2. Reads an integer `n`
3. Uses a `for` loop with `range(n)` to print:

```text
Hello 1
Hello 2
...

Hello n

```

Hint:

```python
for i in range(1, n + 1):
    print(f"Hello {i}")
```

---

## Step 3 – Looping Over a List

Imagine a **list of student names** (like a row of lockers):

```python
students = ["Aisha", "Bilal", "Chen", "Dina"]
```

We can loop over each name:

```python
for name in students:
    print("Hello", name)
```

Output:

```text
Hello Aisha
Hello Bilal
Hello Chen
Hello Dina
```

---

## Step 4 – Looping Over a String

A string is also a **sequence** of characters:

```python
word = "Python"

for ch in word:
    print(ch)
```

Output:

```text
P
y
t
h
o
n
```

We can combine this with conditions, e.g. to count vowels.

---

<!-- _class: ugm-invert -->

## Activity 2 – Count Vowels in a Word

Write a program that:

1. Asks the user for a word
2. Uses a `for` loop to go through each character
3. Counts how many are vowels (`a, e, i, o, u`, case-insensitive)
4. Prints: `"Number of vowels: <count>"`

Hint:

```python
word = input("Enter a word: ")
word = word.lower()
vowels = 0

for ch in word:
    if ch in "aeiou":
        vowels = vowels + 1

print("Number of vowels:", vowels)
```

---

## Step 5 – Combining `for` with `if`

We can use `for` to visit each item, and `if` to decide what to do.

Example: classify numbers as even or odd.

```python
numbers = [3, 4, 7, 10, 11]

for n in numbers:
    if n % 2 == 0:
        print(n, "is even")
    else:
        print(n, "is odd")
```

---

<!-- _class: ugm-funky -->

## Activity 3 – Total and Average

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Write a program that:

1. Asks: `"How many marks?"`
2. Reads an integer `n`
3. Uses a `for` loop to input `n` marks (0–100)
4. Calculates the **total** and **average**
5. Prints both

</div>

<!-- column 2 -->
<div>

Skeleton:

```python
n = int(input("How many marks? "))

total = 0

for i in range(n):
    mark = int(input(f"Enter mark {i+1}: "))
    total = total + mark

average = total / n
print("Total:", total)
print("Average:", average)
```

</div>

</div>

---

## Step 6 – Analogy Revisited

Back to the **locker corridor**:

- The **corridor** = a sequence (range, list, string)
- The **for loop** = you walking along the corridor
- Each **locker** = one item (number, name, character)
- The **indented code** = what you do at each locker

Python lets you say:

> “For each item in this collection, apply these steps.”

---

## Slightly More Advanced – `range` with Steps

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Examples:

```python
# Even numbers from 0 to 10
for n in range(0, 11, 2):
    print(n)

# Countdown from 5 to 1
for n in range(5, 0, -1):
    print(n)
```

</div>

<!-- column 2 -->
<div>

- `range(start, stop, step)` can go **forwards or backwards**
- Useful for:
  - counting down
  - skipping values (e.g. every 2nd or 3rd item)

</div>

</div>

---

<!-- _class: ugm-invert -->

## Activity 4 – Countdown Timer

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Write a program that:

1. Asks for a starting number (e.g. `5`)
2. Uses a `for` loop with `range(start, 0, -1)` to print:

```text
5
4
3
2
1
Go!
```

</div>

<!-- column 2 -->
<div>

Hint:

```python
start = int(input("Start from: "))

for n in range(start, 0, -1):
    print(n)

print("Go!")
```

</div>

</div>

---

## Putting It Together – Mini Design Task

Design a program that:

- Reads 5 student names into a list
- Then uses a `for` loop to print:

```text
Student 1: <name>
Student 2: <name>
...
Student 5: <name>
```

Stretch goal:

- Also count how many names start with the letter `"A"` (case-insensitive)

---

<!-- _class: ugm-funky -->

## Summary – Today’s Concepts

You learned to:

- Use `for` loops to **repeat actions** over:
  - `range()` of numbers
  - lists
  - strings
- Combine `for` with **`if`** to make decisions inside loops
- Use the **locker corridor** analogy to reason about iteration

---

<!-- _class: ugm-invert -->

## Reflection Question

In your notes:

> Explain the difference between using a `for` loop with `range()` and using a `for` loop over a **list** of values. Give one example of each.

Then:

- Write 2–3 sentences describing **in your own words** how the **locker corridor** analogy helps you understand loops.
