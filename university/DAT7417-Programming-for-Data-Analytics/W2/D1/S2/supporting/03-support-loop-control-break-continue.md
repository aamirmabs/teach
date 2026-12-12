# Support Sheet: break, continue and Menus (self-study)

This sheet covers loop tools that we did not need in the session. It has the same layout as the cheat sheets: syntax first, then when to use it. Every example was run in Python 3.12.

---

## 1. Syntax, every part named

```text
for i in range(1, 10):     <- an ordinary loop
    if i == 4:             <- a question inside the loop
        break              <- keyword: leave the loop now
    print(i)
```

- **`break`**: stop the whole loop immediately and carry on after it
- **`continue`**: skip the rest of this pass and go straight to the next one
- **`while True`**: a loop that has no ending condition, so it must have a `break` inside
- **sentinel**: a special value, such as `0` or `quit`, that means "I am finished"

---

## 2. Variations, simple to advanced

### `break`: leave early
**Use this when:** you found what you were looking for and there is no point carrying on.

```python
for i in range(1, 10):
    if i == 4:
        break
    print(i)
```

```text
1
2
3
```

### `continue`: skip one pass
**Use this when:** one value should be ignored but the rest still count.

```python
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
```

```text
1
2
4
5
```

### A sentinel loop: stop when the user says so
**Use this when:** you do not know how many entries there will be.

```python
total = 0
while True:
    sales = float(input("Sales (0 to stop): "))
    if sales == 0:
        break
    total = total + sales
print(total)
```

Typing `100`, `250`, `0` prints `350.0`.

### A menu loop
**Use this when:** a program should keep offering choices until the user quits. Typing `1` then `2` shows `Hello` once, then `Bye`.

```python
while True:
    choice = input("1 = hello, 2 = quit: ")
    if choice == "2":
        break
    print("Hello")
print("Bye")
```

---

## 3. Common traps

- **No `break` in a `while True`**: the loop never ends. Stop it with the red Stop square
- **`break` outside a loop**: Python gives a red `SyntaxError`
- **Checking the sentinel too late**: read the input, test for the sentinel, **then** use the value

---

## 4. Practice (answers are in the Day 1 solutions file)

1. **Predict.** What does this print?

```python
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
```

2. **Build.** Keep asking for daily sales until the user types `0`, then print the total and the number of days. Check values: `100`, `250`, `0` gives `Total: 350.0` over `2` days.

3. **Build (the fraud screener).** Keep asking for an amount until the user types `quit`. For each amount ask `Y` or `N` for international. Flag `Review` if the amount is over 1000 **and** international, or if the amount is over 5000. At the end print the total of the flagged amounts. Check values: `500` `N`, `1500` `Y`, `6000` `N`, `quit` gives a flagged total of `7500.0`.
