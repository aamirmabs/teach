---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Python I/O"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# COM4402 – Input, Output & Data Types in Python

I/O with `input()` and `print()`, Basic data types,
Dynamic typing and Naming rules

---

<!-- _class: ugm-funky -->

## Session Goals

By the end of this session you should be able to:

- Use `input()` and `print()` for **console input/output**
- Use basic **data types**: `int`, `float`, `str`, `bool`
- Explain **dynamic typing** in Python
- Apply simple **naming rules** for variables

---

## Big Picture: Program I/O

Most programs:

- **Input**: get data (from user, file, network…)
- **Process**: compute something
- **Output**: show result

We’ll start with **console I/O** (keyboard + screen).

---

## Pseudocode: Name Greeting

Plain English algorithm:

- Ask the user for their name
- Say hello to them

Pseudocode:

```plaintext
BEGIN
  OUTPUT "What is your name?"
  INPUT name
  OUTPUT "Hello " + name
END
```

---

<!-- _class: ugm-funky -->

## Python: Name Greeting

Python version:

```python
print("What is your name?")
name = input()
print("Hello", name)
```

Notes:

- `print()` = OUTPUT
- `input()` = INPUT (always returns a **string**)

---

<!-- _class: ugm-invert -->

## Activity 1 – Name & Age (Individual)

Pseudocode:

```plaintext
BEGIN
  OUTPUT "Enter your name:"
  INPUT name
  OUTPUT "Enter your age:"
  INPUT age
  OUTPUT "Hello " + name + ", you are " + age + " years old."
END
```

Your task:

- Write the Python version
- Run it and test with your own name & age

---

## Python: Name & Age

One possible solution:

```python
name = input("Enter your name: ")
age = input("Enter your age: ")

print("Hello", name + ", you are", age, "years old.")
```

**Question:** What data type do you think `age` is here?

---

## Data Types – Intuition

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

| Datatype | Example uses                           |
| -------- | -------------------------------------- |
| int      | whole numbers (e.g. 21, -5, 0)         |
| float    | decimal numbers (e.g. 3.14, -0.5)      |
| str      | text / strings (e.g. "Aamir", "Hello") |
| bool     | True or False values                   |

</div>

<!-- column 2 -->
<div>

In pseudocode:

```plaintext
SET age TO 21 // integer
SET price TO 3.50 // real number
SET name TO "Aamir" // string (text)
SET is_student TO TRUE // boolean
```

</div>

</div>

---

## Python Examples: Data Types

```python
age = 21 # int
price = 3.50 # float
name = "Aamir" # str
is_student = True # bool

print(type(age))
print(type(price))
print(type(name))
print(type(is_student))
```

Run and see what Python prints.

---

<!-- _class: ugm-funky -->

## `input()` Always Returns a String

Example:

```python
age = input("Enter age: ")
print(age)
print(type(age))
```

Even if you type: `21`

Python still says the type is `str`.

---

## Converting Input to Numbers

To do maths, we need **numbers**, not strings.

```python
age = int(input("Enter age: "))
height = float(input("Enter height in metres: "))

print(age, type(age))
print(height, type(height))
```

Now we can safely do:

```python
age_next_year = age + 1
```

---

<!-- _class: ugm-invert -->

## Activity 2 – Simple Calculator (Pairs)

Write pseudocode:

```plaintext
BEGIN
  OUTPUT "Enter first number:"
  INPUT a
  OUTPUT "Enter second number:"
  INPUT b
  SET sum TO a + b
  SET product TO a * b
  OUTPUT "Sum is " + sum
  OUTPUT "Product is " + product
END
```

Then write the Python version using:

- `int()` or `float()` as needed
- `print()` to show both results

---

## Python: Simple Calculator (One Version)

```python
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

sum_value = a + b
product = a * b

print("Sum is", sum_value)
print("Product is", product)
```

Try with different inputs (integers, decimals).

---

## Dynamic Typing – Idea

In some languages, variable **type is fixed**.

In Python, the type is attached to the **value**, not the name.

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Pseudocode:

```plaintext
SET x TO 10 // x holds a number
SET x TO "Hello" // now x holds text
```

</div>

<!-- column 2 -->
<div>

Python:

```python
x = 10
print(type(x)) # int

x = "Hello"
print(type(x)) # str
```

</div>

</div>

---

## Dynamic Typing – Discussion

Key points:

- The **same variable name** (`x`) can hold different types at different times.
- This is called **dynamic typing**.
- It’s flexible, but you must be careful with operations.

