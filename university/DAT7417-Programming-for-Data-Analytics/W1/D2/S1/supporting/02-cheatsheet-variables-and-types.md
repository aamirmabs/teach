# Cheat Sheet: Variables, Core Types & PEP 8
**Module:** DAT7417 | **Week 1, Day 2**

## Real-Life Analogy
A **variable** is a labelled storage box. The label is the variable name; the item inside is the value. Assigning a new value replaces what was in the box.

## Core Data Types

| Type | Name | Examples | Notes |
| --- | --- | --- | --- |
| Integer | `int` | `0`, `18`, `-42` | Whole numbers without decimals |
| Float | `float` | `45.50`, `3.14`, `5.0` | Decimal numbers |
| String | `str` | `"Northside"`, `'N7'` | Text wrapped in single or double quotes |
| Boolean | `bool` | `True`, `False` | Capital `T` and `F`, no quotes |

Inspect any value's type with `type()`:
```python
patients = 18
print(type(patients))   # <class 'int'>
```

## PEP 8 Naming Rules (`snake_case`)
- Use lowercase words joined by underscores: `total_revenue`, `fee_per_patient`.
- Start with a letter or underscore (never a digit).
- Choose descriptive names (`vat_rate`, not `x`).

## Common Drawbacks
- **Case sensitivity:** `Total` and `total` are different variables.
- **Overwriting built-ins:** never name a variable `str`, `int`, `float`, `list`, `sum`, or `print`.
- **Confusing text and numbers:** `"42"` is a `str`, not an `int`.
