---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D1 · S1 - IPO Tables & Execution Sheets"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# IPO Tables & Execution Sheets
## From Idea to Structured Plan - Step by Step

**Week 1, Day 1 · Part 1**

---

<!-- _class: default -->

## Where We Are Going in This Deck

1. **Introduce** the Input-Process-Output (IPO) model with an everyday analogy
2. **Recollect** our tea & commute examples to spot Inputs, Processes, and Outputs
3. **Apply (Simple):** build a clean IPO table for a single-formula problem
4. **Apply (Complex):** handle a multi-step problem with a decision rule
5. **Dry-Run:** use an **Execution Sheet** to trace variables on paper before coding

---

<!-- _class: default -->

## Introduce: The IPO Model (Everyday Analogy)

Think of a **vending machine**:

<div class="cols cols-3">
<div class="card accent-azul">

### Input
What goes **in**:
- Coins / card tap
- Selection code (`B4`)

</div>
<div class="card accent-cambridge">

### Process
What happens **inside**:
- Check payment ≥ price
- Release spiral `B4`
- Calculate change

</div>
<div class="card accent-naples">

### Output
What comes **out**:
- Snack dispensed
- Change returned

</div>
</div>

Every Python program you write this term follows this exact **Input → Process → Output** structure.

---

<!-- _class: default -->

## Your Turn - Recollect: Spot I, P, and O

Link back to our **Cup of Tea** and **Commute** examples. What goes in each column?

| Scenario | Input | Process | Output |
| --- | --- | --- | --- |
| **Cup of Tea** | *? (ingredients)* | *? (steps)* | *? (result)* |
| **Commute** | *? (start, end, ...)* | *? (decisions)* | *? (result)* |

---

<!-- _class: default -->

## Solution - Recollect: Spot I, P, and O

| Scenario | Input | Process | Output |
| --- | --- | --- | --- |
| **Cup of Tea** | Water, tea bag, milk | Boil water, steep 3 mins, stir | Hot cup of tea |
| **Commute** | Start, destination, live timetable | Check cancellations, pick fastest route | Arrival at Point B |

Notice how **Abstraction** helped us list only the essential inputs!

---

<!-- _class: default -->

## Your Turn - Apply (Simple): Water Bottle Packer

**Problem:** Given a total volume of water in millilitres (e.g. `3200 ml`), how many full `500 ml` bottles can we fill, and how many millilitres remain?

| Input | Process | Output |
| --- | --- | --- |
| `total_ml` (whole number) | *? (Hint: whole division `//` by 500)* | *?* |
| | *? (Hint: remainder `%` by 500)* | *?* |

---

<!-- _class: default -->

## Solution - Apply (Simple): Water Bottle Packer

| Input | Process | Output |
| --- | --- | --- |
| `total_ml` (whole number) | `full_bottles = total_ml // 500` | `full_bottles` |
| | `remainder_ml = total_ml % 500` | `remainder_ml` |

One input, two straightforward calculations, two clear outputs.

---

<!-- _class: default -->

## Your Turn - Apply (Complex): Clinic Invoice

**Problem:** A clinic charges per consultation. If a patient books **3 or more** visits, apply a **10% discount** before adding **20% VAT**.

| Input | Process | Output |
| --- | --- | --- |
| `visits` (integer) | `base = ?` | *?* |
| `fee` (decimal £) | **IF** `visits >= 3`: *? (10% off)* **ELSE**: *?* | *?* |
| | *? (20% VAT on subtotal)* | *?* |
| | *? (final total)* | |

---

<!-- _class: default -->

## Solution - Apply (Complex): Clinic Invoice

| Input | Process | Output |
| --- | --- | --- |
| `visits` (integer) | `base = visits * fee` | `subtotal` |
| `fee` (decimal £) | **IF** `visits >= 3`: `subtotal = base * 0.90` **ELSE**: `subtotal = base` | `vat_amount` |
| | `vat_amount = subtotal * 0.20` | `grand_total` |
| | `grand_total = subtotal + vat_amount` | |

Now our **Process** column includes both arithmetic *and* a conditional branch.

---

<!-- _class: default -->

## Introduce: Execution Sheets (Dry-Running on Paper)

How do you know your IPO logic works **before** writing a single line of Python?
You **dry-run** it using an **Execution Sheet** (also called a **trace table**):

- Pick realistic test inputs (e.g. `total_ml = 3200`, or `visits = 4, fee = 50`).
- Walk through every step in order, writing down the value of each variable as it changes.
- Catch formula mistakes on paper in 30 seconds instead of debugging for 30 minutes.

---

<!-- _class: default -->

## Your Turn - Execution Sheet (Clinic Invoice)

Dry-run the **Clinic Invoice** with `visits = 4` and `fee = 50.00`:

| Step | Action | `base` | `subtotal` | `vat_amount` | `grand_total` |
| --- | --- | --- | --- | --- | --- |
| 1 | `base = 4 * 50.00` | `?` | - | - | - |
| 2 | Is `visits >= 3`? Apply discount | `?` | `?` | - | - |
| 3 | `vat_amount = subtotal * 0.20` | `?` | `?` | `?` | - |
| 4 | `grand_total = subtotal + vat_amount` | `?` | `?` | `?` | **`?`** |

---

<!-- _class: invert -->

## Solution - Execution Sheet (Clinic Invoice)

**Test Case:** `visits = 4`, `fee = 50.00`

| Step | Action | `base` | `subtotal` | `vat_amount` | `grand_total` |
| --- | --- | --- | --- | --- | --- |
| 1 | `base = 4 * 50.00` | `200.00` | - | - | - |
| 2 | `visits >= 3` is **True** → `200 * 0.90` | `200.00` | `180.00` | - | - |
| 3 | `vat_amount = 180.00 * 0.20` | `200.00` | `180.00` | `36.00` | - |
| 4 | `grand_total = 180.00 + 36.00` | `200.00` | `180.00` | `36.00` | **`216.00`** |

**Quick Check:** What would `grand_total` be if `visits = 2` and `fee = 50.00`? *(Answer: `£120.00`.)*
