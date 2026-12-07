# Week 5, Day 1 - Granular Lesson Plan & Expanded Problem Bank
**Module:** DAT7417: Programming for Data Analytics (Purely Online / FDL)  
**Schedule:** Monday, 5:00 PM (Purely Online via Zoom)  
**Topic:** Data Visualisation with Matplotlib & Seaborn - Chart Choice, Accessibility & Analytical Commentary  
**Scaffolding Level:** Independent Lab Focus (~30% concise instruction / 70% independent practice)  
**Tooling:** **Google Colab**  
**Aligned Outcomes:** IC4, LO3 (*Interpret and critically evaluate insights from data*)  
**AI Boundary Reminder (Category B):** Use AI to explain a plotting error or a chart-design term, not to write your analysis or reflective commentary.

---

## 0. Supporting Documents & Content Specifications (Upfront Manifest)

1. **`W5_D1_CheatSheet_Matplotlib_Seaborn.md`**
   - *Must Include:* **Analogy:** a chart is a headline for your data; the wrong chart is a misleading headline. Table: question type -> chart (compare categories -> bar; distribution -> histogram or box; relationship -> scatter; trend over time -> line; many correlations -> heatmap). **Progressive Applications:** (1) one `sns.histplot` with a title and axis labels -> (2) `sns.countplot` / `barplot` -> (3) `sns.boxplot` by group -> (4) `sns.scatterplot` with `hue` -> (5) `sns.heatmap(df.corr(numeric_only=True), annot=True)` and a two-panel figure with `plt.subplots`. **Accessibility checklist:** readable title, labelled axes with units, a colour-blind-safe palette (`palette='colorblind'`), no meaning carried by colour alone. **Commentary template:** *What the chart shows -> evidence (a number) -> why it matters -> caution.* *Common Drawbacks* box: unlabelled axes; pie charts with many slices; truncated axes; correlation read as causation; too many charts, so none is explained.
2. **`W5_D1_Starter_Colab.zip`** *(Exclude `.venv/`)* - `starter_notebook.ipynb` with `# TODO` chart cells and self-check cells, `data/clean_students.csv`, `data/clean_appointments.csv`. Students can swap in their own clean dataset.
3. **`W5_D1_Activities_EDA_Visualisation.md`** - 9 tiered problems (**E1–E3**, **M1–M3**, **H1–H3**) + 4 **Self-Study** tasks.
4. **`W5_D1_Solutions_EDA_Visualisation.ipynb`** *(Released at end of Day 1)*
5. **`W5_D1_SelfStudy_More_Chart_Types.md`** *(not taught live; part of the syllabus)* - line charts over time, `pairplot`, `violinplot`, faceting with `col=`, saving figures with `plt.savefig`, with worked examples and 6 practice tasks with answers.
6. **`W5_D2_Portfolio_Finalisation_Checklist.md`** *(Released at end of Day 1; used in the Day 2 support session)* - pre-submission checks for all four parts: design spec present; Python app runs from a clean folder; `pytest` green; SQL database file and saved queries included; notebook runs top to bottom after **Restart and run all**; 4–6 charts each with commentary; reflection about 1,000 words with all themes; AI disclosure signed; screencast 3–5 minutes with audible narration; file names follow `DAT7417_<StudentID>_...`; the `.zip` excludes `.venv/`.

---

## 1. How to Work With the Starter `.zip`
1. Download and **unzip** `W5_D1_Starter_Colab.zip`, open `starter_notebook.ipynb` in Colab, and upload the files in `data/` (or your own clean data).
2. Run the setup cell (imports and a fixed theme), then work through the `# TODO` chart cells.
3. Self-check cells confirm that each figure has a title and axis labels.

---

## 2. Chronological Lesson Flow (Day 1)

