# Cheat Sheet: Conditionals Syntax

Quick lookup for `if`, `elif`, `else` and the True / False questions that drive them. Every example was run in Python 3.12. For the ideas behind it, read the Concept Sheet.

---

## 1. The six comparisons

| Symbol | Asks | Example | Answer |
| --- | --- | --- | --- |
| `==` | is it equal? | `18 == 18` | `True` |
| `!=` | is it different? | `18 != 18` | `False` |
| `>` | is it bigger? | `18 > 10` | `True` |
| `<` | is it smaller? | `18 < 10` | `False` |
| `>=` | bigger or equal? | `18 >= 18` | `True` |
| `<=` | smaller or equal? | `18 <= 17` | `False` |

`=` **stores** a value. `==` **asks** a question.

---

## 2. The shape of a decision, every part named

```text
if  patients > 15 :          <- keyword + condition + colon
    print("Busy day")        <- block: indented 4 spaces
elif patients > 5 :          <- keyword + condition + colon (optional, repeatable)
    print("Normal day")      <- block: indented 4 spaces
else :                       <- keyword + colon (optional, always last, no condition)
    print("Quiet day")       <- block: indented 4 spaces
```

- **keyword**: the word Python reserves (`if`, `elif`, `else`)
- **condition**: the True / False question
- **colon**: the `:` that ends the line
- **block**: the indented lines that belong to it

---

## 3. Variations, from simple to advanced

### One path: `if`
**Use this when:** you only act in one case and do nothing otherwise.

```python
x = 5
if x > 3:
    print("big")
```

```text
big
```

### Two paths: `if` / `else`
**Use this when:** there are exactly two outcomes.

```python
x = 2
if x > 3:
    print("big")
else:
    print("small")
```

```text
small
```

### Several ranked paths: `if` / `elif` / `else`
**Use this when:** there are three or more outcomes. The first true question wins, so put the strictest limit first.

```python
x = 7
if x >= 9:
    print("top")
elif x >= 5:
    print("middle")
else:
    print("low")
```

```text
middle
```

### Both must be true: `and`
**Use this when:** a value must fit inside a range, or two facts must both hold.

```python
x = 5
if x > 3 and x < 10:
    print("between 3 and 10")
```

```text
between 3 and 10
```

### At least one is true: `or`
**Use this when:** either of two cases is enough.

```python
day = "Sat"
if day == "Sat" or day == "Sun":
    print("Weekend")
```

```text
Weekend
```

### Flip the answer: `not`
**Use this when:** it is clearer to say what must **not** be true.

```python
x = 5
if not (x > 10):
    print("10 or less")
```

```text
10 or less
```

---

## 4. Common traps and the real error you will see

| Mistake | What you see | Fix |
| --- | --- | --- |
| `=` instead of `==` | `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` | write `==` |
| missing colon | `SyntaxError: expected ':'` | add `:` at the end of the line |
| no indentation | `IndentationError: expected an indented block after 'if' statement on line 2` | indent the block with Tab |
| comparing text with a number | `TypeError: '>' not supported between instances of 'str' and 'int'` | convert with `int()` or `float()` |
| branches in the wrong order | no error, wrong answer | put the strictest limit first, and test with check values |
