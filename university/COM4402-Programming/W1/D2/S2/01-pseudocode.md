---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Pseudocode"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# COM4402 – Pseudocode

## From Everyday Steps to Algorithm Design

---

<!-- _class: ugm-funky -->

## Session Goals

By the end of this session, you will be able to:

- Explain what **pseudocode** is and why we use it
- Write **structured pseudocode** for simple tasks
- Recognise basic **rules and syntax** for pseudocode
- Convert a simple **flowchart** into pseudocode

---

![bg right](./images/0-alien-tea.png)

## Warm-up Activity

**Task (Individual – 5 min):**

Open notepad on your pc and write down the steps to:

**Instruct an Alien to Make a cup of tea**

---

## Discuss: Share Your Steps

We’ll look at a few volunteer examples.

---

<!-- _class: ugm-funky -->

## What are Your Thoughts?

Questions to think about:

- How are these **descriptions different**?
- Which would be easiest for a **robot** to follow?
- Are any steps **missing or ambiguous**?
  - e.g. “Boil water” – how? when? with what?

Key idea:
You just wrote **informal algorithms**.

---

## Why Pseudocode?

Pseudocode is a bridge between:

- **Plain English** (easy to understand, but vague)
- **Real code** (precise, but strict and fussy)

We use pseudocode to:

- Focus on **logic before syntax**
- Communicate ideas with others (including non‑coders)
- Plan solutions that can later be turned into **Python**
- Reduce getting stuck on small language details

---

## What Is Pseudocode?

**Pseudocode** is:

> A structured, language‑independent way of writing algorithms using plain English and programming‑like keywords.

Properties:

- Not a real programming language
- No official “right” version, but we agree a **house style**
- Easy to translate into **any** programming language

---

<!-- _class: ugm-invert -->

## Example: Tea in Pseudocode

<div class="cols cols-2-eq">

<div>

Let’s rewrite “make tea” in a more structured way:

```plaintext
BEGIN
  FILL kettle with water
  SWITCH kettle ON
  WAIT until water is boiling
  PLACE teabag in cup
  POUR boiling water into cup
  WAIT 3 minutes
  REMOVE teabag
  ADD milk if desired
  ADD sugar if desired
  STIR drink
END
```

</div>

<div>

Notice:

- Clear **BEGIN** and **END**
- One action per line
- Simple conditional idea: “if desired”

</div>

</div>

---

## Computer-style Pseudocode Example

Now a more “program-like” example: **Pass / Fail**

```plaintext
BEGIN
  INPUT score
  IF score >= 40 THEN
    OUTPUT "Pass"
  ELSE
    OUTPUT "Fail"
  ENDIF
END
```

This matches the **Pass/Fail flowchart** you’ve seen before.

---

<!-- _class: ugm-funky -->

## Mapping to Code (Preview)

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Pseudocode:

```
INPUT score
IF score >= 40 THEN
  OUTPUT "Pass"
ELSE
  OUTPUT "Fail"
ENDIF
```

</div>

<!-- column 2 -->
<div>

Rough Python:

```python
score = int(input("Enter score: "))
if score >= 40:
  print("Pass")
else:
  print("Fail")
```

We will focus on the **pseudocode** today; Python comes later.

</div>

</div>

---

## Pseudocode Rules & Style (Our House Style)

To keep things consistent in COM4402:

- Use **UPPERCASE** for keywords:
  - `BEGIN`, `END`, `INPUT`, `OUTPUT`
  - `IF`, `THEN`, `ELSE`, `ENDIF`
  - `WHILE`, `DO`, `ENDWHILE`
  - `FOR`, `ENDFOR`
  - `SET`, `RETURN`
- Use **lowercase or mixed** for variables:
  - `score`, `total`, `userName`

---

## Pseudocode Style Guidelines

- One **step per line**
- Indent inside control structures:
  - Inside `IF` / `ELSE` / `WHILE` / `FOR`
- Use clear English conditions:
  - `IF score >= 40 THEN`
- Avoid language-specific symbols:
  - No `{}`, no `;`, no colons required
- Prioritise **clarity over cleverness**

---

<!-- _class: ugm-funky -->

## Recommended Pseudocode Commands

We’ll mainly use:

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

