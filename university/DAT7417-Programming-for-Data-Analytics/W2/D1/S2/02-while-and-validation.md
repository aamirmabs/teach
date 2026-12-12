---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W2 · D1 · S2 - while and Validation"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Repeat Until It Is Right
## while Loops and Validation

**Week 2, Day 1 · Part 2**

---

<!-- _class: default -->

## Where We Are Going (about 25 minutes)

1. When you do not know how many times (3 min)
2. Your first `while` loop (5 min)
3. Asking again until the answer is sensible (5 min)
4. Break it, stop it, fix it (5 min)
5. Build the **clinic batch intake** (7 min)

Chat signals: `ran it`, `stuck`, `fixed it`.

---

<!-- _class: default -->

## What If the Answer Makes No Sense?

A clinic program asks: *How many patients to log?* A user types `0`, or `-5`.

- The rest of the program would run on nonsense
- A cashier does not accept a wrong PIN once and carry on. They ask **again**, until it is right
- Checking that a typed value is sensible, and asking again if not, is called **validation**

Use `for` when you know how many times. Use `while` when you do **not**.

---

<!-- _class: default -->

## Anatomy of a `while` Loop

```text
while count > 0:          <- while + condition + colon
    print(count)          <- block: runs again and again
    count = count - 1     <- must change what the condition checks
```

Python checks the condition **before every pass**. While it is `True`, the block runs. When it becomes `False`, the loop ends.

| Part | Job |
| --- | --- |
| set up | give `count` a starting value |
| condition | keep going while this is `True` |
| update | change `count` so the loop can end |

---

<!-- _class: invert -->

## Your Turn 1: A Countdown (4 min)

In `loops.py`, type:

```python
count = 3
while count > 0:
    print(count)
    count = count - 1
print("Lift off")
```

**Predict** the output, run it, type `ran it`. Then change `3` to `5`.

*(Answer: `3`, `2`, `1`, `Lift off`.)*

---

<!-- _class: default -->

## The Validation Pattern

```python
num_patients = int(input("How many patients to log? "))
while num_patients <= 0:
    print("Please enter a positive number.")
    num_patients = int(input("How many patients to log? "))
```

1. Ask once
2. **While** the answer is not sensible, say so and ask again
3. The moment it is sensible, the loop ends and the program moves on

---

<!-- _class: invert -->

## Your Turn 2: Type the Check (4 min)

1. Create `intake_check.py` and type the three lines above, then add `print("Logged", num_patients)`
2. **Predict:** if you type `0`, then `-5`, then `3`, how many times does the prompt appear? How many times does the message appear?
3. Run it with those three inputs. Type `ran it`

*(Answers: three prompts, and the message twice. The last line prints `Logged 3`.)*

---

<!-- _class: default -->

## Watch Me Break It: an Infinite Loop

On the last line inside the loop I write `answer` instead of `num_patients`:

```python
while num_patients <= 0:
    print("Please enter a positive number.")
    answer = int(input("How many patients to log? "))
```

Type `0`, then type `5`. It keeps asking. `num_patients` never changes, so the condition is always `True`. This is an **infinite loop**.

---

<!-- _class: default -->

## How to Stop a Program

An infinite loop is normal when learning. Do not close PyCharm.

- Click the red **Stop** square in the Run panel
- Or press **Ctrl + F2** on Windows, **Cmd + F2** on Mac

The loop ends and your file is safe.

Then ask the loop's question: **what changes inside the loop?** If nothing changes the condition, it can never end.

---

<!-- _class: invert -->

## Your Turn 3: Stop It, Fix It (3 min)

1. Open `03_fixit_infinite_loop.py`
2. Run it, type `0`, then `5`. It keeps asking
3. **Stop** it with the red square
4. Find the **1 problem** and fix it. Check value: `0` then `3` prints `Logged 3`
5. Type `fixed it`

---

<!-- _class: invert -->

## Your Turn 4: Build the Intake, Step 1 (4 min)

Open your `intake_check.py`. Add a `for` loop below the validation. Remember the stop number is not included, so we add 1:

```python
high_bp_count = 0
for i in range(1, num_patients + 1):
    bp = int(input(f"Patient {i} systolic BP: "))
```

Run it with `2` patients and readings `120` and `150`. It asks for two readings. Type `ran it`.

---

<!-- _class: invert -->

## Your Turn 4: Step 2, Count the High Ones (3 min)

Add the `if` inside the loop (8 spaces in), then the final message:

```python
    if bp >= 140:
        high_bp_count = high_bp_count + 1

print(f"Logged {num_patients} patients | High BP alerts: {high_bp_count}")
```

Replace the old `print("Logged", ...)` line. A reading of `140` or more counts as high.

Run it with the check values on the next slide.

---

<!-- _class: default -->

## Check Your Output

| Inputs, in order | Last line of output |
| --- | --- |
| `0`, `3`, `120`, `150`, `141` | `Logged 3 patients \| High BP alerts: 2` |
| `2`, `139`, `140` | `Logged 2 patients \| High BP alerts: 1` |

In the first run the message **Please enter a positive number.** appears once.

Behind? Open `04_checkpoint_clinic_batch_intake.py`.

---

<!-- _class: default -->

## Quick Check (type your answers in chat)

1. What must change inside a `while` block so the loop can end?
2. What is a loop that never ends called?
3. Which loop do you use when you do **not** know how many times?
4. How do you stop a running program in PyCharm?

*(Answers: the thing the condition checks; an infinite loop; `while`; the red Stop square, or Ctrl + F2 / Cmd + F2.)*

---

<!-- _class: default -->

## What You Can Do Now

- Write a `while` loop with a set-up, a condition and an update
- Validate input by asking again until it is sensible
- Recognise an infinite loop and stop it
- Combine `while`, `for` and `if` in one program

Next: practice sprint. Support sheets: **Loops Syntax Cheat Sheet** and **Concept Sheet**.
