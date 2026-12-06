---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Nested Loops & Loop Applications"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# COM4402 – Loop Applications

## Nested Loops, Patterns & Grids

---

<!-- _class: ugm-funky -->

## Session Goals

By the end of this session, you should be able to:

- Explain what a **nested loop** is
- Trace nested `for` loops **step by step**
- Use nested loops to build:
  - **Text patterns** (triangles, pyramids, checkerboards)
  - **Multiplication grids** and coordinate grids
- Connect these patterns to **real-world tasks**

---

## Quick Recap – Single `for` Loops

We have seen:

```python
for i in range(1, 6):
    print(i)
```

and:

```python
names = ["Aisha", "Bilal", "Chen"]
for name in names:
    print("Hello", name)
```

Key ideas:

- A `for` loop repeats code for **each value** in a sequence
- We can use `range()`, lists, strings, etc.

---

## New Idea – Nested Loops

A **nested loop** is:

> A loop **inside** another loop.

Analogy:

- Outer loop = **rows** in a grid
- Inner loop = **columns** in each row

For each row, we run through **all columns**.

---

## Example 1 – Simple Grid

```python
for row in range(3):         # outer loop
    for col in range(4):     # inner loop
        print("*", end="")
    print()
```

Sample output:

```text
****
****
****
```

- 3 rows
- 4 columns per row
  → total of **12 stars**

---

<!-- _class: ugm-invert -->

## Tracing Example 1

Trace with a table (pseudo-code):

- `row = 0`

  - `col = 0` → print `*`
  - `col = 1` → print `*`
  - `col = 2` → print `*`
  - `col = 3` → print `*`
  - `print()` → move to next line

- `row = 1` → repeat inner loop
- `row = 2` → repeat inner loop

Outer loop controls **how many rows**;
inner loop builds **one row** at a time.

---

## Example 2 – Right-Angled Triangle of Stars

Goal:

```text
*
**
***
****
*****
```

Code:

```python
rows = 5

for i in range(1, rows + 1):
    for j in range(i):
        print("*", end="")
    print()
```

---

<!-- _class: ugm-funky -->

## Tracing Example 2 (First 3 Rows)

`rows = 5`

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

- When `i = 1`:

  - `range(i)` → `range(1)` → `0`
  - Inner loop runs once → prints `*`
  - `print()` → newline
    Output: `*`

- When `i = 2`:

  - `range(2)` → `0, 1`
  - Inner prints `**`
  - Newline

</div>

<!-- column 2 -->
<div>

Output so far:

```text
*
**
```

- When `i = 3`:
  - `range(3)` → `0, 1, 2`
  - Inner prints `***`

</div>

</div>

---

## Activity 1 – Number Triangle (Row Number)

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Desired output:

```text
1
22
333
4444
55555
```

</div>

<!-- column 2 -->
<div>

Hints:

- Outer loop: controls **row number** `i` from 1 to 5
- Inner loop: prints `i` exactly `i` times

Skeleton:

```python
rows = 5

for i in range(1, rows + 1):
    for j in range(i):
        # print i without newline
    # print newline
```

</div>

</div>

---

## Example 3 – Multiplication Grid (5×5)

Goal:

```text
 1  2  3  4  5
 2  4  6  8 10
 3  6  9 12 15
 4  8 12 16 20
 5 10 15 20 25
```

Code:

```python
size = 5

for row in range(1, size + 1):
    line = ""
    for col in range(1, size + 1):
        line += f"{row * col:3}"
    print(line)
```

---

<!-- _class: ugm-invert -->

## Tracing Example 3 (Row 1)

`row = 1`:

- Start: `line = ""`
- `col = 1` → `row * col = 1` → line becomes `"  1"`
- `col = 2` → `2` → line becomes `"  1  2"`
- `col = 3` → `3` → line becomes `"  1  2  3"`
- `col = 4` → `"  1  2  3  4"`
- `col = 5` → `"  1  2  3  4  5"`

Then `print(line)` → prints first row.

Outer loop repeats this for `row = 2, 3, 4, 5`.

---

## Activity 2 – Coordinate Grid

Goal (3 rows, 4 columns):

```text
(0,0) (0,1) (0,2) (0,3)
(1,0) (1,1) (1,2) (1,3)
(2,0) (2,1) (2,2) (2,3)
```

Skeleton:

```python
rows = 3
cols = 4

for r in range(rows):
    line = ""
    for c in range(cols):
        line += f"({r},{c}) "
    print(line.strip())
```

Trace the first row: `r = 0`, `c = 0, 1, 2, 3`.

---

## Example 4 – Hollow Square of Stars

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Goal:

```text
*****
*   *
*   *
*   *
*****
```

We want:

- All stars on **border**
- Spaces inside

</div>

<!-- column 2 -->
<div>

Code:

```python
size = 5

for r in range(size):
    line = ""
    for c in range(size):
        if r == 0 or r == size - 1 or c == 0 or c == size - 1:
            line += "*"
        else:
            line += " "
    print(line)
```

</div>

</div>

---

<!-- _class: ugm-funky -->

## Tracing Example 4 (Middle Row)

Consider `size = 5`, `r = 2`:

- `c = 0`:
  - `c == 0` → border → `*`
- `c = 1`:
  - not first/last row, not first/last col → `" "`
- `c = 2`:
  - `" "`