- `BEGIN` / `END`
- `INPUT <variable>`
- `OUTPUT <message or value>`
- `SET <variable> TO <expression>`
- `IF condition> THEN`
  `  *some steps here*`
  `ELSE`
  `  *some other steps here*`
  `ENDIF`

</div>

<!-- column 2 -->
<div>

- `WHILE dition> DO`
  `  *some steps here*`-
  `ENDWHILE`
- `FOR <variable> FROM <start> TO <end>`
  `  *some steps here*`-
  `ENDFOR`

</div>

</div>

---

## Activity A – Rewrite Tea as Pseudocode

**Task (Individual – 5–7 min):**

Take your original “make tea” steps and:

- Rewrite them using our **pseudocode style**:
  - Add `BEGIN` / `END`
  - One action per line
  - Use indentation
  - Add simple `IF` where it makes sense (e.g. milk/sugar)

We’ll share a few examples after you’re done.

---

<!-- _class: ugm-invert -->

## Activity B – Numeric Pseudocode (Pairs)

**Task:**

Write pseudocode to:

1. Input two numbers
2. Calculate their **sum**
3. Calculate their **average**
4. Output both results

**Hints:**

- Use: `INPUT`, `SET`, `OUTPUT`
- Example variables: `a`, `b`, `sum`, `average`

---

## Activity C – Extended Pass / Fail (Pairs)

**Task:**

Write pseudocode to:

- Input `score`
- Output:
  - `"Distinction"` if `score >= 70`
  - `"Pass"` if `score` is between 40 and 69
  - `"Fail"` if `score < 40`

You will need **chained or nested IFs**.

---

<!-- _class: ugm-invert -->

## Activity D – Menu Outline (Pairs)

**Task:**

Write pseudocode (outline) for a simple menu:

- Show menu options:
  - 1 – Add item
  - 2 – Delete item
  - 3 – Exit
- Input user choice
- If choice == 1 → Output “Add item”
- If choice == 2 → Output “Delete item”
- If choice == 3 → Output “Exit program”

Focus on the **structure**, not detailed implementation.

---

## Flowchart → Pseudocode: Why?

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

You already know flowcharts. Now we:

- Convert **visual structure** into text structure
- Keep the same **logic**, change representation
- Use pseudocode as a stepping stone to **Python**

</div>

<!-- column 2 -->
<div>

Mapping:

- Start / End → `BEGIN` / `END`
- Input / Output → `INPUT` / `OUTPUT`
- Process → `SET` or descriptive action
- Decision → `IF` / `ELSE` / `ENDIF`
- Loop pattern → `WHILE` or `FOR`

</div>

</div>

---

![bg right h:90%](./images/1-fl-sumOf2Nums.png)

## Flowchart Conversion: Add Two Numbers

**Flowchart logic recap:**

---

![bg left h:90%](./images/1-fl-sumOf2Nums.png)

## Example: Add Two Numbers

```
BEGIN
  INPUT a
  INPUT b
  SET sum TO a + b
  OUTPUT sum
END
```

Notice how each **symbol** in the flowchart maps to **one or more lines** of pseudocode.

---

<!-- _class: ugm-funky -->

## In-Class Conversion Task

<div class="cols cols-2-eq">

<!-- column 1 -->
<div>

Pick one of your previous flowcharts, for example:

- **Age Next Year**, or
- **Pass/Fail**, or
- **Add Two Numbers**

</div>

<!-- column 2 -->
<div>

**Task (Pairs):**

- Convert that flowchart into pseudocode, using:
  - Our **recommended commands**
  - Proper indentation
  - Clear variable names

We’ll walk through one example together.

</div>

</div>

---

## Homework: More Pseudocode from Flowcharts

For homework, you will convert:

- 2 **flowchart problems** (e.g. grading system, login with 3 attempts, menu loop).

**Your task:**

- For each given flowchart:
  - Write clear pseudocode following COM4402 style.
- Bring questions/confusions to the next class.

Focus on:

- Correct **logic**
- Good **structure**
- Consistent **style**

---

<!-- _class: ugm-gradient -->

## Why This Practice Matters

This pseudocode work is:

- **Formative** – it prepares you for later assignments and exams
- An opportunity to **practice**, get **feedback**, and **clear doubts**
- Not busywork: it directly supports your ability to design and implement programs

You are adults in a university setting:

- It is **your responsibility** to do the work
- The more you practice now, the easier Python will be later

**Submissions are expected** so we can see your thinking and help you improve.
