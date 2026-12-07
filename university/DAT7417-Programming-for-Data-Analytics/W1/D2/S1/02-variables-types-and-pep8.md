---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D2 · S1 - Variables, Data Types & PEP 8"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Variables, Data Types & PEP 8
## Storing and Naming Data Cleanly

**Week 1, Day 2 · Part 1**

---

<!-- _class: default -->

## What Is a Variable?

**Analogy:** A variable is a **labelled storage box**. The label is the variable name; the contents are the value.

```python
clinic_name = "Northside Health"
patients_seen = 18
fee_per_patient = 45.50
is_open = True
```

- `=` means **assign** (store the right-hand value into the left-hand label)
- Reassigning a variable overwrites the old value

---

<!-- _class: default -->

## Core Python Data Types

| Type | Python Name | Example | Used For |
| --- | --- | --- | --- |
| Integer | `int` | `18`, `-5`, `0` | Whole numbers, counts |
| Float | `float` | `45.50`, `3.14` | Decimals, money, measurements |
| String | `str` | `"Northside"`, `'N7'` | Text, names, IDs |
| Boolean | `bool` | `True`, `False` | Yes/No flags, conditions |

Use `type(value)` to inspect any variable's type:
```python
print(type(patients_seen))   # <class 'int'>
print(type(fee_per_patient)) # <class 'float'>
```

---

<!-- _class: default -->

## PEP 8 Naming Rules (`snake_case`)

<div class="cols cols-2-eq">
<div class="card accent-cambridge">

### Good Names
- `total_revenue`
- `patients_seen`
- `vat_rate`
- `clinic_name`

*Lowercase words separated by underscores; descriptive and clear.*

</div>
<div class="card accent-naples">

### Avoid / Invalid
- `2nd_patient` *(cannot start with a digit)*
- `total revenue` *(no spaces)*
- `x`, `a`, `val1` *(unclear meaning)*
- `str`, `int`, `print` *(overwrites Python built-ins!)*

</div>
</div>

---

<!-- _class: invert -->

## Common Drawbacks to Avoid

- **Case sensitivity:** `Total` and `total` are two completely different variables
- **Overwriting built-ins:** never name a variable `list`, `str`, `int`, or `sum`
- **Quotes matter:** `42` is an `int`, while `"42"` is a `str` (text)

> Next deck: **Arithmetic Operators** and **Walkthrough 2A** (`clinic_stats.py`).
