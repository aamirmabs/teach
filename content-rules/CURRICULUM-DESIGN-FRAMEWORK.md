# Computing Curriculum Design Framework & Quality Evaluation Rubric

**Purpose:** This is a **module-, subject-, and delivery-mode-agnostic** reference specification for designing university computing modules, weekly plans, and granular daily lesson plans (applicable to in-person campus, hybrid, block-taught, or online/FDL delivery).

This file lives on the `soul` branch and is edited there only (see AGENTS.md section 10). Module branches pull it with `git merge main`.

## Instructions for Future Agents
Before creating any new module plan, weekly syllabus, daily lesson plan, or student activity sheet in this repository:
1. **Read this document first**, alongside `AGENTS.md` (for folder nesting, Marp themes, and file naming), `content-rules/PEDAGOGY.md` (how we think about learners and introduce concepts) and `content-rules/CONTENT-WRITING.md` (how decks, code files and sheets are written).
2. **Design from all three entity perspectives** (University, Lecturer, Student) at both the **Module Level** and **Daily Plan Level**, adapting naturally to whatever delivery mode the target module uses.
3. **Follow the Mandatory Daily Plan Structure** below - always opening with the upfront **Supporting Documents & Content Specifications** manifest, including **progressive Simple -> Complex reference applications** and **Real-Life Analogies & Side-by-Side Comparisons ("ELI-Young-Adult")** in atomic cheat sheets, applying **Cross-Platform & Environment Resilience (Windows / macOS / Linux)**, and using the **Downloadable Starter `.zip` + `pytest` Standard** once coding begins.
4. **Self-score your output** using the **Quality Evaluation Metric (Section 7)** before committing. Any plan scoring below the **High Bar (80/100)** must be revised before handoff.
5. **Obey the Repository Editing Safety Rules (Section 8)** whenever you edit, move, or delete existing files.
6. **For any cohort new to programming, also pass the First-Time Coder Readiness Checklist (Section 9).**

---

## 1. Entity 1 - The University / Higher Education Body Perspective
*Focus: Governance, academic standards, constructive alignment, and defensibility.*

- **Module Level:**
  - Anchor every week and assessment component directly to the validated **Learning Outcomes (LOs)** and credit/hour allocation (balancing scheduled contact hours and guided independent study regardless of delivery mode).
  - Apply **selective indicative coverage**: teach core foundational skills synchronously; delegate secondary or contextual indicative topics (e.g., NoSQL, Git, ethics) to guided independent study rather than cramming sessions.
  - Bake in **Assessment Integrity & AI Governance** from Day 1 (e.g., Category B Generative AI boundaries, mandatory disclosure statements, and scalable authentication such as screencasts or `pytest` suites).
  - Ensure **levelness**: Level 7 (PGT) modules must progress beyond syntax into design justification, critical evaluation, and reflective practice.
- **Daily Plan Level:**
  - Explicitly state which LOs and Indicative Content items (IC1-IC5) the session serves.
  - Align reading lists directly with the approved module specification.

---

## 2. Entity 2 - The Lecturer Perspective
*Focus: Live delivery flow, sustainable pacing, reusability, and marking efficiency.*

- **Module Level:**
  - Apply **Graduated Scaffolding (Fading Handholding)**:
    - *Early Phase (e.g., Week 1):* High handholding (~70% guided walkthroughs / 30% practice).
    - *Transition Phase (e.g., Week 2):* Balanced (~50% guided / 50% practice).
    - *Independent Phase (e.g., Weeks 3-5):* Independently managed lab time (~30% concise instruction / 70% active coding, debugging, and clinic support).
  - Use **formal, consistent session labels** (*Part 1* and *Part 2*) and predictable weekly rhythms.
  - Eliminate submission fatigue: avoid micro-dropboxes per session; consolidate hands-on work into downloadable PDF activity sheets and starter `.zip` packs backed by automated `pytest` checks and end-of-session solution releases.
  - **Introduce assessment mechanics early:** teach screencast technique, report formatting, file naming and AI disclosure by Weeks 2-3, so the final week is for finishing rather than first exposure.
