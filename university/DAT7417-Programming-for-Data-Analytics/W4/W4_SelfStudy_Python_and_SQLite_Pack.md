# Self-Study Pack (Optional Extension): Python & SQLite
**Module:** DAT7417 | **Released:** Week 4, Day 1 | **Time:** about 90 minutes | **Tool:** PyCharm

This pack is optional. It shows how a Python program creates, reads, updates and deletes rows in a SQLite database and tests that code safely. It is not required for Assessment 001, but you may mention it in your Part 4 reflection.

**Setup:** create a PyCharm project, add `pytest` to `requirements.txt`, and create `db_utils.py` and `test_db_utils.py`. Python's `sqlite3` module is built in.

---

## 1. The pattern: connect, execute, commit
**Analogy:** a connection is a phone line to the database. You dial, say what you want, confirm changes with `commit`, and hang up.

```python
import sqlite3

def connect(path=':memory:'):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn

def create_table(conn):
    conn.execute('''CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        unit_price REAL NOT NULL CHECK (unit_price >= 0))''')
    conn.commit()
```
`:memory:` creates a temporary database that vanishes when the connection closes. It is ideal for tests.

---

## 2. CRUD with parameters
Always put values in `?` placeholders. Never build SQL by pasting values into a string.
```python
def add_product(conn, name, category, unit_price):
    cur = conn.execute(
        'INSERT INTO products (name, category, unit_price) VALUES (?, ?, ?)',
        (name, category, unit_price))
    conn.commit()
    return cur.lastrowid

def get_product(conn, product_id):
    return conn.execute(
        'SELECT * FROM products WHERE product_id = ?', (product_id,)).fetchone()

def update_price(conn, product_id, new_price):
    cur = conn.execute(
        'UPDATE products SET unit_price = ? WHERE product_id = ?', (new_price, product_id))
    conn.commit()
    return cur.rowcount

def delete_product(conn, product_id):
    cur = conn.execute('DELETE FROM products WHERE product_id = ?', (product_id,))
    conn.commit()
    return cur.rowcount
```
A single parameter still needs a tuple: `(product_id,)`. `rowcount` tells you how many rows changed, so `0` means the ID did not exist.

---

## 3. Why not f-strings? (SQL injection in two lines)
```python
unsafe = f"SELECT * FROM products WHERE category = '{category}'"
safe = 'SELECT * FROM products WHERE category = ?'   # pass (category,) separately
```
If `category` is `x' OR '1'='1`, the unsafe query becomes true for every row and returns the whole table. With `?`, the text is treated purely as a value, so it matches nothing.

---

## 4. Test with an in-memory database
```python
import pytest
from db_utils import connect, create_table, add_product, get_product, update_price, delete_product

@pytest.fixture
def conn():
    c = connect(':memory:')
    create_table(c)
    yield c
    c.close()

def test_add_and_get(conn):
    pid = add_product(conn, 'Pen', 'Stationery', 1.20)
    assert get_product(conn, pid)['name'] == 'Pen'

def test_update_missing_id_returns_zero(conn):
    assert update_price(conn, 999, 5.0) == 0

def test_delete_removes_row(conn):
    pid = add_product(conn, 'Pen', 'Stationery', 1.20)
    assert delete_product(conn, pid) == 1
    assert get_product(conn, pid) is None
```
Run them with the green Play button in PyCharm. Each test gets a fresh empty database, so your real `.db` file is never touched.

---

## Practice Tasks
1. **Easy:** write `count_products(conn)` and a test for it.
2. **Easy:** write `list_by_category(conn, category)` using `?` and test it with two categories.
3. **Medium:** write `load_products_from_csv(conn, csv_path)` that skips bad rows and returns `(loaded, skipped)`.
4. **Medium:** add a test that tries to insert a negative price and expects `sqlite3.IntegrityError` (use `pytest.raises`).
5. **Hard:** make `load_products_from_csv` safe to run twice (hint: `INSERT OR REPLACE`, or a `UNIQUE` column).
6. **Hard:** build a small menu loop that calls your functions, with tests for each function.

**Common drawbacks:** f-strings in SQL; forgetting `commit`; leaving connections open (a `with sqlite3.connect(...)` block commits but does not close); testing against the real database file; wrong relative path when running from a different folder.
