# Activities on Functions and Variable Scope

## Activity 1 – Fix the Greeting

Snippet:

```python
def greet():
    message = "Hello from the function"

greet()
print(message)
```

Task:
Explain why this code crashes, then fix it in **two** different ways:

- Version A: keep `print(message)` outside the function
- Version B: keep `message` inside the function but still print its value somehow

## Activity 2 – Local vs Global Guess

Snippet:

```python
count = 0

def add_one():
    count = count + 1
    print("Inside:", count)

add_one()
print("Outside:", count)
```

Tasks:

1. Predict what happens when this runs.
2. Run it and note the error.
3. Rewrite `add_one()` so that:
   - it takes `count` as a **parameter**
   - returns the **updated** count
   - the global `count` is updated correctly in the main code.

## Activity 3 – Complete the Function

Snippet:

```python
def area_of_rectangle(width, height):
    # TODO: calculate the area
    # TODO: return the result

w = float(input("Enter width: "))
h = float(input("Enter height: "))

# TODO: call the function and print "Area is X"
```

Tasks:

1. Complete the function body.
2. Complete the call at the bottom.
3. Explain which variables are local and which (if any) are global.

## Activity 4 – Parameter vs Global

Two versions:

```python
# Version 1
rate = 0.2

def calculate_tax(amount):
    return amount * rate
```

```python
# Version 2
def calculate_tax(amount, rate):
    return amount * rate
```

Tasks:

1. Write a short main program that uses **Version 1**.
2. Rewrite it to use **Version 2** instead (no global `rate`).
3. In your own words, describe one advantage of Version 2.

## Activity 5 – Bug Hunt: Discount Function

Snippet:

```python
discount = 0

def apply_discount(price):
    if price > 100:
        discount = 10
    final_price = price - discount
    return final_price

p = float(input("Enter price: "))
result = apply_discount(p)
print("Final price:", result)
```

Tasks:

1. Explain why this function does **not** behave as expected when `price > 100`.
2. Fix it without using `global`.
3. Hint: decide what the function really needs as **parameters** and what it should **return**.

## Activity 6 – ATM Helper Functions

Starter:

```python
def show_menu():
    print("1. Deposit")
    print("2. Withdraw")
    print("0. Exit")
    choice = input("Enter choice: ")
    return choice

def deposit(balance):
    amount = float(input("Amount to deposit: "))
    # TODO: if amount > 0, update balance; otherwise print an error
    # TODO: return the (possibly) updated balance

def withdraw(balance):
    amount = float(input("Amount to withdraw: "))
    # TODO: check amount > 0 and amount <= balance
    # TODO: update balance only if valid
    # TODO: return balance
```

Tasks:

1. Complete `deposit` and `withdraw` using only parameters and returns.
2. Write a small main loop using a **local** `balance` that calls these functions.
3. Identify which variables are local to each function.

## Activity 7 – Scope Explanation in Comments

Snippet:

```python
total = 0

def add_mark(mark):
    total = total + mark
    return total

mark1 = int(input("Enter mark 1: "))
total = add_mark(mark1)

mark2 = int(input("Enter mark 2: "))
total = add_mark(mark2)

print("Total:", total)
```

Tasks:

1. Run it and see what error occurs.
2. Fix it by changing the function **parameters/return**, not by using `global`.
3. Add comments explaining:
   - why the original version failed (scope),
   - how the fixed version passes data correctly.

## Activity 8 – Rewrite Using Functions

Original “flat” code:

```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age >= 18:
    print(f"Hello {name}, you are an adult.")
else:
    print(f"Hello {name}, you are under 18.")
```

Tasks:

1. Rewrite this as **two functions**:
   - `get_user_details()` → returns `name` and `age`
   - `print_message(name, age)` → prints the correct message
2. Write a short main section that calls both functions.
3. Explain which variables are local to each function.

## Activity 9 (Medium) – Login + Scope

Starter:

```python
def check_password(input_password):
    # TODO: compare input_password with the correct password
    # TODO: return True if correct, False otherwise

def login():
    # TODO: ask user for a password
    # TODO: call check_password()
    # TODO: print "Welcome" if True, "Access denied" if False
```

Tasks:

1. Choose a fixed correct password **inside** `check_password` (local constant).
2. Complete both functions without any globals.
3. Write a simple main block that calls `login()` twice:
   - once for a correct attempt
   - once for an incorrect attempt (you can simulate by running twice).

## Activity 10 (Medium) – Refactor Parking Time Calculator

Original code (all in one block):

```python
minutes = int(input("Enter total parking minutes: "))

hours = minutes // 60
remaining = minutes % 60

if hours > 0 and remaining > 0:
    print(f"{hours} hour(s) and {remaining} minute(s)")
elif hours > 0:
    print(f"{hours} hour(s)")
else:
    print(f"{remaining} minute(s)")
```

Tasks:

1. Refactor into **two functions**:
   - `convert_minutes(minutes)` → returns `(hours, remaining)`
   - `print_time(hours, remaining)` → prints the formatted message
2. Write a main section that:
   - reads `minutes`
   - calls both functions
3. For each function, list its **parameters**, its **return values**, and its **local variables**.
