# Using the diagrams.net Plugin in PyCharm for Flowcharts

> All **assignment flowcharts** must be created **inside PyCharm** using the diagrams.net plugin, and the `.drawio*` files must be **committed to your Git repository**.

---

## 1. What the Plugin Does

The diagrams.net (draw.io) plugin lets you:

- Create and edit diagrams directly **inside PyCharm**
- Save diagrams as `.drawio.svg`, `.drawio.png`, or `.drawio.xml` so they live in your project
- Version-control your diagrams alongside your **code** (Git)

This is ideal for **flowcharts** required in COM4402 assignments.

---

## 2. Install the diagrams.net Plugin in PyCharm

### 2.1 From the JetBrains Marketplace

![Plugin Marketplace Page](./images/2-pluginWebpage.png)

1. Open PyCharm.
2. Go to
   `File → Settings…` (Windows/Linux) or `PyCharm → Preferences…` (macOS) or use `Ctrl + Alt + S`.
3. In the sidebar, select:
   `Plugins → Marketplace`.
4. In the search bar, type:
   `diagrams.net` or `draw.io`.
5. Find something like:
   **“Diagrams.net Integration”** (by docToolchain).
   Plugin page (for reference):
   <https://plugins.jetbrains.com/plugin/15635-diagrams-net-integration>
   ![Search for "diagram"](./images/3-pluginInsInSettings.png)
6. Click **Install**.
7. Restart PyCharm when prompted.

> If you don’t see the plugin, check you’re online and that you’re using a reasonably recent PyCharm version.

---

## 3. Enabling the Plugin (If Disabled)

If the plugin is installed but inactive:

1. Go to `File → Settings… → Plugins`.
2. Open the **Installed** tab.
3. Find **Diagrams.net Integration**.
4. Tick the checkbox to enable it.
5. Restart PyCharm.

---

## 4. Creating a New diagrams.net Diagram in PyCharm

Typical workflow:

1. In the **Project** tool window, right-click the folder where you want the diagram (e.g. `docs/` or `design/`).
2. Choose **New → File**.
   ![Create a new file](./images/4-newFile.png)
3. Name it something like:
   `flowchart_assignment1.drawio.svg`
   or
   `login_flowchart.drawio.png`.
   ![Set new flowchart file name](./images/5-fileName.png)
4. Press **Enter**. PyCharm should open the file using the diagrams.net editor.
5. Use the diagrams.net UI to draw your flowchart.
6. Click **Save** in the editor (or `Ctrl+S` / `Cmd+S`).

The diagram is now a normal file in your project and can be **committed to Git**.

---

## 5. Keyboard Shortcuts & Useful Actions

Shortcuts can vary by OS and keymap, but some common ones:

- **Open Settings**:
  `Ctrl + Alt + S` (Windows/Linux)
  `Cmd + ,` (macOS)
- **Save diagram**:
  `Ctrl + S` (Windows/Linux)
  `Cmd + S` (macOS)
- **Undo / Redo in diagrams.net**:
  `Ctrl + Z` / `Ctrl + Y` (or `Ctrl + Shift + Z`)
  `Cmd + Z` / `Cmd + Shift + Z` (macOS)

Inside diagrams.net itself, you can also use:

- Duplicate shapes: `Ctrl + D` / `Cmd + D`
- Zoom in/out: `Ctrl + Mousewheel`

> You can customise keymaps in PyCharm:
> `File → Settings… → Keymap` (or `PyCharm → Preferences… → Keymap` on macOS).[7][10]

---

## 6. Flowcharts for COM4402 Assignments

Module requirements:

- All **flowcharts** for COM4402 assignments must be:
  - Created using **diagrams.net inside PyCharm**
  - Saved as `.drawio.svg` / `.drawio.png` / `.drawio.xml` **inside your project**
  - **Committed to your Git repository** along with your code

When you push to GitHub / GitLab:

- The diagrams are versioned with the rest of your work.
- Tutors can review how your design evolves over time.

---

## 8. Quick Checklist Before Submission

- [ ] diagrams.net plugin installed and enabled in PyCharm
- [ ] All required flowcharts created as `.drawio*` files
- [ ] Flowchart files are inside your project folder (not on Desktop / Downloads)
- [ ] Changes committed (`git commit`) and pushed (`git push`) to your repo
- [ ] Repository contains both **code** and **diagrams**

If any of these are missing, fix them **before** the assignment deadline.
