---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D1 · S1 - Computational Thinking & Algorithms"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Computational Thinking & Algorithms
## Thinking Like a Problem Solver Before Writing Code

**Week 1, Day 1 · Part 1**

---

<!-- _class: default -->

## Activity - Analogy 1: Make a Cup of Tea (5-10 mins)

Grab a pen or open a blank note and **write a step-by-step recipe** to make a cup of tea.

- Assume your reader has **never** made tea before.
- Write down every step in order from start to finish.
- Keep it short (6-10 steps) - we will test a few instructions together in 5 minutes!

---

<!-- _class: default -->

## Debrief - Why Vague Instructions Break

<div class="cols cols-2-eq">
<div class="card accent-naples">

### Vague Human Instructions
- *"Boil the kettle"* - is there water in it?
- *"Add milk"* - how much? Whole, oat, or 2 litres?
- *"Let it brew"* - for 3 seconds or 3 hours?

</div>
<div class="card accent-cambridge">

### Explicit Algorithmic Instructions
1. Fill kettle with `300 ml` cold water.
2. Switch kettle ON; wait until water reaches `100°C`.
3. Place 1 tea bag in mug; pour `250 ml` boiling water.
4. Wait `180 seconds`, remove bag, add `20 ml` milk.

</div>
</div>

Computers follow instructions **literally** - an **algorithm** is a finite, unambiguous sequence of steps.

---

<!-- _class: default -->

## Analogy 2: Driving Directions vs GPS

- **Human directions:** *"Turn left after the big red shop, then go a bit further."*
- **Algorithmic GPS:** *"In 200 metres, turn left onto Deane Road. Continue for 1.4 km."*
- Good algorithms eliminate guesswork so **any** person - or Python - gets the exact same result every time.

---

<!-- _class: default -->

## Two Everyday Problems (Hold These in Mind!)

Before we define the 4 pillars of Computational Thinking, consider two ordinary life situations:

<div class="cols cols-2-eq">
<div class="card accent-azul">

### Problem A: Public Transport Commute
Getting from **Point A to Point B** across town when a bus is delayed or a train is cancelled, and you must switch to a backup route to arrive on time.

</div>
<div class="card accent-cambridge">

### Problem B: Hosting a Family Dinner
Cooking a 3-course meal for 8 guests on a fixed budget, with two vegetarian guests, so every dish reaches the table warm at the same time.

</div>
</div>

We will **revisit both problems** at the end to see all 4 pillars in action.

---

<!-- _class: default -->

## Pillar 1: Decomposition - Everyday Analogy

**Real-life idea:** You don't "clean the entire house" in one giant action - you break it into **kitchen, living room, bathroom, bedroom**, and tackle one room at a time.

- Big, intimidating problems become manageable when split into smaller, independent sub-tasks.
- Each sub-task can be solved, checked, and even delegated separately.

---

<!-- _class: default -->

## Pillar 1: Decomposition - Programming Perspective

In software and data analytics, **decomposition** means breaking a program into smaller, focused modules or functions:

- **Example (Monthly Sales Report):**
  1. Load raw CSV data
  2. Clean missing values and currency symbols
  3. Compute totals and averages
  4. Export summary table and chart

Each piece is easier to write, test, and fix when something breaks.

---

<!-- _class: default -->

## Pillar 2: Pattern Recognition - Everyday Analogy

**Real-life idea:** After commuting for a week, you notice that **the 8:15 AM bus is always 10 minutes late on rainy Mondays**.

- Spotting recurring similarities or trends lets you predict what will happen next.
- Instead of solving the same problem from scratch every day, you reuse what worked before.

---

<!-- _class: default -->

## Pillar 2: Pattern Recognition - Programming Perspective

In programming, **pattern recognition** means spotting repeated logic so you can automate it with **loops** or **reusable functions**:

- Calculating VAT for 1,000 products uses the **same formula** 1,000 times.
- Cleaning `"  £1,250.50 "` and `" £45.00 "` follows the **same text-cleaning rule**.
- Recognising patterns prevents copy-paste code and reduces bugs.

