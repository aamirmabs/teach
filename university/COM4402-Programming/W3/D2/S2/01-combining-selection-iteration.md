---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Combining Selection & Iteration"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# COM4402 – Combining Selection & Iteration

## Building Larger Programs with `if`, `for`, `while`

---

<!-- _class: ugm-funky -->

## Session Focus

We are **not** learning new Python features today.

Instead, we will:

- Combine what we already know:
  - `input()`, `print()`
  - Types: `int`, `float`, `str`
  - String handling & formatting (f-strings)
  - Decisions: `if / elif / else`, `match`
  - Loops: `for`, `while`, do‑while style patterns
  - Simple arithmetic
- Apply them to **larger problems**, e.g.:
  - ATM simulator (deposit / withdraw menu)
  - Repeated input with validation

---

## Thinking Programmatically – Big Picture

Good programmers:

1. **Understand the problem** in plain English
2. **Identify inputs** and **outputs**
3. **Spot decisions** (where choices are made)
4. **Spot repetition** (where loops are needed)
5. Write **pseudocode** before Python
6. Translate pseudocode into `if` + loops
7. Test with **small examples** and refine

Today we practise this process.

---

## What We Can Use So Far (Toolbox)

- **Input & Output**
  - `input()`, `print()`, f-strings
- **Data Types**
  - `int`, `float`, `str`, type casting
- **Decision Making**
  - `if`, `elif`, `else`
  - nested `if`
  - `match`/`case` (for simple menus / choices)
- **Iteration**
  - `for` with `range()`
  - `while` loops
  - `while True:` + `break` (do-while style)
- **No data structures yet:**
  - We **avoid** lists, dictionaries, etc. in this session

---

## Key Idea – Conditions _Inside_ Loops

We often need loops **and** decisions together.

Example pattern:

```python
while condition:
    # get input
    # use if/elif/else to decide what to do
```

Real-world analogy:

- While the ATM session is active:
  - show a menu
  - user chooses an option
  - you decide what to do based on the choice

---

## Mini Example – Simple Menu + `if`

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

```python
while True:
    print("1. Say hello")
    print("2. Say goodbye")
    print("0. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("Hello!")
    elif choice == "2":
        print("Goodbye!")
    elif choice == "0":
        print("Exiting...")
        break
    else:
        print("Invalid choice, try again.")
```

</div>

<!-- column 2 -->
<div>

We are combining:

- **Loop** → keep showing menu
- **Selection** → respond to each choice

</div>

</div>

---

<!-- _class: ugm-invert -->

## Guidelines – Thinking About Menus

When designing a menu-driven program:

1. Decide what **options** you need
   e.g. `1. Deposit`, `2. Withdraw`, `3. Show balance`, `0. Exit`
2. Decide what should happen for each option
3. Choose a **loop** to keep showing the menu
4. Inside the loop:
   - read user choice
   - use `if/elif/else` (or `match`) to handle it
5. Have a clear **exit condition** (`0` or `"q"` etc.)

---

## The ATM Simulator – Requirements

We will build a very **simple** ATM:

- Start with a **balance**, e.g. `balance = 0` or `100`
- Show a menu repeatedly:
  - `1. Deposit`
  - `2. Withdraw`
  - `3. Show balance`
  - `0. Exit`
- For option 1: ask for deposit amount, add to balance
- For option 2: ask for withdrawal amount
  - refuse if there is not enough money
- For option 3: display current balance
- For option 0: exit the program

---

## ATM – First Pseudocode

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

```
SET balance to 0

REPEAT
    SHOW menu
    INPUT choice

    IF choice is "1"
        INPUT deposit amount
        ADD to balance
    ELSE IF choice is "2"
        INPUT withdrawal amount
        IF withdrawal <= balance
            SUBTRACT from balance
        ELSE
            SHOW "Insufficient funds"
```

</div>

<!-- column 2 -->
<div>

```
    ELSE IF choice is "3"
        SHOW balance
    ELSE IF choice is "0"
        SHOW "Goodbye"
        STOP loop
    ELSE
        SHOW "Invalid choice"
UNTIL user chooses "0"
```

</div>

</div>

---

<!-- _class: ugm-funky -->

## ATM – Translating to `while` + `if`

```python
balance = 0

while True:
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show balance")
    print("0. Exit")

    choice = input("Enter choice: ")
    if choice == "1":
        # deposit
    elif choice == "2":
        # withdraw
    elif choice == "3":
        # show balance
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")
```

---

## ATM – Deposit Branch

```python
if choice == "1":
    amount = float(input("Enter amount to deposit: "))
    if amount > 0:
        balance = balance + amount
        print(f"Deposited £{amount:.2f}")
    else:
        print("Amount must be positive")
```

Notes:

- We use another `if` **inside** the deposit branch → validation
- This is selection **inside** iteration

---

## ATM – Withdraw Branch

