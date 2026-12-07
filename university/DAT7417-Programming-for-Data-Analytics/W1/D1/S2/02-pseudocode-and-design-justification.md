---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D1 · S2 - Pseudocode & Design Justification"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Structured Pseudocode & Design Justification
## Turning Visual Flow into Readable Logic (LO1)

**Week 1, Day 1 · Part 2**

---

<!-- _class: default -->

## Where We Are Going in This Deck

1. **Introduce** pseudocode through an everyday analogy
2. **Learn** the 6 standard keywords used in DAT7417
3. **Apply (Simple):** write 5-line pseudocode for the Water Bottle Packer
4. **Apply (Complex):** translate Part 1's Clinic Invoice (with discount & VAT) into indented pseudocode
5. **Justify:** structure a concise 250-300 word design justification for Portfolio Part 1 (LO1)

---

<!-- _class: default -->

## Introduce: What Is Pseudocode?

**Everyday analogy:** An **architect's written brief** - structured English halfway between a human recipe and Python.

- **No syntax errors:** you don't worry about colons, brackets, or Python libraries yet.
- **Unambiguous:** any developer can translate your pseudocode directly into Python, SQL, or Java.
- **Indented:** indentation visually shows which lines belong inside an `IF` or a loop.

---

<!-- _class: default -->

## Standard Pseudocode Keywords

| Keyword | Purpose | Example |
| --- | --- | --- |
| `START` / `END` | Marks boundaries of the algorithm | `START` ... `END` |
| `INPUT` | Captures data from the user or file | `INPUT total_ml` |
| `SET` | Stores or calculates a variable | `SET vat = subtotal * 0.20` |
| `IF ... THEN ... ELSE ... ENDIF` | Makes a decision | `IF visits >= 3 THEN` |
| `WHILE` / `FOR EACH` | Repeats steps | `FOR EACH row IN sales` |
| `OUTPUT` | Displays or saves a result | `OUTPUT grand_total` |

Write keywords in **UPPERCASE** and variable names in `snake_case`.

---

<!-- _class: default -->

## Your Turn - Apply (Simple): Water Bottle Packer

Complete the missing `SET` and `OUTPUT` lines using our standard keywords:

```text
START
    INPUT total_ml
    SET full_bottles = ???
    SET remainder_ml = ???
    OUTPUT ???
END
```

---

<!-- _class: default -->

## Solution - Apply (Simple): Water Bottle Packer

Compare this directly with our Part 1 IPO table and straight-line flowchart:

```text
START
    INPUT total_ml
    SET full_bottles = total_ml // 500
    SET remainder_ml = total_ml % 500
    OUTPUT full_bottles, remainder_ml
END
```

Clean, readable, and ready to become 4 lines of Python on Saturday.

---

<!-- _class: default -->

## Your Turn - Apply (Complex): Clinic Invoice

Fill in the discount branch and VAT calculation (10% off for 3+ visits, then 20% VAT):

```text
START
    INPUT visits, fee
    SET base = visits * fee
    IF visits >= 3 THEN
        SET subtotal = ???
    ELSE
        SET subtotal = ???
    ENDIF
    SET vat_amount = ???
    SET grand_total = ???
    OUTPUT subtotal, vat_amount, grand_total
END
```

---

<!-- _class: default -->

## Solution - Apply (Complex): Clinic Invoice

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

Notice how **indentation** makes the `IF / ELSE` branch unmistakable.

---

<!-- _class: invert -->

## Justifying Your Design Choices (LO1 - 250-300 Words)

For **Portfolio Part 1**, you don't just submit a diagram - you **justify** why you designed it that way:

1. **Inputs & Abstraction:** Why did you choose these specific inputs and ignore others?
2. **Control Flow:** Why did you use a flowchart, pseudocode, and `IF / ELSE` branches here?
3. **Edge Cases & Validation:** What happens if a user enters `0`, a negative number, or blank text?

> Next deck: today's **Tiered Design Activities** and your **PyCharm Setup Bridge** to Saturday.
