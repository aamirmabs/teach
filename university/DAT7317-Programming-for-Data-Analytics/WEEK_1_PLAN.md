# Week 1 Detailed Teaching & Activity Plan — DAT7417 (FDL)

**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Week Focus:** Program Design (Computational Thinking, Flowcharts, Pseudocode) & Python Setup in PyCharm  
**Scaffolding Level:** High (~70% guided walkthroughs & handholding / 30% independent practice)  
**Tooling:** Draw.io (or pen/paper) on Day 1; **PyCharm** (exclusively) on Day 2.  
**Design Principle:** Supporting cheat sheets and "common drawbacks" guides are kept **atomic and topic-specific** (placed directly alongside the concept being taught), rather than bundled into one large file.

---

## Day 1 — Monday, 5:00 PM: Computational Thinking & Program Design
*[Note: All sessions for DAT7417 are delivered purely online.]*

### 1. Pre-Session Preparation (10–15 mins before Zoom)
- Read the **Module Welcome** and **Category B Generative AI Policy** on Moodle.
- Test your Monday Zoom link, microphone, and screen-sharing permissions.
- No coding or software installation is required for Day 1.

### 2. Learning Outcomes
By the end of Day 1, you will be able to:
1. Explain the role of programming and computational thinking in data analytics workflows.
2. Decompose real-world analytical problems into clear, sequential steps using execution sheets.
3. Design structured solutions using standard flowcharts and language-agnostic pseudocode.
4. Formulate and justify a chosen design methodology for a computational problem (LO1).

---

### 3. Part 1 — Computational Thinking, IPO & Execution Sheets

#### Taught Content & Expansion
1. **Orientation (10 mins):** How the 5-week FDL block works, Monday/Saturday rhythm, optional 60-minute Saturday support, and how Week 1 feeds into **Part 1 of Assessment 001 (Design Specification, 15%)**.
2. **Everyday Algorithmic Analogies:** Breaking down *making a cup of tea* and the *water bottle problem* to show that computers require unambiguous, ordered instructions.
3. **Input–Process–Output (IPO) Thinking:** Identifying what data enters a system, what transformation occurs, and what result is produced.
4. **Execution Sheets (Hand-Tracing):** Tracking how variable values change line-by-line before ever touching a keyboard.

#### Atomic Topic Cheat Sheets (Placed Inline With Topic)
- `W1_D1_CheatSheet_IPO_and_Decomposition.md` — IPO table template + common mistake: skipping edge-case inputs.
- `W1_D1_CheatSheet_Execution_Sheets.md` — How to build and trace a step-by-step variable state table.

#### Step-by-Step Follow-Along Walkthrough (Part 1)
**Walkthrough 1A: Tracing a Simple Clinic Waiting-Time Calculator**
1. Read the problem statement aloud: *"Given the number of patients ahead and average consultation time (12 mins), calculate estimated wait time."*
2. Fill in the **IPO Table** together: Inputs (`patients_ahead`, `mins_per_patient`), Process (`wait_time = patients_ahead * mins_per_patient`), Output (`wait_time`).
3. Create a 4-column **Execution Sheet** (`Step`, `patients_ahead`, `wait_time`, `Output`).
4. Hand-trace with `patients_ahead = 4`, then test an edge case (`patients_ahead = 0`) to see how the trace behaves.

---

### 4. Part 2 — Flowcharts, Pseudocode & Design Justification

#### Taught Content & Expansion
1. **Flowchart Symbols:** Terminator (Start/End), Process (Rectangle), Input/Output (Parallelogram), Decision (Diamond), and Flow Arrows.
2. **Structured Pseudocode:** Writing readable, language-agnostic steps (`INPUT`, `SET`, `IF ... THEN ... ELSE`, `OUTPUT`).
3. **Justifying Your Design (LO1):** When a flowchart is clearer (visualising branching/business workflows) vs. when pseudocode is stronger (preparing directly for Python syntax).

#### Atomic Topic Cheat Sheets (Placed Inline With Topic)
- `W1_D1_CheatSheet_Flowcharts.md` — Standard symbols + common drawbacks (crossing arrows, unlabelled Yes/No branches).
- `W1_D1_CheatSheet_Pseudocode.md` — Keywords, indentation rules + common drawbacks (writing vague English or premature Python syntax).

