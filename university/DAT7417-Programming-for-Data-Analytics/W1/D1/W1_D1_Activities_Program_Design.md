# Week 1, Day 1 - Activities: Program Design Toolkit
**Module:** DAT7417 | **Monday, 7 December 2026** | **Tools:** Pen & paper, Draw.io (`app.diagrams.net`), or FlowRun

Follow the 4-step workflow (**IPO Table -> Execution Sheet -> Flowchart -> Pseudocode**) where requested. Start with **Easy**, then progress to **Medium** and **Hard**. Solutions are provided in the accompanying Solutions PDF.

---

## Easy Tier (Straight-Line Logic & Single Branch)

### E1 - Currency Converter (IPO + Pseudocode)
Design an algorithm that takes an amount in GBP (`amount_gbp`) and converts it to EUR using a fixed rate of `1.17`.
- **Deliverables:** IPO table + structured pseudocode.
- **Test case:** `amount_gbp = 100` -> `amount_eur = 117.00`.

### E2 - Simple Age Verification (Flowchart)
Design a flowchart that reads a user's `age` and outputs `"Access Granted"` if `age >= 18`, otherwise `"Access Denied"`.
- **Deliverable:** Clean flowchart with labelled `Yes` and `No` arrows.

### E3 - Weekly Study Hours Total (IPO + Execution Sheet)
Design an algorithm that takes `live_hours` and `self_study_hours` for a week, computes `total_hours`, and outputs whether the student met the `40`-hour weekly target (`"On Track"` or `"Below Target"`).
- **Deliverables:** IPO table + Execution Sheet for `live_hours = 9, self_study_hours = 32`.

---

## Medium Tier (Multi-Step Calculations & Branching)

### M1 - Clinic Discount & VAT (Flowchart + Execution Sheet)
Using our Day 1 Clinic Invoice rule (10% discount if `visits >= 3`, then 20% VAT):
- **Deliverables:** Complete flowchart + Execution Sheet for `visits = 2, fee = 60.00` (no discount branch).

### M2 - Student Grade Classifier (IPO + Pseudocode)
Design an algorithm that reads a `score` (0-100) and outputs:
- `"Distinction"` if `score >= 70`
- `"Pass"` if `score >= 50` and `score < 70`
- `"Fail"` if `score < 50`
- **Deliverables:** IPO table + indented `IF / ELSE IF / ELSE` pseudocode.

### M3 - Water Bottle Packer (Full 4-Step Pack)
Produce the complete 4-step design pack (**IPO + Execution Sheet + Flowchart + Pseudocode**) for packing `total_ml` into `500 ml` bottles.
- **Test cases to trace:** `total_ml = 3200` and `total_ml = 450`.

---

## Hard Tier (Multi-Branch Logic & LO1 Justification)

### H1 - Hospital Triage Priority Router (Flowchart + Pseudocode)
A clinic triages patients using `heart_rate` and `temperature_c`:
- If `heart_rate > 120` OR `temperature_c >= 39.5` -> `"Priority 1: Immediate"`
- Else if `heart_rate > 100` OR `temperature_c >= 38.0` -> `"Priority 2: Urgent"`
- Else -> `"Priority 3: Standard"`
- **Deliverables:** Flowchart + structured pseudocode + Execution Sheet for `heart_rate = 105, temperature_c = 37.2`.

### H2 - Multi-Tier Electricity Bill Calculator (IPO + Pseudocode)
An energy supplier charges `£0.25` per unit for the first `100` units, and `£0.35` per unit for every unit above `100`, plus a fixed `£15.00` standing charge.
- **Deliverables:** IPO table + pseudocode + Execution Sheet for `units = 140`.

### H3 - LO1 Design Justification Draft (250 Words)
Pick **H1** or **H2** and write a 250-word justification covering: (1) chosen inputs & abstraction, (2) why you structured the `IF / ELSE` branches in that order, and (3) two edge cases (e.g. negative units or `0`).

---

## Independent Practice Bank (Before Saturday, 12 Dec 2026)
1. **Self-Study 1 - BMI Pseudocode:** Write the complete pseudocode for our Day 1 BMI Check (`weight_kg`, `height_m`, `bmi >= 25`).
2. **Self-Study 2 - Delivery Fee Rule:** Free delivery if `order_total >= 50`, otherwise `£4.99`. Write the IPO table and pseudocode.
3. **Self-Study 3 - Spot the Bug:** A student wrote `IF score >= 50 THEN OUTPUT "Pass" ELSE IF score >= 70 THEN OUTPUT "Distinction"`. Explain why `"Distinction"` will **never** be printed!
4. **Self-Study 4 - PyCharm Setup:** Complete the **PyCharm Setup Guide** PDF before Saturday's live session.
