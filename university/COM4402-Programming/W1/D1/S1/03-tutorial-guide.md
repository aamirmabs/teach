---
marp: true
header: "**University of Greater Manchester** (COM4402: Programming)"
footer: "Setting up PyCharm and Git"
paginate: true
theme: ugm
size: 16:9
---

<!-- _class: heading-formal -->

# COM4402: Programming

## PyCharm + GitHub Setup Session

---

<!-- _class: gradient -->

# Today’s Goal

By the end of this session you will:

- Create a **COM4402** project on the shared drive (M:)
- Put code under **Git** version control
- Sync with **GitHub**
- Be able to work at the **University and at home**

---

<!-- _class: default -->

# Roadmap for This Session

We’ll move between **slides** and your **worksheet**:

1. `M:\code\` setup
2. PyCharm **or** Replit (online fallback)
3. First Python file (`hello.py`)
4. Git & GitHub account setup
5. Git & commits
6. GitHub & sharing
7. Working from home (clone & continue)

You will **follow the worksheet step‑by‑step** as we go.

---

<!-- _class: heading-minimal -->

# Why These Tools?

## PyCharm, Git, and GitHub

---

<!-- _class: default -->

# Why Use PyCharm?

PyCharm helps you:

- Edit Python code with:
  - Syntax highlighting
  - Autocomplete
  - Error hints
- Run code with a **Run** button
- Integrate with:
  - **Git** (version control)
  - **Virtual environments**

For beginners:
Less time fighting the editor, more time thinking about **logic**.

---

<!-- _class: default -->

# What If PyCharm Doesn't Work?

PyCharm can fail to install or run on some machines (especially lab PCs with restricted permissions). **Do not panic** — you have two fallback options:

**Option A — Replit (recommended online fallback)**
- Free, browser-based Python environment
- No installation needed — works on any machine with a browser
- Create a free account at: https://replit.com/
- Start a new Python project — it's ready in seconds

**Option B — Online Python compiler (quick snippets only)**
- For quick practice when you just want to test a few lines:
  - https://www.onlinegdb.com/online_python_compiler
  - https://www.programiz.com/python-programming/online-compiler/
- These are fine for short snippets but **not** for full projects

**Important:** Whichever tool you use, you still need a **GitHub account** and a **Git repository** for your code. The workflow is the same — only the editor changes.

> **Goal:** Have PyCharm **or** Replit working before the next session. If neither works today, use an online compiler temporarily and sort it out at home.

<!-- _class: funky -->

# PyCharm at Home

Download **PyCharm Community Edition** (free):

- https://www.jetbrains.com/pycharm/download/

You can repeat **exactly** the same workflow on your own machine.

---

<!-- _class: default -->

# Connecting Replit to GitHub

If you are using **Replit** instead of PyCharm, you can still sync your code to GitHub:

1. Create your Replit project (Python template)
2. Write your `hello.py` code
3. In Replit, click the **Version Control** icon (left sidebar)
4. Click **Connect to GitHub**
5. Authorise Replit to access your GitHub account
6. Create a new repository (e.g. `COM4402`) or connect to an existing one
7. Commit and push from Replit's interface

Your code is now on GitHub and accessible from anywhere — same as the PyCharm workflow.

> **Note:** Replit's free tier has some limitations (e.g. always-on apps require a paid plan), but for learning Python it is more than sufficient.

<!-- _class: invert -->

![bg right](./images/01-bgFolderSetup.png)

# Part 0

## Set Up `M:\code\`

---

<!-- _class: default -->

# Part 0 – `M:\code\` Folder

Why we use the **M:** drive:

- It’s your **network / shared drive**
- Same files no matter which lab PC you use
- Safer than storing on a random local C: drive

Target structure:

- `M:\code\`
- Inside it: `M:\code\COM4402\`

> **At home:** there is no M: drive. Choose your own folder (e.g. `Documents\code\`) and use it in place of `M:\code\`.

---

<!-- _class: default -->

# Activity: Part 0 (Worksheet)

Do this now:

1. Open **File Explorer**
2. Go to **M:** drive
3. Create folder: `code`
4. Check you have: `M:\code\`

Then pause.

---

<!-- _class: invert -->

![bg right](./images/01-2-bgHelloWorld.png)

# Part 1

## Create the COM4402 Project

---

<!-- _class: default -->

# Part 1 – COM4402 Project in PyCharm

Why a project?

- Keeps all files for this module **together**
- Lets PyCharm remember settings & interpreter
- Easier to use Git and run code

Project name & location:

- Name: **COM4402**
- Location: `M:\code\COM4402`

---

<!-- _class: default -->

# Activity: Part 1 (Worksheet)

In PyCharm:

1. Click **New Project**
2. Set:
   - Location: `M:\code\COM4402`
   - Name: `COM4402`
3. Make sure a **Python interpreter** is selected
4. Click **Create**

Wait until PyCharm finishes creating/indexing the project.

---

<!-- _class: invert -->

![bg right](./images/02-bgFirstFile.png)

# Part 2

## First Python File: `hello.py`

---

<!-- _class: default -->

# What Is a Python File?

- A **Python file** ends with `.py`
- It contains **instructions** for the Python interpreter
- When you **run** it, Python reads the file top to bottom

We’ll start with a very small example.

---

<!-- _class: default -->

# Part 2 – `hello.py`

What you’ll create:

- A file that:
  - Greets COM4402
  - Asks for your name
  - Prints a message using your input

This shows:

- `print()` – sending text to the screen
- `input()` – reading from the keyboard

---

<!-- _class: default -->

# Activity: Part 2 (Worksheet)

In PyCharm:

1. Right‑click `COM4402` in Project panel → **New → Python File**
2. Name it: `hello.py`
3. Type:

```python
print("Hello, COM4402!")
name = input("What is your name? ")
print("Nice to meet you,", name)
```

4. Right‑click the file → **Run 'hello'**
5. Enter your name when asked

Pause once you see the output.

---

<!-- _class: heading-formal -->

# Part 3–5

## Git, GitHub, and Your First Commit

---

<!-- _class: default -->

# What Is Git?

Git is:

- A **version control system**
- Records **snapshots** of your code over time
- Lets you:
  - Go back to previous versions
  - See what changed and when
  - Work safely without fear of “breaking everything”

Think of it like an **infinite undo history** you control.

---

<!-- _class: default -->

# Why Use Git in COM4402?

Because it:

- Shows your **progress over time**
- Helps you avoid losing work
- Is a standard tool in software jobs
- Gives you a **history** of your thinking and changes

We want to see **continuous commits**, not just one big “final” commit.

---

<!-- _class: default -->

# What Is GitHub?

- Git = the **tool** running on your computer
- GitHub = a **website** that stores Git repositories online

GitHub lets you:

- Back up your code in the cloud
- Access it from University **and** home
- Share code with others (and future employers)

---

<!-- _class: invert -->

![bg right](./images/03-bgGitHubAccountCreation.png)

# Part 3

## Setup GitHub Account

---

<!-- _class: default -->

# Part 3 – GitHub Account (Personal Email)

Important:

- Use a **personal email** for GitHub
  (university email disappears after graduation)
- Choose:
  - A **username** you’re happy to keep
  - A **password** you can remember

Save your password:

- Password manager, or
- Note in a safe place, or
- Stored securely on your phone

---

<!-- _class: default -->

# Activity: Part 3 (Worksheet)

If you don’t already have a GitHub account:

1. Go to: https://github.com/
2. Click **Sign up**
3. Use a **personal email**
4. Complete the signup + email verification
5. Store your password safely

If you already have an account:
Make sure you know your password.

---

<!-- _class: invert -->

![bg right](./images/04-bgGitInitialization.png)

# Part 4

## Enable Git

---

<!-- _class: default -->

# Part 4 – Enable Git in Your Project

We now tell PyCharm:

> “Track this project with Git.”

This:

- Starts version control in your `COM4402` folder
- Lets you create **commits** and push to GitHub

---

<!-- _class: default -->

# Activity: Part 4 (Worksheet)

In PyCharm, with COM4402 open:

1. Top menu: **VCS → Enable Version Control Integration…**
2. Choose **Git**
3. Click **OK**

You might notice small colour markers on files (Git tracking).

---

<!-- _class: invert -->

![bg right](./images/05-bg-GitCommit.png)

# Part 5

## Git Commits

---

<!-- _class: default -->

# What Is a Commit?

A **commit** is:

- A **snapshot** of your current code
- With a **message** describing the change

Example messages:

- `First COM4402 Python program`
- `Add input validation`
- `Fix score calculation bug`

We want **many small commits**, not one big one.

---

<!-- _class: default -->

# Part 5 – First Commit

We’ll record our first snapshot:

- Just `hello.py` to start
- With a simple message

---

<!-- _class: default -->

# Activity: Part 5 (Worksheet)

In PyCharm:

1. Ensure `hello.py` is saved
2. Click **Git → Commit…**
3. Tick `hello.py`
4. Commit message:
   `First COM4402 Python program`
5. Click **Commit**

If PyCharm shows warnings, read them; for now, you can still commit.

---

<!-- _class: heading-funky -->

# Part 6–7

## Share to GitHub and Check It

---

<!-- _class: default -->

![bg right](./images/06-bg-PushToRemote.png)

# Part 6 – Share to GitHub

Now we’ll create a **remote copy** of your Git repository on GitHub.

- Local: `M:\code\COM4402` on University machines
- Remote: `https://github.com/your-username/COM4402` on GitHub

