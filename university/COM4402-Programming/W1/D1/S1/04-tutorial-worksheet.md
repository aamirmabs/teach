# COM4402 – PyCharm + GitHub Worksheet

> Goal: Write your first Python program, back it up to GitHub, then connect it to PyCharm on the shared drive so you can work at uni and at home.

## Part 0 – Write Your First Python (Replit)

> **Get your hands dirty first.** Before setting up any tools, write some Python code.

### 0.1 Create a Replit Account

1. Go to: https://replit.com/
2. Click **Sign up**.
3. Use a **personal email** (not your university email).
4. Complete the signup and email verification.

### 0.2 Create a Python Repl

1. Click **+ Create Repl**.
2. Choose the **Python** template.
3. Name it: `COM4402-hello`.
4. Click **Create Repl**.

### 0.3 Write and Run `hello.py`

In the Replit editor, type:

```python
print("Hello, COM4402!")
name = input("What is your name? ")
print("Nice to meet you,", name)
```

1. Click the **Run** button (▶).
2. Enter your name when asked.
3. Confirm you see the output.

> **Tip:** If Replit is not available or you prefer a quick test, use an online compiler:
> - https://www.onlinegdb.com/online_python_compiler
> - https://www.programiz.com/python-programming/online-compiler/

## Part 1 – Set Up GitHub Account

1. Go to: https://github.com/
2. Click **Sign up**.
3. Use a **personal email address** (not your university email).
   - Your university email will be deleted after graduation.
4. Choose:
   - A **username** you're happy to keep.
   - A **password** you will remember.
5. **Save your password securely**:
   - In a password manager,
   - Or written down in a safe place,
   - Or saved in your phone (if you tend to forget).

## Part 2 – Connect Replit to GitHub (Make Backups)

Now back up your code to GitHub so it's safe and accessible from anywhere.

1. In Replit, click the **Version Control** icon (left sidebar).
2. Click **Connect to GitHub**.
3. Authorise Replit to access your GitHub account.
4. Create a new repository named **COM4402** (or connect to an existing one).
5. Click **Commit** and then **Push** from Replit's interface.

> **Important:** All code for this module should be saved in this **COM4402 GitHub repository**. We expect **continuous commits** over the semester (small, frequent saves).

> **Note:** Replit's free tier has some limitations (e.g. always-on apps require a paid plan), but for learning Python it is more than sufficient.

## Part 3 – Open PyCharm and Clone from GitHub

Now bring your code onto the University shared drive so you can work in PyCharm.

### 3.1 Install PyCharm (if not already)

- Download **PyCharm Community Edition** (free):
  https://www.jetbrains.com/pycharm/download/

### 3.2 Clone Your Repository

1. Open **PyCharm**.
2. On the welcome screen, choose **Get from VCS** (or **Get from Version Control**).
3. Paste your repo URL:
   `https://github.com/<your-username>/COM4402.git`
4. Choose a local path on the **M:** drive:
   `M:\code\COM4402`
5. Click **Clone**.

> **At home:** there is no M: drive. Choose your own folder (e.g. `Documents\code\COM4402`) and use it wherever this worksheet says `M:\code\COM4402`.

### 3.3 Verify

1. Confirm PyCharm shows your `hello.py` file.
2. Right-click `hello.py` → **Run 'hello'**.
3. Enter your name when asked.

## Part 4 – Make Your First Commit in PyCharm

Now that your code is in PyCharm, practise the commit workflow.

1. Modify `hello.py` slightly (e.g. add a second print statement).
2. Click **Git → Commit…**
3. Tick `hello.py` in the file list.
4. Commit message:
   `Second COM4402 Python program`
5. Click **Commit**.
6. Click **Git → Push…** to sync to GitHub.

## Part 5 – Check Your Repository Online

1. Open a browser and go to:

   `https://github.com/<your-username>/COM4402`

2. Confirm:
   - The repo exists.
   - `hello.py` is visible.
   - Click it to view your code.

This is now visible from **any** computer with internet.

## Part 6 – Working from Home

### If you use PyCharm at home:

1. Install at home:
   - **Git for Windows**: https://git-scm.com/downloads
   - **PyCharm Community Edition**: https://www.jetbrains.com/pycharm/download/
   - **Python** (if needed): https://www.python.org/downloads/

2. Clone the repo:
   - Open PyCharm → **Get from VCS**
   - Paste: `https://github.com/<your-username>/COM4402.git`
   - Choose a local path, e.g. `C:\Users\<you>\code\COM4402`
   - Click **Clone**

### If you use Replit (no cloning needed)

If you are using Replit, you do **not** need to clone or install anything at home. Your code is already in the cloud:

1. Go to https://replit.com/ and log in.
2. Open your `COM4402` Repl.
3. Continue coding — your work is saved automatically.
4. Commit and push to GitHub from Replit's Version Control panel.

> **Note:** Replit works in any browser, on any device. No installation required.

## Part 7 – Keep Working and Syncing

When you make changes:

1. Modify code in PyCharm or Replit.
2. **Commit** with a meaningful message, e.g.:
   - `Add second exercise`
   - `Fix bug in input handling`
3. **Push** to GitHub:
   - In PyCharm: **Git → Push…**
   - In Replit: Version Control panel → Push

Do this:
- At uni (from M:\code\COM4402),
- At home (from your local COM4402 folder or Replit).

This creates a continuous history of your work.

**Final reflection:**
Why is it helpful for you (and your lecturers) to see a history of many small commits instead of one giant "final" commit?

What part of this workflow do you think COM4402 students will find most confusing: setting the M:\ path, the idea of commits, or cloning the repo at home?