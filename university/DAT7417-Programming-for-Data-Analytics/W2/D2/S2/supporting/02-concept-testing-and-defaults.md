# Concept Sheet: Defaults, Docstrings and Testing

## What this covers and why it matters

Once a function works, three habits keep it trustworthy: a **default** for the usual value, a **docstring** that says what it does, and **tests** that prove it. Assessment 001 Part 4 asks for exactly these.

---

## The analogy

A kitchen scale. A **default** is the usual portion. A **docstring** is the label on the jar. A **test** is weighing the portion every time before you serve it.

---

## Idea 1: defaults

A parameter with a default can be left out of a call. Parameters with defaults always come after those without.

## Idea 2: docstrings

A docstring is a triple-quoted sentence at the top of a function body. `help(function_name)` and PyCharm show it. Write what the function **returns**.

## Idea 3: a test is a promise

A test says "for this input, the output must be that". When you change a function later, the tests tell you at once if you broke an old promise.

## Idea 4: boundary values

Bugs hide where a rule changes. If `70` is a Distinction, test `70` and `69`. If `over 100` gets a discount, test `100` and `101`.

## Idea 5: red, then green

Write the test first and watch it fail, write the function, then watch it pass. A test that never failed might not be testing anything.

---

## Which one do I use?

- A value is usually the same: add a default
- Someone else must understand the function: add a docstring
- A rule changes at a threshold: test either side of it
- You only want a quick check: inline `assert`
- The function is finished: a `test_` file with `pytest`

---

## Worked example: shipping

```python
def shipping(weight_kg, rate=2.50):
    """Return the shipping cost for a parcel."""
    return weight_kg * rate


assert shipping(4) == 10.0
assert shipping(4, 3.0) == 12.0
print("both checks passed")
```

```text
both checks passed
```

Both checks sit just under the function, so one run proves both the default and an override.

---

## Common traps

- A default placed before a parameter without one
- A docstring that describes the code and not the result
- Tests that only try one easy input
- Changing the test to match a wrong answer

---

## Practice (answers are in the solutions sheet)

1. Which two values would you test for a rule "free delivery at 50 or more"?
2. Write a docstring for `double(number)`.
3. In `def f(a, b=2, c)`, what is wrong?
