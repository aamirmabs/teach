# Week 1, Day 1 - Solutions: Program Design Toolkit
**Module:** DAT7417 | *For self-checking after attempting the activities*

---

## Easy Tier

### E1 - Currency Converter
- **IPO:** Input: `amount_gbp` | Process: `amount_eur = amount_gbp * 1.17` | Output: `amount_eur`
- **Pseudocode:**
```text
START
    INPUT amount_gbp
    SET amount_eur = amount_gbp * 1.17
    OUTPUT amount_eur
END
```

### E2 - Simple Age Verification (Flowchart Steps)
1. **Oval:** `START`
2. **Parallelogram:** `INPUT age`
3. **Diamond:** `age >= 18?`
   - **Yes ->** Parallelogram: `OUTPUT "Access Granted"`
   - **No ->** Parallelogram: `OUTPUT "Access Denied"`
4. Both arrows reconnect -> **Oval:** `END`

### E3 - Weekly Study Hours (`live_hours = 9`, `self_study_hours = 32`)
- **IPO:** Inputs: `live_hours`, `self_study_hours` | Process: `total_hours = live_hours + self_study_hours`; `IF total_hours >= 40 THEN "On Track" ELSE "Below Target"` | Output: `total_hours`, `status`
- **Execution Sheet:** Step 1: `total_hours = 9 + 32 = 41` -> Step 2: `41 >= 40` is **True** -> Output: `41`, `"On Track"`.

---

## Medium Tier

### M1 - Clinic Invoice Trace (`visits = 2`, `fee = 60.00`)
| Step | Action | `base` | `subtotal` | `vat_amount` | `grand_total` |
| --- | --- | --- | --- | --- | --- |
| 1 | `base = 2 * 60.00` | `120.00` | - | - | - |
| 2 | `visits >= 3` is **False** -> `subtotal = base` | `120.00` | `120.00` | - | - |
| 3 | `vat_amount = 120.00 * 0.20` | `120.00` | `120.00` | `24.00` | - |
| 4 | `grand_total = 120.00 + 24.00` | `120.00` | `120.00` | `24.00` | **`144.00`** |

### M2 - Student Grade Classifier
```text
START
    INPUT score
    IF score >= 70 THEN
        SET grade = "Distinction"
    ELSE IF score >= 50 THEN
        SET grade = "Pass"
    ELSE
        SET grade = "Fail"
    ENDIF
    OUTPUT grade
END
```

### M3 - Water Bottle Packer Trace
- `total_ml = 3200` -> `full_bottles = 6`, `remainder_ml = 200`
- `total_ml = 450` -> `full_bottles = 0`, `remainder_ml = 450`

---

## Hard Tier

### H1 - Hospital Triage Priority Router
```text
START
    INPUT heart_rate, temperature_c
    IF heart_rate > 120 OR temperature_c >= 39.5 THEN
        SET priority = "Priority 1: Immediate"
    ELSE IF heart_rate > 100 OR temperature_c >= 38.0 THEN
        SET priority = "Priority 2: Urgent"
    ELSE
        SET priority = "Priority 3: Standard"
    ENDIF
    OUTPUT priority
END
```
- **Trace (`heart_rate = 105`, `temperature_c = 37.2`):** Condition 1 is **False** -> Condition 2 is **True** (`105 > 100`) -> Output: `"Priority 2: Urgent"`.

### H2 - Multi-Tier Electricity Bill (`units = 140`)
```text
START
    INPUT units
    IF units <= 100 THEN
        SET usage_cost = units * 0.25
    ELSE
        SET usage_cost = (100 * 0.25) + ((units - 100) * 0.35)
    ENDIF
    SET total_bill = usage_cost + 15.00
    OUTPUT total_bill
END
```
- **Trace (`units = 140`):** `usage_cost = 25.00 + (40 * 0.35) = 39.00` -> `total_bill = 39.00 + 15.00 = £54.00`.

### H3 - LO1 Justification Checklist
Strong 250-word answers clearly state: (1) why only `units` (or `heart_rate` & `temperature_c`) were kept via abstraction, (2) why the highest-priority/threshold branch is checked first, and (3) how negative inputs or `0` should be validated before calculation.

---

## Independent Practice Solutions
1. **BMI:** `INPUT weight_kg, height_m` -> `SET bmi = weight_kg / (height_m * height_m)` -> `IF bmi >= 25 THEN OUTPUT "Elevated BMI" ELSE OUTPUT "Normal / Below 25"`.
2. **Delivery Fee:** `IF order_total >= 50 THEN SET fee = 0 ELSE SET fee = 4.99` -> `SET final_total = order_total + fee`.
3. **Spot the Bug:** Because `score >= 50` is checked **first**, a score of `85` matches `>= 50` and prints `"Pass"`, never reaching `score >= 70`. Always check the strictest threshold (`>= 70`) first!
