---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Decision-Making in Python"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# COM4402 – Decision-Making in Python

## Conditional flow with `if`, `else`,

## `elif` and Nested Conditions

---

<!-- _class: ugm-funky -->

## Session Goals

By the end of this session, you should be able to:

- Use **`if`, `elif`, `else`** to make decisions in Python
- Write and trace **simple** and **nested** conditions
- Use pseudocode to plan decision logic
- Build small programs like:
  - Grade classification
  - Simple login check

---

## Why Do We Need Decisions?

Programs often need to:

- Do **one thing** when a condition is true
- Do **something else** when it’s false

Examples:

- If score ≥ 40 → “Pass”, else “Fail”
- If username & password match → “Login successful”, else “Error”

This is where **`if` statements** come in.

---

<!-- _class: ugm-funky -->

## Pseudocode: Basic Decision

Example: Pass / Fail

```
BEGIN
  INPUT score
  IF score >= 40 THEN
    OUTPUT "Pass"
  ELSE
    OUTPUT "Fail"
  ENDIF
END
```

Key ideas:

- **Condition**: `score >= 40`
- **Two branches**: one for true, one for false

---

## Python: Basic `if/else`

```python
score = int(input("Enter score: "))

if score >= 40:
  print("Pass")
else:
  print("Fail")
```

Notes:

- `if` condition ends with `:`
- Code inside branches is **indented**
- Only **one** branch runs

---

<!-- _class: ugm-invert -->

## Activity 1 – Even or Odd

Pseudocode:

```
BEGIN
  INPUT number
  IF number is even THEN
    OUTPUT "Even"
  ELSE
    OUTPUT "Odd"
  ENDIF
END
```

Task:

- Write the Python version using `%` (remainder)
- Test with different numbers

---

## Multiple Conditions: `if / elif / else`

Sometimes there are more than two options.

Example: Grade by score

Pseudocode:

```
BEGIN
  INPUT score

  IF score >= 70 THEN
    grade = "Distinction"
  ELSEIF score >= 40 THEN
    grade = "Pass"
  ELSE
    grade = "Fail"
  ENDIF

  OUTPUT grade
END
```

---

## Python: `if / elif / else` Example

```python
score = int(input("Enter score (0–100): "))

if score >= 70:
  grade = "Distinction"
elif score >= 40:
  grade = "Pass"
else:
  grade = "Fail"

print("Your grade is:", grade)
```

Python checks conditions **top to bottom**
→ runs the **first** one that is true.

---

<!-- _class: ugm-invert -->

## Activity 2 – Finer Grade Classification

Design a system:

- `score >= 80` → Grade A
- `70–79` → Grade B
- `60–69` → Grade C
- `50–59` → Grade D
- `< 50` → Fail

Steps:

1. Write pseudocode with `IF / ELSEIF / ELSE`
2. Then write the Python `if / elif / else` version

---

## Example Solution (One Version)

```python
score = int(input("Enter score (0–100): "))

if score >= 80:
  grade = "A"
elif score >= 70:
  grade = "B"
elif score >= 60:
  grade = "C"
elif score >= 50:
  grade = "D"
else:
  grade = "Fail"

print("Your grade is:", grade)
```

Note: We go **highest to lowest** and use `>=`.

---

## Nested `if` – Conditions Inside Conditions

Sometimes you need a decision **inside** another decision.

Example idea:

- If score ≥ 40
  - If score ≥ 70 → “Pass with merit”
  - Else → “Pass”
- Else → “Fail”

This is called a **nested `if`**.

---

<!-- _class: ugm-funky -->

## Pseudocode: Nested Example

```
BEGIN
  INPUT score
  IF score >= 40 THEN
    IF score >= 70 THEN
      OUTPUT "Pass with merit"
    ELSE
      OUTPUT "Pass"
    ENDIF
  ELSE
    OUTPUT "Fail"
  ENDIF
END
```

---

## Python: Nested `if`

```python
score = int(input("Enter score (0–100): "))

if score >= 40:
  if score >= 70:
    print("Pass with merit")
  else:
    print("Pass")
else:
  print("Fail")
```

Indentation shows **which `if` belongs to which block**.

---

<!-- _class: ugm-invert -->

## Activity 3 – Login System (Logic)

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

We’ll build a **very simple** login check.

Assumptions:

- Correct username = `"admin"`
- Correct password = `"secret"`

</div>

<!-- column 2 -->
<div>

Pseudocode:

```
BEGIN
  INPUT username
  INPUT password
  IF username == "admin" THEN
    IF password == "secret" THEN
      OUTPUT "Login successful"
    ELSE
      OUTPUT "Wrong password"
    ENDIF
  ELSE
    OUTPUT "Unknown username"
  ENDIF
END
```

</div>

</div>

---

## Python: Login System (Nested `if`)

```python
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
  if password == "secret":
    print("Login successful")
  else:
    print("Wrong password")
else:
  print("Unknown username")
```

Try different combinations.

---

## Alternative: Combined Condition

Same logic using one `if`:

Pseudocode:

```
IF username == "admin" AND password == "secret" THEN
  OUTPUT "Login successful"
ELSE
  OUTPUT "Login failed"
ENDIF
```

Python:

```python
if username == "admin" and password == "secret":
  print("Login successful")
else:
  print("Login failed")
```

---

<!-- _class: ugm-invert -->

## Activity 4 – Login Variants (Pairs)

Modify the login program to:

- Allow **two** valid usernames (e.g. `"admin"`, `"student"`)
- Give a **different welcome message** for each user

Hint:

- Use `if / elif / else`
- Or nested `if`s inside a top-level `if`

---

## Common Pitfalls with `if` Statements

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Watch out for:

- **Missing `:`** at the end of `if` / `elif` / `else`
- **Incorrect indentation** (4 spaces is standard)
- Using `=` instead of `==` in conditions:
  - `=` assigns
  - `==` compares

</div>

<!-- column 2 -->
<div>

Example mistake:

```python
if score = 40: # ❌ wrong
  print("Pass")
```

Correct:

```python
if score == 40: # ✅ compare
  print("Pass")
```

</div>

</div>

---

## Bringing It Together – Mini Design Task

Choose one:

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

1. **Ticket price**:

   - Age < 12 → “Child ticket”
   - 12–17 → “Teen ticket”
   - 18+ → “Adult ticket”

</div>

<!-- column 2 -->
<div>

2. **Temperature message**:

   - `temp < 0` → “Freezing”
   - `0–19` → “Cold”
   - `20–29` → “Warm”
   - `30+` → “Hot”

</div>

</div>

Task:

- Write pseudocode with `IF / ELSEIF / ELSE`
- Then write the Python code

---

<!-- _class: ugm-funky -->

## Summary – Today’s Concepts

You learned to:

- Use **`if`, `elif`, `else`** for decision making
- Write and trace **simple** and **nested** conditions
- Design programs like:
  - Grade classifiers
  - Simple login systems
- Use **pseudocode** to plan before coding

---

<!-- _class: ugm-invert -->

## Reflection Question

In your own words:

> When would you choose to use **nested `if` statements** instead of a single `if / elif / else` chain?

Write 2–3 sentences in your notes and include a small example.
