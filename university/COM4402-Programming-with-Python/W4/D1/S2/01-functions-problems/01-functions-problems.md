# Functions Problem Set

## Overall structure and instructions

You will create **five** small projects (or one project with five modules) where each program file has a matching pytest file.

### Folder structure (inside your PyCharm project)

You can keep everything in one project folder, for example:

```text
project_root/
  functions/
    temperature_converter.py
    test_temperature_converter.py

    exam_grade_helper.py
    test_exam_grade_helper.py

    bus_fare_calculator.py
    test_bus_fare_calculator.py

    atm_refactor.py
    test_atm_refactor.py

    parking_meter_refactor.py
    test_parking_meter_refactor.py
```

### Running tests in PyCharm

1. Make sure **pytest** is installed in your environment (PyCharm can usually install it for you when you first run tests).
2. Right-click on a test file, e.g. `test_temperature_converter.py`.
3. Choose **“Run 'pytest in test_temperature_converter.py'”** (wording may vary slightly).
4. Alternatively, right-click in the project root and choose **“Run 'pytest in …'”** to run all tests.

## Problem 1 – Temperature Converter

- Program file: `temperature_converter.py`
- Test file: `test_temperature_converter.py` (provided separately)

### Functions to implement

1. `c_to_f(celsius: float) -> float`

   - Converts Celsius to Fahrenheit using the formula:
     \( F = C \times \frac{9}{5} + 32 \)
   - Parameters:
     - `celsius` (float): temperature in degrees Celsius.
   - Returns:
     - `float`: temperature in degrees Fahrenheit.

2. `f_to_c(fahrenheit: float) -> float`
   - Converts Fahrenheit to Celsius using the formula:
     \( C = (F - 32) \times \frac{5}{9} \)
   - Parameters:
     - `fahrenheit` (float): temperature in degrees Fahrenheit.
   - Returns:
     - `float`: temperature in degrees Celsius.

### Sample inputs and expected outputs

For `c_to_f`:

- Input: `c_to_f(0)` → Expected output: `32.0`
- Input: `c_to_f(100)` → Expected output: `212.0`
- Input: `c_to_f(-40)` → Expected output: `-40.0`
- Input: `c_to_f(37)` → Expected output: approximately `98.6`

For `f_to_c`:

- Input: `f_to_c(32)` → Expected output: `0.0`
- Input: `f_to_c(212)` → Expected output: `100.0`
- Input: `f_to_c(-40)` → Expected output: `-40.0`
- Input: `f_to_c(98.6)` → Expected output: approximately `37.0`

You may also choose to raise:

- `TypeError` if the argument is not a number (e.g. string, `None`).

## Problem 2 – Exam Grade Helper

- Program file: `exam_grade_helper.py`
- Test file: `test_exam_grade_helper.py`

### Functions to implement

1. `classify_mark(mark: int) -> str`

   - Classifies a single mark.
   - Parameters:
     - `mark` (int): mark between 0 and 100 inclusive.
   - Returns:
     - `"Fail"` if `mark < 40`
     - `"Pass"` if `40 <= mark < 70`
     - `"Distinction"` if `mark >= 70`
   - Errors:
     - Raise `ValueError` if `mark` is outside 0–100.
     - Raise `TypeError` if `mark` is not an integer.

2. `calculate_summary(marks: list[int]) -> tuple[int, float, int, int]`

   - Computes summary statistics for a list of marks.
   - Parameters:
     - `marks` (list of int): each mark should be between 0 and 100.
   - Returns a tuple:
     - `total` (int): sum of all marks.
     - `average` (float): average mark, or `0.0` if the list is empty.
     - `fail_count` (int): number of marks classified as `"Fail"`.
     - `distinction_count` (int): number of marks classified as `"Distinction"`.

   Implementation hint: you should internally call `classify_mark` on each mark.

### Sample inputs and expected outputs

For `classify_mark`:

- Input: `classify_mark(0)` → `"Fail"`
- Input: `classify_mark(39)` → `"Fail"`
- Input: `classify_mark(40)` → `"Pass"`
- Input: `classify_mark(69)` → `"Pass"`
- Input: `classify_mark(70)` → `"Distinction"`
- Input: `classify_mark(100)` → `"Distinction"`

For `calculate_summary`:

- Input: `calculate_summary([30, 40, 80])`

  - total = `150`
  - average = `50.0`
  - fail_count = `1` (only 30)
  - distinction_count = `1` (only 80)

- Input: `calculate_summary([])`
  - total = `0`
  - average = `0.0`
  - fail_count = `0`
  - distinction_count = `0`

You may raise:

- `TypeError` if marks is not a list of integers.
- `ValueError` if any mark is outside 0–100.

## Problem 3 – Bus Fare Calculator

- Program file: `bus_fare_calculator.py`
- Test file: `test_bus_fare_calculator.py`

### Function to implement

1. `get_fare(age: int, is_peak: bool) -> float`

   - Calculates bus fare based on age and whether it is peak time.
   - Base rules:
     - Normal adult fare (16–64): £2.50
     - Child (age < 16): half price → £1.25
     - Senior (age >= 65): fixed £1.00
   - Off-peak rule:
     - If `is_peak` is `False`, apply a 20% discount to the fare above
       (multiply by 0.8).
   - Parameters:
     - `age` (int): must be ≥ 0.
     - `is_peak` (bool): `True` for peak, `False` for off-peak.
   - Returns:

     - `float`: the final fare in pounds.

   - Errors:
     - Raise `ValueError` if `age < 0`.
     - Raise `TypeError` if `age` is not `int` or `is_peak` is not `bool`.

