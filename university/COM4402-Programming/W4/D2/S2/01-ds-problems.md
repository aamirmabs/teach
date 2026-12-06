# Data Structures Problem Set (with Tests)

Each problem goes in its **own file**, with a matching **pytest** file:

- `multiplication_table.py` ↔ `test_multiplication_table.py`
- `student_lookup.py` ↔ `test_student_lookup.py`
- `group_marks.py` ↔ `test_group_marks.py`
- `friends_of_friends.py` ↔ `test_friends_of_friends.py`
- `inventory.py` ↔ `test_inventory.py`

In each program file you will implement the functions listed below.
In each test file, tests will call these functions with **valid**, **border**, and **invalid** inputs.

Here’s the note you can add to Moodle for the **data structures** problems.

---

## Folder structure for Data Structures problem set

For this block, please keep the data structures problems in a separate sub‑folder called `ds` inside your PyCharm project.

A suggested structure:

```text
project_root/
  ds/
    multiplication_table.py
    test_multiplication_table.py

    student_lookup.py
    test_student_lookup.py

    group_marks.py
    test_group_marks.py

    friends_of_friends.py
    test_friends_of_friends.py

    inventory.py
    test_inventory.py
```

Each **program file** in `ds/` has a matching **test file** in the same folder.

## Running tests in PyCharm for `ds`

- To run tests for a single problem (e.g. `inventory`):

  - Right‑click `test_inventory.py` in the `ds/` folder
  - Choose **Run 'pytest in test_inventory.py'**.

- To run **all** data‑structure tests:
  - Right‑click the `ds/` folder
  - Choose **Run 'pytest in ds'** (or similar wording, depending on your PyCharm version).

PyCharm will show you which tests passed/failed and display the messages from the assertions to help you debug your functions.

## Problem 1 – Multiplication Table with List of Rows

**Program file:** `multiplication_table.py`
**Test file:** `test_multiplication_table.py`

You want to create a times table as a list of rows, where each row is itself a list.

### Function to implement

```python
def multiplication_table(n):
    """
    Return an n x n multiplication table as a list of rows (lists).

    Each row i (1..n) should contain:
    [i*1, i*2, ..., i*n]

    If n < 0, raise ValueError.
    If n is not an int, raise TypeError.
    """
    # TODO
```

### Expected input/output examples

- `multiplication_table(0)` → `[]`
- `multiplication_table(1)` → `[[1]]`
- `multiplication_table(3)` →
  `[[1, 2, 3], [2, 4, 6], [3, 6, 9]]`
- `multiplication_table(-1)` → raises `ValueError`
- `multiplication_table(2.5)` → raises `TypeError`

## Problem 2 – Student Lookup with Dictionary

**Program file:** `student_lookup.py`
**Test file:** `test_student_lookup.py`

You have a dictionary mapping student names to marks:

```python
students = {
    "Aisha": 85,
    "Bilal": 72,
    "Chen": 90
}
```

You want to look up marks safely by name.

### Function to implement

```python
def find_mark(students, name):
    """
    Look up a student's mark by name.

    students: dict mapping names (str) to marks (int)
    name: str

    Return the mark (int) if the name exists, otherwise return None.

    Raise TypeError if students is not a dict or name is not a str.
    """
    # TODO
```

### Expected input/output examples

Given:

```python
students = {"Aisha": 85, "Bilal": 72, "Chen": 90}
```

- `find_mark(students, "Aisha")` → `85`
- `find_mark(students, "Chen")` → `90`
- `find_mark(students, "Dina")` → `None`
- `find_mark(["Aisha", "Bilal"], "Aisha")` → raises `TypeError`
- `find_mark(students, 123)` → raises `TypeError`

## Problem 3 – Grouping Marks by Grade

**Program file:** `group_marks.py`
**Test file:** `test_group_marks.py`

You want to organise marks into groups:

- `"Fail"`: marks < 40
- `"Pass"`: 40–69
- `"Distinction"`: 70+

The result should be a dictionary whose keys are `"Fail"`, `"Pass"`, `"Distinction"`, and whose values are **lists** of marks in each group.

### Function to implement

```python
def group_marks(marks):
    """
    Group marks into 'Fail', 'Pass', and 'Distinction'.

    marks: list of integers (0..100)

    Returns a dict:
    {
        "Fail": [...],
        "Pass": [...],
        "Distinction": [...]
    }

    Raise TypeError if marks is not a list or if any element is not int.
    Raise ValueError if any mark is outside 0..100.
    """
    # TODO
```

### Expected input/output examples

- `group_marks([])` →
  `{"Fail": [], "Pass": [], "Distinction": []}`

- `group_marks([20, 35, 40, 55, 72, 88])` →
  `{"Fail": [20, 35], "Pass": [40, 55], "Distinction": [72, 88]}`

- `group_marks([0, 39, 40, 69, 70, 100])` →
  `{"Fail": [0, 39], "Pass": [40, 69], "Distinction": [70, 100]}`

