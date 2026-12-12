# Concept Sheet: Making Decisions with if, elif and else

## What this covers and why it matters

A program that cannot decide is just a calculator. Decisions let your code react: charge delivery or not, flag a patient as urgent, say pass or fail. Almost every analytics script you write will ask a True / False question and then choose a path.

---

## The analogy

In a spreadsheet you write `=IF(B2>500, "Great day", "Quiet day")`. A traffic light does the same: **if** it is green, go; **else** stop. Python writes the same idea with words and indented lines.

---

## Idea 1: a comparison is a yes or no question

A **comparison** asks a question about two values and the answer is `True` or `False`. These two answers are called **booleans**. For example, `18 > 10` is `True` and `18 < 10` is `False`.

Two more small tools sit next to comparisons. `//` tells you how many whole times one number fits into another (`17 // 5` is `3`). `%` tells you what is left over (`17 % 5` is `2`). If `n % 2` is `0`, then `n` is even.

---

## Idea 2: `and`, `or`, `not` join questions

- `and`: **both** questions must be true
- `or`: **at least one** must be true
- `not`: **flips** the answer

`patients > 10 and patients < 20` is the way to say "between 10 and 20".

---

## Idea 3: choosing a path

- `if`: act in one case only
- `if` / `else`: two outcomes
- `if` / `elif` / `else`: three or more ranked outcomes

Python checks the questions from the top and takes the **first** one that is true. Then it ignores the rest. That is why order matters.

---

## Which one do I use?

- If you only act in one case, use a single `if`
- If there are two outcomes, use `if` and `else`
- If there are several ranked outcomes, such as BMI bands, use `if`, `elif` and `else`, and list the strictest limit first
- If a value must fit a range, join two comparisons with `and`
- If either of two things is enough, join them with `or`

---

## Worked example: BMI bands

```python
bmi = 23.5
if bmi < 18.5:
    category = "Underweight"
elif bmi < 25.0:
    category = "Healthy"
elif bmi < 30.0:
    category = "Overweight"
else:
    category = "Obese"
print(category)
```

```text
Healthy
```

`23.5` is not under `18.5`, so Python moves on. It is under `25.0`, so it prints `Healthy` and skips the rest.

---

## Common traps

- **`=` against `==`**: one stores, the other asks
- **Missing colon or indentation**: Python gives a red `SyntaxError` or `IndentationError` and tells you the line
- **Branches in the wrong order**: no red text, but a wrong answer. Always test with check values
- **Text against numbers**: `"5" > 3` gives a `TypeError`, because `"5"` with quotes is text

---

## Practice (answers are in the Day 1 solutions file)

1. **Predict.** What does this print?

```python
x = 12
if x > 20:
    print("A")
elif x > 10:
    print("B")
elif x > 5:
    print("C")
else:
    print("D")
```

2. **Fix.** One line is wrong. Which, and how do you fix it?

```python
x = 5
if x = 5:
    print("five")
```

3. **Build.** A ticket costs nothing under age 5, 4 pounds under age 16, and 8 pounds otherwise. Write the decision. Check values: age `4` gives Free, `10` gives 4 pounds, `30` gives 8 pounds.
