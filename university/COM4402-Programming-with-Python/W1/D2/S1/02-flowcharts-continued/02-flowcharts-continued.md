---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Flowcharts - Continued"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# COM4402 – Session 3: Advanced Flowcharts

## Flowcharts & Complex Problem Solving

**Building on Flowgorithm skills for assignment-ready flowcharts**

---

<!-- _class: ugm-funky -->

## Session 3 Goals

Today you'll:

✅ **Transfer** your Flowgorithm flowcharts to **[draw.io](https://app.diagrams.net/)** (assignment tool)
✅ **Design** flowcharts for **bigger, complex problems**
✅ **Practice** multiple decision logic and clear documentation
✅ **Prepare** for assignment-style flowchart design (no execution needed)

---

## Why Switch from Flowgorithm to [draw.io](https://app.diagrams.net/)?

**Flowgorithm strengths:** Great for learning, testing logic via execution
**Flowgorithm limits:** Can't handle complex assignment problems fully

**[draw.io](https://app.diagrams.net/) advantages:**

- **Unlimited complexity** – perfect for assignments
- **Professional flowchart shapes** (not general shapes)
- **Export** as images/PDF/XML for submission
- **No execution** – focus on **design thinking**

---

<!-- _class: ugm-funky -->

## Warm-up: Transfer Your Flowcharts (30 min)

**Task:** Recreate your **three Session 2 flowcharts** in [draw.io](https://app.diagrams.net/)

### Steps:

1. Go to: [https://app.diagrams.net/](https://app.diagrams.net/)
2. **File → New** → Choose **Flowchart template**
3. **Use ONLY Flowchart shapes** (in the left panel, not General)
4. Recreate **exactly** (same logic, symbols, labels):
   - Add Two Numbers
   - Age Next Year
   - Pass/Fail Decision

**Submit:** Export as jpg/png → Upload to Moodle

---

## [draw.io](https://app.diagrams.net/) Flowchart Shapes (Reminder)

<div class="cols cols-2-eq">

<div>

**Use standard shapes ONLY:**

![width:550px](./../../../D1/S1/05-flowcharts-intro/images/01-basic-symbols-table.jpg)

</div>
<div>

**Avoid:** General shapes, circles, random boxes

**Pro tip:** Zoom out to check flow clarity

</div>
</div>

---

## Bigger Problem 1: Grading System (30 min)

<div class="cols cols-2-eq">

<div>

**Problem:** Input score → Output grade letter

80-100 → A
70-79 → B
60-69 → C
50-59 → D
<50 → Fail

</div>
<div>

**Expected flowchart:**

- **Multiple chained decisions**
- Variable: `score`, `grade`
- **All paths** → Output → End
- Clear decision labels

**Build in [draw.io](https://app.diagrams.net/) now**

</div>

---

## Grading System: What to Watch For

<div class="cols cols-2-eq">

<div>

**Good example structure:**

```plaintext
Start
↓
Input: score
↓
score >= 80?
Yes ↓ No ──►
  Output 'A'
score >= 70?
Yes ↓ No ──►
  Output 'B'
score >= 70?
... (continues)
```

</div>

<div>

**Common errors to avoid:**

- Missing paths to End
- Unlabelled decision branches
- Overly complex individual branches

**Test mentally:** Try score = 85, 72, 45, 100

</div>

---

<!-- _class: ugm-funky -->

## Bigger Problem 2: Login System (25 min)

<div class="cols cols-2-eq">
<div>

**Problem:** 3-attempt login check

Input username + password

If correct → Access Granted

If wrong → Try again (max 3 attempts)

After 3 fails → Account Locked

</div>

<div>

**Key features needed:**

- **Counter variable** (`attempts`)
- **Loop-like structure** (repeat until condition)
- **Nested decisions** (user AND password)
- Multiple exit conditions

**Build in [draw.io](https://app.diagrams.net/) now**

</div>

</div>

---

<!-- _class: ugm-funky -->

## Login System: Variable Strategy

**Declare these variables:**

- `username`, `correctUser = "student"`
- `password`, `correctPass = "com4402"`
- `attempts = 0`

**Flow logic:**
attempts < 3?
Yes → Input user/pass → Check both → attempts++
No → Lock account

**Challenge:** How do you "loop" without a loop symbol?

---

## Practice Problem 3: Menu System (30 min)

<div class="cols cols-2-eq">
<div>

**Problem:** Interactive menu until Exit

Options:

1. Add Record
2. View Records
3. Delete Record
4. Exit

Repeat menu → Get choice → Process → Show menu again

</div>

<div>

**Requirements:**

- **Main loop** structure
- **Switch-like decisions** for 1-4
- Validate choice (1-4 only)
- Variables: `choice`, placeholder data variables

**Build in [draw.io](https://app.diagrams.net/) now**

</div>

---

## Menu System: Loop Pattern

**No loop symbol? Use this pattern:**

Start
↓
Show Menu
↓
Input: choice
↓
choice == 4? ─── No ──►
Yes ↑ ↓
End ◄────────────────── Process choice (1,2,3)
↓
Back to Show Menu

**Key:** Arrow returns to "Show Menu"

---

## Peer Review Protocol (15 min)

**Exchange with neighbour:**

1. **Symbol check:** All flowchart shapes used correctly?
2. **Path check:** Every decision branch reaches End?
3. **Label check:** Decisions clearly labelled (Yes/No, conditions)?
4. **Logic check:** Mentally trace with sample inputs

**Give 1 👍 and 1 suggestion**

---

## Assignment Flowchart Expectations

**What we grade:**

✅ **Correct symbols** from Flowchart library
✅ **Complete paths** (no hanging branches)
✅ **Clear labelling** (conditions, variables)
✅ **Logical flow** (makes sense when traced)
✅ **Problem coverage** (solves what's asked)

**What we DON'T need:**
❌ Code execution
❌ Perfect layout/art
❌ Colors or fancy styling

---

## Save & Export for Submission

**In [draw.io](https://app.diagrams.net/):**

1. **File → Download as → png/PDF** (for viewing)
2. **File → Download as → XML** (editable backup)
3. **Name files clearly:** `grading-system.pdf`, `login.xml`

**Moodle submission:**

- Upload all practice PDFs
- Keep XML files in your COM4402 GitHub repo

---

## Exit Ticket Questions

Answer in Moodle (2 min):

1. **"What's one difference between Flowgorithm and [draw.io](https://app.diagrams.net/) for assignments?"**

2. **"Name one flowchart shape you used today and its purpose."**

3. **"Why must every decision branch eventually reach End?"**

---

## Next Session Preview

**Session 4:** Flowcharts → Pseudocode → Python

You'll:

- Convert today's flowcharts to **pseudocode**
- Map flowchart symbols to **Python structures**
  - Diamond → `if/else`
  - Loop pattern → `while`
- Write working Python matching your flowcharts

**Homework:** Review your three flowcharts. Be ready to explain the logic.

---

<!-- _class: ugm-funky -->

## Quick Reference Links

- **[draw.io](https://app.diagrams.net/)** (or [https://app.diagrams.net/](https://app.diagrams.net/))
- **Flowchart symbols guide:** [LucidChart Video Tutorial](https://www.youtube.com/watch?v=vBtGO9pXfrQ)

**Questions before we finish?**
