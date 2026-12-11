# Pre-Read: Comparison Operators & Booleans (Bridge to Week 2)
**Module:** DAT7417 | **Reading Time:** 5 minutes | **Before:** Monday, 14 December 2026 (5:00 PM)

## Why Comparisons Matter
In Week 1, every line of Python ran from top to bottom. In Week 2, your programs will **make decisions** (`if` / `elif` / `else`) based on whether a condition is `True` or `False`.

## The 6 Comparison Operators

| Operator | Meaning | Example | Result |
| --- | --- | --- | --- |
| `==` | Equal to | `10 == 10` | `True` |
| `!=` | Not equal to | `10 != 5` | `True` |
| `>` | Greater than | `12 > 20` | `False` |
| `<` | Less than | `12 < 20` | `True` |
| `>=` | Greater than or equal | `50 >= 50` | `True` |
| `<=` | Less than or equal | `18.5 <= 25` | `True` |

## Watch Out: `=` vs `==`
- `score = 50` **stores** `50` into `score` (assignment).
- `score == 50` **asks** *"is `score` equal to `50`?"* and returns `True` or `False`.

## Quick Check Before Class
Predict whether each expression is `True` or `False`:
1. `140 >= 140`
2. `"Pass" == "pass"`
3. `100 != 100`
4. `24.9 < 25.0`

*(Answers: 1. `True`, 2. `False` - Python strings are case-sensitive, 3. `False`, 4. `True`.)*