#### Step-by-Step Follow-Along Walkthrough (Part 2)
**Walkthrough 1B: From Problem Statement to Flowchart & Pseudocode (BMI Check)**
1. Start from the IPO table for a BMI calculator (`weight_kg`, `height_m` -> `bmi = weight / (height * height)`).
2. Draw the **Start** oval and **Input** parallelogram together in Draw.io.
3. Add the **Process** rectangle for the formula, then a **Decision** diamond (`bmi >= 25?`) with labelled `Yes` and `No` arrows.
4. Add **Output** parallelograms and **End** oval.
5. Translate each shape line-by-line into **Pseudocode** side-by-side so students see the 1-to-1 mapping.

---

### 5. Tiered In-Session Activities (Day 1)
- **Activity Sheet:** `W1_D1_Activities_Program_Design.md`
  - **Easy:** Hand-trace a provided 6-line execution sheet for a retail subtotal calculation, and draw a linear flowchart for converting kilometres to miles.
  - **Medium:** Convert a real-world rule (e.g., *Blood Pressure Alert* or *Student Pass/Fail Check*) into **both** an IPO table, a flowchart, and structured pseudocode.
  - **Hard:** Design a multi-step retail billing workflow (apply 10% discount if total > £100, add £5 delivery if under £50) with flowchart + pseudocode, plus a **150-word justification** explaining why your chosen representation suits the problem (LO1).
- **Solution Document:** `W1_D1_Solutions_Program_Design.md` *(Released at the end of Day 1 after students attempt the tasks).*

### 6. Take-Home & Bridge to Day 2 (Before Saturday 9:00 AM)
- **Mandatory Setup Task:** Follow `W1_Setup_PyCharm_Guide.md` to install **Python 3** and **PyCharm** on your computer.
- **Verification Check:** Open PyCharm, create a test project called `DAT7417_W1`, and confirm you can run `print("Ready for Day 2")`. Post in the Moodle peer forum if you hit any installation issues before Saturday.

---

## Day 2 — Saturday, 9:00 AM (+ Optional 60-Min Individualised Support): PyCharm & First Scripts

### 1. Pre-Session Preparation (10 mins before Zoom)
- Open **PyCharm** before joining the Saturday Zoom call.
- Have your Day 1 pseudocode notes ready—we will turn plain logic into working Python code.

### 2. Learning Outcomes
By the end of Day 2, you will be able to:
1. Configure and navigate **PyCharm** to create, run, and inspect Python scripts.
2. Declare variables using appropriate core data types (`int`, `float`, `str`, `bool`) and PEP 8 naming.
3. Capture user input, perform safe type casting, and apply arithmetic operators accurately.
4. Format clean, readable console output using Python **f-strings** and basic string methods.

---

### 3. Part 1 — PyCharm Orientation, Variables, Data Types & Operators

#### Taught Content & Expansion
1. **PyCharm Guided Tour:** Project panel, editor, Run button, console output, and reading basic red error messages (tracebacks).
2. **Variables & Core Types:** `int`, `float`, `str`, `bool`, using `type()`, and **PEP 8** (`snake_case`, meaningful names).
3. **Arithmetic Operators:** `+`, `-`, `*`, `/` (always returns float), `//` (floor division), `%` (modulo), `**` (exponent), and operator precedence (PEMDAS).

#### Atomic Topic Cheat Sheets (Placed Inline With Topic)
- `W1_D2_CheatSheet_PyCharm_Shortcuts.md` — Creating files, running scripts, reading tracebacks.
- `W1_D2_CheatSheet_Variables_and_Types.md` — Core types, PEP 8 naming + common drawbacks (overwriting built-ins like `str` or `list`).
- `W1_D2_CheatSheet_Operators_Drawbacks.md` — Arithmetic operators + common drawbacks (`/` vs `//`, floating-point precision, `+` concatenating strings instead of adding numbers).

