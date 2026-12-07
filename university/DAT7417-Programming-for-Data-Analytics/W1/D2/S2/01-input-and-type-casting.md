---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D2 · S2 - User Input & Type Casting"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# User Input & Type Casting
## Turning Keyboard Text into Usable Numbers

**Week 1, Day 2 · Part 2**

---

<!-- _class: default -->

## Capturing Input with `input()`

```python
name = input("Enter your name: ")
print("Welcome,", name)
```

**Golden Rule:** `input()` **always** returns a `str` (text) - even when the user types `42` or `19.99`.

```python
age = input("Enter age: ")   # user types 25
print(type(age))             # <class 'str'>
```

---

<!-- _class: default -->

## Explicit Type Casting

Convert text to numbers using `int()` or `float()`:

<div class="cols cols-2-eq">
<div class="card accent-naples">

### Wrong (No Casting)
```python
price = input("Price: ")
total = price * 2
# "25" * 2 -> "2525" !
```

</div>
<div class="card accent-cambridge">

### Right (Cast to `float`)
```python
price = float(input("Price: "))
total = price * 2
# 25.0 * 2 -> 50.0
```

</div>
</div>

---

<!-- _class: invert -->

## Common Drawbacks to Avoid

- **`ValueError` on non-numeric text:** `int("twenty")` crashes because `"twenty"` is not digits
- **Decimal strings in `int()`:** `int("12.5")` raises `ValueError` - use `float("12.5")` instead
- **Forgetting a trailing space in prompts:** use `input("Price (£): ")` so user typing doesn't stick to the colon

> Next deck: **f-Strings**, **String Cleaning**, and **Walkthrough 2B** (`profit_calc.py`).
