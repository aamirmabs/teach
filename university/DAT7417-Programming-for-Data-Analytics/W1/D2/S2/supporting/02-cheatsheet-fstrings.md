# Cheat Sheet: Python f-Strings
**Module:** DAT7417 | **Week 1, Day 2**

## Basic Syntax
Prefix the string with `f` and embed expressions inside `{ }`:
```python
name = "Asha"
score = 84.5
print(f"Student: {name} | Score: {score}")
```

## Formatting Numbers & Alignment

| Pattern | Meaning | Example (`val = 1250.5`) | Output |
| --- | --- | --- | --- |
| `{val:.2f}` | Fixed 2 decimal places | `f"{val:.2f}"` | `1250.50` |
| `{val:,.2f}` | Thousands separator + 2 decimals | `f"£{val:,.2f}"` | `£1,250.50` |
| `{rate:.1%}` | Percentage (1 decimal; `rate = 0.175`) | `f"{rate:.1%}"` | `17.5%` |
| `{text:<20}` | Left-align in 20 spaces | `f"{'Coffee':<20}"` | `'Coffee              '` |
| `{val:>10.2f}` | Right-align in 10 spaces, 2 decimals | `f"{val:>10.2f}"` | `'   1250.50'` |

## Common Drawbacks
- **Forgetting the leading `f`:** `"{name}"` prints the literal text `{name}`.
- **Order of comma and decimal:** write `:,.2f`, never `:.2,f`.
- **Mismatched quotes:** if the outer string uses double quotes `"..."`, use single quotes `'...'` inside `{ }`.
