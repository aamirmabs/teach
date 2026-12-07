---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D1 · S1 — Computational Thinking & Algorithms"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# Computational Thinking & Algorithms
## Thinking Like a Data Analyst Before Writing Code

**Week 1, Day 1 · Part 1**

---

<!-- _class: default -->

## Why Programming Matters in Data Analytics

<div class="cols cols-2-eq">
<div class="card accent-azul">

### Spreadsheets Hit Limits
- Manual clicks are hard to repeat accurately
- Large or messy files slow down or break
- Hard to audit *how* a number was produced

</div>
<div class="card accent-cambridge">

### Code Makes Work Reproducible
- One script cleans 10 rows or 100,000 rows
- Every step is written down and testable
- Same input always produces the same output

</div>
</div>

---

<!-- _class: default -->

## What Is an Algorithm?

An **algorithm** is a finite, unambiguous, ordered set of steps to solve a problem.

<div class="cols cols-3">
<div class="card">

### 1. Finite
It must eventually stop and produce a result.

</div>
<div class="card">

### 2. Unambiguous
Every step has one clear meaning—no guessing.

</div>
<div class="card">

### 3. Ordered
Sequence matters; swapping steps changes the outcome.

</div>
</div>

---

<!-- _class: default -->

## Analogy 1: Making a Cup of Tea

Computers cannot fill in the blanks. Compare:

<div class="cols cols-2-eq">
<div class="card accent-naples">

### Vague (Human)
1. Boil water
2. Make tea
3. Add milk

*Which mug? How much water? Did you take the teabag out?*

</div>
<div class="card accent-cambridge">

### Explicit (Algorithmic)
1. Fill kettle with 300 ml cold water
2. Switch kettle on; wait until boiled
3. Place 1 teabag in mug; pour 250 ml water
4. Steep 3 minutes; remove teabag
5. Add 20 ml milk; stir 5 seconds

</div>
</div>

---

<!-- _class: default -->

## Analogy 2: The Water Bottle Problem

**Problem:** You have **3.2 litres** of water and **500 ml** bottles. How many whole bottles do you need to hold all the water?

<div class="cols cols-2-eq">
<div>

### Step-by-Step Decomposition
1. **Convert units:** `3.2 L × 1000 = 3200 ml`
2. **Divide:** `3200 / 500 = 6.4`
3. **Interpret remainder:** 6 full bottles hold `3000 ml`, leaving `200 ml`
4. **Decision:** You need **7** whole bottles

</div>
<div class="card accent-azul">

### What This Teaches Us
- Always check **units** before calculating
- Division produces a quotient and a **remainder**
- Real-world context decides whether to round up or down

</div>
</div>

---

<!-- _class: invert -->

## Four Pillars of Computational Thinking

1. **Decomposition** — break a big problem into smaller, manageable parts
2. **Pattern Recognition** — spot repeated steps or shared structure
3. **Abstraction** — focus on what matters; ignore irrelevant detail
4. **Algorithmic Design** — write clear, ordered steps anyone (or a computer) can follow

> Next deck: turning a word problem into an **IPO Table** and an **Execution Sheet**.
