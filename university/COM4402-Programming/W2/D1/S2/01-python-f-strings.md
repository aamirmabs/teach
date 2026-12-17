---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Python Strings"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# COM4402 – Python Strings

Type casting (converting input), String formatting & f-strings,
Concatenation, Escape characters and Common string methods

---

<!-- _class: ugm-funky -->

## Session Goals

By the end of this session, you should be able to:

- Convert user input to the **right type** (int, float)
- Format strings using **f-strings** and concatenation
- Use **escape characters** for quotes and new lines
- Apply common string methods:
  - `.upper()`
  - `.lower()`
  - `.replace()`
  - `.strip()`

---

## Quick Recap: `input()` & Types

Remember:

- `input()` **always** returns a string:

```python
age = input("Enter age: ")
print(age, type(age))
```

To do maths, we must **convert**:

```python
age = int(input("Enter age: "))
height = float(input("Enter height in metres: "))
```

---

## 1. Type Casting (Converting Types)

**Type casting** = converting one type to another.

Common conversions:

```python
int("10") # 10
float("3.14") # 3.14
str(42) # "42"
```

With user input:

```python
age = int(input("Enter your age: "))
price = float(input("Enter price: "))
```

Be careful: invalid input (e.g. `"abc"`) will cause an error.

---

<!-- _class: ugm-funky -->

## Activity 1 – Simple Receipt

Write a program that:

1. Asks for `item_name` (string)
2. Asks for `price` (float)
3. Asks for `quantity` (int)
4. Calculates `total = price * quantity`
5. Prints the total

Focus on **type casting** correctly.

---

## 2. Concatenation vs Commas in `print()`

Two ways to build output:

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

### Concatenation with `+`:

```python
name = "Aamir"
message = "Hello " + name + "!"
print(message)
```

Both sides of `+` must be **strings**.

</div>

<!-- column 2 -->
<div>

### Commas in `print()`:

```python
age = 21
print("You are", age, "years old.")
```

`print()` adds spaces between arguments and converts to string automatically.

</div>

</div>

---

## 3. f-Strings – Modern String Formatting

**f-strings** are often the cleanest way:

```python
name = "Aamir"
age = 21
print(f"Hello {name}, you are {age} years old.")
```

Anything inside `{}` is evaluated as Python code:

```python
price = 3.5
quantity = 4
print(f"Total cost: £{price * quantity}")
```

---

<!-- _class: ugm-funky -->

## Activity 2 – Compare Styles

Given variables:

```python
name = "Sam"
age = 19
course = "COM4402"
```

Write three prints:

1. Using concatenation with `+`
2. Using commas in `print()`
3. Using an **f-string**

All should say:

```
Hello Sam, you are 19 and enrolled in COM4402.
```

---

## 4. Escape Characters

Sometimes you need special characters **inside** strings.

Common ones:

```python
print("He said "Hello" to everyone.")
print("Line 1\nLine 2\nLine 3")
print("C:\Users\student\Documents")
```

- `\"` → double quote inside a string
- `\n` → newline
- `\\` → backslash

---

<!-- _class: ugm-funky -->

## Activity 3 – Multi-line Message

Write a program that prints:

```
Your details:
Name: Alice
Age: 20
Course: COM4402
```

Try using:

- `\n` for new lines
- or multiple `print()` calls
- or an f-string with `\n` embedded

---

## 5. Common String Methods

String methods help you transform text.

Given:

```python
text = " hello, world! "
```

Examples:

```python
print(text.upper()) # " HELLO, WORLD! "
print(text.lower()) # " hello, world! "
print(text.strip()) # "hello, world!" (removes spaces at ends)
print(text.replace("world", "Python")) # " hello, Python! "
```

Note: these methods return **new strings**; they don’t change the original.

---

## Trimming Input – `.strip()`

Users often type extra spaces:

```python
name = input("Enter your name: ")
print(f"Raw name: '{name}'")
print(f"Stripped: '{name.strip()}'")
```

`strip()` removes spaces at the **start and end**:

- Useful before comparing or storing input.

---

<!-- _class: ugm-funky -->

## Activity 4 – Tidy Name

Write a program that:

1. Asks for the user’s full name
2. Uses `.strip()` to remove extra spaces
3. Uses `.upper()` to show the name in uppercase
4. Prints both original and processed versions

Example output:

```
Original: ' alice smith '
Processed: 'ALICE SMITH'
```

---

## 6. Personalised Letter Generator

We’ll combine:

- Input
- Type casting
- f-strings
- String methods

---

## Pseudocode – Letter Generator

```
BEGIN
  OUTPUT "Enter your name:"
  INPUT name
  OUTPUT "Enter your course name:"
  INPUT course
  OUTPUT "Enter current year of study:"
  INPUT year
  OUTPUT "Enter your favourite programming language:"
  INPUT language

  SET name TO trimmed and title-cased version of name
  SET course TO uppercase version of course

  OUTPUT personalised letter using all details
END
```

---

## Python – Letter Generator (Example)

```python
name = input("Enter your full name: ")
course = input("Enter your course name: ")
year = int(input("Enter your current year of study: "))
language = input("Enter your favorite programming language: ")

name = name.strip().title()
course = course.strip().upper()
language = language.strip()

letter = letter = f"""Dear {name},

Welcome to {course}.
You are currently in year {year} of your studies,
and it's great to hear that you enjoy {language}.

Best wishes,
COM4402 Teaching Team"""


print("\n--- Your Letter ---\n")
print(letter)
```

---

<!-- _class: ugm-funky -->

## Activity 5 – Customise the Letter

Modify the letter generator to:

- Add a line about **goals**, e.g. ask:
  - `"What is one goal you have for this module?"`
- Include that goal in the letter.
- Use at least **one** string method (`.upper()`, `.title()`, `.strip()`, etc).

---

## Extra String Methods (Optional Preview)

Other useful methods:

```python
text = "python programming"

print(text.title()) # "Python Programming"
print(text.startswith("py")) # True
print(text.endswith("ing")) # True
print(len(text)) # length of string
```

We’ll use more of these later in the module.

---

## Summary – Today’s Concepts

You have learned to:

- Convert input to numbers with `int()` and `float()`
- Build strings using:
  - concatenation (`+`)
  - `print()` with commas
  - **f-strings** for clarity
- Use escape characters like `\"` and `\n`
- Apply string methods:
  - `.upper()`, `.lower()`, `.strip()`, `.replace()`, `.title()`

---

<!-- _class: ugm-invert -->

## Reflection Task

In your notes:

> Write a short explanation (3–4 lines) of when you would choose an **f-string** over concatenation with `+` or using commas in `print()`.

Include an example for each style.
