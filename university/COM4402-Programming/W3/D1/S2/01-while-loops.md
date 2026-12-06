---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Python `while` & Do-While Style Loops"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# COM4402 – Python `while` Loops

## Repeating _Until_ a Condition Changes

(While & Do-While Style Loops in Python)

---

<!-- _class: ugm-funky -->

## Recap – Where Are We?

So far, we have used:

- **Variables & Types**
  - `int`, `float`, `str`
- **Input/Output**
  - `input()`, `print()`, f-strings
- **Strings**
  - `.strip()`, `.upper()`, `.lower()`, `.replace()`
- **Decisions**
  - `if`, `elif`, `else`, nested `if`
  - `match/case` for multi-way branching
- **Loops**
  - `for` loops with `range()`, lists and strings

This session, we add **`while` loops** and a **“do-while style”** pattern in Python.

---

## Analogy – Repeating Tasks at Home

Think about 3 different routines:

1. **For loop** – “Put 10 chairs in a row”

   - You know **exactly** how many times to repeat.

2. **While loop** – “Wash dishes **while** the sink is not empty”

   - You do **not** know how many dishes there are.

3. **Do-while style** – “Try logging in:
   show the login screen, **then** keep asking while it’s wrong”
   - You want the code to run **at least once**,
     then repeat **while** a condition is true.

We’ll map each of these to Python.

---

## `for` vs `while` – Big Picture

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

- Use a **`for` loop** when:

  - You know the number of repetitions
  - You are looping over a collection: list, string, range

</div>

<!-- column 2 -->
<div>

- Use a **`while` loop** when:
  - You **don’t know** how many times
  - You repeat “until something happens”
    (user chooses to exit, input is valid, game is over…)

</div>

</div>

---

## Basic `while` Loop – Syntax

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Generic shape:

```python
while condition:
    # code to repeat
    # (make sure something changes!)
```

</div>

<!-- column 2 -->
<div>

Example: count from 1 to 5:

```python
count = 1

while count <= 5:
    print(count)
    count = count + 1  # update!
```

</div>

</div>

- Check condition **before** each repetition
- If condition is `False` at the start, loop **never runs**

---

<!-- _class: ugm-invert -->

## Activity 1 – Simple Counter

Predict the output:

```python
x = 0

while x < 3:
    print("x is", x)
    x = x + 1
```

Then:

- Run it in Python
- Change the condition to `x <= 3`
- What changes and why?

---

## Danger Zone – Infinite Loops

If you forget to update the variable, the loop may **never end**:

```python
count = 1

while count <= 5:
    print(count)
    # whoops, forgot: count = count + 1
```

The condition `count <= 5` is **always true**.

Rule of thumb:

> In every `while` loop, make sure
> something inside can eventually make the condition **False**.

---

<!-- _class: ugm-funky -->

## Example – Menu with `while`

```python
choice = ""

while choice != "0":
    print("1. Say hello")
    print("2. Say goodbye")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Hello!")
    elif choice == "2":
        print("Goodbye!")
    elif choice == "0":
        print("Exiting...")
    else:
        print("Invalid choice")
```

- We keep looping **while choice is not `"0"`**.

---

## “Do-While” – The Idea

Many languages have:

```pseudo
DO
    do something
WHILE condition
```

This **guarantees** the body runs **at least once**,
then repeats _while_ the condition is true.

Python has no `do` keyword,
but we can **simulate** it.

---

## Analogy – Do-While vs While

Think about **checking homework**:

- **While**:

  - “If there is any homework, check it.”
  - It’s possible there is **none** → you do **nothing**.

- **Do-While**:
  - “Check homework once, then keep checking while more arrives.”
  - You **always** check at least once.

Python:

- **`while` loop** → “check condition first”
- **do-while style** → “run once, then check with `while`”

---

<!-- _class: ugm-invert -->

## Do-While Style Pattern in Python

Example: ask for a positive number
(we want to prompt at least once):

```python
while True:
    number = int(input("Enter a positive number: "))
    if number > 0:
        break
    print("That is not positive, try again.")

print("You entered:", number)
```

