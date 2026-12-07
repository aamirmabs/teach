---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D1 · S2 — Pseudocode & Design Justification"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Pseudocode & Design Justification
## From Diagrams to Structured, Language-Agnostic Steps

**Week 1, Day 1 · Part 2**

---

<!-- _class: default -->

## What Is Structured Pseudocode?

Pseudocode is **plain, structured English** that reads like code without tying you to a specific programming language.

| Flowchart Shape | Pseudocode Keyword |
| --- | --- |
| Oval (Start / End) | `START` ... `END` |
| Parallelogram (Input / Output) | `INPUT` / `OUTPUT` |
| Rectangle (Process) | `SET variable = expression` |
| Diamond (Decision) | `IF ... THEN ... ELSE ... ENDIF` |

---

<!-- _class: default -->

## Walkthrough 1B: BMI Check in Pseudocode

```text
START
    INPUT weight_kg
    INPUT height_m
    SET bmi = weight_kg / (height_m * height_m)
    IF bmi >= 25 THEN
        OUTPUT "Elevated BMI"
    ELSE
        OUTPUT "Normal/Below 25"
    ENDIF
END
```

Notice the **uppercase keywords**, **clear indentation** inside `IF`/`ELSE`, and **explicit formula**—no vague phrases like *"calculate BMI"*.

---

<!-- _class: default -->

## Flowcharts vs Pseudocode (LO1)

<div class="cols cols-2-eq">
<div class="card accent-azul">

### Flowcharts Excel At
- High-level overview of branches and loops
- Communicating logic to non-programmers
- Spotting dead ends visually

</div>
<div class="card accent-cambridge">

### Pseudocode Excels At
- Fast to write, edit, and version
- Close 1-to-1 translation into Python
- Handling detailed formulas and nested rules cleanly

</div>
</div>

---

<!-- _class: default -->

## Justifying Your Design Choices (LO1)

At Level 7, **showing a diagram is not enough**—you must justify *why* your design fits the problem.

A strong 150–300 word justification answers:
1. **Why this representation?** (e.g., flowchart for stakeholder clarity, pseudocode for direct Python translation)
2. **How did you handle edge cases?** (e.g., `bmi == 25.0`, `patients_ahead == 0`, negative inputs)
3. **Why this ordering of conditions?** (e.g., checking the highest threshold first to avoid unreachable branches)

---

<!-- _class: invert -->

## Common Drawbacks to Avoid

- Writing vague prose (`"apply the discount"`) instead of explicit formulas (`SET total = order_total * 0.90`)
- Mixing in premature Python syntax (`def`, `print()`, `elif`)
- Forgetting `ENDIF` or inconsistent indentation
- Describing *what* your flowchart shows instead of justifying *why* you designed it that way
