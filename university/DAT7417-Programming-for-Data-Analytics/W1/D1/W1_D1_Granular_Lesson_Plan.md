# Week 1, Day 1 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Monday, 5:00 PM (Purely Online via Zoom)  
**Topic:** Computational Thinking, Decomposition, IPO Tables, Execution Sheets, Flowcharts & Pseudocode  
**Scaffolding Level:** High (~70% guided walkthroughs & handholding / 30% independent practice)  
**Tooling:** Draw.io (or pen/paper) — 100% code-free onboarding  
**Aligned Outcomes:** IC1, LO1 (*Formulate and justify design specifications using appropriate programming methodologies*)

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

All supporting handouts (exported as PDF for students) for Week 1, Day 1 are listed below with exact specifications of what must be written inside each file:

1. **`W1_D1_CheatSheet_IPO_and_Decomposition.md`**
   - *Purpose:* Quick reference for breaking a word problem into Inputs, Processes, and Outputs.
   - *Must Include:* 3-column IPO template table; 2 worked mini-examples (1 health, 1 business); checklist for spotting hidden/implicit inputs (e.g., fixed VAT rate `0.20`, consultation time `12` mins); *"Common Drawbacks"* box (putting outputs inside the Process column; forgetting units).
2. **`W1_D1_CheatSheet_Execution_Sheets.md`**
   - *Purpose:* Step-by-step guide to hand-tracing variable state before writing code.
   - *Must Include:* Blank 5-column trace table template (`Step`, `Action`, `Var1`, `Var2`, `Output`); worked trace showing how values overwrite previous values; rule for testing at least 1 normal case and 1 edge case (`0` or boundary); *"Common Drawbacks"* box (updating variables out of order; skipping initialization).
3. **`W1_D1_CheatSheet_Flowcharts.md`**
   - *Purpose:* Atomic reference for standard flowchart symbols and layout hygiene.
   - *Must Include:* Plain-text table of the 5 core symbols (Oval = Start/End, Parallelogram = Input/Output, Rectangle = Process, Diamond = Decision, Arrows = Flowlines); Draw.io quick-start tips; *"Common Drawbacks"* box (unlabelled Yes/No arrows on diamonds, crossing flowlines, dangling branches that never reach End, cramming two actions into one box).
4. **`W1_D1_CheatSheet_Pseudocode.md`**
   - *Purpose:* Atomic reference for writing structured, language-agnostic pseudocode.
   - *Must Include:* Standard uppercase keyword bank (`START`, `END`, `INPUT`, `SET`, `IF ... THEN ... ELSE ... ENDIF`, `OUTPUT`); indentation rules; 1-to-1 comparison table showing how a flowchart shape maps to a pseudocode line; *"Common Drawbacks"* box (writing vague English prose like "calculate discount" instead of explicit formulas; mixing in premature Python syntax).
5. **`W1_D1_Activities_Program_Design.md`**
   - *Purpose:* Consolidated student worksheet for Day 1 in-session and take-home practice.
   - *Must Include:* All 9 tiered problems (**E1–E3**, **M1–M3**, **H1–H3**) with clear input/output expectations, plus the 3 **Additional Independent Practice Bank** problems (`Self-Study 1–3`) and the 150-word LO1 design justification prompt.
6. **`W1_D1_Solutions_Program_Design.md`** *(Released at end of Day 1)*
   - *Purpose:* Self-checking answer key unlocked after students attempt the tasks.
   - *Must Include:* Completed execution sheet tables, full structured pseudocode solutions for every Easy/Medium/Hard task, expected boundary trace outputs, and a model 150-word LO1 design justification.
