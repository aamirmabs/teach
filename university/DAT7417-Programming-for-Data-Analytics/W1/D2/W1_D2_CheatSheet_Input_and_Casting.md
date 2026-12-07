# Cheat Sheet: User Input & Type Casting
**Module:** DAT7417 | **Week 1, Day 2**

## Capturing Input
`input(prompt)` displays a message, waits for the user to press **Enter**, and **always returns a `str`**.

```python
name = input("Enter patient name: ")
```

## Explicit Casting

| Function | Converts To | Example | Result |
| --- | --- | --- | --- |
| `int(x)` | Whole number | `int("42")` | `42` |
| `float(x)` | Decimal number | `float("19.99")` | `19.99` |
| `str(x)` | Text | `str(42)` | `"42"` |

## Wrong vs Right

```python
# WRONG — input() returns text, so "25" * 2 becomes "2525"
price = input("Enter price: ")
double_price = price * 2

# RIGHT — cast immediately to float
price = float(input("Enter price: "))
double_price = price * 2
```

## Common Drawbacks
- **Forgetting `input()` returns `str`:** always wrap numeric inputs in `int(...)` or `float(...)`.
- **`ValueError` on bad text:** `float("abc")` or `int("12.5")` crashes. (We will learn how to catch these safely in Week 3.)
- **Prompt spacing:** include a trailing space (`"Enter price: "`) for cleaner console output.
