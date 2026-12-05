# `match` case Practice Problems

## Conversion Problems (if/else → match/case)

**Problems 1-5**: Convert these from your previous if/else set to `match` statements:

1. **Cinema Ticket Category** (originally if/elif/else chain for age ranges)
2. **Library Fine Calculator** (originally days_late ranges)
3. **Traffic Light Action** (originally colour matching with .lower())
4. **Multiple of 3, 5, or Both** (originally FizzBuzz logic)
5. **Module Mark Status** (originally combined coursework/exam conditions)

## New match/case Problems (6-10)

6. **Shape Area Calculator**

Ask for shape type: `"circle"`, `"square"`, `"triangle"`, `"rectangle"`.
Ask for appropriate dimensions (radius, side, base/height, length/width).
Use `match` to calculate and print area for each shape.
`case _:` → "Invalid shape".

7. **Day of Week Message**

Ask for day number (1-7).

```
match day:
    case 1: "Monday - Start of work week"
    case 6 | 7: "Weekend - Relax!"
    case _: "Weekday"
```

Test with `|` (or) operator for weekends.

8. **Drink Order System**

Ask for drink choice: `"coffee"`, `"tea"`, `"water"`, `"juice"`.

```
match drink.lower():
    case "coffee":
        price = 2.50
    case "tea":
        price = 1.80
    case _:
        price = 0
```

Print order confirmation with price.

9. **Grade Letter to Number**

Ask for grade letter: `"A"`, `"B"`, `"C"`, `"D"`, `"F"`.
Use `match` to convert to numerical range:

```
case "A": print("80-100")
case "B": print("70-79")
...
case _: print("Invalid grade")
```

10. **Command Line Tool**

Ask for command: `"create"`, `"read"`, `"update"`, `"delete"`, `"list"`.

```
match command.strip().lower():
    case "create": print("Creating new file...")
    case "read": print("Reading file contents...")
    case "update": print("Updating file...")
    case "delete": print("Deleting file...")
    case "list": print("Files: file1.txt, file2.py")
    case _ if command.startswith("help"): print("Available: create, read...")
    case _: print("Unknown command. Type 'help'")
```

Include a **guard clause** (`case _ if ...`) for "help".