### Sample inputs and expected outputs

- Input: `get_fare(30, True)`

  - Adult peak → £2.50

- Input: `get_fare(30, False)`

  - Adult off-peak → £2.50 × 0.8 = £2.00

- Input: `get_fare(10, True)`

  - Child peak → £1.25

- Input: `get_fare(10, False)`

  - Child off-peak → £1.25 × 0.8 = £1.00

- Input: `get_fare(65, True)`

  - Senior peak → £1.00

- Input: `get_fare(80, False)`

  - Senior off-peak → £1.00 × 0.8 = £0.80

- Input: `get_fare(-1, True)`
  - Should raise `ValueError`.

## Problem 4 – Refactor Simple ATM to Functions

- Program file: `atm_refactor.py`
- Test file: `test_atm_refactor.py`

For testing, we will focus on pure functions that do not call `input()` directly. The menu loop itself does not need to be tested with pytest.

### Functions to implement

1. `deposit(balance: float, amount: float) -> float`

   - Applies deposit rules to update the balance.
   - Parameters:
     - `balance` (float): current balance (assumed ≥ 0).
     - `amount` (float): amount to deposit.
   - Logic:
     - If `amount <= 0`, raise `ValueError`.
     - Otherwise, return `balance + amount`.

2. `withdraw(balance: float, amount: float) -> float`

   - Applies withdrawal rules to update the balance.
   - Parameters:
     - `balance` (float): current balance (assumed ≥ 0).
     - `amount` (float): amount to withdraw.
   - Logic:
     - If `amount <= 0`, raise `ValueError`.
     - If `amount > balance`, raise `ValueError` (insufficient funds).
     - Otherwise, return `balance - amount`.

3. (Optional in tests) `show_balance(balance: float) -> str`
   - Returns a formatted string representation of the balance.
   - Parameters:
     - `balance` (float).
   - Returns:
     - `str` like `"Current balance: £100.00"`.

Your interactive `atm()` function can use `input()`/`print()` and call these helpers, but the tests will only call the helpers.

### Sample inputs and expected outputs

For `deposit`:

- `deposit(0.0, 50.0)` → `50.0`
- `deposit(100.0, 25.0)` → `125.0`
- `deposit(100.0, -10.0)` → raises `ValueError`

For `withdraw`:

- `withdraw(100.0, 40.0)` → `60.0`
- `withdraw(50.0, 50.0)` → `0.0`
- `withdraw(50.0, 60.0)` → raises `ValueError` (insufficient funds)
- `withdraw(50.0, -5.0)` → raises `ValueError`

For `show_balance` (if you implement it):

- `show_balance(100.0)` → `"Current balance: £100.00"`

## Problem 5 – Refactor Parking Meter to Functions

- Program file: `parking_meter_refactor.py`
- Test file: `test_parking_meter_refactor.py`

Here we build pure functions that can be tested separately from any interactive loop.

### Functions to implement

1. `add_time(current_minutes: int, minutes_to_add: int, max_minutes: int) -> int`

   - Adds parking time but caps at a maximum.
   - Parameters:
     - `current_minutes` (int): current accumulated parking time (≥ 0).
     - `minutes_to_add` (int): number of minutes to add (e.g. 30 or 60, must be > 0).
     - `max_minutes` (int): maximum allowed parking time (e.g. 120).
   - Logic:
     - If `minutes_to_add <= 0`, raise `ValueError`.
     - Compute `new_total = current_minutes + minutes_to_add`.
     - If `new_total > max_minutes`, return `max_minutes`.
     - Else return `new_total`.

2. `convert_minutes(time_minutes: int) -> tuple[int, int]`

   - Converts total minutes to (hours, minutes).
   - Parameters:
     - `time_minutes` (int): total minutes (≥ 0).
   - Returns:
     - `(hours, remaining_minutes)` where:
       - `hours = time_minutes // 60`
       - `remaining_minutes = time_minutes % 60`

3. `format_time(hours: int, minutes: int) -> str`
   - Formats hours and minutes into a human-readable string.
   - Parameters:
     - `hours` (int): number of hours (≥ 0).
     - `minutes` (int): number of minutes (≥ 0, < 60).
   - Returns:
     - For example:
       - If `hours = 0`, `minutes = 45` → `"45 minute(s)"`
       - If `hours = 1`, `minutes = 0` → `"1 hour(s)"`
       - If `hours = 1`, `minutes = 30` → `"1 hour(s) 30 minute(s)"`

### Sample inputs and expected outputs

For `add_time`:

- `add_time(0, 30, 120)` → `30`
- `add_time(90, 30, 120)` → `120` (capped)
- `add_time(120, 30, 120)` → `120` (already max)
- `add_time(0, -10, 120)` → raises `ValueError`

For `convert_minutes`:

- `convert_minutes(0)` → `(0, 0)`
- `convert_minutes(45)` → `(0, 45)`
- `convert_minutes(60)` → `(1, 0)`
- `convert_minutes(90)` → `(1, 30)`
- `convert_minutes(135)` → `(2, 15)`

For `format_time`:

- `format_time(0, 45)` → `"45 minute(s)"`
- `format_time(1, 0)` → `"1 hour(s)"`
- `format_time(2, 15)` → `"2 hour(s) 15 minute(s)"`

If you like, next step can be: drafting one example `test_*.py` file for one of these problems (e.g. `test_temperature_converter.py`) in the same style as earlier, tailored to the final function names and behaviours above.
