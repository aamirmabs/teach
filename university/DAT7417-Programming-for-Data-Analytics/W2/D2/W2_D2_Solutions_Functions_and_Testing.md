# Week 2, Day 2: Solutions (Functions and Testing)
**Module:** DAT7417 | Run in Python 3.12. All 45 pack tests pass against these solutions.

---

## Easy

**E1**
```python
def format_name(raw_name):
    return raw_name.strip().title()
```
```text
Asha Khan
Ben O'Neil
```

**E2**
```python
def gbp_to_eur(amount, rate=1.17):
    """Return amount in pounds converted to euros, rounded to 2 decimal places."""
    return round(amount * rate, 2)
```

**E3**
```python
def get_grade(score):
    """Return Distinction (70+), Merit (60+), Pass (50+) or Fail."""
    if score >= 70:
        return "Distinction"
    elif score >= 60:
        return "Merit"
    elif score >= 50:
        return "Pass"
    else:
        return "Fail"
```

---

## Medium

**M1** (two fixes: store the new answer, and return it)
```python
def get_positive_float(prompt):
    value = float(input(prompt))
    while value <= 0:
        print("Please enter a positive number.")
        value = float(input(prompt))
    return value
```
```text
Please enter a positive number.
Please enter a positive number.
Double: 25.0
```

**M2**
```python
def classify_triage(temp_c, pain_score):
    if temp_c >= 39.0 or pain_score >= 8:
        return "Urgent"
    elif temp_c >= 37.5 or pain_score >= 5:
        return "Standard"
    else:
        return "Low Priority"
```

**M3**
```python
def calc_margin(revenue, cost):
    profit = revenue - cost
    if revenue == 0:
        return profit, 0.0
    margin_pct = round(profit / revenue * 100, 1)
    return profit, margin_pct
```

---

## Hard

**H1**
```python
def apply_discount(order_total):
    if order_total > 100:
        return order_total * 0.90
    return order_total


def delivery_fee(order_total):
    if order_total < 50:
        return 5.0
    return 0.0


def add_vat(net, vat_rate=0.20):
    return round(net * (1 + vat_rate), 2)


def final_total(order_total):
    net = apply_discount(order_total) + delivery_fee(order_total)
    return add_vat(net)
```

**H2**
```python
def is_suspicious(amount, is_intl):
    return (amount > 1000 and is_intl) or amount > 5000


def risk_label(amount, is_intl):
    if is_suspicious(amount, is_intl):
        return "Review"
    return "OK"
```

**H3**
```python
def years_to_target(start, rate_pct, target, max_years=100):
    balance = start
    years = 0
    while balance < target and years < max_years:
        balance = balance * (1 + rate_pct / 100)
        years = years + 1
    if balance >= target:
        return years
    return -1
```

---

## Self-Study

**1. Refactor Week 1**
```python
def celsius_to_fahrenheit(celsius):
    """Return the temperature in Fahrenheit."""
    return celsius * 9 / 5 + 32


def pack_bottles(total_ml):
    """Return (full bottles of 500 ml, ml left over)."""
    return total_ml // 500, total_ml % 500
```
```text
32.0
212.0
(6, 200)
```
(from `celsius_to_fahrenheit(0)`, `celsius_to_fahrenheit(100)` and `pack_bottles(3200)`)

**2. Leap year**
```python
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
```

**3. Password strength**
```python
def is_strong_password(pwd):
    if len(pwd) < 8:
        return False
    for letter in pwd:
        if letter.isdigit():
            return True
    return False
```

**4. Debug challenge** (bugs: defaults after non-defaults, a local name reading itself, `print` instead of `return`)
```python
service_fee = 1.50


def shipping_cost(weight_kg, rate=2.50):
    cost = rate * weight_kg
    fee = service_fee + 1
    cost = cost + fee
    return cost


total = shipping_cost(weight_kg=4)
print("Total:", total)
```
```text
Total: 12.5
```

**5.** No code. A good clip names the function, runs it, shows a green test and states one improvement.

---

## Concept Sheet Practice

- **Functions sheet 1:** `16`
- **Functions sheet 2:** `greet` prints and returns nothing, so `print(greet("Asha"))` prints the greeting and then `None`
- **Functions sheet 3:** `def to_pence(pounds): return pounds * 100`
- **Testing sheet 1:** `49` and `50`
- **Testing sheet 2:** `"""Return double the number."""`
- **Testing sheet 3:** `c` has no default but follows `b`, which has one
