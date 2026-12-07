---
marp: true
header: "**University of Greater Manchester** (DAT7417: Programming for Data Analytics)"
footer: "W1 · D2 · S1 - PyCharm Tour & Tracebacks"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: title -->

# PyCharm Tour & Reading Tracebacks
## Your Local Python Environment

**Week 1, Day 2 · Saturday, 12 December 2026 · Part 1**

---

<!-- _class: default -->

## Why PyCharm?

<div class="cols cols-2-eq">
<div class="card accent-azul">

### Built for Python
- Automatically creates a project virtual environment (`.venv`)
- Highlights syntax errors and PEP 8 warnings before you run
- One-click **Run** and **pytest** support

</div>
<div class="card accent-cambridge">

### Essential Shortcuts
| Action | Windows / Linux | macOS |
| --- | --- | --- |
| Run current file | `Shift + F10` | `Ctrl + R` |
| Comment / uncomment | `Ctrl + /` | `Cmd + /` |
| Reformat code (PEP 8) | `Ctrl + Alt + L` | `Cmd + Opt + L` |

</div>
</div>

---

<!-- _class: default -->

## Creating & Running Your First File

1. Open your `DAT7417_W1` project (**File → Open**)
2. Right-click the project folder → **New → Python File**
3. Name it `hello.py` (lowercase, no spaces)
4. Type `print("Ready for Day 2")`
5. Click the **green Play button** (or `Shift + F10` / `Ctrl + R`)
6. Check the **Run** panel at the bottom for output

---

<!-- _class: default -->

## Don't Panic When You See Red Text

A **traceback** is Python's diagnostic report - it tells you *exactly* what went wrong and where.

```text
Traceback (most recent call last):
  File "clinic_stats.py", line 6, in <module>
    avg_per_hour = total_rev / hours_open
NameError: name 'total_rev' is not defined
```

### The 3-Step Traceback Rule
1. **Read the bottom line first** - error type (`NameError`) and message
2. **Check the line number** - `line 6` in `clinic_stats.py`
3. **Inspect that line (and the line above it)** - look for typos or missing brackets

---

<!-- _class: invert -->

## Common Setup Pitfalls

- **"No Python interpreter configured":** open the top-level project folder, not a nested subfolder
- **Hidden file extensions on Windows:** make sure your file is `script.py`, not `script.py.txt`
- **Virtual environment (`.venv`):** PyCharm creates one per project - that is good practice, not a bug

> Keep the **PyCharm Shortcuts** PDF cheat sheet open beside your editor today.
