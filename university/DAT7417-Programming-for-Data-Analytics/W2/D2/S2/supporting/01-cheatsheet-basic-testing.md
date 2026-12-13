# Cheat Sheet: Basic Testing
**Module:** DAT7417 | **Week 2, Day 2**

Examples were run in Python 3.12 with pytest 8.3.5.

---

## 1. Setting up pytest in PyCharm

- **Route A (banner):** File > Open the `W2_D2_Starter` folder. If PyCharm shows a banner about requirements, click **Install requirements**
- **Route B (Python Packages panel):** open the **Python Packages** tool window, search `pytest` and click install
- Either route installs into the project's own `.venv`. Do not install it for your whole computer

---

## 2. Syntax, every part named

```text
from retail_utils import final_order_total   <- fetch the function to test

def test_delivery_under_50():                <- test_ name: pytest finds it
    assert final_order_total(30) == 42.00    <- assert: this must be true
```

The file name must start with `test_` too.

---

## 3. Variations, simple to advanced

### Inline assert
**Use this when:** you want a quick check while you build.
```python
assert double(4) == 8
```
Silence means it passed.

### Normal case plus boundary cases
**Use this when:** a rule changes at a threshold. Test just either side.
```python
assert get_grade(70) == "Distinction"
assert get_grade(69) == "Merit"
```

### Decimals with round()
**Use this when:** the answer is a decimal. Round inside the function, then compare.
```python
print(round(0.1 + 0.2, 2) == 0.3)
```
```text
True
```

### Decimals with pytest.approx
**Use this when:** you cannot round the function itself.
```python
import pytest

print(0.1 + 0.2 == pytest.approx(0.3))
```
```text
True
```

### Several asserts in one test
**Use this when:** the checks belong together.
```python
def test_labels():
    assert risk_label(6000, False) == "Review"
    assert risk_label(500, True) == "OK"
```

### A dedicated test file
**Use this when:** a function is finished. One `test_` file per module.

---

## 4. Reading a red result

```text
assert None == 129.6
```

Left of `==` is what your function returned. Right of it is what the test expected. `None` on the left usually means a missing `return`.

---

## 5. Common traps

- **File or function missing the `test_` prefix**: pytest silently skips it
- **Installing outside `.venv`**: PyCharm cannot find `pytest`
- **Testing `print()` output**: tests check what a function **returns**
- **Comparing decimals with `==` without rounding**: `0.30000000000000004` is not `0.3`
- **Editing the test to make it pass**: change the function, not the check
