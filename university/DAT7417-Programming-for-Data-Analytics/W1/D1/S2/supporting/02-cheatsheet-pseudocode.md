# Cheat Sheet: Structured Pseudocode & LO1 Justification
**Module:** DAT7417 | **Week 1, Day 1**

## Real-Life Analogy
**Pseudocode** is an **architect's written brief** - structured English halfway between a human recipe and Python. There are no syntax errors to worry about, yet any programmer can translate it straight into code.

## Standard Keywords (DAT7417 Convention)

| Keyword | Purpose | Example |
| --- | --- | --- |
| `START` / `END` | Marks the start and finish | `START` ... `END` |
| `INPUT` | Reads data from user or file | `INPUT weight_kg, height_m` |
| `SET` | Assigns or computes a variable | `SET bmi = weight_kg / (height_m * height_m)` |
| `IF ... THEN ... ELSE ... ENDIF` | Branches on a condition | `IF bmi >= 25 THEN` |
| `WHILE` / `FOR EACH` | Repeats a block of steps | `FOR EACH item IN basket` |
| `OUTPUT` | Displays or saves a result | `OUTPUT bmi, status` |

## Simple -> Complex Examples

### Simple: Water Bottle Packer
```text
START
    INPUT total_ml
    SET full_bottles = total_ml // 500
    SET remainder_ml = total_ml % 500
    OUTPUT full_bottles, remainder_ml
END
```

### Complex: Clinic Invoice
```text
START
    INPUT visits, fee
    SET base = visits * fee
    IF visits >= 3 THEN
        SET subtotal = base * 0.90
    ELSE
        SET subtotal = base
    ENDIF
    SET vat_amount = subtotal * 0.20
    SET grand_total = subtotal + vat_amount
    OUTPUT subtotal, vat_amount, grand_total
END
```

## LO1 Design Justification Template (250-300 Words)
For **Portfolio Part 1** (the release and due dates are in the Part 1 brief on Moodle), cover three points:
1. **Inputs & Abstraction:** Why these exact inputs were chosen and what was left out.
2. **Control Flow:** Why your flowchart/pseudocode uses specific branches (`IF / ELSE`) and variable names.
3. **Edge Cases:** How your design behaves for `0`, negative numbers, or boundary values.

## Common Drawbacks
- **Forgetting indentation:** Indent everything inside `START ... END` and `IF ... ENDIF`.
- **Mixing raw Python syntax:** Keep it language-neutral (`SET`, `INPUT`, `OUTPUT`), not `float(input(...))`.