- `c = 3`:
  - `" "`
- `c = 4`:
  - `c == size - 1` → border → `*`

Row 2 prints: `*   *`

---

## Example 5 – Centered Pyramid of Stars

Goal (4 rows):

```text
   *
  ***
 *****
*******
```

Code:

```python
rows = 4

for i in range(1, rows + 1):
    spaces = rows - i        # leading spaces
    stars = 2 * i - 1        # odd number of stars
    print(" " * spaces + "*" * stars)
```

---

<!-- _class: ugm-invert -->

## Tracing Example 5 (Row 1 & 2)

Row 1: `i = 1`

- `spaces = 4 - 1 = 3`
- `stars = 2 * 1 - 1 = 1`
- Print `"   " + "*"`

Row 2: `i = 2`

- `spaces = 4 - 2 = 2`
- `stars = 2 * 2 - 1 = 3`
- Print `"  " + "***"`

---

## Activity 3 – Checkerboard Pattern

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Goal (8×8):

```text
#.#.#.#.
.#.#.#.#
#.#.#.#.
.#.#.#.#
#.#.#.#.
.#.#.#.#
#.#.#.#.
.#.#.#.#
```

Hint:

- Use nested loops: `for r in range(8):` and `for c in range(8):`
- When `r + c` is even → `#`
- When `r + c` is odd → `.`

</div>

<!-- column 2 -->
<div>

Skeleton:

```python
size = 8

for r in range(size):
    line = ""
    for c in range(size):
        if (r + c) % 2 == 0:
            line += "#"
        else:
            line += "."
    print(line)
```

</div>

</div>

---

## Example 6 – Increasing Number Triangle

Goal (4 rows):

```text
1
23
456
78910
```

Code:

```python
rows = 4
current = 1

for i in range(1, rows + 1):
    line = ""
    for _ in range(i):
        line += str(current)
        current += 1
    print(line)
```

---

<!-- _class: ugm-invert -->

## Tracing Example 6 (Row 1 & 2)

Start: `current = 1`

Row 1: `i = 1`

- inner loop runs once:
  - `line = "" + "1"` → `"1"`
  - `current = 2`
- print `"1"`

Row 2: `i = 2`

- first inner iteration:
  - `line = "" + "2"` → `"2"`
  - `current = 3`
- second inner iteration:
  - `line = "2" + "3"` → `"23"`
  - `current = 4`
- print `"23"`

---

## Activity 4 – Times Table Block (2–4, ×1–5)

Goal:

```text
2 x 1 = 2   3 x 1 = 3   4 x 1 = 4
2 x 2 = 4   3 x 2 = 6   4 x 2 = 8
2 x 3 = 6   3 x 3 = 9   4 x 3 =12
2 x 4 = 8   3 x 4 =12   4 x 4 =16
2 x 5 =10   3 x 5 =15   4 x 5 =20
```

Skeleton:

```python
for mul in range(1, 6):
    line = ""
    for table in range(2, 5):
        result = table * mul
        line += f"{table} x {mul} = {result:<2}   "
    print(line.rstrip())
```

---

## Example 7 – Pascal-like Triangle (5 Rows)

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Goal:

```text
1
1 1
1 2 1
1 3 3 1
1 4 6 4 1
```

</div>

<!-- column 2 -->
<div>

Code:

```python
rows = 5
current_row = [1]

for _ in range(rows):
    print(" ".join(str(x) for x in current_row))
    next_row = [1]
    for i in range(len(current_row) - 1):
        next_row.append(current_row[i] + current_row[i + 1])
    next_row.append(1)
    current_row = next_row
```

</div>

</div>

---

<!-- _class: ugm-funky -->

## Tracing Example 7 (First 3 Rows)

Start: `current_row = [1]`

1. Print: `1`
   Build `next_row`:

   - `len(current_row) - 1` → `0` → no middle elements
   - `next_row = [1] + [1]` → `[1, 1]`
   - `current_row = [1, 1]`

2. Print: `1 1`
   Build `next_row`:

   - `i = 0`: `1 + 1 = 2` → `[1, 2]`
   - Append `1` → `[1, 2, 1]`
   - `current_row = [1, 2, 1]`

3. Print: `1 2 1`
   Build `next_row` similarly → `[1, 3, 3, 1]`

---

## Real-World Connections

Nested loops are used for:

- **2D grids**:
  - Games (chess boards, minesweeper, maps)
  - Images (pixels in rows and columns)
- **Tables and reports**:
  - Timetables
  - Multiplication tables
  - Heatmaps
- **Simulations**:
  - Running combinations of parameters
  - Checking all pairs in a list

---

<!-- _class: ugm-invert -->

## Summary – Today’s Concepts

You have learned to:

- Understand and trace **nested loops**:
  - Outer loop → rows
  - Inner loop → columns / repeated elements
- Build **patterns**:
  - triangles, pyramids, hollow squares, checkerboards
- Build **grids**:
  - multiplication tables
  - coordinate grids
  - Pascal-like triangle
- Link patterns to **real-world 2D structures**

---

## Reflection Task

In your notes:

> Choose one pattern or grid from today and
>
> 1. Draw the output by hand
> 2. Write the nested loops that generate it
> 3. Trace the first **two rows** line by line

Be ready to explain:

- What the **outer loop** controls
- What the **inner loop** controls
