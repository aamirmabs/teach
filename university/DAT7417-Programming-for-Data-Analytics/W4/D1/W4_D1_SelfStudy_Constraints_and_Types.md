# Self-Study Pack: Constraints & Data Types in SQLite
**Module:** DAT7417 | **Released:** Week 4, Day 1 | **Time:** about 40 minutes | **Tool:** DB Browser for SQLite

Rules in a table protect you from bad data. You will create a small table, break each rule on purpose, and read the error message. Do this in a new, empty database so you never touch the course files.

---

## 1. Creating a table
**Analogy:** a table definition is a paper form. Each column is a box. Constraints are the instructions printed beside the boxes (required, one per person, must be 0 or more).

```sql
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    name       TEXT NOT NULL UNIQUE,
    category   TEXT NOT NULL,
    unit_price REAL NOT NULL CHECK (unit_price >= 0)
);
```

| Constraint | What it enforces |
| --- | --- |
| `PRIMARY KEY` | Each row is identified by a unique value |
| `NOT NULL` | The box cannot be left empty |
| `UNIQUE` | No two rows share this value |
| `CHECK (...)` | The value must pass a test |
| `FOREIGN KEY` | The value must exist in another table |

---

## 2. Data types
SQLite uses flexible typing. The common type names are `INTEGER`, `REAL`, `TEXT` and `BLOB` (raw bytes). A column's type is a preference, not a strict rule, so a text value may be accepted by a number column. Check the types after any CSV import, and use `typeof(column)` to inspect a value.
```sql
SELECT name, unit_price, typeof(unit_price) FROM products;
```
Dates are usually stored as text in `YYYY-MM-DD` form, which sorts correctly.

---

## 3. Foreign keys
```sql
CREATE TABLE orders (
    order_id   INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL,
    qty        INTEGER NOT NULL CHECK (qty > 0),
    FOREIGN KEY (product_id) REFERENCES products (product_id)
);
```
SQLite only enforces foreign keys when they are switched on. Run this on each connection or session, and check it with `PRAGMA foreign_keys;` (1 means on):
```sql
PRAGMA foreign_keys = ON;
```

---

## 4. Break the rules (try each one)
```sql
INSERT INTO products (name, category, unit_price) VALUES ('Pen', 'Stationery', 1.20);
INSERT INTO products (name, category, unit_price) VALUES ('Pen', 'Stationery', 1.50);   -- UNIQUE
INSERT INTO products (name, category, unit_price) VALUES (NULL, 'Stationery', 1.00);    -- NOT NULL
INSERT INTO products (name, category, unit_price) VALUES ('Ink', 'Stationery', -2);     -- CHECK
INSERT INTO orders (product_id, qty) VALUES (999, 1);                                   -- FOREIGN KEY
```
Expected messages are close to: `UNIQUE constraint failed`, `NOT NULL constraint failed`, `CHECK constraint failed`, and `FOREIGN KEY constraint failed`. If the last one does not appear, foreign keys are not switched on.

---

## Self-Check Questions
1. Why is a name a poor primary key? (Names repeat and change.)
2. Which constraint stops a negative price?
3. What does `PRAGMA foreign_keys = ON;` change?
4. Why might a column of numbers imported from a CSV report `typeof` as `text`?

## Practice Tasks
1. Create a `clinicians` table with `clinician_id`, `name` (required) and `specialty` (required). Insert three rows.
2. Create an `appointments` table with a foreign key to `clinicians` and a `CHECK (fee >= 0)`. Insert a valid row, then break each rule.
3. Import a CSV (Week 4 Day 1), then rebuild its table with proper types and constraints and copy the rows across using `INSERT INTO new_table SELECT ... FROM old_table;`.

**Common drawbacks:** forgetting the foreign key pragma, so bad links are silently accepted; assuming the declared type is enforced; making a column `UNIQUE` that legitimately repeats.
