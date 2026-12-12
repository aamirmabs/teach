---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W2 · D1 · S1 - Practice Sprint 1"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Practice Sprint 1
## Decisions on Your Own

**Week 2, Day 1 · Part 1**

---

<!-- _class: default -->

## Where We Are Going (20 minutes)

1. **E1** Exam grade band (6 min)
2. **E3** Even or odd (4 min)
3. **M1** BMI fix-it (8 min)
4. Catch-up and questions (2 min)

All files are in `code-w2-s1/activities/`. Use the chat signals `ran it`, `stuck` and `fixed it`.

---

<!-- _class: invert -->

## Your Turn 1: E1 Grade Band (6 min)

1. Open `01_e1_grade_band.py`
2. Fill the **3 blanks** marked `____`
3. Run it with `72`, `65`, `50` and `49`
4. Type `ran it` in the chat

| Mark | Grade |
| --- | --- |
| 70 or more | Distinction |
| 60 or more | Merit |
| 50 or more | Pass |

---

<!-- _class: default -->

## E1 Check Values and Hints

| Input | Output |
| --- | --- |
| `72` | `Distinction` |
| `65` | `Merit` |
| `50` | `Pass` |
| `49` | `Fail` |

- `NameError: name '____' is not defined` means a blank is still there
- Start with the biggest mark, as in the BMI chain

---

<!-- _class: invert -->

## Your Turn 2: E3 Even or Odd (4 min)

1. Open `02_e3_even_or_odd.py`
2. Fill the **1 blank** marked `____`
3. Run it with `7`, then with `20`
4. Type `ran it`

Hint: remember the trick from the first deck. What number do you divide by to test for even?

*(Check values: `7 is Odd` and `20 is Even`.)*

---

<!-- _class: invert -->

## Your Turn 3: M1 BMI Fix-It (8 min)

1. Open `03_m1_bmi_fix.py`
2. It has **3 problems**. A new one may appear after each fix
3. **One problem gives no red text at all**, only a wrong answer
4. Type `fixed it` when all three check values pass

---

<!-- _class: default -->

## M1 Check Values

| Weight | Height | Correct output |
| --- | --- | --- |
| `72` | `1.75` | `BMI: 23.5 - Category: Healthy` |
| `50` | `1.8` | `BMI: 15.4 - Category: Underweight` |
| `95` | `1.7` | `BMI: 32.9 - Category: Obese` |

Stuck? Read the **last line** of the red text first. If `72` and `1.75` says `Overweight`, look at the order of the branches.

---

<!-- _class: default -->

## Behind? Rejoin Here

- Comparisons: open `02_checkpoint_comparisons.py`
- BMI classifier: open `04_checkpoint_bmi_classifier.py`
- Bug with no error: open `05_fixit_bmi_order.py`

Use the 5-minute buffer after this deck to catch up. Ask in the chat if you are stuck.

---

<!-- _class: default -->

## What You Can Do Now

- Choose between `if`, `if` / `else` and `if` / `elif` / `else`
- Use `%` to test for even and odd
- Fix errors and wrong answers using check values

Break time (15 minutes). Next: **loops**, making Python repeat work for you.