Question:
What happens if you try `x + 1` after `x = "Hello"`?

---

<!-- _class: ugm-invert -->

## Activity 3 – Type Confusion (Whole Class)

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Consider:

```python
age = input("Enter age: ")
age_next_year = age + 1
print(age_next_year)
```

</div>

<!-- column 2 -->
<div>

Predict:

- Will this run?
- If not, what kind of error might you get?

Then fix it so it works correctly.

</div>

</div>

---

## Fixed Version

```python
age = int(input("Enter age: "))
age_next_year = age + 1
print("Next year you will be", age_next_year)
```

Now `age` is an `int`, so `age + 1` is valid.

---

## Naming Rules – Why They Matter

Good variable names:

- Make code easier to **read**
- Make bugs easier to **spot**
- Help others (and future you) understand the logic

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Bad:

```python
x = 21
y = 1.75
z = True
```

</div>

<!-- column 2 -->
<div>

Better:

```python
age = 21
height_m = 1.75
is_student = True
```

</div>

</div>

---

## Pseudocode: Naming (Bad vs Good)

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Bad:

```plaintext
SET x TO 21
SET y TO "Alice"
```

</div>

<!-- column 2 -->
<div>

Better:

```plaintext
SET age TO 21
SET name TO "Alice"
```

</div>

</div>

We’ll follow a **simple, consistent style**.

---

## Naming Rules – Simple Style (PEP 8 Inspired)

Use:

- **lowercase_with_underscores** for variables:

  - `total_score`, `user_name`, `is_valid`

- Names must:

  - start with a **letter** or `_`
  - contain only letters, numbers, `_`

- **No spaces**, **no starting with numbers**:
  - `2name` ❌
  - `user name` ❌

---

<!-- _class: ugm-invert -->

## Activity 4 – Rename the Variables (Pairs)

Given pseudocode:

```plaintext
SET a TO 50
SET b TO 60
SET c TO a + b
OUTPUT c
```

Task:

1. Rename `a`, `b`, `c` to meaningful names (in pseudocode).
2. Then write the Python code with your new names.

Example purpose: “total exam marks for two tests”.

---

<!-- _class: ugm-invert -->

## Activity 5 – User Profile Program

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Pseudocode:

```plaintext
BEGIN
  OUTPUT "Enter your name:"
  INPUT name
  OUTPUT "Enter your age:"
  INPUT age
  OUTPUT "Enter your height in metres:"
  INPUT height
  SET age_plus_one TO age + 1
  OUTPUT "Hello " + name
  OUTPUT "Next year you will be " + age_plus_one
END
```

</div>

<!-- column 2 -->
<div>

Write Python that:

- Uses `input()`
- Converts `age` and `height` to numbers
- Prints the two messages

</div>

</div>

---

## Python: User Profile (One Version)

```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in metres: "))

age_plus_one = age + 1

print("Hello", name)
print("Next year you will be", age_plus_one)
print("Your height is", height, "metres")
```

Check:

- Types of `age` and `height`
- Variable names

---

<!-- _class: ugm-invert -->

## Activity 6 – Product Cost (Pairs)

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Pseudocode:

```plaintext
BEGIN
  OUTPUT "Enter product name:"
  INPUT product_name
  OUTPUT "Enter price:"
  INPUT price
  OUTPUT "Enter quantity:"
  INPUT quantity
  SET total_cost TO price * quantity
  OUTPUT "You bought " + quantity + " of " + product_name
  OUTPUT "Total cost is " + total_cost
END
```

</div>

<!-- column 2 -->
<div>

Your task:

- Write the Python program
- Decide which types you need (`int` / `float` / `str`)
- Use good variable names

</div>

</div>

---

## Python: Product Cost (Example)

```python
product_name = input("Enter product name: ")
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))

total_cost = price * quantity

print("You bought", quantity, "of", product_name)
print("Total cost is", total_cost)
```

Try different values and see the result.

---

<!-- _class: ugm-funky -->

## Summary – What You Learned Today

- `print()` for **output**, `input()` for **input**
- Basic data types: `int`, `float`, `str`, `bool`
- `input()` returns a **string** → convert when needed
- **Dynamic typing**: type belongs to the value, not the name
- **Naming rules**: clear, descriptive, lowercase_with_underscores

---

## Reflection Question

In your own words:

> Why is it important to think about **data types** and **variable names** when writing even very small Python programs?

Write 2–3 sentences in your notes.
