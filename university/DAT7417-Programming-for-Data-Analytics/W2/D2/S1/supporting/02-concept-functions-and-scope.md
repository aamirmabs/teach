# Concept Sheet: Functions, return and Scope

## What this covers and why it matters

Analytics code repeats the same jobs: clean a name, work out a margin, classify a patient. A **function** is a named block of code you write once and use whenever you need it. Functions make code shorter, easier to fix and easier to test, which is exactly what Assessment 001 asks for.

---

## The analogy

A recipe card. You write it once. Every time you cook, you follow the card with different ingredients (the **arguments**) and get a dish back (the **return value**). In a spreadsheet, a named formula does the same job.

---

## Idea 1: define, then call

`def` writes the card. It does not cook anything. Only a **call**, such as `greet("Asha")`, follows the card. A function you never call never runs.

## Idea 2: parameters and arguments

A **parameter** is the empty slot on the card (`name`). An **argument** is what you put in the slot on a call (`"Asha"`). The counts must match, or Python tells you in a `TypeError`.

## Idea 3: return hands a value back

A function can **show** something with `print`, or **hand back** something with `return`. A shown value is gone. A returned value can be stored, added to, compared or tested. A function with no `return` hands back `None`, which means nothing at all.

## Idea 4: scope

Names made inside a function are **local**: they exist only while that function runs, like writing on a meeting-room whiteboard. Names made outside are **global**. The safe habit is to pass values in with parameters and take answers out with `return`.

## Idea 5: small functions that call each other

One function, one job. `calculate_bmi` works out a number. `classify_bmi` names it. Splitting a program this way is called **decomposition**, and it lets you check each part alone.

---

## Which one do I use?

- If the job needs no input, use no parameters
- If the caller needs an answer back, use `return`
- If you only want to display something at the end, use `print`
- If one input is nearly always the same, give it a default value
- If a job has several steps, give each step its own function
- If you need two answers, return a pair

---

## Worked example: VAT

```python
def add_vat(price):
    total = price * 1.2
    return total


price_with_vat = add_vat(50)
print("Price with VAT:", price_with_vat)
```

```text
Price with VAT: 60.0
```

`total` lives and dies inside `add_vat`. The `return` carries its **value** out, and `price_with_vat` catches it.

---

## Common traps

- **`print` where `return` belongs**: later lines receive `None`
- **Using a local name outside**: `NameError`
- **Forgetting to call**: defining a function does not run it
- **Changing a global inside a function**: `UnboundLocalError`

---

## Practice (answers are in the solutions sheet)

1. **Predict.** What does this print?

```python
def triple(number):
    return number * 3


print(triple(5) + 1)
```

2. **Fix.** This should print `Hello, Asha` and then `Done`, but it prints `None` after the greeting. Why?

```python
def greet(name):
    print("Hello,", name)


print(greet("Asha"))
```

3. **Build.** Write `to_pence(pounds)` that returns pounds times 100. Check values: `to_pence(1.5)` gives `150.0` and `to_pence(0)` gives `0`.