- `group_marks([-5, 50])` → raises `ValueError` (invalid mark)
- `group_marks("not a list")` → raises `TypeError`
- `group_marks([50, "60"])` → raises `TypeError`

## Problem 4 – Friends of Friends with Sets

**Program file:** `friends_of_friends.py`
**Test file:** `test_friends_of_friends.py`

You have a social network where each person has a set of friends:

```python
friends = {
    "Alice": {"Bob", "Chen"},
    "Bob": {"Alice", "Dina"},
    "Chen": {"Alice"},
    "Dina": {"Bob"}
}
```

You want to find **friends of friends** for a given person:

- People who are friends of your friends
- But not you
- And not already your direct friends

### Function to implement

```python
def friends_of_friends(friends, name):
    """
    Return a set of friends-of-friends for 'name'.

    friends: dict mapping names (str) to sets of friend names (str)
    name: str

    Steps:
      - Start with result = empty set
      - For each friend f in friends[name], add all friends[f] to result
      - Remove 'name' from result (if present)
      - Remove any direct friends of 'name' from result

    If name is not in friends, return an empty set.

    Raise TypeError if 'friends' is not a dict or 'name' is not a str.
    """
    # TODO
```

### Expected input/output examples

Given:

```python
friends = {
    "Alice": {"Bob", "Chen"},
    "Bob": {"Alice", "Dina"},
    "Chen": {"Alice"},
    "Dina": {"Bob"}
}
```

- `friends_of_friends(friends, "Alice")`

  - Alice’s direct friends: `{"Bob", "Chen"}`
  - Friends of Bob: `{"Alice", "Dina"}`
  - Friends of Chen: `{"Alice"}`
  - Friends-of-friends = `{"Alice", "Dina"}`
  - Remove `"Alice"` and `{"Bob", "Chen"}` → `{"Dina"}`
    → Expected output: `{"Dina"}`

- `friends_of_friends(friends, "Bob")`

  - Direct friends: `{"Alice", "Dina"}`
  - FoF: friends of Alice (`{"Bob", "Chen"}`) + friends of Dina (`{"Bob"}`)
  - Combined: `{"Bob", "Chen"}`
  - Remove `"Bob"` and direct friends (`{"Alice", "Dina"}`) → `{"Chen"}`
    → Expected output: `{"Chen"}`

- `friends_of_friends(friends, "Unknown")` → `set()` (empty set)
- `friends_of_friends("not a dict", "Alice")` → raises `TypeError`
- `friends_of_friends(friends, 123)` → raises `TypeError`

## Problem 5 – Simple Inventory with Dictionaries

**Program file:** `inventory.py`
**Test file:** `test_inventory.py`

You manage an inventory for a shop. Each item has:

- `name` (key)
- `quantity` (int)
- `price` per unit (float)

The inventory is stored as a dictionary of dictionaries:

```python
inventory = {
    "coffee": {"quantity": 10, "price": 2.50},
    "tea": {"quantity": 5, "price": 1.80}
}
```

### Functions to implement

```python
def add_item(inventory, name, quantity, price):
    """
    Add a new item or update an existing one.

    inventory: dict
    name: str
    quantity: int (must be >= 0)
    price: float (must be >= 0)

    If the item already exists, update its quantity and price.
    Return the updated inventory.

    Raise TypeError for wrong types.
    Raise ValueError for negative quantity or price.
    """
    # TODO
```

```python
def sell_item(inventory, name, quantity):
    """
    Sell a given quantity of an item.

    inventory: dict
    name: str
    quantity: int (must be > 0)

    If the item exists AND there is enough stock:
      - reduce the quantity
      - return the total sale value (quantity * price)

    If item does not exist or not enough stock, raise ValueError.

    Raise TypeError for wrong types.
    """
    # TODO
```

```python
def total_inventory_value(inventory):
    """
    Return the total value of all stock in the inventory.

    Sum over all items: quantity * price

    Raise TypeError if inventory is not a dict or values not in expected format.
    """
    # TODO
```

### Expected input/output examples

Given:

```python
inventory = {}
inventory = add_item(inventory, "coffee", 10, 2.50)
inventory = add_item(inventory, "tea", 5, 1.80)
```

- `total_inventory_value(inventory)`

  - coffee: 10 × 2.50 = 25.00
  - tea: 5 × 1.80 = 9.00
    → total = `34.00`

- `sell_item(inventory, "coffee", 2)`

  - sale value = `2 × 2.50 = 5.00`
  - coffee quantity becomes `8`

- `sell_item(inventory, "tea", 10)` → raises `ValueError` (not enough stock)
- `sell_item(inventory, "unknown", 1)` → raises `ValueError`
- `add_item(inventory, "sugar", -5, 1.0)` → raises `ValueError`
- `add_item(inventory, "milk", 3, -1.0)` → raises `ValueError`
