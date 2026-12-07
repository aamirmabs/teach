# Cheat Sheet: Execution Sheets (Trace Tables)
**Module:** DAT7417 | **Week 1, Day 1**

## Real-Life Analogy
An **Execution Sheet** (or **trace table**) is a **dress rehearsal on paper**. You pretend to be Python, step through your algorithm one line at a time, and record the value of every variable as it changes.

## How to Build an Execution Sheet
1. Create columns for **Step**, **Action**, and **every variable** in your algorithm.
2. Pick a realistic **test case** (e.g. `visits = 4, fee = 50.00`).
3. Execute one line per row, updating only the variable that changes.
4. Check whether the final output matches your hand calculation.

## Worked Example: Clinic Invoice (`visits = 4`, `fee = 50.00`)

| Step | Action | `base` | `subtotal` | `vat_amount` | `grand_total` |
| --- | --- | --- | --- | --- | --- |
| 1 | `base = 4 * 50.00` | `200.00` | - | - | - |
| 2 | `visits >= 3` is **True** -> `200 * 0.90` | `200.00` | `180.00` | - | - |
| 3 | `vat_amount = 180.00 * 0.20` | `200.00` | `180.00` | `36.00` | - |
| 4 | `grand_total = 180.00 + 36.00` | `200.00` | `180.00` | `36.00` | **`216.00`** |

## Always Test Edge Cases
- **Boundary values:** Test `visits = 3` (discount triggers) and `visits = 2` (no discount).
- **Zero / small values:** Test `total_ml = 0` or `total_ml = 499` in the Water Bottle Packer (`0` full bottles, `499 ml` left).

## Common Drawbacks
- **Skipping steps in your head:** Always write one row per calculation so logic bugs cannot hide.
- **Testing only the "happy path":** Always trace at least one `True` branch and one `False` branch.
