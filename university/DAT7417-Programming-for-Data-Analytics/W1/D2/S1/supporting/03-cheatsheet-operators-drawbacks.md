# Cheat Sheet: Arithmetic Operators & Drawbacks
**Module:** DAT7417 | **Week 1, Day 2**

## Operator Reference

| Operator | Operation | Example | Result |
| --- | --- | --- | --- |
| `+` | Addition | `10 + 3` | `13` |
| `-` | Subtraction | `10 - 3` | `7` |
| `*` | Multiplication | `10 * 3` | `30` |
| `/` | True division | `10 / 2` | `5.0` |
| `//` | Floor division (whole number) | `10 // 3` | `3` |
| `%` | Modulo (remainder) | `10 % 3` | `1` |
| `**` | Exponent (power) | `2 ** 3` | `8` |

## Precedence (PEMDAS)
1. Parentheses `(...)`
2. Exponents `**`
3. Multiplication / Division `*`, `/`, `//`, `%`
4. Addition / Subtraction `+`, `-`

When in doubt, add parentheses to make your formula unmistakable: `(profit / revenue) * 100`.

## Common Drawbacks
- **`/` always returns a `float`:** `10 / 2` produces `5.0`, not `5`.
- **String concatenation:** `"10" + "5"` gives `"105"`, not `15`.
- **Mixing `str` and `int`:** `"Total: " + 15` raises `TypeError` - use an f-string instead.
- **Floating-point quirks:** `0.1 + 0.2` produces `0.30000000000000004`; format output with `:.2f` or `round(val, 2)`.
