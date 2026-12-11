# Setup Guide: Installing Python & PyCharm Community Edition
**Module:** DAT7417 | **Complete Before:** Saturday, 12 December 2026 (9:00 AM)

We use **PyCharm Community Edition** (100% free) for Weeks 1-3 of DAT7417. Follow the steps for your operating system below.

---

## Step 1: Install Python (3.11 or Newer)

### Windows
1. Download the latest Python 3 installer from [python.org/downloads](https://www.python.org/downloads/).
2. Run the installer. **CRITICAL:** Tick the checkbox **"Add python.exe to PATH"** at the bottom before clicking **Install Now**.
3. Open **PowerShell** and run `python --version` to confirm you see `Python 3.11.x` (or newer).

### macOS
1. Download the macOS installer from [python.org/downloads](https://www.python.org/downloads/) and run it.
2. Open **Terminal** and run `python3 --version` to confirm you see `Python 3.11.x` (or newer).

---

## Step 2: Install PyCharm Community Edition

1. Visit [jetbrains.com/pycharm/download](https://www.jetbrains.com/pycharm/download/).
2. Scroll down to **PyCharm Community Edition** (free, open-source - you do **not** need the paid Professional trial).
3. Download and install using the default options:
   - **Windows:** run the `.exe` installer.
   - **macOS:** open the `.dmg` file and drag **PyCharm CE** into **Applications**.

---

## Step 3: Create Your `DAT7417_W1` Project & Test It

1. Open PyCharm and click **New Project**.
2. Set the project location to a clean folder named `DAT7417_W1` (e.g. `Documents/DAT7417_W1`).
3. Leave **Project venv** selected so PyCharm automatically creates a local `.venv` virtual environment, then click **Create**.
4. Right-click the `DAT7417_W1` folder in the left panel -> **New -> Python File** -> name it `hello` (`hello.py`).
5. Type:
   ```python
   print("Hello DAT7417 - Ready for Saturday!")
   ```
6. Run the file:
   - **Windows / Linux:** press `Shift + F10` (or click the green **Play** icon).
   - **macOS:** press `Ctrl + R` (or click the green **Play** icon).
7. Confirm the message appears in the **Run** panel at the bottom.

---

## Common Troubleshooting
- **"No Python interpreter configured":** Go to **Settings / Preferences -> Project -> Python Interpreter -> Add Interpreter -> Add Local Interpreter** and select your Python 3 installation.
- **Forgot to tick "Add python.exe to PATH" (Windows):** Re-run the Python installer, click **Modify**, and tick **Add Python to environment variables**.
- **Still stuck?** Join Saturday's session 10 minutes early or stay for the optional **+60-minute support hour** for one-to-one setup help.
