---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Switch Statements"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title-->

# COM4402 – Multi-way Branching

## Simulating “Switch” Statements in Python

(Python <= 3.9 has no built-in `switch`, but we can build the same idea.)

---

<!-- _class: ugm-funky-->

## Session Goals

By the end of this session, you should be able to:

- Explain what a **switch-style** multi-way branch is
- Compare **`if/elif/else` ladders** with switch-style logic
- Implement menu-style programs in Python using:
  - `if/elif/else`
  - (Optionally) dictionaries-as-switch
- Build a **menu-driven calculator** program

---

## What Is a “Switch” Statement?

In many languages (e.g. C, Java, C#):

- `switch` chooses **one branch** based on a **single value**
- It’s used for **multi-way branching**
  (many different cases for the same variable)

Generic idea (pseudo):

```
SWITCH choice
  CASE 1: do A
  CASE 2: do B
  CASE 3: do C
  DEFAULT: do something else
ENDSWITCH
```

Python doesn’t have this exact keyword (in version ≤ 3.9), so we simulate it.

---

## Multi-way Branching in Python

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

```python
if choice == 1:
  # do A
elif choice == 2:
  # do B
elif choice == 3:
  # do C
else:
  # default
```

We often use an **if/elif/else ladder**, which achieves the **same effect** as a traditional `switch`.

</div>

<!-- column 2 -->
<div>

```python
match choice:
  case 1:
    # do A
  case 2:
    # do B
  case 3:
    # do C
  case _:
    # default
```

From Python 3.10 onwards, we can use **`match` / `case`** for switch-style branching.
`case _:` is the **default** (runs if no other case matches).

</div>

</div>

---

## Pseudocode: Switch-style Menu

```
BEGIN
  OUTPUT "1. Add"
  OUTPUT "2. Subtract"
  OUTPUT "3. Multiply"
  OUTPUT "4. Exit"

  INPUT choice

  SWITCH choice
    CASE 1:
      PERFORM addition
    CASE 2:
      PERFORM subtraction
    ...
    ...
    DEFAULT:
      OUTPUT "Invalid choice"
  ENDSWITCH
END
```

---

## The `match` Statement in Python

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

**Switch-style (conceptual)**

```
SWITCH choice
  CASE 1: Add
  CASE 2: Subtract
  CASE 3: Multiply
  CASE 4: Exit
  DEFAULT: Invalid choice
ENDSWITCH
```

</div>

<!-- column 2 -->
<div>

**Python `match` equivalent**

```python
match choice:
  case 1:
    # Add
  case 2:
    # Subtract
  case 3:
    # Multiply
  case 4:
    # Exit
  case _:
    # Invalid choice (default)
```

</div>

</div>

Same idea, different syntax – `match`/`case` behaves like a modern switch.

---

<!-- _class: ugm-funky -->

## Activity 1 – Static Menu

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Write pseudocode:

```
BEGIN
  OUTPUT "1. Say hello"
  OUTPUT "2. Say goodbye"
  OUTPUT "3. Say your name"

  INPUT choice

  ...
END
```

</div>

<!-- column 2 -->
<div>

```
BEGIN
  ...

  IF choice == 1 THEN
    OUTPUT "Hello!"
  ELSEIF choice == 2 THEN
    OUTPUT "Goodbye!"
  ELSEIF choice == 3 THEN
    OUTPUT "My name is Python."
  ELSE
    OUTPUT "Invalid choice"
  ENDIF
END
```

</div>

</div>

Then write the Python version using `if/elif/else`.

---

<!-- _class: ugm-invert -->

## Python: Static Menu Example

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

With `if/else` statements:

```python
print("1. Say hello")
print("2. Say goodbye")
print("3. Say your name")

choice = int(input("Enter your choice: "))

if choice == 1:
  print("Hello!")
elif choice == 2:
  print("Goodbye!")
elif choice == 3:
  print("My name is Python.")
else:
  print("Invalid choice")
```

</div>

<!-- column 2 -->
<div>

With `match-case` statements:

```python
print("1. Say hello")
print("2. Say goodbye")
print("3. Say your name")

choice = int(input("Enter your choice: "))

match choice:
    case 1:
        print("Hello!")
    case 2:
        print("Goodbye!")
    case 3:
        print("My name is Python.")
    case _:
        print("Invalid choice")

```

</div>

</div>

---

## Towards a Menu-driven Calculator

We now want a menu that:

- Lets the user choose an operation:
  - 1 – Add
  - 2 – Subtract
  - 3 – Multiply
  - 4 – Divide
  - 5 – Exit
- Repeats until the user chooses **Exit**

We’ll design this using multi-way branching.

---

## Pseudocode: Menu-driven Calculator (Structure)

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Note the **loop** around the menu.

```
BEGIN
  REPEAT
    OUTPUT "1. Add"
    OUTPUT "2. Subtract"
    ...
    OUTPUT "5. Exit"
    INPUT choice

    IF choice == 1 THEN
      PERFORM addition
    IF choice == 2 THEN
      PERFORM subtraction
  ...
  UNTIL choice == 5
END
```

</div>

<!-- column 2 -->
<div>

With `switch` case statements:

```
BEGIN
  REPEAT
    OUTPUT "1. Add"
    ...
    OUTPUT "5. Exit"
    INPUT choice

    SWITCH choice
      CASE 1:
        PERFORM addition
      CASE 2:
        PERFORM subtraction
      ...
    ENDSWITCH

  UNTIL choice == 5
END
```

</div>

</div>

---

## `if/else` Menu-driven Calculator (Skeleton)

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

```python
while True:
  print("1. Add")
  print("2. Subtract")
  print("3. Multiply")
  print("4. Divide")
  print("5. Exit")

  choice = int(input("Enter your choice: "))
```

</div>

<!-- column 2 -->
<div>

```python
  if choice == 1: # TODO: perform addition
    pass
  elif choice == 2: # TODO: perform subtraction
    pass
  elif choice == 3: # TODO: perform multiplication
    pass
  elif choice == 4: # TODO: perform division
    pass
  elif choice == 5:
    print("Goodbye!")
    break
  else:
    print("Invalid choice")
```

</div>

</div>

We’ll fill in the operations next.

---

## `match` Menu-driven Calculator (Skeleton)

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

```python
while True:
  print("1. Add")
  print("2. Subtract")
  print("3. Multiply")
  print("4. Divide")
  print("5. Exit")

choice = int(input("Enter your choice: "))
```

</div>

<!-- column 2 -->
<div>

```python
match choice:
    case 1:  # TODO: perform addition
        pass
    case 2:  # TODO: perform subtraction
        pass
    case 3:  # TODO: perform multiplication
        pass
    case 4:  # TODO: perform division
        pass
    case 5:
        print("Goodbye!")
        break
    case _:
        print("Invalid choice")
```

</div>

</div>

We’ll fill in the operations next.

---

## Comparing `if/else` and `match-case`

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

```python
match choice:
    case 1:  # TODO: perform addition
        pass
    case 2:  # TODO: perform subtraction
        pass
    case 3:  # TODO: perform multiplication
        pass
    case 4:  # TODO: perform division
        pass
    case 5:
        print("Goodbye!")
        break
    case _:
        print("Invalid choice")
```

</div>

<!-- column 2 -->
<div>

```python
  if choice == 1: # TODO: perform addition
    pass
  elif choice == 2: # TODO: perform subtraction
    pass
  elif choice == 3: # TODO: perform multiplication
    pass
  elif choice == 4: # TODO: perform division
    pass
  elif choice == 5:
    print("Goodbye!")
    break
  else:
    print("Invalid choice")
```

</div>

</div>

---

## Filling in One Case: Choice 1 Addition

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

```python
if choice == 1:
  a = float(input("Enter first number: "))
  b = float(input("Enter second number: "))
  result = a + b
  print("Result:", result)
```

</div>

<!-- column 2 -->
<div>

```python
match choice:
    case 1:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        result = a + b
        print("Result:", result)
```

</div>

</div>

Similarly for subtraction, multiplication, division.

Question:
What extra check do we need for **division**?

---

<!-- _class: ugm-funky -->

## Activity 2 – Complete the Calculator

Task:

- Complete all cases in the menu-driven calculator:
  - 1 – Add
  - 2 – Subtract
  - 3 – Multiply
  - 4 – Divide (check division by zero)
- Use `if/elif/else` for the **multi-way branch**
- Test with different inputs and choices

Hint: start with **addition only**, then add more cases.

---

## (Optional) Dictionary as a “Switch” in Python

### For advanced students / preview:

We can map **choices to functions**:

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

```python
def add():
  print("You chose add")

def subtract():
  print("You chose subtract")

actions = {
  1: add,
  2: subtract
}
```

</div>

<!-- column 2 -->
<div>

```python
choice = int(input("Enter choice: "))

if choice in actions:
  actionschoice # call the selected function
else:
  print("Invalid choice")
```

This is a more “switch-like” pattern.

</div>

</div>

---

<!-- _class: ugm-funky -->

## Activity 3 – Small “Switch” with Dictionary (Optional)

For those who finish early:

- Create 3 small functions:
  - `say_hello()`
  - `say_goodbye()`
  - `say_name()`
- Create a dictionary mapping:
  - `1 → say_hello`
  - `2 → say_goodbye`
  - `3 → say_name`
- Ask for a choice and call the right function if it exists

This is an alternative to a long `if/elif/else` ladder.

---

<!-- _class: ugm-invert -->

## When to Use Multi-way Branching?

Use a multi-way structure when:

- One variable (`choice`, `option`, `command`) controls **many possible paths**
- Each path is **mutually exclusive**
- You want clear, readable separation of cases

In Python:

- Start with `if/elif/else`
- Shift to `match` if there are many conditions
- Consider dictionaries-as-switch when cases grow large or repeat

---

<!-- _class: ugm-funky -->

## Summary – Today’s Concepts

You learned to:

- Understand **switch-style** multi-way branching
- Implement it in Python with **`if/elif/else` ladders**
- Build a **menu-driven calculator** using:
  - Input
  - Loop
  - Multi-way decision
- Optionally use a **dictionary** to simulate a switch

---

## Reflection Question

In your own words:

> What are the pros and cons of using a long `if/elif/else` ladder for a menu, and when might you consider a different pattern (like a dictionary) instead?

Write 3–4 sentences and include a tiny example.
