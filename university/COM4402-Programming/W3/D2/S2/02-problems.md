# Combining Everything Problem Set

## Problem 1 – Simple ATM (Core Features)

Requirements:

- Start with `balance = 0.0`.
- Repeated menu:
  - `1. Deposit`
  - `2. Withdraw`
  - `3. Show balance`
  - `0. Exit`
- Deposit: positive amounts only.
- Withdraw: positive and ≤ balance.

Starter code:

```python
def atm_simple():
    balance = 0.0

    while True:
        print("\n=== Simple ATM ===")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Show balance")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            # TODO: handle deposit (check amount > 0, update balance)
            pass
        elif choice == "2":
            # TODO: handle withdraw (check > 0, <= balance)
            pass
        elif choice == "3":
            # TODO: show balance formatted to 2 decimal places
            pass
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")
```

---

## Problem 2 – Limited Login + Main Menu

Requirements:

- Up to 3 login attempts for `"admin" / "python123"`.
- On success, show main menu in a loop:
  - `1. Say hello`
  - `2. Show username`
  - `0. Logout`.

Starter code:

```python
def login_then_menu():
    correct_user = "admin"
    correct_pass = "python123"

    attempts = 0
    max_attempts = 3

    # Login phase
    while attempts < max_attempts:
        username = input("Username: ")
        password = input("Password: ")

        if username == correct_user and password == correct_pass:
            print("Login successful")
            break
        else:
            print("Incorrect username or password")
            attempts = attempts + 1

    if attempts == max_attempts:
        print("Account locked")
        return  # stop the function here

    # Main menu phase
    # TODO: write a while loop here to show the menu repeatedly
    #   while loop
    #     input choice
    #
    #     if choice == "1":
    #         # TODO: print a greeting
    #         pass
    #     elif choice == "2":
    #         # TODO: show the username that logged in
    #         pass
    #     elif choice == "0":
    #         print("Logging out...")
    #         break
    #     else:
    #         print("Invalid choice")
```

---

## Problem 3 – Marks Entry & Classification

Requirements:

- Ask how many marks.
- For each mark:
  - Classify: Fail / Pass / Distinction.
- At end: total, average, count of fails, count of distinctions.

Starter code:

```python
def marks_classification():
    n = int(input("How many marks will you enter? "))

    total = 0
    fail_count = 0
    distinction_count = 0

    # Loop to read each mark
    for i in range(1, n + 1):
        mark = int(input(f"Enter mark {i}: "))

        # TODO: classify the mark with if/elif/else
        # TODO: update total, fail_count, distinction_count
        pass

    # After the loop
    if n > 0:
        average = total / n
    else:
        average = 0

    # TODO: print total, average, fail_count, distinction_count
```

---

## Problem 4 – Enhanced ATM with Daily Limit

Requirements:

- `balance = 100.0`, `withdrawn_today = 0.0`, `max_withdraw = 250.0`.
- Menu:
  - `1. Deposit`
  - `2. Withdraw`
  - `3. Show balance`
  - `4. Show withdrawn today`
  - `0. Exit`
- Withdraw must respect:
  - amount > 0
  - amount ≤ balance
  - `withdrawn_today + amount <= max_withdraw`.

Starter code:

```python
def atm_with_limit():
    balance = 100.0
    withdrawn_today = 0.0
    max_withdraw = 250.0

    # TODO: write a while loop here to show the ATM menu repeatedly
    # while True:
    #     print("\n=== ATM with Daily Limit ===")
    #     print("1. Deposit")
    #     ...
    #     ...
    #     ...
    #     print("0. Exit")
    #
    #     choice = input("Enter choice: ")
    #
    #     if choice == "1":
    #         # TODO: deposit with positive check, update balance
    #         pass
    #     elif choice == "2":
    #         # TODO: withdraw with:
    #         #   - positive check
    #         #   - balance check
    #         #   - daily limit check using withdrawn_today and max_withdraw
    #         pass
    #     elif choice == "3":
    #         # TODO: print balance
    #         pass
    #     elif choice == "4":
    #         # TODO: print withdrawn_today and max_withdraw
    #         pass
    #     elif choice == "0":
    #         print("Goodbye!")
    #         break
    #     else:
    #         print("Invalid choice")
```

---

## Problem 5 – Parking Meter Simulator

Requirements:

- `time_minutes = 0`, `max_minutes = 120`.
- Menu:
  - `1. Insert £1 (30 minutes)`
  - `2. Insert £2 (60 minutes)`
  - `3. Show time remaining`
  - `0. Finish and print ticket`
- Do not allow `time_minutes` to exceed `max_minutes`.
- Show time as hours and minutes.

Starter code:

```python
def parking_meter():
    time_minutes = 0
    max_minutes = 120

    # TODO: write a while loop here to show the parking menu repeatedly
    #
    #     input choice
    #
    #     if choice == "1":
    #         # TODO: add 30 minutes (without exceeding max_minutes)
    #         pass
    #     elif choice == "2":
    #         # TODO: add 60 minutes (without exceeding max_minutes)
    #         pass
    #     elif choice == "3":
    #         # TODO: show time remaining in hours and minutes
    #         # hint: hours = time_minutes // 60, minutes = time_minutes % 60
    #         pass
    #     elif choice == "0":
    #         print("Printing ticket...")
    #         # TODO: maybe show final time before exiting
    #         break
    #     else:
    #         print("Invalid choice")
```
