---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D2 · S1 - First Look at Code & PyCharm"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# First Look at Code & PyCharm
## Reading code, opening PyCharm, and running your first line

**Week 1, Day 2 · Saturday, 12 December 2026 · Part 1**

---

<!-- _class: default -->

## Where We Are Going (about 30 minutes)

1. **Read** a real program and notice how much you already understand
2. **Meet** PyCharm and find the four areas of its window
3. **Type, run and change** your first line of code
4. **Meet** your first error and learn to read it calmly

You will type something in every section. Use the chat: type `ran it` when your code runs and `stuck` if it does not.

Files in the `code-w1-s1` folder are numbered in the order we open them today.

---

<!-- _class: default -->

## Read This Program (No Typing Yet)

```python
# A tiny program for a small clinic
clinic_name = "Northside Health"
patients_seen = 18
fee_per_patient = 45.50

total_revenue = patients_seen * fee_per_patient

print("Welcome to", clinic_name)
if total_revenue > 500:
    print("Great day! Revenue was", total_revenue)
else:
    print("Quiet day. Revenue was", total_revenue)
```

Do not worry about running it. Just read it.

---

<!-- _class: invert -->

## Your Turn 1: What Do You Notice? (3 min)

Put your answers in the chat:

- Which **words** do you recognise?
- What do you notice about the lines that start with `#`?
- What is on the **left** of each `=` sign?
- What is different about `"Northside Health"` and `18`?
- Some lines start with **spaces**. Why might that be?
- What do you think this program prints?

---

<!-- _class: default -->

## Python Is Plain English With a Little Formatting

| You noticed | What it is |
| --- | --- |
| Lines starting with `#` | A **comment**: a note for humans that Python ignores |
| Words before `=` | **Names** that label information |
| Text inside quotes | **Text**: the quotes tell Python "these are words" |
| Numbers with no quotes | **Numbers** Python can do maths with |
| `print(...)` | Show something on the screen |
| `if` and `else` | A **decision** (we meet these in Week 2) |
| Spaces at the start of a line | **Indentation**: shows which lines belong to the `if` or `else` |

It printed `Welcome to Northside Health` and `Great day! Revenue was 819.0`. You can already read most of it.

---

<!-- _class: default -->

## What Is Code? What Is Python?

- **Code** is a list of instructions for a computer, like a recipe: steps in order.
- **Python** is one language for writing those instructions. It reads close to English, which is why we use it.
- **Running** a program means asking Python to follow your instructions from the top, one line at a time.
- **Day 1 link:** your IPO tables, flowcharts and pseudocode were the plan. Python is how we make the computer carry it out.

---

<!-- _class: default -->

## Where Do We Write Code? Meet PyCharm

**PyCharm** is a writing tool built for code. Think of a word processor that also:

- colours your code so it is easier to read
- underlines mistakes as you type
- has a button that runs your program

You only need four parts of it today.

---

<!-- _class: default -->

## The PyCharm Window: Four Areas

<div class="cols cols-2-eq">
<div>

```text
+----------------+-------------------------------+
| 1 PROJECT      | 2 EDITOR            [4 RUN >] |
| your files     | type your code here           |
|                |                               |
+----------------+-------------------------------+
| 3 RUN PANEL: results and error messages        |
+------------------------------------------------+
```

</div>
<div>

1. **Project panel** (left): your files and folders
2. **Editor** (middle): **this is where you type your code**
3. **Run panel** (bottom): results and error messages appear here
4. **Run button** (green triangle, top right): starts your program

</div>
</div>

---

<!-- _class: invert -->

## Your Turn 2: Find the Four Areas (3 min)

1. Open **PyCharm**
2. Open your `DAT7417_W1` project
3. Point your mouse at each of the four areas
4. Type `found it` in the chat

Cannot find the project or PyCharm will not open? See the help slide at the end of this deck.

---

<!-- _class: default -->

## Make Your First File

1. Right-click the `DAT7417_W1` folder in the **Project panel**
2. Choose **New**, then **Python File**
3. Type `hello` and press **Enter**
4. A new tab called `hello.py` opens in the **Editor**

The `.py` ending tells PyCharm this file contains Python code.

---

<!-- _class: default -->

## Your First Line of Code

```python
print("Hello, DAT7417")
```

- `print` means: show this on the screen
- the brackets `( )` hold what you want to show
- the quotes `" "` mean: this is text

Type it yourself instead of copying. Typing builds the habit.

---

<!-- _class: default -->

## Run It

| Way to run | How |
| --- | --- |
| Windows | `Shift + F10` |
| Mac | `Ctrl + R` |
| Any computer | Click the green triangle |

Look in the **Run panel** at the bottom. You should see:

```text
Hello, DAT7417
```

---

<!-- _class: invert -->

## Your Turn 3: Run It (2 min)

1. Type the line in `hello.py`
2. Run it
3. Type `ran it` in the chat

If the Run panel shows red text instead, type `stuck`. That is normal, and we are about to learn how to fix it.

---

<!-- _class: invert -->

## Your Turn 4: Change It (4 min)

1. Change the text so it greets **you** by name
2. Add a second line: `print("I am learning Python")`
3. **Predict:** how many lines will appear in the Run panel?
4. Run it and check

Behind? Open `02_checkpoint_hello.py` to see the finished version.

---

<!-- _class: default -->

## Errors Are Normal

Everyone gets red text, including experienced programmers every day. Red text means Python is telling you what to fix, not telling you off.

Let us break something on purpose. Delete the closing quote:

```python
print("Hello, DAT7417)
```

Python reports:

```text
  File "hello.py", line 1
    print("Hello, DAT7417)
          ^
SyntaxError: unterminated string literal (detected at line 1)
```

---

<!-- _class: default -->

## Reading Red Text in Three Steps

A different mistake: we typed `prnt` instead of `print`.

```text
Traceback (most recent call last):
  File "hello.py", line 1, in <module>
    prnt("Hello, DAT7417")
    ^^^^
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

1. **Read the last line first.** It names the problem: `NameError`, and often suggests the fix.
2. **Find the line number.** `line 1` is where Python stopped.
3. **Look at that line, and the one above it.** Spot the typo, the missing quote or the missing bracket.

---

<!-- _class: invert -->

## Your Turn 5: Fix-It 1 (4 min)

1. Open `03_fixit_hello.py`
2. Run it and read the red text using the three steps
3. Fix the problem and run it again
4. A **second** problem may appear once the first is fixed. That is normal. Fix that one too.
5. Type `fixed it` in the chat

---

<!-- _class: default -->

## If PyCharm Will Not Open or Run

- **No Python interpreter configured:** open **Settings**, then **Project**, then **Python Interpreter**, and choose your Python
- **File ends in `.txt`:** rename it so it ends in `.py`
- **Opened a folder inside the project:** open the top-level `DAT7417_W1` folder
- **Still stuck?** Use the fallback below to keep up today, then fix your install in the support hour

**Fallback:** [FALLBACK LINK: online Python editor - add before class]

---

<!-- _class: default -->

## What You Can Do Now

- Read a short program and spot names, text, numbers, comments and indentation
- Find the editor, the Run panel and the Run button
- Create a `.py` file, type a line and run it
- Read red text in three steps and fix a typo

Next: **variables**, the names that hold your information.

Support sheet: **PyCharm Shortcuts & Reading Errors**.
