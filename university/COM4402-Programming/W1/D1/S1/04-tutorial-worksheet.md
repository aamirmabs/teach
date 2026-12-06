# COM4402 – PyCharm + GitHub Worksheet

> Goal: Create a **COM4402** project on the shared drive, put code under Git, and sync with GitHub so you can work at uni and at home.

## Part 0 – Prepare Your Folder (M: Drive)

1. Open **File Explorer**.
2. Go to your **M:** drive.
3. Create a folder named:

   `M:\code\`

4. All code for this module should live somewhere inside this `code` folder.

> **At home:** there is no M: drive. Choose your own folder (e.g. `Documents\code\`) and use it wherever this worksheet says `M:\code\`.

## Part 1 – Create the COM4402 Project in PyCharm

1. Open **PyCharm Community Edition**
   - Download at home:
     https://www.jetbrains.com/pycharm/download/
2. Click **“New Project”**.
3. Set:
   - **Location:** `M:\code\COM4402`
   - **Name:** `COM4402` (PyCharm will use the folder name).
4. Make sure a **Python interpreter** is selected.
5. Click **Create**.

## Part 2 – Create and Run `hello.py`

1. In PyCharm, in the **Project** panel, right‑click `COM4402`.
2. Select **New → Python File**.
3. Name it: `hello.py`.
4. Type:

   ```python
   print("Hello, COM4402!")
   name = input("What is your name? ")
   print("Nice to meet you,", name)
   ```

5. Right‑click in the editor → **Run 'hello'**.
6. Enter your name in the Run window.

## Part 3 – Sign Up for GitHub (Personal Email Only)

1. Go to: https://github.com/
2. Click **Sign up**.
3. Use a **personal email address** (not your university email).
   - Your university email will be deleted after graduation.
4. Choose:
   - A **username** you’re happy to keep.
   - A **password** you will remember.
5. **Save your password securely**:
   - In a password manager,
   - Or written down in a safe place,
   - Or saved in your phone (if you tend to forget).

## Part 4 – Enable Git in COM4402 Project

1. In PyCharm, open your `COM4402` project.
2. On the top menu, click:
   **VCS → Enable Version Control Integration…**
3. Select **Git**, then click **OK**.

## Part 5 – First Commit

1. Make sure `hello.py` is saved.
2. Click **Git → Commit…**
3. Tick `hello.py` in the file list.
4. In **Commit Message**, type:

   `First COM4402 Python program`

5. Click **Commit**.

## Part 6 – Share COM4402 to GitHub

1. In PyCharm, click:
   **Git → GitHub → Share Project on GitHub…**
   - If asked, log in with your GitHub account.
2. Repository name:
   `COM4402`
3. Description (optional):
   `All code for COM4402 module`
4. Click **Share** / **OK**.
5. Wait until the upload finishes.

**Important:**
All code for this module should be saved in this **COM4402 GitHub repository**.
We expect **continuous commits** over the semester (small, frequent saves).

## Part 7 – Check Your Repository Online

1. Open a browser and go to:

   `https://github.com/<your-username>/COM4402`

2. Confirm:
   - The repo exists.
   - `hello.py` is visible.

## Part 8 – Clone the Repository to Your Home Computer

> This lets you continue development **at home**.

### 8.1 Install Tools at Home

- **Git for Windows**:
  https://git-scm.com/downloads
- **PyCharm Community Edition**:
  https://www.jetbrains.com/pycharm/download/
- **Python (if needed)**:
  https://www.python.org/downloads/

### 8.2 Clone the Repo into a New Folder

1. On your home computer, create a folder, e.g.:

   `C:\Users\<you>\code\COM4402-home\` (or similar)

2. Open **PyCharm** at home.
3. On the welcome screen, choose **Get from VCS** (or **Get from Version Control**).
4. In the URL field, paste your repo URL, e.g.:

   `https://github.com/<your-username>/COM4402.git`

5. Choose a local path (e.g. `C:\Users\<you>\code\COM4402`).
6. Click **Clone**.

## Part 9 – Keep Working and Syncing

When you make changes:

1. Modify code in PyCharm.
2. **Commit** with a meaningful message, e.g.:
   - `Add second exercise`
   - `Fix bug in input handling`
3. **Push** to GitHub:
   - **Git → Push…**

Do this:

- At uni (from M:\code\COM4402),
- At home (from your local COM4402 folder).

This creates a continuous history of your work.

**Final reflection:**
Why is it helpful for you (and your lecturers) to see a history of many small commits instead of one giant “final” commit?

What part of this workflow do you think your COM4402 students will find most confusing: setting the M:\ path, the idea of commits, or cloning the repo at home?