```python
elif choice == "2":
    amount = float(input("Enter amount to withdraw: "))
    if amount <= 0:
        print("Amount must be positive")
    elif amount > balance:
        print("Insufficient funds")
    else:
        balance = balance - amount
        print(f"Withdrew £{amount:.2f}")
```

We now have:

- `while True:` → loop
- `if/elif` on `choice` → menu options
- inner `if/elif/else` → validation logic

---

<!-- _class: ugm-invert -->

## Activity 1 – Complete the ATM Skeleton

Task:

1. Start from the skeleton with `balance = 0` and `while True:`
2. Implement:
   - Deposit branch with validation (no negative deposits)
   - Withdraw branch with validation (no negative and no overdraft)
   - Show balance branch
3. Test manually with:
   - Valid deposit and withdraw
   - Withdraw more than balance
   - Invalid menu option

---

## Thinking Programmatically – Checklist

When solving a problem:

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

1. **Inputs**

   - What does the user enter?
   - Are there any **restrictions** (e.g. > 0)?

2. **Outputs**

   - What do we need to display?

3. **State**

   - What must the program **remember** between steps?
     (e.g. `balance`, `attempts`)

</div>

<!-- column 2 -->
<div>

4. **Decisions**

   - Where do we branch with `if/elif/else`?

5. **Repetition**
   - Where do we use `while` or `for`?

</div>

</div>

---

## Example – Limited Login Attempts

Specification:

- Correct password: `"python123"`
- User has **3 attempts**
- On success → `"Login successful"` and stop
- After 3 failures → `"Account locked"`

We must track:

- `attempts` (state)
- `password` input (each loop)
- conditions:
  - `password == correct_password`
  - `attempts < 3`

---

## Limited Login – Pseudocode

```
SET correct_password to "python123"
SET attempts to 0
SET max_attempts to 3

WHILE attempts < max_attempts
    INPUT password
    IF password == correct_password
        OUTPUT "Login successful"
        STOP
    ELSE
        OUTPUT "Incorrect password"
        INCREMENT attempts

OUTPUT "Account locked"
```

---

<!-- _class: ugm-funky -->

## Limited Login – Code

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

```python
correct_password = "python123"
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    pwd = input("Enter password: ")
    if pwd == correct_password:
        print("Login successful")
        break
    else:
        print("Incorrect password")
        attempts = attempts + 1

if attempts == max_attempts:
    print("Account locked")
```

</div>

<!-- column 2 -->
<div>

Again we are combining:

- **Loop** (`while`)
- **Selection** (`if/elif/else`)
- **State** (`attempts`)

</div>

</div>

---

## Activity 2 – Extend the ATM

Add **extra rules** to your ATM:

1. Add a **daily limit**, e.g. `max_withdraw = 250`
2. Track how much has been withdrawn in this session
3. Before allowing a withdrawal, also check that:
   - `amount + withdrawn_today <= max_withdraw`

Think in steps:

- What new **state** do we need?
  (`withdrawn_today = 0`)
- Where do we **update** it?
- What new **conditions** do we add?

---

## Combining Concepts – What We’re Really Practising

We are now using:

- **Variables** to remember state (balance, attempts, totals)
- **Arithmetic** to compute new values
- **Selection** (`if`, `elif`, `else`) to handle cases
- **Iteration** (`while`, sometimes `for`) to:
  - show menus
  - repeat until valid
  - repeat until exit

No new syntax – just **larger problems** built from small pieces.

---

<!-- _class: ugm-invert -->

## Guidelines – Step-by-Step Problem Solving

When you see a new problem:

1. **Highlight keywords**: “until”, “again”, “maximum”, “if”
2. Draw a **little diagram** of the process
3. Write **pseudocode** first
4. Identify:
   - variables (state)
   - decisions (if/else)
   - loops (while/for)
5. Only then start writing Python

If stuck:
try a **smaller version** of the problem first.

---

## Activity 3 – Design Your Own Menu Program

Pick a scenario (no lists yet):

- Simple **vending machine**:
  - balance, price of items, top-up, buy
- **Parking meter**:
  - add coins, show time remaining, cancel and refund
- **Quiz** with 3 fixed questions:
  - menu to start quiz, show score, exit

Task:

- Write requirements in English
- Identify:
  - inputs, outputs, state, decisions, loops
- Draft pseudocode

---

<!-- _class: ugm-funky -->

## Summary – Today’s Concepts

You practised:

- Combining:
  - `if/elif/else`
  - `while` loops
  - variables & arithmetic
- Building:
  - menu-driven programs
  - stateful simulations (ATM, login)
- Thinking in terms of:
  - **Inputs → Process → Outputs**
  - **State + Decisions + Repetition**

---

<!-- _class: ugm-invert -->

## Reflection Question

In your notes:

> Choose either the ATM or the limited login problem.
>
> 1. List all the variables it needs
> 2. For each variable, write what it represents and where it changes
> 3. Explain how the loop and `if/else` work together

This is the kind of reasoning you will need for the **coursework** and **exam** problems.
