# Self-Study Pack: NoSQL & Data Ethics
**Module:** DAT7417 | **Released:** Week 4, Day 2 | **Time:** about 45 minutes | **Feeds:** Assessment 001 Part 4 (reflection)

This topic is not taught live, but it is part of the module. Read it at your own pace, then write three sentences for each reflection prompt at the end. Those notes become the raw material for your Part 4 reflection.

---

## Part A: Relational vs Document Databases (about 20 minutes)

### The analogy
A **relational database** (like SQLite) is a filing cabinet of fixed forms. Every patient form has the same boxes, and forms link to each other by ID number. A **document database** is a folder of flexible packing lists. Each list holds everything about one thing, and two lists in the same folder can have different fields.

### The same data, two ways
Relational (three tables, linked by IDs):

| patients | | | clinicians | | appointments | | |
| --- | --- | --- | --- | --- | --- | --- | --- |
| patient_id | name | | clinician_id | name | appt_id | patient_id | clinician_id |
| 7 | Asha Khan | | 3 | Dr Lee | 101 | 7 | 3 |

Document (one nested JSON record):
```json
{
  "patient_id": 7,
  "name": "Asha Khan",
  "appointments": [
    {"appt_id": 101, "clinician": "Dr Lee", "wait_minutes": 12}
  ]
}
```

### Comparison

| Aspect | Relational (SQLite) | Document (JSON / NoSQL) |
| --- | --- | --- |
| Structure | Fixed columns, defined in advance | Each document can differ |
| Links | `JOIN` on keys | Nested inside, or referenced by ID |
| Consistency | Rules enforced by the database (keys, constraints) | Often left to the application |
| Strong at | Consistent records, flexible summaries across tables | One read returns a whole self-contained record; changing shapes |
| Weak at | Awkward for deeply nested or changing data | Data can be duplicated; cross-record summaries are harder |

Two points to remember. First, NoSQL does not mean no structure: the structure is held in each document or in your code instead of in the database. Second, you already use the document idea: a `.json` file from Week 3 is a one-document store.

### Try it (10 minutes)
1. Take one row of `clinic.db` joined to its clinician. Write it as a nested JSON document by hand.
2. Write one question that is easy in SQL (for example average wait by specialty across all patients) and one that is easy with documents (print everything about one patient).
3. Load your JSON in Python with `json.load()` (Week 3) and print one nested value.

---

## Part B: Data Ethics & UK GDPR in Plain Terms (about 20 minutes)

**Personal data** is any information about a person who can be identified, directly or indirectly (a name, an ID number, a postcode combined with other details).

The UK GDPR sets out **seven principles**, in the ICO's wording:

| Principle | In plain terms | What it means for your project |
| --- | --- | --- |
| Lawfulness, fairness, transparency | Use data legally, fairly and openly | Only use data you are allowed to use; say what you did with it |
| Purpose limitation | Use it for the reason you collected it | Do not reuse a dataset for an unrelated purpose |
| Data minimisation | Collect only what you need | Drop columns you do not need (names, full postcodes) |
| Accuracy | Keep it correct and up to date | Clean errors; record how you did it |
| Storage limitation | Keep it only as long as needed | Delete test copies when finished |
| Integrity and confidentiality (security) | Keep it safe | Do not upload personal data to public places; limit who has the files |
| Accountability | Be able to show you complied | Keep a change log, as you do in Week 4 |

### Anonymisation vs pseudonymisation
- **Anonymisation** means people can no longer be identified by any means reasonably likely to be used. Properly anonymised data falls outside data protection law.
- **Pseudonymisation** replaces identifiers (for example a name becomes a code) and keeps the key separately. It reduces risk, but pseudonymised data is still personal data wherever someone holds the extra information.
- Common mistake: swapping names for IDs and calling it anonymous. If you still hold the key, it is not.

### Bias and sustainable practice
- **Bias:** ask who is missing from your data, and whether a pattern could reflect how the data was collected rather than the real world.
- **Sustainable practice:** store and process only what you need, delete test data, avoid needless re-runs of heavy notebooks, and prefer small samples while developing.

### Try it (10 minutes)
List every column in your Part 3 dataset. Mark each as personal, possibly identifying when combined, or not personal. For each personal column, write remove, mask or keep, with a one-line reason.

---

## Part C: Reflection Prompts (3 sentences each)
1. **Coding and testing:** Describe one bug that a test caught in your own code and what it taught you.
2. **SQL vs NoSQL:** Name one part of your project better suited to tables and one better suited to documents. Why?
3. **Ethics:** Which GDPR principle matters most for your dataset, and what specific action did you take about it?
4. **Sustainability:** Name one choice that reduced unnecessary data or processing in your project.
5. **AI use:** What did you use AI for, what did you change afterwards, and what did you do yourself?

**Common drawbacks:** assuming NoSQL has no structure; treating pseudonymised data as risk-free; claiming ethics without naming a specific action in your own project.

**Optional debrief:** bring your answers to the Week 5 Day 2 support session if you want feedback.
