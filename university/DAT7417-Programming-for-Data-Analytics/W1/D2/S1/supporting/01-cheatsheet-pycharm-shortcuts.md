# Cheat Sheet: PyCharm Shortcuts & Reading Tracebacks
**Module:** DAT7417 | **Week 1, Day 2**

## Everyday PyCharm Shortcuts

| Action | Windows / Linux | macOS |
| --- | --- | --- |
| Run current file | `Shift + F10` | `Ctrl + R` |
| Comment / uncomment line(s) | `Ctrl + /` | `Cmd + /` |
| Reformat code to PEP 8 | `Ctrl + Alt + L` | `Cmd + Opt + L` |
| Duplicate current line | `Ctrl + D` | `Cmd + D` |
| Search everywhere | `Shift` twice | `Shift` twice |
| Stop a running script | `Ctrl + F2` | `Cmd + F2` |

## Creating a New Python File
1. Right-click your project folder in the left **Project** panel.
2. Choose **New → Python File**.
3. Type a lowercase name with underscores (e.g. `profit_calc`), then press **Enter**.

## 3-Step Guide to Reading a Python Traceback
```text
Traceback (most recent call last):
  File "clinic_stats.py", line 6, in <module>
    avg_per_hour = total_rev / hours_open
NameError: name 'total_rev' is not defined
```
1. **Read the bottom line first:** `NameError: name 'total_rev' is not defined` tells you *what* happened.
2. **Read the line number:** `line 6` in `clinic_stats.py` tells you *where* Python stopped.
3. **Check that line and the line above it:** look for spelling typos, missing quotes, or missing brackets.

## Common Drawbacks
- **Running the wrong file:** check the file name in the top-right Run dropdown, or right-click inside the editor and click **Run 'filename'**.
- **Opening a subfolder:** always open the top-level project folder so PyCharm finds your `.venv`.