Pattern:

- Use `while True:` for an **infinite loop**
- Use `break` to exit when we’re done
- This is similar to a **do-while**: ask at least once, repeat while invalid.

---

## Comparing the Three (Analogy Summary)

- **For loop** – “Set 10 chairs”:
  You know **how many** repetitions.

- **While loop** – “Wash dishes while the sink is not empty”:
  Condition is checked **before** each wash.

- **Do-while style** – “Ask password, then repeat while incorrect”:
  You **ask at least once**, then repeat as long as needed.

---

<!-- _class: ugm-funky -->

## Example – Guess the Number (While Loop)

We don’t know **how many** guesses the user will need:

```python
secret = 7
guess = None

while guess != secret:
    guess = int(input("Guess the number (1–10): "))

    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print("Correct!")
```

- Loop continues while `guess != secret`
- Condition may be true many times, or just once

---

## Activity 2 – Password Check (Do-While Style)

Write a program that:

- Stores a password in a variable, e.g. `correct = "python123"`
- Keeps asking the user to `"Enter password:"`
- If correct, print `"Access granted"` and stop
- If wrong, print `"Try again"` and ask again

Use this **pattern**:

```python
while True:
    # ask for password
    # if correct → break
    # else → message and loop again
```

---

## Example – Summing Until 0 (Sentinel Loop)

We don’t know how many numbers the user will enter.

Rule: keep reading numbers until the user enters `0`.

```python
total = 0

while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    total = total + num

print("Total is:", total)
```

- `0` is called a **sentinel value** (it means “stop”)

---

<!-- _class: ugm-invert -->

## Activity 3 – Average Until 0

Extend the previous idea:

- Keep asking for marks (0–100)
- `0` means “stop”
- At the end, print:
  - how many marks
  - the average mark

Hints:

- Track both `total` and `count`
- Be careful not to include the final `0` in the calculations

---

## `for` vs `while` – Code Comparison

Count from 1 to 5:

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

```python
# for version
for i in range(1, 6):
    print(i)
```

</div>

<!-- column 2 -->
<div>

```python
# while version
i = 1
while i <= 5:
    print(i)
    i = i + 1
```

</div>

</div>

They do the **same thing**,
but `for` is shorter when we know the range.

---

<!-- _class: ugm-funky -->

## Activity 4 – Convert `for` to `while`

Convert this `for` loop into a `while` loop:

```python
for i in range(3):
    name = input("Enter a name: ")
    print("Hello", name)
```

Questions:

- Which version is easier to read?
- When might you prefer `while` anyway?

---

## Common Pitfalls with `while`

Watch out for:

- **Forgetting to update** the loop variable
- Using the **wrong condition** (never becomes false)
- Relying on `break` without a clear plan

Checklist:

- What makes the condition **false** eventually?
- Do I need a **maximum number of attempts** as a safety?

---

<!-- _class: ugm-invert -->

## Mini Design Task – Simple Login Menu

Design a program that:

- Shows a menu:
  - `1. Login`
  - `0. Exit`
- If user chooses `1`:
  - Ask for username and password
  - Check them against stored values
  - Say success or failure
- Menu repeats until user chooses `0`

Use a **`while` loop** around the menu.

Stretch:
Use a **do-while style** pattern for the login attempts.

---

<!-- _class: ugm-funky -->

## Summary – Today’s Concepts

You learned to:

- Use **`while` loops** to repeat until a condition changes
- Recognise when to pick:
  - `for` (known count / collections)
  - `while` (unknown count / condition-based)
  - do-while style (run once, then repeat while needed)
- Use patterns with:
  - `while True:` + `break`
  - Sentinel values like `0` to stop input

---

<!-- _class: ugm-invert -->

## Reflection Question

In your notes:

> Describe a task from daily life that fits
> (a) a `for` loop,
> (b) a `while` loop, and
> (c) a do-while style loop.

For each one:

- Write 1–2 sentences explaining why that loop type fits
- Sketch a tiny Python snippet for one of them.
