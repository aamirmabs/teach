---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D1 · S1 — IPO Tables & Execution Sheets"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# IPO Tables & Execution Sheets
## Decomposing Problems and Hand-Tracing State

**Week 1, Day 1 · Part 1**

---

<!-- _class: default -->

## The IPO Model

Every program—from a 3-line calculator to an analytics pipeline—follows **Input → Process → Output**.

| Input (What goes in) | Process (What happens) | Output (What comes out) |
| --- | --- | --- |
| Raw values from a user, file, or database | Calculations, rules, and transformations | Results displayed, saved, or charted |

**Watch out for hidden inputs:** fixed constants like a 20% VAT rate (`0.20`) or a 12-minute consultation slot belong in your design explicitly.

---

<!-- _class: default -->

## Walkthrough 1A: Clinic Waiting-Time Calculator

**Scenario:** A walk-in clinic averages **12 minutes** per patient. Given the number of patients ahead in the queue, estimate the waiting time.

| Input | Process | Output |
| --- | --- | --- |
| `patients_ahead` (integer) | `wait_time = patients_ahead * 12` | `"Estimated wait: <wait_time> minutes"` |

*Common drawback:* never put `"display wait_time"` in the Process column—displaying belongs in **Output**.

---

<!-- _class: default -->

## What Is an Execution Sheet (Trace Table)?

An **execution sheet** lets you play the role of the computer on paper. You track every variable's value step by step before writing any code.

### Trace: `patients_ahead = 4`

| Step | Action | `patients_ahead` | `wait_time` | Output |
| --- | --- | --- | --- | --- |
| 1 | `INPUT patients_ahead` | `4` | — | — |
| 2 | `SET wait_time = patients_ahead * 12` | `4` | `48` | — |
| 3 | `OUTPUT wait_time` | `4` | `48` | `Estimated wait: 48 minutes` |

---

<!-- _class: default -->

## Always Test an Edge Case

What happens if `patients_ahead = 0`?

| Step | Action | `patients_ahead` | `wait_time` | Output |
| --- | --- | --- | --- | --- |
| 1 | `INPUT patients_ahead` | `0` | — | — |
| 2 | `SET wait_time = patients_ahead * 12` | `0` | `0` | — |
| 3 | `OUTPUT wait_time` | `0` | `0` | `Estimated wait: 0 minutes` |

The calculation works, but `"You can go straight in"` would be much friendlier—which is why we need **decisions** in Part 2.

---

<!-- _class: invert -->

## Common Drawbacks to Avoid

- Putting outputs inside the **Process** column
- Forgetting units (minutes vs hours, £ vs pence, kg vs g)
- Updating variables out of order on a trace table
- Testing only one "happy path" and skipping `0` or boundary values

> Keep your **IPO & Execution Sheets** PDF cheat sheets open as we move into Part 2 after the break.