---

<!-- _class: default -->

# Activity: Part 6 (Worksheet)

In PyCharm:

1. Click **Git → GitHub → Share Project on GitHub…**
2. If prompted, log in to GitHub
3. Repository name: **COM4402**
4. Description (optional):
   `All code for COM4402 module`
5. Click **Share / OK**
6. Wait until upload completes

All code for this module should be saved in this **COM4402 repository**.

---

<!-- _class: invert -->

# Part 7

## Verify Commit

---

<!-- _class: default -->

# Part 7 – Check on GitHub

Let’s make sure it worked.

You should now have:

- A **COM4402** repo on GitHub
- A visible `hello.py` file

---

<!-- _class: default -->

# Activity: Part 7 (Worksheet)

In a browser:

1. Go to:
   `https://github.com/<your-username>/COM4402`
2. Confirm:
   - The repository exists
   - `hello.py` is listed
   - Click it to view your code

This is now visible from **any** computer with internet.

---

<!-- _class: heading-funky -->

# Working From Home

## Clone, Code, Commit, Push

---

<!-- _class: default -->

# Working From Home: Overview

At home you will:

1. Install required tools
2. **Clone** the COM4402 repo to your own machine
3. Continue coding
4. Commit and push back to GitHub

Same Git / PyCharm workflow, just a different folder.

