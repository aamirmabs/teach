---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W2 · D2 · S1 - Warm-Up and First Functions"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Your Own Commands
## Warm-Up, Then Functions

**Week 2, Day 2 · Part 1**

---

<!-- _class: default -->

## Where We Are Going (about 25 minutes)

1. Warm-up: a menu that keeps asking (5 min)
2. What a function is, and why we write them (4 min)
3. Define one and call it (8 min)
4. Pass a value in with a parameter (4 min)
5. Hand a value back with `return` (4 min)

Chat signals: `ran it`, `stuck`, `fixed it`. Files are in the `code-w2d2-s1` folder, numbered in the order we open them.

---

<!-- _class: default -->

## Warm-Up: A Menu That Keeps Asking

Until now, every `while` had a condition that ended it. A menu should keep asking until the user says stop.

- `while True:` means keep going, with no ending condition
- `break` means leave the loop right now

```python
while True:
    choice = input("1 = say hello, 2 = quit: ")
    if choice == "2":
        break
    print("Hello")
print("Bye")
```

The loop-control support sheet from the previous class covers this in more depth.

---

<!-- _class: invert -->

## Your Turn 1: Run the Menu (3 min)

1. Open `01_warmup_menu.py`
2. **Predict:** what prints if you type `1`, then `1`, then `2`?
3. Run it and type those three answers. Type `ran it` in the chat

*(Answer: `Hello`, `Hello`, then `Bye`. Typing `2` reaches the `break`.)*

---

<!-- _class: default -->

## You Already Use Functions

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

A **function** is a named block of code that does one job. `len`, `round` and `max` were written by someone else. Today you write your own.

Spreadsheet link: a named formula you write once and use in many cells.

---

<!-- _class: default -->

## Why Write Your Own?

Imagine the same three lines pasted for every patient.

- Fix a mistake in one copy and you forget the others
- The file grows long and hard to read

A function lets you **write once, name it, and use it whenever you need it**. A recipe card works the same way: written once, followed many times.

---

<!-- _class: default -->

## Anatomy of a Function

```text
def greet(name):               <- def + name + (parameter) + colon
    print("Hello,", name)      <- body: 4 spaces in

greet("Asha")                  <- call: the name with ( ) and a value
```

| Word | Plain English |
| --- | --- |
| **def** | the keyword that starts a function |
| **parameter** | a name inside the brackets that waits for a value (`name`) |
| **body** | the indented lines that run when the function is used |
| **call** | using the function by writing its name and `( )` |
| **argument** | the actual value you pass in when you call (`"Asha"`) |

Defining does **not** run the body. Only a call runs it.

---

<!-- _class: invert -->

## Your Turn 2: Type Your First Function (4 min)

Create `functions.py` and type:

```python
def greet(name):
    print("Hello,", name)


greet("Asha")
greet("Ben")
```

**Predict** how many lines appear, then run. Type `ran it`.

```text
Hello, Asha
Hello, Ben
```

Behind? Open `02_checkpoint_first_function.py`.

---

<!-- _class: invert -->

## Your Turn 3: Change It (3 min)

1. Add a third call: `greet("Chen")`
2. **Predict** the new output, then run
3. Change the word `Hello,` inside the function to `Welcome,` and run again

One edit inside the function changes **every** call. That is the point of a function.

---

<!-- _class: default -->

## Watch Me Break It

Three edits to `functions.py`. Read the **last line** of each red message:

| Edit | Last line of the red text |
| --- | --- |
| call `greet("Asha", "Ben")` | `TypeError: greet() takes 1 positional argument but 2 were given` |
| call `greet()` with nothing | `TypeError: greet() missing 1 required positional argument: 'name'` |
| remove the `:` after `def greet(name)` | `SyntaxError: expected ':'` |
| remove the 4 spaces before `print` | `IndentationError: expected an indented block after function definition on line 1` |

The number of arguments must match the number of parameters.

---

<!-- _class: default -->

## Handing a Value Back: `return`

```python
def double(number):
    return number * 2


print(double(4))
answer = double(4) + 1
print(answer)
```

```text
8
9
```

- `return` sends a value **back** to the line that called the function
- The caller can store it, add to it or print it
- `return` also ends the function immediately

---

<!-- _class: default -->

## Quick Check (type your answers in chat)

1. What word starts a function?
2. In `def greet(name):`, is `name` a parameter or an argument?
3. In `greet("Asha")`, is `"Asha"` a parameter or an argument?
4. Does writing the `def` lines run the body?

*(Answers: `def`; parameter; argument; no, only a call runs it.)*

---

<!-- _class: default -->

## What You Can Do Now

- Run a menu loop and leave it with `break`
- Define a function with `def` and call it more than once
- Pass a value in with a parameter
- Hand a value back with `return`

Next: why `print` and `return` are different, and where a function's names live.

Support sheets: **Functions Syntax Cheat Sheet** and **Concept Sheet**.
