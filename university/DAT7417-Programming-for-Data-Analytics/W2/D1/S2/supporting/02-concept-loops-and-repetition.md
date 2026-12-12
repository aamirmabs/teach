# Concept Sheet: Repeating Work with for and while

## What this covers and why it matters

Data work is repetition: read every row, total every day, check every patient. Typing the same line a thousand times is impossible. A **loop** repeats a block of code for you. One pass through the block is one **iteration**.

---

## The analogy

In a spreadsheet you write a formula once and **fill down**: the same rule is applied to every row. A `for` loop is fill-down. A `while` loop is a cashier who keeps saying "please enter your PIN" until it is right.

---

## Idea 1: `for` repeats a known number of times

`for i in range(5)` runs the block five times. The loop variable `i` holds `0`, then `1`, then `2`, `3`, `4`. The stop number is never included, which is the most common source of mistakes.

## Idea 2: `range()` has three shapes

- `range(5)`: counts from 0. Use it when you know how many times
- `range(1, 6)`: starts at 1 and stops before 6. Use it when your start is not zero
- `range(0, 20, 5)`: adds a step. Use it when you need to jump. A negative step counts down

## Idea 3: the accumulator

A variable that starts at `0` and collects a running total. Inside the loop you write `total = total + i`, which reads "the new total is the old total plus `i`". Set it to zero **before** the loop or Python raises a `NameError`.

## Idea 4: `while` repeats until a condition is false

A `while` loop needs three things: a **set-up** (a starting value), a **condition** (keep going while this is `True`) and an **update** (something in the block that changes the value the condition checks). Without the update the loop never ends. That is an **infinite loop**.

## Idea 5: validation

**Validation** means checking a typed value is sensible and asking again if not. The pattern is: ask once, then `while` the answer is not sensible, say so and ask again.

---

## Which one do I use?

- If you know how many times, use `for` with one number
- If your start is not zero, add a start: `range(1, 6)`
- If you need to jump, add a step. To count down, use a negative step
- If you need a total, add an accumulator and set it to 0 before the loop
- If you do not know how many times, use `while`
- If you are checking what the user typed, use the validation pattern

---

## Worked example: the clinic intake

```python
num_patients = int(input("How many patients to log? "))
while num_patients <= 0:
    print("Please enter a positive number.")
    num_patients = int(input("How many patients to log? "))

high_bp_count = 0
for i in range(1, num_patients + 1):
    bp = int(input(f"Patient {i} systolic BP: "))
    if bp >= 140:
        high_bp_count = high_bp_count + 1

print(f"Logged {num_patients} patients | High BP alerts: {high_bp_count}")
```

With inputs `0`, `3`, `120`, `150`, `141` the last line is `Logged 3 patients | High BP alerts: 2`. The `while` handled the bad `0`. The `for` read each patient. The `if` counted the high readings.

---

## Common traps

- **Off-by-one**: `range(1, 5)` stops at 4. No red text, just a wrong total
- **Accumulator not set**: `NameError: name 'total' is not defined`
- **Nothing changes in the `while`**: an infinite loop. Stop it with the red Stop square (Ctrl + F2 on Windows, Cmd + F2 on Mac)
- **A decimal in `range()`**: `TypeError: 'float' object cannot be interpreted as an integer`

---

## Practice (answers are in the Day 1 solutions file)

1. **Predict.** What does `for i in range(2, 10, 3): print(i)` print?

2. **Fix.** This should add the numbers 1 to 5 and print `15`, but it prints `10`. What is wrong?

```python
total = 0
for i in range(1, 5):
    total = total + i
print(total)
```

3. **Build.** Ask for a number from 1 to 10. If it is outside that range, say so and ask again. Check values: typing `0`, `11`, `7` accepts `7`.
