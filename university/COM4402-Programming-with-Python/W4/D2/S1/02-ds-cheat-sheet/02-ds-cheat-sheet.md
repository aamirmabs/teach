## Python Data Structures – Cheat Sheet

### 1. Lists

**What:** Ordered, changeable collection of items.

**When:**

- You care about order (first, second, …).
- You will add/remove/change items.
- e.g. list of marks, list of names.

**Why:**

- Easy to loop over.
- Simple to grow/shrink.

**How (syntax + examples):**

```python
# create
marks = [50, 60, 70]

# access
first = marks[0]      # 50
last = marks[-1]      # 70

# modify
marks[1] = 65         # [50, 65, 70]

# add
marks.append(80)      # [50, 65, 70, 80]
marks.insert(1, 55)   # [50, 55, 65, 70, 80]

# remove
marks.remove(55)      # remove first 55
popped = marks.pop()  # remove last item, returns it

# loop
for mark in marks:
    print(mark)

# length
print(len(marks))
```

---

### 2. Tuples

**What:** Ordered, **immutable** (cannot change) collection.

**When:**

- Fixed data that should not change.
- e.g. coordinates `(x, y)`, date `(year, month, day)`.

**Why:**

- Makes it clear the data is “read‑only”.
- Can be used safely as dictionary keys.

**How:**

```python
# create
point = (3, 4)
date = (2026, 1, 11)

# access
x = point[0]   # 3
y = point[1]   # 4

# cannot modify
# point[0] = 10  # TypeError

# tuple unpacking
year, month, day = date
print(year, month, day)
```

---

### 3. Sets

**What:** Unordered collection of **unique** items (no duplicates).

**When:**

- You only care about membership (“is this present?”).
- Need uniqueness (e.g. no repeated module codes or emails).

**Why:**

- Fast membership checks: `x in my_set`.
- Automatically removes duplicates.

**How:**

```python
# create
modules = {"COM4402", "COM4403"}

# add (duplicates ignored)
modules.add("COM4404")
modules.add("COM4402")  # already there, no effect

# remove
modules.remove("COM4403")  # KeyError if not present
modules.discard("COM9999") # no error if not present

# membership
if "COM4402" in modules:
    print("Enrolled on COM4402")

# convert from list to remove duplicates
emails = ["a@x.com", "b@x.com", "a@x.com"]
unique_emails = set(emails)
print(len(unique_emails))  # 2
```

---

### 4. Dictionaries (`dict`)

**What:** Mapping from **key → value**.

**When:**

- Want to look up values by a meaningful key (name, id, code).
- e.g. `student_name → mark`, `product_name → price`.

**Why:**

- Fast lookup `dict[key]`.
- Organises related info clearly.

**How:**

```python
# create
student_marks = {
    "Aisha": 85,
    "Bilal": 72,
    "Chen": 90
}

# read
print(student_marks["Aisha"])  # 85

# safe read with default
mark = student_marks.get("Dina", None)  # None if not found

# add / update
student_marks["Dina"] = 78       # add
student_marks["Bilal"] = 75      # update

# delete
del student_marks["Chen"]

# membership (keys)
if "Aisha" in student_marks:
    print("Aisha exists")

# loop over keys / values
for name, mark in student_marks.items():
    print(name, mark)
```

---

### 5. Choosing the Right Structure

- **List**

  - Multiple items in order.
  - You will **change** the collection.
  - Example: marks for a module, menu options.

- **Tuple**

  - Fixed group of values that belong together.
  - Should not change.
  - Example: `(x, y)`, `(year, month, day)`.

- **Set**

  - Unique items, order doesn’t matter.
  - Quick `in` checks.
  - Example: unique modules, unique email addresses.

- **Dictionary**
  - Look up values by key.
  - Example: `name → mark`, `item → (quantity, price)`.

---

### 6. Quick Patterns

**List + loop:**

```python
marks = [50, 60, 70]
total = 0
for m in marks:
    total += m
average = total / len(marks)
```

**Set for uniqueness:**

```python
names = ["Aisha", "Bilal", "Aisha"]
unique_names = set(names)
print(unique_names)  # {'Aisha', 'Bilal'}
```

**Dict as simple database:**

```python
inventory = {
    "coffee": {"quantity": 10, "price": 2.50},
    "tea": {"quantity": 5, "price": 1.80}
}

# update quantity
inventory["coffee"]["quantity"] += 2

# total value
total_value = 0
for item, info in inventory.items():
    total_value += info["quantity"] * info["price"]
```
