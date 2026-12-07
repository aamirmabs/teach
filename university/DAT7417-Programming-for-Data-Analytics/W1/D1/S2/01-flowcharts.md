---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D1 · S2 - Flowcharts"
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

## Where We Are Going in This Deck

1. **Introduce** why visualising logic beats guessing in code
2. **Learn** the 5 essential flowchart symbols
3. **Recollect & Apply (Simple):** turn Part 1's Water Bottle Packer into a straight-line flowchart
4. **Apply (Complex):** add a `Yes` / `No` decision diamond for the BMI Check
5. **Check:** spot common layout bugs before drawing your own

---

<!-- _class: default -->

## Introduce: Flowcharts as a Visual Map

**Everyday analogy:** A **troubleshooting diagram** (e.g. *"Is the router plugged in? Yes → check Wi-Fi; No → plug it in"*).

<div class="cols cols-2-eq">
<div>

- Turns abstract logic into a **visual map**
- Makes branches (`Yes` / `No`) and dead ends obvious immediately
- Easy to discuss with non-technical stakeholders (clinicians, managers, clients)

</div>
<div class="card accent-azul">

### Tools You Can Use Today
- **Draw.io** (`app.diagrams.net`) - quick drag-and-drop diagramming
- **FlowRun** - build and **run** flowcharts directly in your browser to test your logic live
- Pen and paper for fast rough sketches

</div>
</div>

---

<!-- _class: default -->

## Essential Flowchart Symbols

![h:500 center](images/basic-symbols-table.jpg)

---

<!-- _class: default -->

## Your Turn - Apply (Simple): Water Bottle Packer

Map our Part 1 **Water Bottle Packer** IPO into a straight-line flowchart. Which shape and text go in steps 2 to 5?

1. **Oval:** `START`
2. **?** *(Hint: read `total_ml`)*
3. **?** *(Hint: calculate `full_bottles`)*
4. **?** *(Hint: calculate `remainder_ml`)*
5. **?** *(Hint: display both results)*
6. **Oval:** `END`

---

<!-- _class: default -->

## Solution - Apply (Simple): Water Bottle Packer

With no decisions, the flowchart is a clean **straight line**:

1. **Oval:** `START`
2. **Parallelogram:** `INPUT total_ml`
3. **Rectangle:** `full_bottles = total_ml // 500`
4. **Rectangle:** `remainder_ml = total_ml % 500`
5. **Parallelogram:** `OUTPUT full_bottles, remainder_ml`
6. **Oval:** `END`

One arrow in, one arrow out - every step flows top to bottom.

---

<!-- _class: default -->

## Apply (Complex): BMI Check Flowchart

Now we add a **Decision diamond** so the flow branches based on a condition:

<div class="cols cols-2-eq">
<div>

### Logic to Map
1. `START`
2. `INPUT weight_kg, height_m`
3. `SET bmi = weight_kg / (height_m * height_m)`
4. **Diamond:** `bmi >= 25?`
   - **Yes:** `OUTPUT "Elevated BMI"`
   - **No:** `OUTPUT "Normal / Below 25"`
5. `END`

</div>
<div class="card">

### Flowchart Diagram

<!-- [IMAGE PLACEHOLDER: images/bmi-flowchart.png - Complete BMI Check flowchart] -->
*[Image placeholder: Complete BMI Check flowchart]*

</div>
</div>

---

<!-- _class: invert -->

## Layout Hygiene & Quick Check

- **Unlabelled decision arrows:** always label both `Yes` and `No` exits from a diamond
- **Dangling branches:** every path must reconnect and reach `END`
- **Crossing flowlines:** rearrange boxes so arrows stay clean and readable
- **Overloaded boxes:** one action per rectangle - never cram three steps into one box

**Quick Check:** If a diamond has only a `Yes` arrow and no `No` arrow, what happens when the condition is `False`?

> Next deck: writing **Structured Pseudocode** and justifying your design choices (LO1).
