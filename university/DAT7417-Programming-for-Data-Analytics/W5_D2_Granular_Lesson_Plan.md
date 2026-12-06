# Week 5, Day 2 — Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Saturday, 9:00 AM (+ Optional 60-Minute Portfolio Clinic)  
**Topic:** Part 1 — NoSQL & Ethics Overview (short debrief of independent study); Part 2 — Data Visualisation with Matplotlib & Seaborn  
**Scaffolding Level:** Independent Lab Focus (~30% concise instruction / 70% independent practice and clinic support)  
**Tooling:** **Google Colab**  
**Aligned Outcomes:** IC4, IC5, LO3 (*Document database principles; ethical and sustainable data handling; interpret and critically evaluate insights*)  
**AI Boundary Reminder (Category B):** Use AI to explain a plotting error or a chart-design term, not to write your analysis or reflective commentary.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W5_D2_CheatSheet_NoSQL_and_Ethics_Overview.md`**
   - *Purpose:* Two-page overview that supports the guided independent-study pack. Teaching time is short; this handout carries the content.
   - *Must Include:*
     - **Real-Life Analogy & Comparison ("ELI-Young-Adult"):** a relational database is a filing cabinet with fixed forms; a document database is a folder of flexible packing lists where each can have different fields. Table: relational vs document on structure, joins, flexibility, consistency and typical use.
     - **Worked example:** one patient record as a nested JSON document beside the same data as three SQL tables.
     - **Ethics and sustainability checklist:** what personal data is, GDPR principles in plain terms (lawful use, minimum data, accuracy, limited storage, security; UK GDPR and the Data Protection Act 2018 for UK-based work), anonymisation vs pseudonymisation, bias in data, and sustainable practice (store and process only what you need, delete test data, avoid needless re-runs).
     - **Reflection prompts (5):** one for each Part 4 theme, feeding the SQL vs NoSQL and ethics sections.
     - *"Common Drawbacks"* box: assuming NoSQL means no structure; treating anonymised data as risk-free; claiming ethics without naming a specific action in your own project.
2. **`W5_D2_CheatSheet_Matplotlib_Seaborn.md`**
   - *Purpose:* Atomic reference for choosing and building clear charts.
   - *Must Include:*
     - **Real-Life Analogy & Comparison:** a chart is a headline for your data; the wrong chart is a misleading headline. Table: question type -> chart (compare categories -> bar; show distribution -> histogram or box; relationship -> scatter; trend over time -> line; many correlations -> heatmap).
     - **Progressive Applications (Simple -> Complex):** (1) one `sns.histplot` with a title and axis labels -> (2) `sns.countplot` / `barplot` -> (3) `sns.boxplot` by group -> (4) `sns.scatterplot` with `hue` -> (5) `sns.heatmap(df.corr(numeric_only=True), annot=True)` and a two-panel figure with `plt.subplots`.
     - **Accessibility checklist:** readable title, labelled axes with units, a colour-blind-safe palette (`palette="colorblind"`), no meaning carried by colour alone, legible font sizes.
     - **Commentary template:** *What the chart shows -> evidence (a number) -> why it matters -> caution.*
     - *"Common Drawbacks"* box: unlabelled axes; pie charts with many slices; truncated axes that exaggerate differences; correlation read as causation; too many charts, so none is explained.
3. **`W5_D2_Starter_Colab.zip`** *(Exclude `.venv/`)* — `starter_notebook.ipynb` with `# TODO` chart cells and self-check cells, `data/clean_students.csv` and `data/clean_appointments.csv`.
4. **`W5_D2_Activities_EDA_Visualisation.md`** — 9 tiered problems (**E1–E3**, **M1–M3**, **H1–H3**) + 4 **Self-Study** tasks.
5. **`W5_D2_Solutions_EDA_Visualisation.ipynb`** *(Released at end of Day 2)*
6. **`W5_D2_Portfolio_Finalisation_Checklist.md`** *(Replaces a bridge; there is no Week 6)* — pre-submission checks for all four parts: design spec present; app runs from a clean folder; `pytest` green; database file included; notebook runs top to bottom after **Restart and run all**; 4–6 charts each with commentary; reflection about 1,000 words with all four themes; AI disclosure signed; screencast 3–5 minutes with audible narration; file names follow `DAT7417_<StudentID>_...`; the `.zip` excludes `.venv/`.

---

## 1. How to Work With the Starter `.zip` & Automated Tests
1. Download and **unzip** `W5_D2_Starter_Colab.zip`, open `starter_notebook.ipynb` in Colab, and upload the files in `data/`.
2. Run the setup cell (imports and a fixed theme), then work through the `# TODO` chart cells.
3. Self-check cells confirm that each figure has a title and axis labels.
4. Colab runs in the browser, so no local install can block anyone.

---

