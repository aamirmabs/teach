---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Python Built-in Data Structures"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# COM4402 – Built‑in Data Structures in Python

## Lists, Tuples, Sets and Dictionaries

---

<!-- _class: ugm-funky -->

## Why Do We Need Data Structures?

So far, we’ve mostly stored **one value per variable**:

```python
mark1 = 65
mark2 = 70
mark3 = 80
```

Problems with this:

- Hard to work with **many** values
- Hard to:
  - loop over them
  - find averages / min / max
  - update them as a group

We need ways to store and organise **collections** of data.

---

## What Is a Data Structure?

A **data structure** is a way of:

- **Storing** data
- **Organising** data
- **Accessing** and **updating** data efficiently

Python gives us built‑in data structures:

- `list` – ordered, changeable collection
- `tuple` – ordered, **unchangeable** collection
- `set` – unordered collection of **unique** items
- `dict` (dictionary) – mapping of `key → value` pairs

---

## Overview – When to Use What?

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

- **List**:

  - You have an **ordered** collection
  - You might need to **add/remove/modify** items
  - Example: marks for a student, names in a class

- **Tuple**:

  - Like a list, but **fixed** (immutable)
  - Example: coordinates `(x, y)`, a date `(year, month, day)`

</div>

<!-- column 2 -->
<div>

- **Set**:

  - You just care about **unique values**, no duplicates
  - Example: unique module codes a student is taking

- **Dictionary**:
  - You want to look up values by a **key**
  - Example: student name → mark, username → password

</div>

</div>

---

<!-- _class: ugm-funky -->

## 1. Lists

A **list** is an ordered, changeable collection.

Syntax:

```python
numbers = [10, 20, 30]
names = ["Aisha", "Bilal", "Chen"]
mixed = [21, "Alice", 1.75]
```

- Uses **square brackets** `[]`
- Items separated by commas
- Can hold **different types**

---

## Lists – Accessing Items

Lists use **indexing** (positions start at 0):

```python
marks = [50, 60, 70, 80]

print(marks[0])  # first item -> 50
print(marks[1])  # second -> 60
print(marks[3])  # fourth -> 80
```

We can also loop:

```python
for mark in marks:
    print(mark)
```

---

## Lists – Modifying Items

You can **change** items:

```python
marks = [50, 60, 70]
marks[1] = 65  # change second mark

print(marks)  # [50, 65, 70]
```

You can **add** items:

```python
marks.append(80)       # add to end
marks.insert(1, 55)    # insert at position 1
```

You can **remove** items:

```python
marks.remove(50)       # remove first occurrence of 50
deleted = marks.pop()  # remove last item and return it
```

---

<!-- _class: ugm-invert -->

## List Example – Average Mark

```python
marks = [50, 60, 70, 80]

total = 0
for mark in marks:
    total = total + mark

average = total / len(marks)
print("Average:", average)
```

Without a list, we would need separate variables and repeat code.

Using a list:

- Data is **grouped** together
- Loops become much **simpler**

---

<!-- _class: ugm-funky -->

## 2. Tuples

A **tuple** is like a list, but **immutable** (cannot be changed).

Syntax:

```python
point = (3, 4)
date = (2026, 1, 9)  # year, month, day
```

- Uses **round brackets** `()`
- Often used for **fixed** collections

---

## Tuples – Accessing Items

You use indexing, just like lists:

```python
point = (3, 4)

print(point[0])  # 3
print(point[1])  # 4
```

But you **cannot** modify:

```python
point[0] = 10  # ❌ TypeError
```

---

## Tuple Example – Coordinates

```python
start = (0, 0)
end = (5, 10)

print("Start x:", start[0])
print("Start y:", start[1])
print("End x:", end[0])
print("End y:", end[1])
```

Tuples are useful when:

- The collection should **not change**
- You want to indicate “these values belong together”

---

<!-- _class: ugm-funky -->

## 3. Sets

A **set** is a collection of **unique** items (no duplicates).

Syntax:

```python
numbers = {1, 2, 3}
unique_codes = {"COM4402", "COM4403"}
```