| Block | Duration | Focus | Vertical |
| --- | --- | --- | --- |
| **Pre-Session** | 10 mins | Read `W5_D1_PreRead_Matplotlib_Seaborn.md`; open the starter notebook or your own data | 1. Pre-Session Prep |
| **Part 1 - Block 1** | 20 mins | Choose the right chart; accessibility; commentary template + **Walkthrough 11A** (critique a poor chart, then fix it) | 2. Core Content + 3. Cheat Sheet |
| **Part 1 - Block 2** | 50 mins | Independent lab: `E1–E3`, `M1` + live Q&A | 4. Tiered Activities |
| **Break** | 15 mins | Screen break | - |
| **Part 2 - Block 3** | 15 mins | **Walkthrough 11B:** distribution, category and heatmap in Seaborn | 2. Core Content (Walkthrough) |
| **Part 2 - Block 4** | 55 mins | Independent lab: `M2–M3`, `H1–H3` on your Part 3 dataset + live Q&A | 4. Tiered Activities |
| **Wrap-Up** | 10 mins | Release Solutions + Finalisation Checklist + Bridge to Day 2 | 4. Solutions + 5. Portfolio + 6. Bridge |

Live instruction totals about 35 minutes of a roughly 175-minute session.

---

## 3. Part 1 & Part 2 Granular Teaching Content

### Walkthrough 11A: Fix a Poor Chart (Part 1)
Show a truncated-axis bar chart with no labels, then rebuild it: zero-based axis, title, axis labels with units, one sentence of commentary.

### Walkthrough 11B: Three Charts in Seaborn (Part 2)
```python
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(palette='colorblind')
df = pd.read_csv('clean_appointments.csv')

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
sns.histplot(data=df, x='wait_minutes', ax=axes[0])
axes[0].set(title='Waiting time', xlabel='Minutes', ylabel='Appointments')
sns.boxplot(data=df, x='status', y='wait_minutes', ax=axes[1])
axes[1].set(title='Wait by status', xlabel='Status', ylabel='Minutes')
sns.heatmap(df.corr(numeric_only=True), annot=True, ax=axes[2])
axes[2].set(title='Correlations')
plt.tight_layout()
plt.show()
```

---

## 4. Expanded Tiered Activities (`W5_D1_Activities_EDA_Visualisation.md`)

### Easy Tier (One Clear Chart)
1. **E1 - Distribution:** Plot a histogram of one numeric column with title, axis labels and a one-line comment.
2. **E2 - Category Counts:** Plot a labelled bar chart of appointment `status` counts.
3. **E3 - Fix a Chart:** Repair a supplied chart (missing labels, overlapping text, poor colours).

### Medium Tier (Compare and Explain)
1. **M1 - Compare Groups:** Draw a box plot of wait time by clinician specialty and write a three-sentence interpretation using the commentary template.
2. **M2 - Relationship:** Draw a scatter plot of two numeric columns with `hue`, and state whether the pattern is strong, weak or absent.
3. **M3 - Trend:** Group by month, plot a line chart, and mention one caution (for example few data points).

### Hard Tier (Portfolio-Ready Analysis)
1. **H1 - Four-Chart Story:** Build four related charts for your dataset that together answer one question.
2. **H2 - Heatmap With Judgement:** Draw a correlation heatmap and explain two relationships, one of which you decide not to over-interpret.
3. **H3 - Findings Cell:** Write a 150-word markdown conclusion that cites at least three numbers from your charts and one limitation of the data.

---

## 5. Additional Independent Practice Bank (Take-Home)
1. **Self-Study 1 - Chart Critique:** Find a chart in a news article and list three improvements using the accessibility checklist.
2. **Self-Study 2 - Palette Test:** Re-plot one chart in greyscale and check that it is still readable.
3. **Self-Study 3 - More Chart Types:** Work through `W5_D1_SelfStudy_More_Chart_Types.md`.
4. **Self-Study 4 - Reflection Draft:** Write 200 words for the SQL vs NoSQL or ethics part of your reflection, using one concrete example from your own project and the NoSQL and Ethics pack.

---

## 6. Portfolio Milestone & Bridge to Day 2
- **Portfolio Milestone (Week 5, Day 1):** Complete **Part 3 (25%)**: a notebook that runs top to bottom, with 4–6 charts and commentary.
- **Bridge to Day 2 (Saturday, 9:00 AM):** Day 2 is a support session. Run `W5_D2_Portfolio_Finalisation_Checklist.md` on your own work first, note what is missing, and bring questions or book a one-to-one slot.