#### Step-by-Step Follow-Along Walkthrough (Part 1)
**Walkthrough 2A: Your First Analytics Script in PyCharm (`clinic_stats.py`)**
1. Create a new file `clinic_stats.py` inside `DAT7417_W1`.
2. Define three variables together: `patients_seen = 18`, `fee_per_patient = 45.50`, `clinic_name = "Northside Health"`.
3. Print `type()` of each variable and run the script.
4. Calculate `total_revenue = patients_seen * fee_per_patient` and `avg_per_hour = total_revenue / 8`.
5. Deliberately introduce a typo (`print(total_revnue)`) so students see a `NameError` traceback and fix it together.

---

### 4. Part 2 — User Input, Type Casting, f-Strings & String Cleaning

#### Taught Content & Expansion
1. **The #1 Beginner Trap (`input()`):** `input()` *always* returns a `str`. Demonstrating `"10" + "5" == "105"` vs. `int("10") + int("5") == 15`.
2. **Type Casting:** Converting safely with `int()`, `float()`, and `str()`.
3. **f-Strings:** Embedding variables directly in strings, formatting currency/decimals (`:.2f`), thousands separators (`:,.2f`), and basic alignment.
4. **String Cleaning Basics:** `.strip()`, `.lower()`, `.upper()`, `.title()` for messy real-world user input.

#### Atomic Topic Cheat Sheets (Placed Inline With Topic)
- `W1_D2_CheatSheet_Input_and_Casting.md` — `input()`, `int()`, `float()` + common drawbacks (`ValueError` when casting text).
- `W1_D2_CheatSheet_FStrings.md` — Dedicated f-string formatting reference (`:.2f`, `:,`, width/alignment) + common drawbacks (forgetting the leading `f`, mismatched quotes).
- `W1_D2_CheatSheet_String_Methods.md` — `.strip()`, `.lower()`, `.title()`, `.replace()` for quick data cleaning.

#### Step-by-Step Follow-Along Walkthrough (Part 2)
**Walkthrough 2B: Interactive Profit Margin Calculator (`profit_calc.py`)**
1. Create `profit_calc.py` in PyCharm.
2. Prompt for `product_name = input("Enter product name: ").strip().title()`.
3. Prompt for `revenue = float(input("Enter total revenue (£): "))` and `cost = float(input("Enter total cost (£): "))`.
4. Compute `profit = revenue - cost` and `margin_pct = (profit / revenue) * 100`.
5. Print a clean summary using f-strings: `print(f"{product_name}: Profit = £{profit:,.2f} ({margin_pct:.1f}% margin)")`.
6. Run the script twice with different inputs to verify formatting.

---

### 5. Tiered In-Session Activities (Day 2)
- **Activity Sheet:** `W1_D2_Activities_Python_Basics.md`
  - **Easy:** Write a script that asks for a student's name, module code, and target grade, cleans the name with `.strip().title()`, and prints a formatted profile card using f-strings.
  - **Medium:** Build a **Temperature Converter** (Celsius to Fahrenheit, formatted to 1 decimal place) and a **Simple Business Profit & Unit Cost Calculator** using `input()`, `float()`, and arithmetic operators.
  - **Hard:** Build a **Multi-Line Retail Receipt Generator** that takes 3 item names/prices/quantities, cleans messy whitespace/casing, calculates subtotal, 20% VAT, and grand total, and prints an aligned receipt using f-strings.
- **Solution Document:** `W1_D2_Solutions_Python_Basics.md` *(Released at the end of Day 2 after students complete the activities).*
- **Optional 60-Minute Saturday Support:** Individualised troubleshooting for PyCharm issues, casting errors, or Medium/Hard activity questions.

### 6. Take-Home, Portfolio Milestone & Bridge to Week 2
- **Take-Home Practice:** Complete any unfinished Medium/Hard tasks from Day 2 and compare your scripts against `W1_D2_Solutions_Python_Basics.md`.
- **Portfolio Milestone (Week 1):** Draft **Part 1 of Assessment 001 (Design Specification, 15%)**—your initial flowchart/pseudocode and 250–300 word design justification.
- **Bridge to Week 2 (Before Next Monday 5:00 PM):** Read the 5-minute primer `W2_PreRead_Comparison_Operators.md` (`==`, `!=`, `<`, `>`, `<=`, `>=`) so you arrive ready to build `if`/`elif`/`else` decision logic in Week 2 Day 1.
