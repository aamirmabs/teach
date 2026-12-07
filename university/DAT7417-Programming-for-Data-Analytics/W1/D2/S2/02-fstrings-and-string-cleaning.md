---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D2 · S2 - f-Strings & String Cleaning"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# f-Strings & String Cleaning
## Formatting Output and Tidying Messy Text

**Week 1, Day 2 · Part 2**

---

<!-- _class: default -->

## Formatting with f-Strings

Put an `f` before the opening quote and place variables inside `{ }`:

```python
product = "Desk Lamp"
profit = 1250.5
margin = 0.2468

print(f"{product}: Profit = £{profit:,.2f} ({margin:.1%})")
# Desk Lamp: Profit = £1,250.50 (24.7%)
```

| Specifier | Meaning | Example Output |
| --- | --- | --- |
| `:.2f` | 2 decimal places | `45.50` |
| `:,.2f` | Thousands comma + 2 decimals | `1,250.50` |
| `:.1%` | Percentage (1 decimal) | `24.7%` |
| `:<20` / `:>8.2f` | Left / right column alignment | Receipt tables |

---

<!-- _class: default -->

## Cleaning Messy Text Input

Real-world user and CSV data is messy (`"  desk lamp  "`, `"£1,250.50"`).

```python
raw = "  northside clinic  "
clean = raw.strip().title()        # "Northside Clinic"

price_text = "  £1,250.50 "
price = float(price_text.strip().replace("£", "").replace(",", ""))
```

**Immutability trap:** strings do not change in place.
- `name.strip()` *(does nothing - result is thrown away!)*
- `name = name.strip()` *(reassigns the cleaned string)*

---

<!-- _class: default -->

## Walkthrough 2B: `profit_calc.py`

Type and run this in PyCharm (`code-w1-s2/profit_calc.py`):

```python
product_name = input("Enter product name: ").strip().title()
revenue = float(input("Enter total revenue (£): "))
cost = float(input("Enter total cost (£): "))

profit = revenue - cost
margin_pct = (profit / revenue) * 100

print(f"\n{product_name}: Profit = £{profit:,.2f} ({margin_pct:.1f}% margin)")
```

---

<!-- _class: invert -->

## Common Drawbacks to Avoid

- Forgetting the leading `f` (`print("Total: {total}")` prints literal braces)
- Calling `.strip()` or `.replace()` without assigning the result back
- Using the same quote mark inside `{ }` as outside without escaping

> Next deck: today's **Tiered Activities** and **Bridge to Week 2**.