## 2. Chronological Lesson Flow (Day 2)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Finish the NoSQL and ethics reading pack; read `W5_D2_PreRead_Matplotlib_Seaborn.md`; open the starter notebook | 1. Pre-Session Prep |
| **Part 1 — Block 1** | 20 mins | **NoSQL and Ethics Debrief:** relational vs document comparison; one GDPR example from each student's own data; share one reflection prompt answer | 2. Core Content + 3. Cheat Sheet |
| **Part 1 — Block 2** | 10 mins | Quick write: 3 sentences for your reflection on SQL vs NoSQL or ethics | 5. Take-Home / Portfolio |
| **Break** | 15 mins | Screen break | — |
| **Part 2 — Block 3** | 20 mins | Choose the right chart; accessibility; commentary template + **Walkthrough 11A** (critique a poor chart, then fix it) | 2. Core Content + 3. Cheat Sheet |
| **Part 2 — Block 4** | 15 mins | **Walkthrough 11B:** distribution, category and heatmap in Seaborn | 2. Core Content (Walkthrough) |
| **Part 2 — Block 5** | 50 mins | Independent lab: `E1–E3`, `M1–M3`, `H1–H3` on your Part 3 dataset + live Q&A | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release Solutions + Finalisation Checklist + how to submit | 4. Solutions + 5. Portfolio |
| **+60-Min Portfolio Clinic** | +60 mins | One-to-one or small-group checks of any portfolio part: run the app, check the notebook, rehearse the screencast | Extended Support |

The live NoSQL and ethics teaching is 20 minutes; the rest of the topic is carried by the handout and your own reading.

---

## 3. Part 1 & Part 2 Granular Teaching Content

### Comparison: Relational vs Document Data

| Aspect | Relational (SQLite) | Document (JSON / NoSQL) |
| --- | --- | --- |
| Analogy | Filing cabinet with fixed forms | Folder of flexible packing lists |
| Structure | Fixed columns, defined in advance | Each document can differ |
| Links | `JOIN` on keys | Nested data or references |
| Strong at | Consistent records, summaries | Changing, nested data |

### Walkthrough 11A: Fix a Poor Chart (Part 2)
Show a truncated-axis bar chart with no labels, then rebuild it: zero-based axis, title, axis labels with units, one sentence of commentary.

### Walkthrough 11B: Three Charts in Seaborn (Part 2)
```python
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(palette="colorblind")
df = pd.read_csv("clean_appointments.csv")

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
sns.histplot(data=df, x="wait_minutes", ax=axes[0])
axes[0].set(title="Waiting time", xlabel="Minutes", ylabel="Appointments")
sns.boxplot(data=df, x="status", y="wait_minutes", ax=axes[1])
axes[1].set(title="Wait by status", xlabel="Status", ylabel="Minutes")
sns.heatmap(df.corr(numeric_only=True), annot=True, ax=axes[2])
axes[2].set(title="Correlations")
plt.tight_layout()
plt.show()
```

---

## 4. Expanded Tiered Activities (`W5_D2_Activities_EDA_Visualisation.md`)

### Easy Tier (One Clear Chart)
1. **E1 — Distribution:** Plot a histogram of one numeric column with title, axis labels and a one-line comment.
2. **E2 — Category Counts:** Plot a labelled bar chart of appointment `status` counts.
3. **E3 — Fix a Chart:** Repair a supplied chart (missing labels, rotated overlapping text, poor colours).

### Medium Tier (Compare and Explain)
1. **M1 — Compare Groups:** Draw a box plot of wait time by clinician specialty and write a three-sentence interpretation using the commentary template.
2. **M2 — Relationship:** Draw a scatter plot of two numeric columns with `hue`, and state whether the pattern is strong, weak or absent.
3. **M3 — Trend:** Group by month, plot a line chart, and mention one caution (for example few data points).

### Hard Tier (Portfolio-Ready Analysis)
1. **H1 — Four-Chart Story:** Build four related charts for your dataset that together answer one question.
2. **H2 — Heatmap With Judgement:** Draw a correlation heatmap and explain two relationships, one of which you decide not to over-interpret.
3. **H3 — Findings Cell:** Write a 150-word markdown conclusion that cites at least three numbers from your charts and one limitation of the data.

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 — Chart Critique:** Find a chart in a news article and list three improvements using the accessibility checklist.
2. **Self-Study 2 — Palette Test:** Re-plot one chart in greyscale and check that it is still readable.
3. **Self-Study 3 — Ethics Audit:** List the personal fields in your dataset and state what you removed, masked or kept, with a reason for each.
4. **Self-Study 4 — Reflection Draft:** Write 200 words for the SQL vs NoSQL part of your reflection, using one concrete example from your own project.

---

## 6. Portfolio Milestone & Submission
- **Portfolio Milestone (Week 5):** Complete **Part 3 (25%)**, finalise **Part 2** and **Part 4** (about 1,000-word reflection plus the 3–5 minute screencast), run `W5_D2_Portfolio_Finalisation_Checklist.md`, and submit **Assessment 001** using the file-naming standard in `W3_D2_Portfolio_Report_and_AI_Disclosure.md`.
- **Bridge:** This is the final session. Use the clinic for any last checks before you submit.