7. **`W1_Setup_PyCharm_Guide.md`** *(Bridge to Day 2 — Expanded with Pitfalls & Official Links)*
   - *Purpose:* Step-by-step guide to installing Python 3 and **PyCharm** before Saturday 9:00 AM.
   - *Must Include:*
     - **Python vs. Python 3 Distinction:** Explain why macOS/Linux terminals use `python3` / `pip3` while Windows uses `python` / `py`, and note how to do a manual install from `python.org` (checking *"Add Python to PATH"* on Windows) if installing outside PyCharm.
     - **PyCharm Community Edition vs. Professional (Enterprise) Edition:** Explain that Community Edition is 100% free and sufficient for Weeks 1–3, while Professional (Enterprise) adds database/Jupyter/web tools and is **free for university students** via the JetBrains Educational License (`@university` email).
     - **Project-Level Virtual Environments (`.venv`) & Common Pitfalls:**
       - Explain that PyCharm creates a separate `.venv` per project by default (a best practice, not a bug).
       - *Pitfall 1:* Installing packages (`pip install pytest`) into the global/system Python instead of the project `.venv` (show how to use PyCharm's **Python Packages** tool window or verify `(.venv)` appears in the PyCharm Terminal).
       - *Pitfall 2:* Opening a subfolder or wrong interpreter causing *"No Python interpreter configured"* errors.
       - *Pitfall 3:* Missing PATH on Windows or macOS Command Line Tools prompt.
     - **Official PyCharm Documentation & Support Links:**
       - [PyCharm Installation Guide](https://www.jetbrains.com/help/pycharm/installation-guide.html)
       - [Configuring a Virtual Environment in PyCharm](https://www.jetbrains.com/help/pycharm/creating-virtual-environment.html)
       - [JetBrains Free Educational Licenses](https://www.jetbrains.com/community/education/#students)
       - [JetBrains / PyCharm Support Portal](https://intellij-support.jetbrains.com/hc/en-us)
     - **Verification Step:** Create project `DAT7417_W1` and verify `print("Ready for Day 2")` runs cleanly.

---

## 1. Chronological Lesson Flow (Day 1)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10–15 mins | Read Module Welcome & Category B AI Policy; test Monday Zoom link | 1. Pre-Session Prep |
| **Part 1 — Block 1** | 20 mins | Orientation + Everyday Algorithmic Analogies (Tea, Water Bottle) | 2. Core Content |
| **Part 1 — Block 2** | 25 mins | IPO Tables & Execution Sheets + Open Atomic Cheat Sheets | 2. Core Content + 3. Cheat Sheet |
| **Part 1 — Block 3** | 25 mins | **Walkthrough 1A:** Clinic Waiting-Time Calculator (IPO + Execution Sheet) | 2. Core Content (Walkthrough) |
| **Break** | 15 mins | Screen break | — |
| **Part 2 — Block 4** | 25 mins | Flowcharts + Structured Pseudocode + LO1 Justification + Cheat Sheets | 2. Core Content + 3. Cheat Sheet |
| **Part 2 — Block 5** | 25 mins | **Walkthrough 1B:** BMI Check (IPO -> Flowchart Steps -> Pseudocode) | 2. Core Content (Walkthrough) |
| **Part 2 — Block 6** | 35 mins | Tiered In-Session Activities (Easy / Medium / Hard) + Live Q&A | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release Solutions + Mandatory PyCharm Setup Bridge for Saturday | 4. Solutions + 6. Bridge |

---

## 2. Part 1 — Computational Thinking, IPO & Execution Sheets

### 2.1 Orientation & Everyday Algorithmic Analogies
- **Orientation:** Zero prior coding experience required; Monday 5:00 PM / Saturday 9:00 AM (+ optional 60-min support); feeds directly into **Assessment 001 Part 1 (Design Specification, 15%, LO1)**.
- **Analogy 1 (Making Tea):** Computers cannot guess missing steps. An algorithm is finite, unambiguous, and ordered.
- **Analogy 2 (Water Bottle Problem):** Decomposing 3.2 L into 500 ml bottles (`3200 / 500 = 6.4` -> need **7** whole bottles) shows unit conversion, division, and remainder handling.

### 2.2 Walkthrough 1A: Clinic Waiting-Time Calculator
- **IPO:** Input `patients_ahead` -> Process `wait_time = patients_ahead * 12` -> Output `wait_time`.
- **Trace (`patients_ahead = 4`):** Step 1 (`4`), Step 2 (`48`), Step 3 (`"Estimated wait: 48 minutes"`).
- **Edge Case (`patients_ahead = 0`):** Motivates decision logic in Part 2.

---

## 3. Part 2 — Flowcharts, Pseudocode & LO1 Design Justification

### 3.1 Walkthrough 1B: BMI Check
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

## 4. Expanded Tiered In-Session Activities (`W1_D1_Activities_Program_Design.md`)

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

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 (Energy Bill Estimator):** Build an IPO table + pseudocode taking `kwh_used` and `unit_rate` plus a fixed £0.55 daily standing charge over 30 days.
2. **Self-Study 2 (Library Late Fine):** £0.50/day for the first 7 days overdue, £1.00/day beyond 7 days. Write pseudocode and trace `days_late = 5` and `days_late = 10`.
3. **Self-Study 3 (Spot the Bug):** Given a broken flowchart with an unlabelled decision diamond and a missing `End` node, list 3 defects and redraw it cleanly.

---

## 6. Bridge to Day 2 (Before Saturday 9:00 AM)
- Follow `W1_Setup_PyCharm_Guide.md` to install **Python 3** and **PyCharm**, create project `DAT7417_W1`, and verify `print("Ready for Day 2")` runs cleanly.
