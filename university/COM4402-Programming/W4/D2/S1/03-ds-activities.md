# Data Structures Activities

## Activities 1–5: Choose a Data Structure + CRUD Functions

For each scenario, decide which built‑in data structure (list, tuple, set, dict) is most appropriate, and then write **small functions** that perform CRUD operations:

- **Create** (or add)
- **Read** (access/find)
- **Update**
- **Delete** (or remove)

### Activity 1 – Student Marks (SOLVED EXAMPLE)

You need to store exam marks for several students in a module and look up or change a student’s mark by their **name**.

Tasks:

1. Decide which data structure to use.
2. Write these functions:

   ```python
   def add_mark(marks, name, mark):
       """Add or update a student's mark."""
       # TODO

   def get_mark(marks, name):
       """Return a student's mark, or None if not found."""
       # TODO

   def update_mark(marks, name, new_mark):
       """Update a student's mark if they exist."""
       # TODO

   def delete_mark(marks, name):
       """Remove a student's mark if they exist."""
       # TODO
   ```

3. Demonstrate usage in a small main block.

**Suggested solution + reasoning:**

Best data structure: **dictionary** (`dict`).

- Keys: student names (e.g. `"Aisha"`)
- Values: marks (e.g. `85`)
- We want fast **lookup by name**, not by position.

Sample solution:

```python
def add_mark(marks, name, mark):
    marks[name] = mark   # create or overwrite
    return marks

def get_mark(marks, name):
    if name in marks:
        return marks[name]
    return None

def update_mark(marks, name, new_mark):
    if name in marks:
        marks[name] = new_mark
        return True
    return False

def delete_mark(marks, name):
    if name in marks:
        del marks[name]
        return True
    return False
```

Reasoning:

- We can create, read, update, delete entries by **key**.
- No duplicates for student names → dictionary fits well.

Students should apply the same style of reasoning for the next four scenarios.

## Activity 2 – Classroom Seating Plan

You need to store the names of students in a **single row** of seats in a lab. You care about the **order** of seats, and you may need to move students around (change who sits where).

Tasks:

1. Choose the most appropriate data structure and justify it in a comment.
2. Write these functions:

   ```python
   def create_row(names):
       """Create a seating row from a list of names."""
       # TODO

   def get_student_at(row, index):
       """Return the student at a given seat index, or None if invalid."""
       # TODO

   def swap_seats(row, index1, index2):
       """Swap the students at two positions."""
       # TODO

   def remove_student(row, name):
       """Remove the first occurrence of a student by name."""
       # TODO
   ```

## Activity 3 – Unique Course Codes

You need to record which **modules** a student is taking. Students cannot be enrolled in the same module twice. You only need to know **which modules**, not their order.

Tasks:

1. Choose a data structure and justify your choice.
2. Write:

   ```python
   def enrol_module(modules, code):
       """Add a module code if not already present."""
       # TODO

   def is_enrolled(modules, code):
       """Return True if the student is enrolled on this module."""
       # TODO

   def drop_module(modules, code):
       """Remove a module if present."""
       # TODO

   def count_modules(modules):
       """Return how many modules the student is taking."""
       # TODO
   ```

## Activity 4 – Fixed Student Record

A student record always has: `(id_number, name, year_of_study)`. These three fields are set when the student is created and are not meant to be changed, but you want to **read** them later.

Tasks:

1. Choose the data structure and justify it.
2. Write:

   ```python
   def create_student(id_number, name, year):
       """Return a new student record."""
       # TODO

   def get_name(student):
       """Return the student's name from the record."""
       # TODO

   def get_year(student):
       """Return the student's year_of_study from the record."""
       # TODO
   ```

## Activity 5 – Product Catalogue

You are building a tiny catalogue for an online shop. Each product has a **name** and a **price**.

Tasks:

1. Choose a structure to map product names to prices.
2. Write:

   ```python
   def add_product(catalogue, name, price):
       """Add or update a product's price."""
       # TODO

   def get_price(catalogue, name):
       """Return the product price, or None if not found."""
       # TODO

   def increase_all_prices(catalogue, percent):
       """Increase every product's price by a given percent."""
       # TODO

   def remove_product(catalogue, name):
       """Remove a product by name."""
       # TODO
   ```

## Activities 6–8: Complete or Debug Code

### Activity 6 – Debug the List Average

The code should compute the average of a list of numbers, but it has bugs.

```python
def average(numbers):
    total = 0
    for i in range(1, len(numbers)):
        total = total + numbers[i]
    avg = total / len(numbers)
    return avg

marks = [50, 60, 70]
print("Average is", average(marks))
```

Tasks:

1. Run it and see what average you get.
2. Fix the bugs:
   - The loop range
   - What happens if `numbers` is empty?
3. Explain in a comment why the original version was wrong.

## Activity 7 – Complete the Dictionary Lookup

You have a dictionary of country → capital, but the function is incomplete:

```python
capitals = {
    "France": "Paris",
    "Spain": "Madrid",
    "Japan": "Tokyo"
}

def get_capital(country):
    # TODO: return the capital if country exists
    # If not, return the string "Unknown country"

print(get_capital("France"))  # expected: "Paris"
print(get_capital("Germany")) # expected: "Unknown country"
```

Tasks:

1. Complete `get_capital(country)` using dictionary operations.
2. Make sure **no KeyError** is raised for an unknown country.

## Activity 8 – Debug the Set Membership

This code is meant to print the number of **unique email addresses**, but it doesn’t work correctly:

```python
def count_unique_emails(emails):
    unique_emails = {}
    for email in emails:
        unique_emails.add(email)
    return len(unique_emails)

emails_list = ["a@x.com", "b@x.com", "a@x.com"]
print(count_unique_emails(emails_list))  # expected: 2
```

Tasks:

1. Identify why this code fails (or gives incorrect behaviour).
2. Fix it using the correct data structure.
3. Rewrite the body of `count_unique_emails` with a short, clear solution.

## Activities 9–10: Slightly More Advanced Activities

### Activity 9 – Word Frequency Counter (Dictionary)

You are given a sentence and want to count how many times each word appears.

Example:

```text
"This is a test this is only a test"
```

should give something like:

```python
{
    "this": 2,
    "is": 2,
    "a": 2,
    "test": 2,
    "only": 1
}
```

Tasks:

1. Convert input sentence to lower case.
2. Split into words by spaces.
3. Use a **dictionary** to store `word → count`.
4. Write:

   ```python
   def word_counts(sentence):
       """Return a dict mapping each word to its count."""
       # TODO
   ```

5. Print the dictionary to check.

Stretch: iterate over the dictionary and print one word per line with its count.

## Activity 10 – Simple In-Memory “Database” of Students

Manage a small collection of students using a dictionary of dictionaries.

Requirements:

- Each student has:
  - `id` (string)
  - `name` (string)
  - `mark` (int)
- Use a dictionary: `students[id] = {"name": ..., "mark": ...}`

Tasks:

1. Write:

   ```python
   def add_student(students, student_id, name, mark):
       """Add a student record."""
       # TODO

   def get_student(students, student_id):
       """Return the student dict for this id, or None."""
       # TODO

   def update_mark(students, student_id, new_mark):
       """Update a student's mark if they exist."""
       # TODO

   def delete_student(students, student_id):
       """Delete a student by id."""
       # TODO
   ```

2. In a small main block:
   - Create an empty `students = {}`
   - Add two or three students
   - Update one mark
   - Print all students (e.g. `print(students)`)

Stretch: loop through `students` and print a nice table: `id – name – mark`.
