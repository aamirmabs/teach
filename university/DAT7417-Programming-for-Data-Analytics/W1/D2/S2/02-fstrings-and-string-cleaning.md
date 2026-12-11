---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D2 · S2 - f-Strings & Cleaning Text"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Making Output Neat
## f-Strings and Cleaning Typed Text

**Week 1, Day 2 · Part 2**

---

<!-- _class: default -->

## Where We Are Going (about 25 minutes)

1. Why our output looks rough
2. **f-strings**: put variables inside a sentence
3. Two ways to **format numbers**
4. **Clean** messy typed text with `.strip()` and `.title()`
5. One example of `.replace()` and of **chaining**
6. Finish `profit_calc.py`

---

<!-- _class: default -->

## The Problem: Rough Output

```python
profit = 1250.5
print("Profit:", profit)
```

```text
Profit: 1250.5
```

A report should say `£1,250.50`. We need a way to **control how a value is displayed**.

---

<!-- _class: default -->

## f-Strings: Variables Inside a Sentence

```python
profit = 1250.5
print(f"Profit: {profit}")
```

```text
Profit: 1250.5
```

- Put the letter `f` **before** the opening quote
- Put variable names inside curly brackets `{ }`
- Python swaps each `{name}` for its value

---

<!-- _class: invert -->

## Your Turn 1: Convert a Print Line (3 min)

In `profit_calc.py`, change the last line to:

```python
print(f"Profit: {profit}")
```

Run it with `2500` and `1249.5`. It should still say `Profit: 1250.5`. Type `ran it` in the chat.

---

<!-- _class: default -->

## Two Ways to Format a Number

```python
profit = 1250.5
print(f"Profit: {profit:.2f}")
print(f"Profit: £{profit:,.2f}")
```

```text
Profit: 1250.50
Profit: £1,250.50
```

| Pattern | Meaning |
| --- | --- |
| `{profit:.2f}` | exactly 2 decimal places |
| `{profit:,.2f}` | commas for thousands, and 2 decimal places |

More options (percentages, alignment) are in the f-strings support sheet.

---

<!-- _class: invert -->

## Your Turn 2: Predict, Then Run (3 min)

With `profit = 1250.5`, **predict** what each line prints:

```python
print(f"A: {profit:.2f}")
print(f"B: £{profit:,.2f}")
print(f"C: {profit:.1f}")
```

Run them and compare. Post line C in the chat.

*(Answers: `1250.50`, `£1,250.50`, `1250.5`.)*

---

<!-- _class: invert -->

## Your Turn 3: Fix-It 5 (3 min)

The output should be: `Desk Lamp sold for £1,250.50`

1. Open `03_fixit_fstring.py`
2. Run it. What does it print?
3. Fix one problem at a time. There are two.
4. Type `fixed it` in the chat

Hint: a missing `f` does **not** cause an error. It just prints the curly brackets.

---

<!-- _class: default -->

## Messy Typed Text

People type extra spaces and odd capitals.

```python
raw = "  desk lamp  "
print(raw.strip())
print(raw.strip().title())
```

```text
desk lamp
Desk Lamp
```

- `.strip()` removes spaces from both ends
- `.title()` gives each word a capital letter
- Two methods in one line, left to right, is called **chaining**

---

<!-- _class: default -->

## Save the Result

Strings do not change themselves. This does nothing useful:

```python
name = "  asha khan "
name.strip()
print(repr(name))
```

```text
'  asha khan '
```

Save the cleaned value back into a variable:

```python
name = name.strip().title()
print(repr(name))
```

```text
'Asha Khan'
```

---

<!-- _class: invert -->

## Your Turn 4: Clean the Product Name (3 min)

In `profit_calc.py`, add a first line:

```python
product_name = input("Product name: ").strip().title()
```

Run it and type `  desk lamp  ` with extra spaces. Then print `product_name` to check. Post what you see in the chat.

---

<!-- _class: default -->

## One More Example: `.replace()`

Prices often arrive with symbols:

```python
print("£1,200".replace("£", ""))
```

```text
1,200
```

Chaining a few steps turns messy text into a number:

```python
price_text = "  £1,250.50 "
price = float(price_text.strip().replace("£", "").replace(",", ""))
print(price)
```

```text
1250.5
```

More methods are in the String Methods support sheet.

---

<!-- _class: invert -->

## Your Turn 5: Finish the Profit Calculator (5 min)

Make `profit_calc.py` match this:

```python
product_name = input("Product name: ").strip().title()
revenue = float(input("Total revenue (£): "))
cost = float(input("Total cost (£): "))

profit = revenue - cost
margin_pct = profit / revenue * 100

print(f"{product_name}: profit £{profit:,.2f} ({margin_pct:.1f}% margin)")
```

Run it with `  desk lamp  `, `2500` and `1249.5`:

```text
Desk Lamp: profit £1,250.50 (50.0% margin)
```

`:.1f` is the same idea as `:.2f` with one decimal place.

Behind? Open `04_profit_calc.py`.

---

<!-- _class: default -->

## What You Can Do Now

- Build a sentence with an f-string
- Format numbers with `:.2f` and `:,.2f`
- Clean typed text with `.strip()` and `.title()`
- Save a cleaned value back into a variable

Next: a block of **tiered activities**.

Support sheets: **f-Strings** and **String Methods**.
