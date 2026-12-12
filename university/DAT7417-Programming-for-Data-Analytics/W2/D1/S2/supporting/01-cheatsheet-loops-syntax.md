# Cheat Sheet: Loops Syntax

Quick lookup for `for`, `range()` and `while`. Every example was run in Python 3.12. For the ideas behind it, read the Concept Sheet.

---

## 1. The shape of a `for` loop, every part named

```text
for i in range(5):        <- keyword + loop variable + in + range(...) + colon
    print(i)              <- block: indented 4 spaces, runs once per pass
```

- **loop variable**: the name (here `i`) that holds the current number
- **`in`**: "take each value from"
- **range**: a run of whole numbers. The stop number is **never** included
- **block**: the indented lines that repeat

## 2. The shape of a `while` loop, every part named

```text
count = 3                  <- set up: give the checked name a starting value
while count > 0:           <- keyword + condition + colon
    print(count)           <- block: indented 4 spaces, repeats while the condition is True
    count = count - 1      <- update: change what the condition checks
```

---

## 3. `for` and `range()` variations, simple to advanced

### One number: `range(stop)`
**Use this when:** you know how many times to repeat. It counts from 0.

```python
for i in range(5):
    print(i)
```

```text
0
1
2
3
4
```

### Start and stop: `range(start, stop)`
**Use this when:** your start is not 0, for example counting patients from 1.

```python
for i in range(1, 4):
    print("Patient", i)
```

```text
Patient 1
Patient 2
Patient 3
```

### Start, stop and step: `range(start, stop, step)`
**Use this when:** you want to jump, such as every 5th number.

```python
for i in range(0, 20, 5):
    print(i)
```

```text
0
5
10
15
```

### Counting down: a negative step
**Use this when:** you need to go from a bigger number to a smaller one. The start must be the bigger number.

```python
for i in range(3, 0, -1):
    print(i)
```

```text
3
2
1
```

### A running total: the accumulator
**Use this when:** you need a total, a count or a sum across the loop. Set it to 0 **before** the loop.

```python
total = 0
for i in range(1, 6):
    total = total + i
print(total)
```

```text
15
```

---

## 4. `while` variations, simple to advanced

### A counter
**Use this when:** you want to repeat while a number is in range.

```python
count = 1
while count <= 3:
    print(count)
    count = count + 1
```

```text
1
2
3
```

### Ask again until it is sensible (validation)
**Use this when:** you do not know how many times the user will get it wrong.

```python
n = int(input("How many patients to log? "))
while n <= 0:
    print("Please enter a positive number.")
    n = int(input("How many patients to log? "))
```

Typing `0`, `-5`, `3` shows the message twice, then the program moves on with `n` as `3`.

---

## 5. Common traps and the real error you will see

| Mistake | What you see | Fix |
| --- | --- | --- |
| missing colon on the `for` line | `SyntaxError: expected ':'` | add `:` |
| no indentation under `for` | `IndentationError: expected an indented block after 'for' statement on line 1` | indent the block |
| accumulator never set | `NameError: name 'total' is not defined` | write `total = 0` before the loop |
| decimal in `range()` | `TypeError: 'float' object cannot be interpreted as an integer` | use whole numbers |
| `range(1, 5)` when you meant 1 to 5 | no error, total is `10` instead of `15` | stop at 6, and use check values |
| nothing changes the `while` condition | the program never ends | stop it with the red Stop square, then add the update |
