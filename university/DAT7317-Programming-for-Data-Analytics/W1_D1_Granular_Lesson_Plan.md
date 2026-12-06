# Week 1, Day 1 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Monday, 5:00 PM (Purely Online via Zoom)  
**Topic:** Computational Thinking, Decomposition, IPO Tables, Execution Sheets, Flowcharts & Pseudocode  
**Scaffolding Level:** High (~70% guided walkthroughs & handholding / 30% independent practice)  
**Aligned Outcomes:** IC1, LO1

---

## PART 1: COMPUTATIONAL THINKING, IPO & EXECUTION SHEETS

### 1.1 Orientation & Everyday Algorithmic Analogies
- **Orientation:** Zero prior coding experience required; Monday 5:00 PM / Saturday 9:00 AM (+ optional 60-min support); feeds directly into **Assessment 001 Part 1 (Design Specification, 15%, LO1)**.
- **Analogy 1 (Making Tea):** Computers cannot guess missing steps. An algorithm is finite, unambiguous, and ordered.
- **Analogy 2 (Water Bottle Problem):** Decomposing 3.2 L into 500 ml bottles (`3200 / 500 = 6.4` -> need **7** whole bottles) shows unit conversion, division, and remainder handling.

### 1.2 IPO Tables & Execution Sheets
- **IPO Table (`W1_D1_CheatSheet_IPO_and_Decomposition.md`):** Columns for **Input**, **Process**, **Output**. *Drawback:* Forgetting implicit constants (e.g., VAT rate `0.20`).
- **Execution Sheets (`W1_D1_CheatSheet_Execution_Sheets.md`):** Step-by-step memory trace table. Always test one **normal** case and one **edge** case (`0` or boundary).

### 1.3 Walkthrough 1A: Clinic Waiting-Time Calculator
- **IPO:** Input `patients_ahead` -> Process `wait_time = patients_ahead * 12` -> Output `wait_time`.
- **Trace (`patients_ahead = 4`):** Step 1 (`4`), Step 2 (`48`), Step 3 (`"Estimated wait: 48 minutes"`).
- **Edge Case (`patients_ahead = 0`):** Motivates decision logic in Part 2.

---

## PART 2: FLOWCHARTS, PSEUDOCODE & LO1 DESIGN JUSTIFICATION

### 2.1 Flowcharts & Structured Pseudocode
- **Flowcharts (`W1_D1_CheatSheet_Flowcharts.md`):** Oval (Start/End), Parallelogram (Input/Output), Rectangle (Process), Diamond (Decision), Arrows. *Drawbacks:* Unlabelled Yes/No branches, dangling paths.
- **Pseudocode (`W1_D1_CheatSheet_Pseudocode.md`):** `START`, `INPUT`, `SET`, `IF ... THEN ... ELSE ... ENDIF`, `OUTPUT`, `END`. *Drawbacks:* Vague English or premature Python syntax.
- **LO1 Justification:** Flowcharts clarify branching for non-technical stakeholders; pseudocode maps 1-to-1 into Python code.

### 2.2 Walkthrough 1B: BMI Check
```text
START
    INPUT weight_kg
    INPUT height_m
    SET bmi = weight_kg / (height_m * height_m)
    IF bmi >= 25 THEN
        OUTPUT "Elevated BMI"
    ELSE
        OUTPUT "Normal/Below 25"
    ENDIF
END
```

---

## EXPANDED TIERED IN-SESSION ACTIVITIES (`W1_D1_Activities_Program_Design.md`)

### Easy Tier (Foundational Tracing & Linear Flow)
1. **E1 — Retail VAT Execution Sheet:** Hand-trace `price = 25`, `qty = 3` through `subtotal = price * qty`, `vat = subtotal * 0.20`, `total = subtotal + vat`.
2. **E2 — Kilometres to Miles Flowchart:** Draw a linear flowchart converting `km` to `miles = km * 0.621371`.
3. **E3 — Student Attendance Percentage IPO:** Create an IPO table and pseudocode to compute attendance % from `sessions_attended` and `total_sessions`.

### Medium Tier (Single-Branch Decisions Across Domains)
1. **M1 — Blood Pressure Alert (Health):** If `systolic_bp >= 140`, output `"High BP — Refer to Doctor"`, else `"Routine Monitoring"`. Produce IPO + Flowchart + Pseudocode.
2. **M2 — Pass/Fail Exam Checker (Education):** Read a student's `score` (0–100). If `score >= 50`, output `"Pass"`, else output `"Fail — Resit Required"`.
3. **M3 — Pharmacy Low-Stock Alert (Business):** Read `current_stock` and `reorder_level`. If `current_stock <= reorder_level`, output `"Reorder Required"`, else `"Stock Sufficient"`.

### Hard Tier (Multi-Branch Workflows + LO1 Design Justification)
1. **H1 — Online Retail Billing & Delivery:** If `order_total > 100`, apply 10% discount; else if `order_total < 50`, add £5 delivery; else free delivery. Write pseudocode, draw flowchart, trace `£120`, `£75`, `£30`, and write a **150-word LO1 design justification**.
2. **H2 — Clinic Triage Priority:** Given `temperature_c` and `pain_score` (1–10), flag `"Urgent"` if `temperature_c >= 39.0` OR `pain_score >= 8`, `"Standard"` if `temperature_c >= 37.5`, else `"Low Priority"`. Produce flowchart + pseudocode + 3 boundary test traces.
3. **H3 — Fraud Risk Flagging:** Flag a transaction as `"Review"` if `amount > 1000` AND `is_international == True`, else `"Approved"`. Justify why pseudocode or a flowchart is clearer for compliance officers.

---

## ADDITIONAL INDEPENDENT PRACTICE BANK (TAKE-HOME)
1. **Self-Study 1 (Energy Bill Estimator):** Build an IPO table + pseudocode taking `kwh_used` and `unit_rate` plus a fixed £0.55 daily standing charge over 30 days.
2. **Self-Study 2 (Library Late Fine):** £0.50/day for the first 7 days overdue, £1.00/day beyond 7 days. Write pseudocode and trace `days_late = 5` and `days_late = 10`.
3. **Self-Study 3 (Spot the Bug):** Given a broken flowchart with an unlabelled decision diamond and a missing `End` node, list 3 defects and redraw it cleanly.

---

## BRIDGE TO DAY 2 (BEFORE SATURDAY 9:00 AM)
- Install **Python 3** and **PyCharm** using `W1_Setup_PyCharm_Guide.md`, create project `DAT7417_W1`, and verify `print("Ready for Day 2")` runs cleanly.
