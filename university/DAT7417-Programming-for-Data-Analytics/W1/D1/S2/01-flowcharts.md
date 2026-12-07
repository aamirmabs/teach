---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D1 · S2 — Flowcharts"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Flowcharts
## Visualising Control Flow Before Writing Code

**Week 1, Day 1 · Part 2**

---

<!-- _class: default -->

## Why Draw Flowcharts?

<div class="cols cols-2-eq">
<div>

- Turns abstract logic into a **visual map**
- Makes branches (`Yes` / `No`) and dead ends obvious immediately
- Easy to discuss with non-technical stakeholders (clinicians, managers, clients)

</div>
<div class="card accent-azul">

### Tools You Can Use Today
- **Draw.io** (`app.diagrams.net`) — quick drag-and-drop diagramming
- **FlowRun** — build and **run** flowcharts directly in your browser to test your logic live
- Pen and paper for fast rough sketches

</div>
</div>

---

<!-- _class: default -->

## Core Flowchart Shapes (1 of 2)

<div class="cols cols-3">
<div class="card">

### Terminator (Oval)
Marks **START** and **END** of the algorithm.

<!-- [IMAGE PLACEHOLDER: images/shape-oval.png — Oval Start/End symbol] -->
*[Image placeholder: Oval]*

</div>
<div class="card">

### Input / Output (Parallelogram)
Reading data in or displaying results out.

<!-- [IMAGE PLACEHOLDER: images/shape-parallelogram.png — Parallelogram Input/Output symbol] -->
*[Image placeholder: Parallelogram]*

</div>
<div class="card">

### Process (Rectangle)
A calculation, assignment, or action step.

<!-- [IMAGE PLACEHOLDER: images/shape-rectangle.png — Rectangle Process symbol] -->
*[Image placeholder: Rectangle]*

</div>
</div>

---

<!-- _class: default -->

## Core Flowchart Shapes (2 of 2)

<div class="cols cols-2-eq">
<div class="card accent-cambridge">

### Decision (Diamond)
A `Yes` / `No` (True / False) question with **two labelled outgoing arrows**.

<!-- [IMAGE PLACEHOLDER: images/shape-diamond.png — Diamond Decision symbol] -->
*[Image placeholder: Diamond]*

</div>
<div class="card accent-naples">

### Flowlines (Arrows)
Show the exact direction of execution from one shape to the next.

<!-- [IMAGE PLACEHOLDER: images/shape-arrow.png — Directional Arrow flowline] -->
*[Image placeholder: Arrow]*

</div>
</div>

---

<!-- _class: default -->

## Worked Example: BMI Check Flowchart

<div class="cols cols-2-eq">
<div>

### Logic to Map
1. `START`
2. `INPUT weight_kg, height_m`
3. `SET bmi = weight_kg / (height_m * height_m)`
4. Decision: `bmi >= 25?`
   - **Yes:** `OUTPUT "Elevated BMI"`
   - **No:** `OUTPUT "Normal / Below 25"`
5. `END`

</div>
<div class="card">

### Flowchart Diagram

<!-- [IMAGE PLACEHOLDER: images/bmi-flowchart.png — Complete BMI Check flowchart] -->
*[Image placeholder: Complete BMI Check flowchart]*

</div>
</div>

---

<!-- _class: invert -->

## Layout Hygiene & Common Drawbacks

- **Unlabelled decision arrows:** always label both `Yes` and `No` exits from a diamond
- **Dangling branches:** every path must reconnect and reach `END`
- **Crossing flowlines:** rearrange boxes so arrows stay clean and readable
- **Overloaded boxes:** one action per rectangle—never cram three steps into one box

> Next deck: writing **Structured Pseudocode** and justifying your design choices (LO1).
