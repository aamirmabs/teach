---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Functions & Variable Scope"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# COM4402 – Functions & Scope

## Where Do Variables “Live” in Python?

---

<!-- _class: ugm-funky -->

## Session Goals

By the end of this session, you should be able to:

- Understand and use **functions** in Python
- Explain what **scope** means for a variable in Python
- Distinguish between **local** and **global** variables
- Predict which variables are visible **inside** and **outside** a function
- Refactor a longer program (e.g. ATM-style) into **functions** that share data correctly

---

<!-- _class: ugm-invert -->

## What Is a Function?

A **function** is a reusable block of code that performs a specific task.

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Why use functions?

- Avoid repeating the **same code** many times
- Break a large problem into **smaller pieces**
- Make programs easier to **read**, **test**, and **fix**

</div>

<!-- column 2 -->
<div>

General idea:

```python
def function_name(parameters):
    # code
    # maybe use parameters
    # maybe return a value
```

</div>

</div>

---

## Basic Function Syntax

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Structure:

```python
def greet():
    print("Hello!")

# calling the function
greet()
greet()
```

</div>

<!-- column 2 -->
<div>

Key points:

- `def` introduces a **function definition**
- `greet` is the **name**
- `()` means “no parameters”
- Indented block is the **function body**
- To run it, we **call** it: `greet()`

</div>

</div>

---

## Functions with Parameters

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Functions can take **inputs** (parameters):

```python
def greet(name):
    print(f"Hello {name}!")

greet("Aisha")
greet("Bilal")
```

</div>

<!-- column 2 -->
<div>

Here:

- `name` is a **parameter**
- `"Aisha"` and `"Bilal"` are **arguments** (values we pass in)
- The function can be reused with different values

</div>

</div>

---

## Functions that Return a Value

Some functions **compute** something and give back a result:

```python
def add(a, b):
    result = a + b
    return result

total = add(3, 4)
print("Total is", total)
```

Notes:

- `return` sends a value back to the caller
- `a`, `b`, and `result` are **local** to `add`
- `total` is used outside after the function finishes

---

<!-- _class: ugm-invert -->

## Using Functions to Organise a Program

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Instead of one big block:

```python
# long code here...
# more long code...
# even more long code...
```

Benefits:

- Each function has **one job**
- Easier to **read**, **debug**, and **reuse**
</div>

<!-- column 2 -->
<div>

We split into functions:

```python
def show_menu():
    # print menu options

def handle_deposit(balance):
    # ask for amount, update balance, return new balance

def handle_withdraw(balance):
    # ask for amount, check funds, return new balance

def atm():
    # main loop that uses the helper functions
```

</div>

</div>

---

## Functions and Previous Topics

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Functions can contain:

- Input / output:
  - `input()`, `print()`
- Decisions:
  - `if`, `elif`, `else`
- Loops:
  - `for`, `while`
- Calculations and string handling

</div>

<!-- column 2 -->
<div>

Example:

```python
def classify_mark(mark):
    if mark < 40:
        return "Fail"
    elif mark < 70:
        return "Pass"
    else:
        return "Distinction"
```

We can call `classify_mark()` from inside a loop for many marks.

</div>

</div>

---

## Why Scope Matters

<!-- _class: ugm-funky -->

Scope = **where** a variable is recognised.

- Some variables only exist **inside a function**
- Others exist for the **whole file**

If you don’t understand scope, you get:

- `"NameError: name 'x' is not defined"`
- Surprising behaviour when two variables have the **same name**

---

## Simple Example – Local Variable

```python
def greet():
    message = "Hello from inside the function"
    print(message)

greet()
print(message)  # What happens here?
```

- `message` is created **inside** `greet()`
- It is a **local variable**
- It only exists **inside** the function

---

<!-- _class: ugm-invert -->

## Local Scope – Key Idea

> A variable created **inside** a function belongs to that function.
> It cannot be used outside it.

- Local to `greet()`
- Disappears when the function finishes

---

## Simple Example – Global Variable

```python
message = "Hello from outside"

def greet():
    print(message)

greet()
print(message)
```

Here:

- `message` is created **outside** any function
- It is a **global variable**
- Accessible **inside and outside** the function

---

<!-- _class: ugm-invert -->

## Global Scope – Key Idea

> A variable created **at the top level** of your file is global.
> It can be read from inside functions.

But: globals can cause confusion if overused.

For now, we’ll **read** globals inside functions but avoid changing them.

---

## When Names Clash

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

```python
message = "Global message"

def greet():
    message = "Local message"
    print("Inside:", message)

greet()
print("Outside:", message)
```

</div>

<!-- column 2 -->
<div>

Output:

```text
Inside: Local message
Outside: Global message
```

- The **local** `message` in `greet()` **hides** the global one while inside the function.

</div>

</div>

---

## Scope Rules (Simplified)

1. A name **assigned inside** a function → local to that function
2. A name **assigned at top level** → global
3. Inside a function:
   - Python uses **local** variables first
   - If not found locally, it looks for a **global** with that name

---

## Functions that Use Parameters

Better than relying on globals:

```python
def greet(name):
    message = f"Hello {name}"
    print(message)

greet("Aisha")
```

- `name` is a **parameter** → local to `greet`
- `message` is also local
- Function receives **data as arguments**, doesn’t fetch globals

