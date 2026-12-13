# Week 2, Day 2: Activities (Functions and Testing)
**Module:** DAT7417 | **Tiers:** Easy E1-E3, Medium M1-M3, Hard H1-H3, Self-Study 1-5

AI boundary (Category B): you may ask an AI to explain an error. You may not ask it to write your functions or tests.

**Where the files are:** E1 and M1 are in `code-w2d2-s1/activities/`. Everything else is in the numbered folders of `W2_D2_Starter`. For the pack tasks, write the function in the module file and run the matching `test_` file until it is green.

---

## Easy Tier

**E1 Clean Name** (`01_e1_format_name.py`): fill the 2 blanks so `format_name(raw_name)` removes outer spaces and capitalises each word. Check values: `Asha Khan` and `Ben O'Neil`.

**E2 Currency Converter** (`02_e2_fx`): write `gbp_to_eur(amount, rate=1.17)` returning the converted value rounded to 2 decimal places. Check: `gbp_to_eur(100)` is `117.0`.

**E3 Exam Grade** (`03_e3_exam`): write `get_grade(score)` returning `"Distinction"` (70 or more), `"Merit"` (60 or more), `"Pass"` (50 or more) or `"Fail"`.

---

## Medium Tier

**M1 Positive Number Prompt** (`02_m1_positive_float_fix.py`): the file has 2 problems. Fix them so `-5`, `0`, `12.5` gives the message twice and then `Double: 25.0`.

**M2 Clinic Triage** (`04_m2_triage`): write `classify_triage(temp_c, pain_score)`.

| Result | Rule |
| --- | --- |
| Urgent | temperature 39.0 or more, or pain 8 or more |
| Standard | temperature 37.5 or more, or pain 5 or more |
| Low Priority | anything else |

**M3 Unit Profit** (`05_m3_finance`): write `calc_margin(revenue, cost)` returning `profit` and `margin_pct` as a pair, written `return profit, margin_pct`. Margin is profit divided by revenue times 100, rounded to 1 decimal place. If revenue is `0`, return `0.0` for the margin.

---

## Hard Tier

**H1 Modular Checkout** (`06_h1_checkout`): write `apply_discount` (10% off when over 100), `delivery_fee` (5.0 when under 50, otherwise 0.0), `add_vat` (rounded to 2 places, default rate `0.20`) and `final_total`, which joins the three.

**H2 Fraud Screener** (`07_h2_fraud`): a payment is suspicious when it is over 1000 **and** international, or over 5000 whatever the country. `risk_label` returns `"Review"` or `"OK"`. Test the edges `1000`, `1000.01`, `5000`, `5000.01`.

**H3 Savings Simulator** (`08_h3_savings`): write `years_to_target(start, rate_pct, target, max_years=100)`. Starting loop from the previous class:

```python
balance = 1000
years = 0
while balance < 1200 and years < 100:
    balance = balance * (1 + 5 / 100)
    years = years + 1
print(years)
```

That prints `4`. Turn it into a function that **returns** the years, or `-1` if the target is not reached within `max_years`.

---

## Self-Study

1. **Refactor Week 1:** turn `temp_converter.py` and `bottle_packer.py` into functions with docstrings.
2. **Leap Year** (`09_ss2_leap_year`): write `is_leap_year(year)`. A year divisible by 4 is a leap year, except centuries, unless divisible by 400.
3. **Password Strength** (`10_ss3_password`): write `is_strong_password(pwd)`: at least 8 characters and at least one digit. Hint: `for letter in pwd:` visits each character in turn, and `letter.isdigit()` is `True` for a digit.
4. **Scope and `None` Debug** (`11_ss4_debug`): fix the 3 bugs in `debug_challenge.py`. A new error appears after each fix. Target output: `Total: 12.5`.
5. **Screencast Rehearsal:** re-record your 60-second clip until it is calm and clear. Check the font and the microphone.
