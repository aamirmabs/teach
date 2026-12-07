# Self-Study Pack: More Chart Types
**Module:** DAT7417 | **Released:** Week 5, Day 1 | **Time:** about 40 minutes | **Tool:** Google Colab

In class you built histograms, bar charts, box plots, scatter plots and a heatmap. This pack adds a few more charts and how to save your figures. Use your own clean dataset, or the starter data.

Setup for every example:
```python
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(palette='colorblind')
df = pd.read_csv('clean_appointments.csv')
```

---

## 1. Line chart: change over time
Use when the x-axis is a date or sequence.
```python
df['appt_date'] = pd.to_datetime(df['appt_date'])
monthly = df.groupby(df['appt_date'].dt.to_period('M'))['wait_minutes'].mean().reset_index()
monthly['appt_date'] = monthly['appt_date'].dt.to_timestamp()
sns.lineplot(data=monthly, x='appt_date', y='wait_minutes', marker='o')
plt.title('Average wait by month'); plt.xlabel('Month'); plt.ylabel('Minutes')
plt.show()
```

## 2. Violin plot: distribution shape by group
```python
sns.violinplot(data=df, x='status', y='wait_minutes')
plt.title('Wait time by status'); plt.xlabel('Status'); plt.ylabel('Minutes')
plt.show()
```

## 3. Pair plot: many relationships at once
```python
sns.pairplot(df[['wait_minutes', 'fee']].dropna())
plt.show()
```
Use sparingly; it shows a lot but explains nothing without your commentary.

## 4. Facets: one chart per group
```python
g = sns.displot(data=df, x='wait_minutes', col='status')
g.set_axis_labels('Minutes', 'Appointments')
plt.show()
```

## 5. Saving a figure
```python
fig, ax = plt.subplots(figsize=(6, 4))
sns.histplot(data=df, x='wait_minutes', ax=ax)
ax.set(title='Waiting time', xlabel='Minutes', ylabel='Appointments')
fig.savefig('wait_hist.png', dpi=150, bbox_inches='tight')
```
Saved files appear in the Colab Files panel and vanish when the session ends, so download what you need.

---

## Practice Tasks
1. Plot a line chart of a count per month and add one sentence of commentary.
2. Draw a violin plot for a numeric column by a category. When is it better than a box plot?
3. Make a two-column facet of a histogram split by a two-valued category.
4. Save any chart as a PNG and open it from the Files panel.
5. Take one chart and change the palette to a colour-blind-safe one. Check it in greyscale.
6. Choose one chart type you have learned and name a situation where it would mislead.

**Hints:** (1) group, count, then `sns.lineplot`; (2) violins show the full shape, boxes show summary points, but violins can confuse new readers; (3) `col=` creates the columns; (6) pie charts with many slices, truncated bar axes and dual axes are common culprits.

**Common drawbacks:** dates left as text, so the line chart orders badly; too many facets to read; savefig after `plt.show()` saves an empty figure in some setups (save first, or use the `fig` object).