- **Daily Plan Level:**
  - Open with a complete **Supporting Documents & Content Specifications** manifest so every cheat sheet, sample dataset/database, activity sheet, starter `.zip`, and solution file is scoped before writing slides.
  - Keep cheat sheets **atomic and topic-specific** (placed right next to the concept being taught, always including **progressive Simple -> Complex reference applications**, **real-life analogies & comparisons**, and a *"Common Drawbacks / Beginner Traps"* section).
  - For multi-layer topics (such as databases or APIs), prefer a **"Start at the End -> Work Backwards -> Build From Scratch"** flow: show a working end-state artifact first (e.g., a populated database alongside its source CSV), let students query/use it, and only then have them build schemas and tables themselves.
  - **Density Rule (Trim Teaching, Grow Handouts):** each Part introduces one concept family. If a session needs more than roughly 50 minutes of live instruction, split the topic across sessions or move explanation into handouts (cheat sheets, query/question packs, worked examples) instead of adding talk time. Students should spend most of a session working, not listening.
  - **Hands-on cadence:** plan a student action (type, predict, fix) at least every 5 to 7 minutes, shown on a consistent "Your Turn" slide, with chat signals so the lecturer can see the room.
  - Include a **Chronological Lesson Flow Table** mapping every block to the 6 verticals (*Pre-Session Prep, Core Content & Walkthrough, Atomic Cheat Sheets, Tiered Activities & Solutions, Take-Home/Portfolio, Bridge to Next Session*).

---

## 3. Entity 3 - The Student Perspective
*Focus: Cognitive load management, clarity, just-in-time rescue, and visible progress.*

- **Module Level:**
  - **Zero-friction onboarding:** Start with language-agnostic problem solving (everyday analogies, IPO tables, execution sheets) before introducing IDE setup and syntax.
  - **Incremental portfolio momentum:** Every week ends with a concrete **Portfolio Milestone** so students build their summative assessment piece by piece.
- **Daily Plan Level:**
  - **Real-Life Analogies & Side-by-Side Comparisons ("ELI-Young-Adult" Standard):** Whenever introducing abstract concepts or competing tools (e.g., `list` vs `tuple` vs `set` vs `dict`; CSV vs JSON vs SQLite), explain them in plain, relatable young-adult terms (not childish ELI5) using everyday mental models paired with a quick side-by-side comparison table.
  - Answer *"What do I do before, during, and after class?"* at a glance.
  - Provide **step-by-step follow-along walkthroughs** (including deliberate error-tracing exercises so tracebacks feel normal).
  - Offer **tiered differentiation** (**Easy** for confidence, **Medium** for core competence, **Hard** for stretch) plus an **Additional Independent Practice Bank** for self-study. Tier by task type: fill in and change, fix broken code, build from blank (see PEDAGOGY.md section 7).
  - Release **Solution Documents** at the end of each session for immediate self-checking, and include a 5-minute **Bridge to Next Session** pre-read/setup task.

---

## 4. Mandatory Daily Plan Blueprint
Every daily plan (`W<n>_D<n>_Granular_Lesson_Plan.md`) must contain these exact sections in order:
1. **Header & Metadata** (Schedule, Delivery Mode, Scaffolding Ratio, Tooling, Aligned LOs, Category B AI Reminder).
2. **Supporting Documents & Content Specifications (Upfront Manifest)** - Exact filename + extensive bulleted content spec for every cheat sheet (with progressive Simple -> Complex reference applications + real-life analogies/comparisons), setup guide, starter `.zip`, activity sheet, and solution file.
3. **How to Work With the Starter `.zip` & Automated Tests** *(De facto standard once coding/testing begins)*.
4. **Chronological Lesson Flow Table** - Block-by-block timeline mapped to the 6 verticals.
5. **Part 1 & Part 2 Granular Teaching Content** - Analogies/comparisons, talking points, code/pseudocode snippets, common drawbacks, and step-by-step follow-along walkthroughs.
6. **Expanded Tiered Activities (Easy / Medium / Hard)** - Minimum 3 varied problems per tier.
7. **Additional Independent Practice Bank (Take-Home)** - Minimum 3 self-study problems.
8. **End-of-Session Solutions Summary, Portfolio Milestone & Bridge to Next Session.**

---

## 5. De Facto Standard: Downloadable Starter `.zip` Packs with `pytest`
Because students may not yet be proficient with GitHub, coding sessions use **downloadable starter `.zip` folders** for in-session and take-home practice.

*Note (transition rule):* In the first sessions, before students meet `pytest`, in-class code is provided as **numbered standalone files** in the session's `code-w<week>-s<session>/` folder (see CONTENT-WRITING.md section 4). Move to the `.zip` + `pytest` pack from the first session that needs automated checks. The transition point is when the session's learning objectives include writing or running tests. If a plan uses `.zip` + `pytest` before students have been introduced to pytest, that is a conflict — fix the plan to use numbered standalone files instead.

