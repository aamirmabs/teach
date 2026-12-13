# Pre-Read: Functions (Bridge to the Next Class)
**Module:** DAT7417 | **Reading Time:** 5 minutes | **Before:** the next class

## You Already Use Functions

Every time you wrote `print(...)`, `input(...)` or `int(...)` you used a **function**: a named block of code that does one job. Someone else wrote them. In the next class you write your own.

```python
print(len("hello"))
print(round(3.14159, 2))
print(max(3, 9, 4))
```

```text
5
3.14
9
```

## What a Function Looks Like

```python
def greet(name):
    print("Hello,", name)


greet("Asha")
```

```text
Hello, Asha
```

- `def` starts a function
- `name` inside the brackets waits for a value
- `greet("Asha")` uses the function. Using it is called a **call**

## Quick Check Before Class

1. What does `max(3, 9, 4)` give?
2. In `round(3.14159, 2)`, what are the two values inside the brackets?
3. Which word starts a function you write yourself?

*(Answers: `9`; `3.14159` and `2`; `def`.)*
