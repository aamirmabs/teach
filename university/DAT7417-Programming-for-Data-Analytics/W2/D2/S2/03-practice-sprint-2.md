---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W2 · D2 · S2 - Practice Sprint 2"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Practice Sprint 2
## Write Functions Until the Tests Go Green

**Week 2, Day 2 · Part 2**

---

<!-- _class: default -->

## How This Sprint Works (30 minutes)

Each task is a numbered folder in `W2_D2_Starter`. For each:

1. Read the docstring in the module file
2. Replace `pass` with your code
3. Run the matching `test_` file
4. Type `fixed it` when it is green

Start at the top and take as many as time allows.

---

<!-- _class: default -->

## The Tasks

| Tier | Folder | You write |
| --- | --- | --- |
| Easy | `02_e2_fx` | `gbp_to_eur(amount, rate=1.17)` |
| Easy | `03_e3_exam` | `get_grade(score)` |
| Medium | `04_m2_triage` | `classify_triage(temp_c, pain_score)` |
| Medium | `05_m3_finance` | `calc_margin(revenue, cost)` returning a pair |
| Hard | `06_h1_checkout` | three small functions and one that joins them |
| Hard | `07_h2_fraud` | `is_suspicious` and `risk_label` |
| Hard | `08_h3_savings` | `years_to_target` with a limit |

Full wording is in the Activities worksheet.

---

<!-- _class: default -->

## Reading a Red Test

If `classify_triage` used `>` where `>=` belongs:

```text
    def test_urgent_temperature_boundary():
>       assert classify_triage(39.0, 1) == "Urgent"
E       AssertionError: assert 'Standard' == 'Urgent'
```

1. The `>` arrow marks the failing line
2. Left of `==` is what your function returned
3. Right of `==` is what the test expected

The test name tells you which boundary to look at.

---

<!-- _class: default -->

## Stuck? Try This Order

1. Read the **last** `E` line of the red text
2. Check you used `return`, not `print`
3. Check a boundary: `>` against `>=`
4. Type `stuck` in chat with the folder name

AI boundary: you may ask an AI to explain an error message. You may not ask it to write your function or your tests.

Behind? Open `01_walkthrough_retail/checkpoint_retail_utils.py` and start from `02_e2_fx`.

---

<!-- _class: default -->

## Rest of the Pack: Take Home

- `09_ss2_leap_year`: a leap-year function with 4 tests
- `10_ss3_password`: a password-strength function with 4 tests
- `11_ss4_debug`: a script with 3 bugs and no test

All are in the Activities worksheet as self-study.