---

<!-- _class: default -->

## Pillar 3: Abstraction - Everyday Analogy

**Real-life idea:** Look at the **London Underground map**. It hides exact street distances, river curves, and building heights - keeping **only** station names, lines, and interchanges.

- **Abstraction** means filtering out irrelevant noise so you can focus on the details that actually matter for your decision.

---

<!-- _class: default -->

## Pillar 3: Abstraction - Programming Perspective

In data analytics, **abstraction** means choosing which fields (variables/columns) to keep and which to ignore:

- **Example (BMI Check):** You need `weight_kg` and `height_m`. You deliberately ignore `eye_colour`, `postcode`, and `favourite_food`.
- Focusing on essential inputs keeps your data model clean and fast.

---

<!-- _class: default -->

## Pillar 4: Algorithmic Design - Everyday Analogy

**Real-life idea:** A **flat-pack furniture manual** or **emergency evacuation plan** - a clear, ordered sequence of steps with clear `if / then` branches when a condition occurs.

- Order matters: you must put the socks on *before* the shoes.
- Every branch must have a clear next step.

---

<!-- _class: default -->

## Pillar 4: Algorithmic Design - Programming Perspective

In programming, **algorithmic design** means writing the exact step-by-step recipe (via **IPO tables**, **flowcharts**, and **pseudocode**) *before* opening PyCharm:

- Sequence (Step 1 → Step 2 → Step 3)
- Selection (`IF` condition `THEN` ... `ELSE` ...)
- Iteration (`REPEAT` / `FOR EACH` ...)

---

<!-- _class: default -->

## Your Turn - Problem A: Public Transport Commute

Fill in how each pillar applies to getting from Point A to Point B:

| Pillar | Your Ideas (Hints) |
| --- | --- |
| **Decomposition** | *Hint: What smaller legs make up the journey?* |
| **Pattern Recognition** | *Hint: What delays or backups repeat each week?* |
| **Abstraction** | *Hint: What details matter, and what can you ignore?* |
| **Algorithmic Design** | *Hint: Write one `IF cancelled -> ...` rule.* |

---

<!-- _class: default -->

## Solution - Problem A: Public Transport Commute

| Pillar | Applied to the Commute |
| --- | --- |
| **Decomposition** | Split journey into: walk to stop → bus leg → train leg → walk to destination |
| **Pattern Recognition** | Notice that 8:15 AM trains often cancel in winter; tram is the reliable backup |
| **Abstraction** | Focus on departure times, stops, and fares; ignore bus colour or seat fabric |
| **Algorithmic Design** | *IF train cancelled → walk 4 mins to tram stop → take Line 2 → exit at Central* |

---

<!-- _class: default -->

## Your Turn - Problem B: Hosting a Family Dinner

Fill in how each pillar applies to cooking a 3-course meal for 8 guests:

| Pillar | Your Ideas (Hints) |
| --- | --- |
| **Decomposition** | *Hint: What separate stages take you from plan to table?* |
| **Pattern Recognition** | *Hint: Which dishes share the same prep or oven temp?* |
| **Abstraction** | *Hint: What must you track vs what can you ignore?* |
| **Algorithmic Design** | *Hint: What order/timings keep every dish warm?* |

---

<!-- _class: invert -->

## Solution - Problem B: Hosting a Family Dinner

| Pillar | Applied to the Family Dinner |
| --- | --- |
| **Decomposition** | Split into: menu planning → shopping → prep → cooking → plating |
| **Pattern Recognition** | Reuse the same oven temperature (`180°C`) for two roasted dishes at once |
| **Abstraction** | Track budget, headcount, and allergies; ignore plate brand or napkin pattern |
| **Algorithmic Design** | Start slow-roast at 5:00 PM, boil veg at 6:30 PM, plate starter at 6:50 PM |

> Next deck: turning algorithms into **IPO Tables** and **Execution Sheets**.
