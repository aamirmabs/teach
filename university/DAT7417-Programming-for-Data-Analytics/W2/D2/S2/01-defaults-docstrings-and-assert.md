---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W2 · D2 · S2 - Defaults, Docstrings and assert"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Better Functions
## Defaults, Docstrings and assert

**Week 2, Day 2 · Part 2**

---

<!-- _class: default -->

## Where We Are Going (20 minutes)

1. Default arguments (5 min)
2. Docstrings (4 min)
3. `assert`: a line that checks your function (7 min)
4. Why floats need care in a check (4 min)

Chat signals: `ran it`, `stuck`, `fixed it`.

---

<!-- _class: default -->

## Default Arguments

A coffee shop asks for your order. If you say nothing, you get "the usual". A **default argument** is the usual: a value the parameter takes when the call does not give one.

```python
def shipping(weight_kg, rate=2.50):
    return weight_kg * rate


print(shipping(4))
print(shipping(4, 3.0))
print(shipping(rate=1.0, weight_kg=4))
```

```text
10.0
12.0
4.0
```

The last call uses **keyword arguments**: each value is labelled with its parameter name, so the order no longer matters.

---

<!-- _class: default -->

## One Rule: Defaults Go Last

```python
def shipping_cost(rate=2.50, weight_kg):
    return rate * weight_kg
```

```text
SyntaxError: parameter without a default follows parameter with a default
```

Python matches values to parameters left to right, so every parameter **without** a default must come **before** any parameter **with** one.

---

<!-- _class: invert -->

## Your Turn 1: Add a Default (4 min)

Create `defaults.py`, type the `shipping` function from two slides ago and the three `print` lines.

1. **Predict** all three outputs, then run. Type `ran it`
2. Change the default `rate` to `3.0`. **Predict** the first output, then run

*(Answer: `12.0`. Only calls that omit `rate` change.)*

---

<!-- _class: default -->

## Docstrings

A **docstring** is a short description of what a function does, written in triple quotes as the first line of the body. Code is read many more times than it is written.

```python
def shipping(weight_kg, rate=2.50):
    """Return the shipping cost for a parcel."""
    return weight_kg * rate


help(shipping)
```

```text
Help on function shipping in module __main__:

shipping(weight_kg, rate=2.5)
    Return the shipping cost for a parcel.
```

PyCharm also shows the docstring when you hover over the function name.

---

<!-- _class: default -->

## assert: A Check You Write Once

An **assertion** is a line that says "this must be true". If it is true, nothing happens. If not, Python stops.

```python
def double(number):
    return number * 2


assert double(4) == 8
print("first assert passed")
assert double(5) == 11
print("never reached")
```

```text
first assert passed
AssertionError
```

The second `assert` fails because `double(5)` is `10`, so the last `print` never runs.

---

<!-- _class: invert -->

## Your Turn 2: Check `double` (4 min)

1. Type the `double` function and the first `assert` line
2. Run it. Silence means it passed. Type `ran it`
3. Add `assert double(5) == 11`. **Predict**, then run
4. Fix the number so it passes again. Type `fixed it`

A passing check prints nothing. That is normal.

---

<!-- _class: default -->

## Floats Need Care

Computers store decimals approximately:

```python
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2) == 0.3)
```

```text
0.30000000000000004
True
```

`assert 0.1 + 0.2 == 0.3` fails with `AssertionError`. Use `round(...)` in your function, as `final_order_total` does, so a check against `129.60` is safe.

---

<!-- _class: default -->

## Quick Check (type your answers in chat)

1. Does `def f(a=1, b):` work? Why?
2. Where does a docstring go?
3. What does a **passing** `assert` print?
4. What does a **failing** `assert` raise?

*(Answers: no, defaults go last; first line of the body, in triple quotes; nothing; `AssertionError`.)*

---

<!-- _class: default -->

## What You Can Do Now

- Give a parameter a default and call with keyword arguments
- Document a function with a docstring
- Check a function with `assert`
- Round a result so a decimal check is reliable

Next: `pytest` runs many checks for you, and the starter zip holds the files.

Support sheets: **Basic Testing Cheat Sheet** and **Testing and Defaults Concept Sheet**.
