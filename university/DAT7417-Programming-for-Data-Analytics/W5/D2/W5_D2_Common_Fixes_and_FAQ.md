# Common Fixes & FAQ
**Module:** DAT7417 | **For:** the final week of work on Assessment 001

| # | Problem | Likely cause | Fix |
| --- | --- | --- | --- |
| 1 | `pytest` cannot find a data file | Path is relative to the wrong folder | Build paths with `pathlib.Path(__file__).parent / 'data' / 'file.csv'` |
| 2 | Code works on my laptop only | A hard-coded path such as `C:\Users\...` | Use `pathlib.Path` and keep data inside the project folder |
| 3 | The zip is huge | The `.venv` folder is inside it | Delete `.venv`, keep `requirements.txt`, then re-zip |
| 4 | Notebook fails on **Restart and run all** | Cells depend on run order or on uploaded files | Move imports and loading to the top; re-upload the data files first |
| 5 | DB Browser shows my changes, but the file looks unchanged | Changes were not written | Click **Write Changes** (Ctrl+S) before closing |
| 6 | Blank lines between rows in my output CSV | Missing `newline=''` when opening the file | Use `open(path, 'w', newline='', encoding='utf-8')` |
| 7 | Screencast has no sound | Wrong microphone or muted recording | Record 10 seconds first and play it back |
| 8 | Reflection is under or over the word count | Padding or missing evidence | Replace filler with one number or example from your own work |
| 9 | File names are rejected | Wrong naming pattern | Use `DAT7417_<StudentID>_...` exactly as in the checklist |
| 10 | I am unsure what to write in the AI disclosure | No running note was kept | List each use, what you asked, what you changed; sign the statement |

## FAQ
**Can I use AI to fix an error message?** Yes, to understand it. Not to write your code, queries, notebook or reflection.

**Do I have to do the optional Python and SQLite pack?** No. It is an extension, and you may mention it in your reflection.

**What if my SQL queries return nothing?** Check quotes (single for text), `= NULL` versus `IS NULL`, and whether your join has an `ON`.

**What if I missed a session?** See the Catch-Up Pathways handout.
