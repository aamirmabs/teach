# Cheat Sheet: IPO Tables & Problem Decomposition
**Module:** DAT7417 | **Week 1, Day 1**

## Real-Life Analogy
Think of a **vending machine**:
- **Input:** Coins / card tap and selection code (`B4`)
- **Process:** Check payment >= price, release spiral `B4`, compute change
- **Output:** Snack dispensed and change returned

Every Python program follows this exact **Input -> Process -> Output (IPO)** structure.

## The 4 Pillars of Computational Thinking

| Pillar | Everyday Meaning | Programming Meaning |
| --- | --- | --- |
| **Decomposition** | Break a big task into smaller rooms/stages | Split a program into small, focused functions |
| **Pattern Recognition** | Spot what repeats every week | Reuse logic with loops or functions |
| **Abstraction** | Keep only what matters (like a Tube map) | Choose essential variables/columns; ignore noise |
| **Algorithmic Design** | Write exact, ordered steps with `IF` branches | Build IPO, flowchart, and pseudocode before coding |

## Simple -> Complex IPO Examples

### Simple: Water Bottle Packer
| Input | Process | Output |
| --- | --- | --- |
| `total_ml` (integer) | `full_bottles = total_ml // 500` | `full_bottles` |
| | `remainder_ml = total_ml % 500` | `remainder_ml` |

### Complex: Clinic Invoice (Discount + VAT)
| Input | Process | Output |
| --- | --- | --- |
| `visits` (integer) | `base = visits * fee` | `subtotal` |
| `fee` (decimal £) | **IF** `visits >= 3`: `subtotal = base * 0.90` **ELSE**: `subtotal = base` | `vat_amount` |
| | `vat_amount = subtotal * 0.20` | `grand_total` |
| | `grand_total = subtotal + vat_amount` | |

## Common Drawbacks
- **Putting formulas in the Input column:** Inputs are only raw data supplied by the user or a file.
- **Skipping Abstraction:** Listing irrelevant fields (like patient eye colour on an invoice) clutters your design.
- **Vague Process steps:** Write `base = visits * fee`, not *"calculate the cost"*.