---

<!-- _class: default -->

# Tools to Install at Home

You may need:

- **Git for Windows**
  https://git-scm.com/downloads
- **PyCharm Community Edition**
  https://www.jetbrains.com/pycharm/download/
- **Python** (if not already installed)
  https://www.python.org/downloads/

---

<!-- _class: invert -->

![bg right](./images/07-bgGitCloneAtHome.png)

# Part 8

## Cloning

---

<!-- _class: default -->

# Part 8 – Clone at Home

Cloning means:

> “Download a full copy of this Git repo onto this computer.”

You can then:

- Edit code
- Commit changes
- Push back to GitHub

---

<!-- _class: default -->

# Activity: Part 8 (Worksheet)

On your home machine:

1. Open **PyCharm**
2. On welcome screen choose **Get from VCS** / **Get from Version Control**
3. Paste your repo URL, e.g.:
   `https://github.com/<your-username>/COM4402.git`
4. Choose a local path, e.g.:
   `C:\Users\<you>\code\COM4402`
5. Click **Clone**

You now have a local copy to work on at home.

---

<!-- _class: default -->

# Part 9 – Keep Working and Syncing

Your habit for this module:

1. Edit code in PyCharm (uni or home)
2. **Commit** with a meaningful message
3. **Push** to GitHub

We will see:

- A timeline of your work
- Regular, small updates
- Evidence of your learning process

---

<!-- _class: invert -->

# Wrap-Up & Reflection

Today you:

- Created a **COM4402** project on `M:\code\`
- Wrote and ran your first Python file
- Enabled **Git** and made a **commit**
- Shared to **GitHub**
- Learned how to **clone** at home

**Reflection question:**
Why is it helpful for you (and your lecturers) to see a history of many small commits instead of one big “final” commit?