---

## Example – Function Returning a Value

```python
def add(a, b):
    result = a + b
    return result

x = add(3, 4)
print(x)
```

- `a`, `b`, `result` are **local**
- `x` is **global** in this file
- Data flows using **parameters** and **return values**

---

<!-- _class: ugm-invert -->

## Activity 1 – Predict the Output

```python
total = 10

def add_five(x):
    total = x + 5
    return total

y = add_five(total)
print("y =", y)
print("total =", total)
```

Questions:

- What is printed for `y`?
- What is printed for `total`?
- Does the function change the global `total`?

---

## Applying Scope to Previous Work

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

We’ve written code like this before (single block):

```python
balance = 0.0

while True:
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show balance")
    print("0. Exit")

    choice = input("Enter choice: ")
    # many lines of code here...
```

</div>

<!-- column 2 -->
<div>

Today: split this into **functions**, and decide:

- What should each function **know** (local variables)?
- What should be **shared** (parameters / return values)?

</div>

</div>

---

## Refactoring – ATM Example (High Level)

We’ll build:

- A **main function** that controls the loop
- Helper functions:
  - `show_menu()`
  - `handle_deposit(balance)` → returns new balance
  - `handle_withdraw(balance)` → returns new balance
  - `show_balance(balance)`

Goal: avoid too many globals. Pass `balance` in and out.

---

## Step 1 – Menu Function

```python
def show_menu():
    print("\n=== Simple ATM ===")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show balance")
    print("0. Exit")
    choice = input("Enter choice: ")
    return choice
```

- `choice` is **local** to `show_menu`, but returned to caller
- No globals needed here

---

## Step 2 – Deposit Function

```python
def handle_deposit(balance):
    amount = float(input("Enter amount to deposit: "))
    if amount > 0:
        balance = balance + amount
        print(f"Deposited £{amount:.2f}")
    else:
        print("Amount must be positive.")
    return balance
```

- `balance` is a **parameter** (local copy of value)
- Function returns the **updated** balance
- Caller decides what to do with the returned value

---

## Step 3 – Withdraw Function

```python
def handle_withdraw(balance):
    amount = float(input("Enter amount to withdraw: "))
    if amount <= 0:
        print("Amount must be positive.")
    elif amount > balance:
        print("Insufficient funds.")
    else:
        balance = balance - amount
        print(f"Withdrew £{amount:.2f}")
    return balance
```

---

## Step 4 – Show Balance Function

```python
def show_balance(balance):
    print(f"Current balance: £{balance:.2f}")
```

- Reads balance passed as parameter
- Does **not** modify it

---

<!-- _class: ugm-funky -->

## Step 5 – Main ATM Loop Using Functions

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

```python
def atm():
    balance = 0.0  # local to atm()

    while True:
        choice = show_menu()

        if choice == "1":
            balance = handle_deposit(balance)
        elif choice == "2":
            balance = handle_withdraw(balance)
        elif choice == "3":
            show_balance(balance)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")
```

</div>

<!-- column 2 -->
<div>

- `balance` is **local** to `atm`
- Other functions **don’t see** it directly
- They receive it as a parameter and return an updated value

</div>

</div>

---

## Why This Is Better

Compared to one huge block:

- Each function:
  - has a **clear job**
  - uses **local variables**
  - is easier to test
- `atm()` clearly shows the **flow** of the program
- Fewer surprises with variables:
  - No accidental changes from far away
  - Scope is controlled

---

<!-- _class: ugm-invert -->

## Activity 2 – Add a Daily Limit with Scope in Mind

Extend the ATM functions:

- In `atm()`, add:
  - `withdrawn_today = 0.0`
  - `max_withdraw = 250.0`
- Write a new function:

```python
def handle_withdraw_with_limit(balance, withdrawn_today, max_withdraw):
    # similar to handle_withdraw, but also
    # checks withdrawn_today + amount <= max_withdraw
    # and returns BOTH updated balance and withdrawn_today
    return balance, withdrawn_today
```

Then update `atm()` to use this function and assign both returned values.

---

## Common Scope Mistakes

- Trying to use a local variable **outside** its function:

  ```python
  def f():
      x = 10

  f()
  print(x)  # NameError
  ```

- Reusing the same name locally and globally and assuming they are the same variable.
- Modifying globals inside functions without realising it (we’ll avoid `global` for now).

---

## Practical Guidelines

When writing functions:

1. Ask: “What **inputs** does this function need?”
   - Put them in the **parameter list**
2. Ask: “What **outputs** does this function produce?”
   - Return them with `return`
3. Minimise use of **global variables**
4. Keep variables as local as possible:
   - Easier to reason about
   - Fewer unexpected interactions

---

<!-- _class: ugm-funky -->

## Summary – Today’s Concepts

You have learned to:

- Explain **local** vs **global** scope
- Predict which variables are visible where
- Pass information via **parameters** and **return values**
- Refactor a larger program (ATM-style) into **functions** with clear scope

---

## Reflection Task

In your notes:

> Take one of your previous programs (e.g. a marks calculator or while-loop menu) and:
>
> 1. List all the variables it uses.
> 2. Decide which function each variable should belong to (local).
> 3. Decide which values need to be passed as parameters or returned.
