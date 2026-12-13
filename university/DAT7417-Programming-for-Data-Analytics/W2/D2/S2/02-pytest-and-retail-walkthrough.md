---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W2 · D2 · S2 - pytest and the Retail Walkthrough"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Let the Computer Check
## pytest and Walkthrough 4B

**Week 2, Day 2 · Part 2**

---

<!-- _class: default -->

## Where We Are Going (25 minutes)

1. What `pytest` is, and how the starter zip works (8 min)
2. **Walkthrough 4B:** red, then write the function, then green (15 min)
3. Break a test on purpose (2 min)

Chat signals: `ran it`, `stuck`, `fixed it`.

---

<!-- _class: default -->

## What `pytest` Is

A teacher with a marking list checks every answer for you. **`pytest`** is a tool that does this for code.

- It looks in files whose names start with `test_`
- It runs every function whose name starts with `test_`
- Each test function holds one or more `assert` lines
- It reports **passed** (green) or **failed** (red)

A `test_` function is a normal function. The name is what `pytest` looks for.

---

<!-- _class: default -->

## Opening the Starter Zip

1. **Extract** `W2_D2_Starter.zip` to a normal folder
2. In PyCharm choose **File > Open** and pick the `W2_D2_Starter` folder
3. If a banner says requirements are missing, click **Install requirements**
4. Open the `01_walkthrough_retail` folder

`requirements.txt` contains one word, `pytest`. Installing it puts `pytest` in the project's own `.venv`, not on your whole computer.

Stuck on step 3? Type `stuck`. The Basic Testing Cheat Sheet shows the **Python Packages** route.

---

<!-- _class: default -->

## Anatomy of a Test File

```python
from retail_utils import final_order_total


def test_discount_over_100():
    assert final_order_total(120) == 129.60
```

- `from retail_utils import ...` fetches the function from `retail_utils.py` in the same folder
- `def test_...` names one check, so a failure tells you which
- `assert` says what must be true

The module file holds the function. The test file holds the checks. They are separate on purpose.

---

<!-- _class: invert -->

## Your Turn 1: Run the Tests Red (3 min)

1. Open `test_retail_utils.py` in `01_walkthrough_retail`
2. Click the **green Play button** beside a test function and choose to run
3. Read the first failure. Type `ran it`

```text
assert None == 129.6
5 failed
```

`None` appears because `final_order_total` is still empty. Red is the **starting point**, not a mistake.

---

<!-- _class: default -->

## The Rules We Must Satisfy

| Order total | What happens | Example |
| --- | --- | --- |
| over 100 | 10% off | `120` becomes `108.0` before VAT |
| under 50 | add 5.00 delivery | `30` becomes `35.0` before VAT |
| otherwise | no change | `75` stays `75` |

Then add VAT (default `0.20`) and round to 2 decimal places.

Checks: `120` gives `129.60`, `30` gives `42.00`, `75` gives `90.00`.

---

<!-- _class: invert -->

## Your Turn 2: Write the Function (10 min)

Open `retail_utils.py`. Replace `pass` with:

```python
    if order_total > 100:
        net = order_total * 0.90
    elif order_total < 50:
        net = order_total + 5.0
    else:
        net = order_total
    return round(net * (1 + vat_rate), 2)
```

Re-run the tests. Type `ran it` with your result. Behind? Compare with `checkpoint_retail_utils.py`.

---

<!-- _class: default -->

## Green

```text
test_retail_utils.py::test_discount_over_100 PASSED
test_retail_utils.py::test_delivery_under_50 PASSED
test_retail_utils.py::test_middle_band_unchanged PASSED
test_retail_utils.py::test_exactly_100_gets_no_discount PASSED
test_retail_utils.py::test_custom_vat_rate PASSED

5 passed
```

PyCharm shows the same result as a green tick list. The time on the last line differs on every run.

---

<!-- _class: invert -->

## Your Turn 3: Break It On Purpose (2 min)

1. In `retail_utils.py` change `order_total > 100` to `order_total >= 100`
2. **Predict:** which test turns red?
3. Run the tests and read the failing name
4. Change it back. Type `fixed it`

*(The test named `test_exactly_100_gets_no_discount` exists to catch exactly this boundary mistake.)*

---

<!-- _class: default -->

## What You Can Do Now

- Open a project folder and install `pytest` in PyCharm
- Run a `test_` file with the green Play button
- Read a red result and find which check failed
- Write a function until its tests go green

Next: practice sprint 2.