### Required `.zip` Structure
- `requirements.txt` - Contains `pytest` (and any session-specific packages).
- Starter `.py` files - Pre-named files with function stubs and docstrings (`# TODO: implement`).
- `test_*.py` files - Pre-written automated `pytest` checks matching the starter stubs.
- Sample data/databases (`data/*.csv`, `data/*.db`) where applicable.
- **CRITICAL RULE:** **Never** include a `.venv/` folder inside the `.zip` (virtual environments are OS- and path-specific and break across Windows/macOS/Linux).

### Standard Student Workflow in PyCharm
1. Download and **extract (unzip)** the session `.zip` folder to a normal directory.
2. Open **PyCharm** -> **File -> Open** -> select the unzipped folder.
3. PyCharm automatically creates a local project `.venv` and detects `requirements.txt`.
4. Click the **"Install requirements"** banner at the top of the editor (or install `pytest` via PyCharm's **Python Packages** tab).
5. Complete the `# TODO` code in the starter `.py` files, then click the **green Play button** next to any `test_*.py` file to verify green checkmarks.

---

## 6. Cross-Platform & Environment Resilience (Windows / macOS / Linux)
Students on personal machines run heterogeneous OS setups (Windows 10/11, macOS Intel/Apple Silicon, Linux). Every module and daily plan must design defensively for cross-platform parity:

- **IDE-First Workflows Over Raw Shell Commands:** Prefer PyCharm's GUI tools (**Python Packages** panel, 1-click **"Install requirements"** banner, green **Play** button) over raw terminal commands.
- **Explicit OS Command & Shortcut Parity:** List Windows/Linux and macOS equivalents side-by-side (`python` / `py` vs. `python3`; `Ctrl+/` vs. `Cmd+/`; `Shift+F10` vs. `Ctrl+R`).
- **OS-Agnostic Paths & Archives:** Never hardcode OS-specific paths (`C:\Users\...` or `/Users/...`); use relative paths or `pathlib.Path`. Exclude `.venv/`, `__pycache__/`, and `.DS_Store` from all `.zip` packs.
- **Common OS Pitfalls Documented Upfront:** Address Windows *"Add Python to PATH"* and hidden file extensions (`script.py.txt`), macOS Command Line Tools prompts, and Linux `python3-venv` / `pip3` packages in setup guides.
- **Emergency Browser Fallback:** Maintain a zero-install fallback (e.g., Google Colab) so a student hitting a local OS/admin-permission blocker can still participate live. The fallback link must be real and tested before class.

---

## 7. Quality Evaluation Metric & Numeric Scoring Rubric (0-100)

Run this rubric against any generated module plan, weekly plan, or daily lesson plan. Score each of the **10 categories from 0 to 10**, then sum the scores for a **Total Quality Score (out of 100)**.

| # | Evaluation Category | Entity | 0-3 (Weak) | 4-7 (Adequate) | 8-10 (Exemplary) | Score (/10) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Constructive Alignment (LOs & Spec)** | University | No LO links or misaligned topics | LOs listed but loosely tied to tasks | Every block, walkthrough, and task explicitly maps to LOs & Portfolio | ___ / 10 |
| 2 | **Selective Indicative & Study Balance** | University | Tries to cram 100% live or ignores independent hours | Reasonable pacing but unclear independent study | Clear split between scheduled core teaching and guided independent study | ___ / 10 |
| 3 | **Assessment & AI Integrity** | University | No assessment link or AI guidance | Mentions portfolio or AI briefly | Concrete weekly portfolio milestone + clear Category B AI & authentication links | ___ / 10 |
| 4 | **Chronological Flow & Pacing** | Lecturer | Unordered topic list | Rough sequence without timing/verticals | Crisp block-by-block chronological table (Part 1 / Part 2) mapped to 6 verticals | ___ / 10 |
| 5 | **Graduated Scaffolding Accuracy** | Lecturer | Same handholding level every week | Mentions scaffolding but tasks don't reflect it | Instruction-to-practice ratio matches the phase (70/30 -> 50/50 -> 30/70) | ___ / 10 |
| 6 | **Upfront Supporting Docs Manifest** | Lecturer | No document list or bundled mega-handout | Lists filenames with 1-line labels | Complete upfront manifest naming atomic, topic-specific files with extensive content specs | ___ / 10 |
| 7 | **Atomic Cheat Sheets, Analogies & Apps** | Student | Generic syntax copy-paste, no traps | Covers syntax with minor notes | Per-topic cheat sheets with ELI-Young-Adult analogies/comparisons, Simple -> Complex apps, OS parity & traps | ___ / 10 |
| 8 | **Walkthrough Depth & Clarity** | Student | High-level summary ("demo a script") | Partial code/steps | Full step-by-step walkthroughs (Start-at-the-End / deliberate error-fixing where appropriate) | ___ / 10 |
| 9 | **Tiered Variety, Starter `.zip` & Self-Study** | Student | 1-2 generic exercises | 1-2 per tier, limited variety | 3+ varied domain problems per tier + 3+ self-study tasks + cross-platform Starter `.zip` (`pytest` + `requirements.txt`) | ___ / 10 |
| 10 | **Pre-Session Prep & Next-Session Bridge** | Student | Starts cold, ends abruptly | Basic homework note | Clear pre-session checklist, end-of-session solution release, and 5-min bridge to next class | ___ / 10 |

### Sum Total & Performance Bars
- **Total Score = Sum of Categories 1-10 (Max 100)**
- **Low Bar (0-59) - Reject / Major Rework:** Missing core verticals, weak alignment, or insufficient detail. Do not commit.
- **Medium Bar (60-79) - Acceptable / Needs Polish:** Structurally sound but lacks depth in problem variety, cheat sheet specs, or walkthrough granularity.
- **High Bar (80-100) - Production-Ready:** Fully aligned across University, Lecturer, and Student perspectives; ready for deployment or downstream agent content generation.

A plan for a first-time-coder cohort must score at least the High Bar **and** pass every item in Section 9.

---

## 8. Repository Editing Safety Rules (Mandatory for Agents)
1. **Read before you write.** Fetch the current file (and check its history) before editing. Never replace a detailed plan with a shorter rewrite; edit in place or append. If a file must shrink, say so and get approval first.
2. **Check the result.** After each write, compare the file size or blob SHA with what you expect. An unexpected drop in size is a red flag; restore from history immediately.
3. **Move by copy, verify, then delete.** To rename or move a folder: create the copies in the new location, confirm unchanged files have identical blob SHAs, and only then delete the originals.
4. **Match the validated module code.** Confirm the module code against the validated module specification (DAT7417, not DAT7317) and keep folder and file names consistent with it.
5. **Keep plans in sync.** The Moodle copy-paste plan and the granular daily plans describe the same sessions. When a topic, Part, bridge, or document name changes in one, change it in the other in the same commit.
6. **Protect `main`, and treat it as the single source of truth for rules.** Module branches never push to `main`; the owner merges. The rule documents (`AGENTS.md`, `CLAUDE.md`, everything in `content-rules/`, and `style-guide/`) are edited on the `soul` branch only and pulled into module branches with `git merge main`. Never edit a copy of them on a module branch.
7. **No unexplained placeholders.** Do not commit a placeholder for an image or link that does not exist. Use a text alternative, or list the item as an owner TODO in the commit summary.
8. **Run before you write.** Run every code sample and quote real output and real error messages.
9. **Renames with limited tools.** When a tool cannot rename or delete in bulk, push the new files and the updated references in one commit, then give the owner a `git rm` script for the old files.

---

## 9. First-Time Coder Readiness Checklist (Pass / Fail)

For any cohort new to programming, every item must pass before a daily plan or deck set is committed. The thinking behind each item is in `content-rules/PEDAGOGY.md`.

- [ ] The plan names the least experienced student and lists exactly what they already know.
- [ ] Concepts are listed in dependency order, and each block introduces one idea.
- [ ] Every new term is explained in plain language before it is named.
- [ ] The first technical session opens with a read-before-you-write program and a short discussion.
- [ ] IDE orientation is taught, not assumed: where to type, where output appears, how to run, how to read an error.
- [ ] A student action (type, predict or fix) happens at least every 5 to 7 minutes.
- [ ] Each concept follows the sequence: analogy, demonstrate, predict, practise, change one thing, break it, name it, check.
- [ ] Fix-it tasks are included, with at least one bug that gives a wrong answer and no error.
- [ ] Checkpoint files exist so a student who falls behind can rejoin.
- [ ] Deferred detail is in support sheets with exercises, and recorded in a deferred-concepts register with a return session.
- [ ] Windows and Mac steps are shown side by side, and a tested no-install fallback exists.
- [ ] Timings are realistic for a beginner, with a buffer and a stated order of what to cut.
- [ ] Provided code files are numbered in order of use, and the decks name them.
- [ ] No em dashes, no unexplained placeholders, and every code sample was run.