- Uses **curly braces** `{}` (like maths sets)
- Order is **not guaranteed**
- Automatically removes duplicates

---

## Sets – Adding & Membership

```python
modules = {"COM4402", "COM4403"}

modules.add("COM4404")
modules.add("COM4402")   # already there, no effect

print(modules)
```

Check if an item is in the set:

```python
if "COM4402" in modules:
    print("You are taking COM4402")
```

---

<!-- _class: ugm-invert -->

## Set Example – Unique Names

```python
names = ["Aisha", "Bilal", "Aisha", "Chen", "Bilal"]

unique_names = set(names)

print(unique_names)
print("Number of unique names:", len(unique_names))
```

- `set(names)` creates a set from a list
- Duplicate values are **removed**

---

<!-- _class: ugm-funky -->

## 4. Dictionaries (`dict`)

A **dictionary** stores pairs: `key → value`.

Syntax:

```python
student_marks = {
    "Aisha": 85,
    "Bilal": 72,
    "Chen": 90
}
```

- Uses **curly braces** `{}` with `key: value`
- Keys are typically strings or numbers
- Values can be any type

---

## Dictionaries – Accessing & Modifying

Access by **key**, not by position:

```python
student_marks = {"Aisha": 85, "Bilal": 72, "Chen": 90}

print(student_marks["Aisha"])  # 85
```

Add or update:

```python
student_marks["Dina"] = 78        # add new
student_marks["Bilal"] = 75       # update existing
```

Check if a key exists:

```python
if "Chen" in student_marks:
    print("Chen's mark is", student_marks["Chen"])
```

---

## Dictionary Example – Simple Lookup

```python
prices = {
    "coffee": 2.50,
    "tea": 1.80,
    "water": 1.00
}

item = input("Enter item name: ")

if item in prices:
    print("Price is £", prices[item])
else:
    print("Unknown item")
```

Advantages:

- We can look up values directly by name (`key`)
- No need to search through a list manually

---

<!-- _class: ugm-funky -->

## Comparison – When to Use Each?

- **List**: ordered data, can change; use when order matters and you will modify items.
- **Tuple**: ordered, cannot change; use for fixed groups of values.
- **Set**: unique items, no duplicates; good for membership tests (is X present?).
- **Dictionary**: key → value mapping; good when you want to look up values by a key.

---

## Example – ATM Accounts with Dictionary

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Combining previous topics with a `dict`:

```python
balances = {
    "alice": 100.0,
    "bilal": 50.0
}

username = input("Enter username: ")

if username in balances:
    print("Current balance:", balances[username])
    amount = float(input("Deposit amount: "))
    balances[username] = balances[username] + amount
    print("New balance:", balances[username])
else:
    print("Unknown user")
```

</div>

<!-- column 2 -->
<div>

Data structure (dictionary) helps us:

- store **many** accounts
- update the right balance by **username**

</div>

</div>

---

## Organising Data with Structures

Without data structures:

- Many separate variables (`mark1`, `mark2`, `mark3`, …)
- Harder to loop, update, and pass around

With data structures:

- We group data into **lists**, **tuples**, **sets**, **dictionaries**
- Loops and functions become more powerful:
  - e.g. loop over `marks`, or keys in a dictionary
- Programs become:
  - **shorter**
  - **clearer**
  - easier to **extend**

---

<!-- _class: ugm-invert -->

## Summary – Today’s Concepts

You learned to:

- Explain why we need data structures in Python
- Use:
  - `list` for ordered, changeable collections
  - `tuple` for fixed collections
  - `set` for unique items
  - `dict` for key → value mappings
- Add, access and modify data in each structure

Next time we will combine data structures with:

- loops (`for`),
- conditions (`if/elif/else`),
- and functions to solve more complex problems.

---

## Reflection Task

In your notes:

> For each data structure (list, tuple, set, dict), write:
>
> - one real‑world example of data it could store
> - one short code snippet that:
>   - creates the structure,
>   - adds at least one item,
>   - and prints something from it.

Be ready to share one of your examples.
