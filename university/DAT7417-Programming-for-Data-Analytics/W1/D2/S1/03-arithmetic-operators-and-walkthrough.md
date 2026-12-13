---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D2 · S1 - Maths with Python"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Doing Maths with Python
## Turning Variables into Results

**Week 1, Day 2 · Part 1**

---

<!-- _class: default -->

## Where We Are Going (about 20 minutes)

1. Python as a **calculator**
2. Using **variables** in maths
3. Finish the **clinic calculation**
4. Break it on purpose and **read the error**
5. Two extra tools from the design session: `//` and `%`

---

<!-- _class: default -->

## Python as a Calculator

| Symbol | Meaning | Example | Result |
| --- | --- | --- | --- |
| `+` | add | `10 + 3` | `13` |
| `-` | subtract | `10 - 3` | `7` |
| `*` | multiply | `10 * 3` | `30` |
| `/` | divide | `10 / 2` | `5.0` |

Division with `/` always gives a decimal: `10 / 2` is `5.0`, not `5`.

---

<!-- _class: invert -->

## Your Turn 1: Try the Calculator (3 min)

1. Create a new file called `scratch.py`
2. Type these four lines:

```python
print(10 + 3)
print(10 - 3)
print(10 * 3)
print(10 / 2)
```

3. **Predict** each result, then run
4. In the chat, type what `10 / 2` printed

---

<!-- _class: default -->

## Use Variables in Maths

Variables work wherever a number works:

```python
patients_seen = 18
fee_per_patient = 45.50
total_revenue = patients_seen * fee_per_patient
print(total_revenue)
```

```text
819.0
```

Read line 3 as: *`total_revenue` becomes `patients_seen` times `fee_per_patient`.*

---

<!-- _class: invert -->

## Your Turn 2: Finish the Clinic File (5 min)

Make `clinic_stats.py` match this exactly (delete the old print lines):

```python
clinic_name = "Northside Health"
patients_seen = 18
fee_per_patient = 45.50
hours_open = 8

total_revenue = patients_seen * fee_per_patient
avg_per_hour = total_revenue / hours_open

print("Clinic:", clinic_name)
print("Revenue:", total_revenue)
print("Average per hour:", avg_per_hour)
```

Run it. Type `ran it` in the chat.

---

<!-- _class: default -->

## Check Your Output

```text
Clinic: Northside Health
Revenue: 819.0
Average per hour: 102.375
```

Behind? The finished file is `06_clinic_stats.py` in the code folder.

---

<!-- _class: invert -->

## Predict, Then Run (3 min)

Change `patients_seen = 18` to `patients_seen = 20`.

**Before you run it**, write down in the chat:

- the new revenue
- the new average per hour

Then run it and compare.

*(Answers: `910.0` and `113.75`.)*

---

<!-- _class: default -->

## Watch Me Break It

On **line 7**, I change `total_revenue` to `total_rev`:

```python
avg_per_hour = total_rev / hours_open
```

Follow along if you like: edit line 7, run, and look at the red text.

---

<!-- _class: default -->

## Read the Error

```text
Traceback (most recent call last):
  File "clinic_stats.py", line 7, in <module>
    avg_per_hour = total_rev / hours_open
                   ^^^^^^^^^
NameError: name 'total_rev' is not defined. Did you mean: 'total_revenue'?
```

1. **Last line:** `total_rev` is not defined. Python does not know that name.
2. **Line number:** line 7
3. **Look at the line:** we created `total_revenue`, but typed `total_rev`. Python even suggests the fix.

Change it back and run again.

---

<!-- _class: default -->

## Surprise: Text Is Not a Number

```python
print(10 + 5)
print("10" + "5")
```

```text
15
105
```

With numbers, `+` adds. With text, `+` **joins** the pieces together. Quotes change the meaning, as we saw earlier.

---

<!-- _class: invert -->

## Your Turn 3: Fix-It 3 (3 min)

1. Open `07_fixit_revenue.py`
2. Run it and read the red text
3. Fix it and run again
4. Type `fixed it` in the chat

---

<!-- _class: default -->

## Two More Tools From the Design Session

Remember the water bottle packer with `3200 ml` and `500 ml` bottles?

```python
print(3200 // 500)
print(3200 % 500)
```

```text
6
200
```

- `//` gives the **whole** number of times: 6 full bottles
- `%` gives what is **left over**: 200 ml

Try them in `scratch.py`. (`3200 / 500` would give `6.4`, which is not what we need.)

---

<!-- _class: default -->

## What You Can Do Now

- Use `+`, `-`, `*` and `/` with numbers and variables
- Build a small program line by line and check its output
- Read a `NameError` and fix it
- Use `//` and `%` for whole numbers and remainders

Break time. Next: asking the user for **input**.

Support sheet: **Operators & Common Surprises** (powers, order of operations, rounding).
