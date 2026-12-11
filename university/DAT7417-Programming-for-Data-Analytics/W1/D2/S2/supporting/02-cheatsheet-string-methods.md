# Cheat Sheet: String Cleaning Methods
**Module:** DAT7417 | **Week 1, Day 2**

## Real-Life Analogy
String methods are **tidying tools** for messy forms: trimming extra spaces, fixing capitalisation, and stripping currency symbols.

## Essential Methods

| Method | What It Does | Example | Result |
| --- | --- | --- | --- |
| `.strip()` | Removes leading & trailing spaces | `"  hi  ".strip()` | `"hi"` |
| `.lower()` | All lowercase | `"DAT7417".lower()` | `"dat7417"` |
| `.upper()` | All uppercase | `"dat7417".upper()` | `"DAT7417"` |
| `.title()` | Capitalises each word | `"asha khan".title()` | `"Asha Khan"` |
| `.replace(a, b)` | Replaces `a` with `b` | `"£1,200".replace("£", "")` | `"1,200"` |

## Method Chaining
```python
name = input("Full name: ").strip().title()
raw_price = "  £1,250.50  "
price = float(raw_price.strip().replace("£", "").replace(",", ""))
```

## Common Drawbacks
- **Immutability:** strings never change in place. Calling `name.strip()` without reassigning (`name = name.strip()`) leaves `name` unchanged.
- **`.title()` on apostrophes:** `"o'connor".title()` gives `"O'Connor"`, which is fine, while `"don't".title()` gives `"Don'T"`.
