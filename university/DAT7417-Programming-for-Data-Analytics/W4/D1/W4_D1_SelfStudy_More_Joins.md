# Self-Study Pack: More Joins
**Module:** DAT7417 | **Released:** Week 4, Day 1 | **Time:** about 40 minutes | **Tool:** DB Browser for SQLite

In class you learned one `INNER JOIN`. This pack covers the next three ideas. Work on a copy of `clinic.db` and `retail.db`.

---

## 1. LEFT JOIN: keep everyone on the left
**Analogy:** an `INNER JOIN` is the guest list matched to wristbands; only people with both appear. A `LEFT JOIN` keeps the whole guest list, and anyone without a wristband gets blank (`NULL`) wristband details.

```sql
SELECT p.name, a.appt_date
FROM patients AS p
LEFT JOIN appointments AS a ON a.patient_id = p.patient_id;
```
Patients with no appointment still appear, with `NULL` in `appt_date`.

**Find the missing:** add `WHERE a.appt_id IS NULL` to list patients who have never had an appointment.

| Join | Rows returned |
| --- | --- |
| `INNER JOIN` | Only rows with a match on both sides |
| `LEFT JOIN` | Every left row, plus matches where they exist |

---

## 2. Joining three tables
Chain joins one at a time. Each `ON` links the new table to one already in the query.
```sql
SELECT a.appt_date, p.name AS patient, c.name AS clinician, a.fee
FROM appointments AS a
INNER JOIN patients AS p ON a.patient_id = p.patient_id
INNER JOIN clinicians AS c ON a.clinician_id = c.clinician_id
ORDER BY a.appt_date DESC
LIMIT 10;
```
Tip: build it in steps. Run the first join, check the rows, then add the second.

---

## 3. Join, then group
Join first to bring the columns together, then `GROUP BY` to summarise.
```sql
SELECT c.name, COUNT(*) AS visits, SUM(a.fee) AS income
FROM appointments AS a
INNER JOIN clinicians AS c ON a.clinician_id = c.clinician_id
GROUP BY c.clinician_id, c.name
ORDER BY income DESC;
```
**Double-counting trap:** if one order has three item rows, joining orders to order_items gives three rows per order. Use `COUNT(DISTINCT o.order_id)` when you mean orders, not rows.

---

## Practice Cards
1. **J1:** List patients who have never had an appointment.
2. **J2:** List every clinician with their number of appointments, including clinicians with zero.
3. **J3:** Show the ten most recent appointments with patient name and clinician name.
4. **J4:** Show the five patients with the highest total `fee` for `'Attended'` appointments.
5. **J5 (`retail.db`):** List customers who have never placed an order.
6. **J6 (`retail.db`):** Show revenue (`qty * unit_price`) per product category, highest first.

---

## Answers
```sql
-- J1
SELECT p.name FROM patients AS p
LEFT JOIN appointments AS a ON a.patient_id = p.patient_id
WHERE a.appt_id IS NULL;

-- J2
SELECT c.name, COUNT(a.appt_id) AS visits
FROM clinicians AS c
LEFT JOIN appointments AS a ON a.clinician_id = c.clinician_id
GROUP BY c.clinician_id, c.name;

-- J3
SELECT a.appt_date, p.name AS patient, c.name AS clinician
FROM appointments AS a
INNER JOIN patients AS p ON a.patient_id = p.patient_id
INNER JOIN clinicians AS c ON a.clinician_id = c.clinician_id
ORDER BY a.appt_date DESC LIMIT 10;

-- J4
SELECT p.name, SUM(a.fee) AS total_fee
FROM appointments AS a
INNER JOIN patients AS p ON a.patient_id = p.patient_id
WHERE a.status = 'Attended'
GROUP BY p.patient_id, p.name
ORDER BY total_fee DESC LIMIT 5;

-- J5
SELECT c.name FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL;

-- J6
SELECT p.category, SUM(oi.qty * p.unit_price) AS revenue
FROM order_items AS oi
INNER JOIN products AS p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;
```

**Common drawbacks:** a `WHERE` on the right-hand table can silently turn a `LEFT JOIN` back into an inner join; joins with no `ON` multiply rows; grouping by name only when two people share a name (group by the ID too).
