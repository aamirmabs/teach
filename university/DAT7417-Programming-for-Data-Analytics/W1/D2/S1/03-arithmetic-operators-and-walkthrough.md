---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D2 · S1 - Arithmetic Operators & Walkthrough 2A"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Arithmetic Operators & Walkthrough 2A
## Doing Maths in Python Without Falling into Traps

**Week 1, Day 2 · Part 1**

---

<!-- _class: default -->

## Python Arithmetic Operators

| Operator | Meaning | Example | Result |
| --- | --- | --- | --- |
| `+` / `-` | Addition / Subtraction | `10 + 3` | `13` |
| `*` | Multiplication | `10 * 3` | `30` |
| `/` | True division *(always `float`)* | `10 / 2` | `5.0` |
| `//` | Floor division *(whole part)* | `10 // 3` | `3` |
| `%` | Modulo *(remainder)* | `10 % 3` | `1` |
| `**` | Exponent *(power)* | `2 ** 3` | `8` |

Use parentheses `(...)` to make operator precedence unmistakable.

---

<!-- _class: default -->

## Classic Beginner Traps

<div class="cols cols-2-eq">
<div class="card accent-naples">

### String Addition vs Maths
```python
"10" + "5"   # "105" (joins text!)
10 + 5       # 15    (adds numbers)
```
Adding `str + int` raises a `TypeError`.

</div>
<div class="card accent-azul">

### Division & Rounding
```python
10 / 2       # 5.0 (always float)
3200 // 500  # 6   (full bottles)
3200 % 500   # 200 (ml left over)
```
Remember our Day 1 water bottle problem!

</div>
</div>

---

<!-- _class: default -->

## Walkthrough 2A: `clinic_stats.py`

Type and run this in PyCharm (`code-w1-s1/clinic_stats.py`):

```python
clinic_name = "Northside Health"
patients_seen = 18
fee_per_patient = 45.50
hours_open = 8

total_revenue = patients_seen * fee_per_patient
avg_per_hour = total_revenue / hours_open
print("Clinic:", clinic_name, "| Revenue:", total_revenue, "| Avg/hr:", avg_per_hour)
```

---

<!-- _class: invert -->

## Deliberate Bug Exercise

1. Change `total_revenue` on line 7 to `total_rev`
2. Run the file (`Shift + F10` / `Ctrl + R`)
3. Read the red **Traceback** from the bottom line up:
   - What error type did Python report?
   - Which line number did it point to?
4. Fix the typo and re-run

> Break time! After the break we add user input, type casting, and clean f-string formatting.
