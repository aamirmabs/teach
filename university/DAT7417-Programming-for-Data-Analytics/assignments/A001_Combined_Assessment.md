# Assessment 001: CityRide Data Analysis Portfolio

**Module:** DAT7417 Programming for Data Analytics
**Total marks:** 100
**Learning outcomes:** LO1, LO2, LO3

---

### Learning Outcomes

- **LO1:** Formulate and justify design specifications using appropriate programming methodologies to address complex computational and analytical problems.
- **LO2:** Demonstrate a comprehensive and systematic understanding of programming and testing techniques through the design, implementation, and evaluation of software solutions using a high-level programming language.
- **LO3:** Apply programming and database query techniques to extract, manipulate, and interpret data from relational and document databases, critically evaluating insights derived from these processes.

---

## The scenario (used in every part)

**CityRide** is a city bike-share scheme. Riders unlock a bike at a station, ride, and return it. After each ride they can leave a rating from 1 to 5. CityRide exports ride records and a list of stations as CSV files, but the files are untidy: some names are misspelt, some numbers are missing or impossible, and some rides appear twice.

The manager has three hunches and no evidence:

1. Weekend rides last longer than weekday rides.
2. Some stations get lower ratings than others.
3. Members and casual riders ride for different lengths of time.

You are a junior data analyst. Over this module you will clean the data, store it in a database, answer the hunches and report what you found.

---

## What you will do (overview)

This assessment has 4 parts. Each part builds on the previous one. Here is what you will do, why, and what you will learn.

| Step | What you do | Why | Learning objective |
|---|---|---|---|
| 1 | Write requirements (4 must-do, 2 must-not-do) | Know what the system should and should not do before coding | Translate a scenario into testable requirements |
| 2 | Draw a flowchart | Visualise the process before writing code | Understand decisions and loops as structural elements |
| 3 | Write pseudocode | Bridge design and code | Focus on logic, not syntax |
| 4 | Justify your design (250-300 words) | Explain why, not just how | Articulate technical decisions in writing |
| 5 | Run `generate_data.py` | Create the messy CSV files | Run a Python script; understand file I/O |
| 6 | Finish 8 functions using tests | Clean the data step by step | TDD (red-green), handle invalid data, deduplicate |
| 7 | Write `cityride_report.py` | Compose functions into a program | Pipeline pattern: input → process → output |
| 8 | Clean the stations file in code | Apply cleaning to a second dataset | Cleaning is context-specific |
| 9 | Build a SQLite database | Store clean data for querying | Relational databases, schema, keys |
| 10 | Write 5 SQL queries | Answer the manager's hunches | Aggregation, filtering, joining |
| 11 | Explain two decisions (150-200 words) | Reflect on data quality choices | Cleaning involves judgment |
| 12 | Load data in a Colab notebook | Explore with Pandas | DataFrames, shape, dtypes |
| 13 | Clean the feedback data | Fix a new dataset | Cleaning skills transfer to new data |
| 14 | Explore with Pandas | Answer 3 questions | groupby, value_counts, basic operations |
| 15 | Make 3-4 charts | Visualise findings | Choose chart types, communicate with visuals |
| 16 | Write findings and a data limit | Summarise analysis | Acknowledge data limitations |
| 17 | Record a screencast (10 min) | Demonstrate your work live | Communicate technical work verbally |
| 18 | Write a reflection (1,000 words) | Reflect on learning | Reflection, comparison, ethics, AI honesty |

**The progression:** design → implementation → analysis → reflection. This mirrors a real data analyst's workflow.

---

## Part 1: Design Specification (15 marks)

Design the workflow before you code it. Submit one document with:

1. **Requirements (a short list).** At least 4 things the system must do and 2 things it must not do (for example, it must not change the original files).
2. **A flowchart** of the workflow from "raw CSV" to "answers to the hunches".
3. **Pseudocode** for the cleaning step: load the file, check each row, keep or drop it, save the clean rows.
4. **A justification of 250 to 300 words** explaining your main design choices in your own words.

You do not need to run any code in this part.

### Marking criteria (15 marks)

| Criterion | Marks | What earns the marks |
| --- | --- | --- |
| Requirements | 3 | Clear, specific, linked to the CityRide scenario, includes things the system must not do |
| Flowchart | 4 | Correct symbols, logical order, includes decisions and a loop, easy to follow |
| Pseudocode | 4 | Matches the flowchart, plain steps, covers loading, checking, keeping or dropping and saving |
| Justification | 4 | Explains why you chose these steps and what could go wrong, in your own words |

---

## Part 2: Python and SQL (40 marks)

This part continues the CityRide scenario from Part 1.

### What you are given

The `A001_Part2_Starter` folder contains:

- `generate_data.py`: run it once to create the two messy CSV files in a `data` folder
- `cityride_tools.py`: functions with `# TODO` for you to finish
- `test_cityride_tools.py`: ready-made tests with hints. **Do not edit this file**
- `requirements.txt`: install it so `pytest` works

### Your tasks

**A. Finish the functions.** Run the tests with the green Play button. Read the Hint under each red result, fix one function, run again. Work from the top. Your goal is to make all 14 tests green.

**B. Write a small report script** called `cityride_report.py` that uses your functions to:

1. load the rides file
2. clean it and print how many rows were kept and removed
3. print the average ride length for weekdays and weekends
4. save the clean rows to `cityride_rides_clean.csv`

**C. Tidy the stations file.** Using Python, remove the repeated station, standardise the names with your `standardise_station` function, and replace a blank area with `Unknown`. Save it as `cityride_stations_clean.csv`. All cleaning must be done in code. Do not edit the CSV files by hand.

**D. Build the database.** In DB Browser for SQLite, create a database and import your two clean files. Include a simple schema sketch showing the tables, columns and the key that links them.

**E. Write 5 SQL queries** and save them. They must include `SELECT`, `WHERE`, `GROUP BY`, `ORDER BY`, an aggregate such as `AVG` or `COUNT`, and one `INNER JOIN` between rides and stations. Add one sentence under each query saying what it tells you. Use at least one query to check each hunch from Part 1.

**F. Explain two decisions.** In 150 to 200 words, say why you removed the rows you removed, and what you would check next.

### Evidence to include

- A screenshot of the all-green test run
- Screenshots of your key code with a short explanation
- Screenshots of your queries and results
- Your `.py` files and the `.db` file in a `DAT7417_<StudentID>_CodeAndDB.zip`

### Marking criteria (40 marks)

| Criterion | Marks | What earns the marks |
| --- | --- | --- |
| Python functions and structure | 10 | Functions work, names are clear, short docstrings, tidy layout (PEP 8) |
| Cleaning and report script | 10 | Data cleaned in code, original files untouched, report prints correct figures, 150 to 200 word explanation is clear |
| Testing and debugging | 6 | Tests run, evidence shown, you can describe one bug you found and how a hint helped you fix it |
| SQL database and queries | 10 | Clean import, schema sketch with keys, 5 working queries including an `INNER JOIN` |
| Explaining the results | 4 | Each query has a plain-language sentence and the hunches are addressed |

---

## Part 3: Analysis and Visualisation (25 marks)

This part continues the CityRide scenario. You now work in a Google Colab notebook with NumPy and Pandas.

### What you are given

A third small file from CityRide: `cityride_feedback_messy.csv` (provided on Moodle). It holds rider comments with a ride ID, a date and a short category such as "Bike", "Station" or "App". Like the other files, it has untidy parts.

### Your tasks

1. **Load and look.** Load the file with Pandas. Show its shape, the first rows and the column types.
2. **Clean.** Fix the untidy parts with code: repeated rows, mixed capitalisation, extra spaces and blank values. Add a short text cell saying what you did and why.
3. **Explore.** Use Pandas to answer 3 simple questions, for example how many comments each category has and which category is most common.
4. **Chart.** Make 3 or 4 charts with Matplotlib or Seaborn. Every chart needs a title, axis labels and one sentence below it saying what it shows.
5. **Wrap up.** End with 3 or 4 sentences of findings and one limit of the data.

### Marking criteria (25 marks)

| Criterion | Marks | What earns the marks |
| --- | --- | --- |
| Loading and cleaning | 6 | Data loaded, untidy parts fixed in code, short explanation of choices |
| Exploration | 5 | 3 sensible questions answered with Pandas |
| Charts | 8 | 3 or 4 charts, suitable type, titles and labels present, readable |
| Commentary and organisation | 6 | One sentence under each chart, findings and a limit stated, notebook runs from top to bottom with tidy headings |

---

## Part 4: Reflection and Screencast (20 marks)

### Your tasks

**A. Screencast (up to 10 minutes, MP4).** Record your screen, your face and your voice. Zoom or any recorder you like works. Show:

1. your Python report script running and the clean file it creates
2. the tests running green
3. one of your SQL queries running in DB Browser
4. one chart from your notebook
5. one design decision you made and why

The Week 2 primer practised exactly this on a 60-second clip.

**B. Reflection (about 1,000 words)** in four short sections:

1. **Coding and testing:** what the tests taught you, one bug you fixed and what you would do differently
2. **SQL and NoSQL:** one thing each is good for, using CityRide as the example
3. **Ethics and sustainability:** how data about riders should be handled, based on the self-study pack
4. **AI use:** a declaration of every tool you used, what for, and what you changed afterwards

Support any claim with evidence from your own work. Reference any sources you quote using the university's standard referencing requirement.

### Marking criteria (20 marks)

| Criterion | Marks | What earns the marks |
| --- | --- | --- |
| Screencast demonstration | 6 | Shows all five items, clear voice, readable screen, within 10 minutes |
| Reflection on coding and testing | 5 | Specific examples from your own code and tests, honest about what went wrong |
| SQL vs NoSQL and ethics | 5 | Accurate comparison tied to CityRide, sensible points on data handling |
| AI declaration and writing quality | 4 | Complete honest declaration, clear structure, consistent referencing |

---

## Use of Generative Artificial Intelligence (GAI) Applications in this Assessment

**Selected category: B** (GAI can be used to assist you with the assessment for specific tasks)

| AI Status | Application | Notes |
|---|---|---|
| Category A | No GAI tool is permitted. | While grammar and/or spell checkers may be used to correct individual words and sentences, the use of GAI is not allowed. This is because the learning outcomes require you to produce original assessment work without any GAI assistance. Any GAI outputs which are presented as your own original work/skills and are not authorised and acknowledged will be assessed for academic misconduct. |
| **Category B (selected)** | GAI can be used to assist you with the assessment. Specify tasks. | Grammar and/or spell checkers may be used to correct individual words and sentences. GAI can also be used for specific tasks, e.g. (1) to generate initial ideas which must then be subject to fact checking by authoritative sources, (2) to structure assessments, (3) to generate summary information which should then be put into your own words and referenced. Any GAI outputs which are presented as your own original work/skills and are not authorised and acknowledged will be assessed for academic misconduct. |
| Category C | GAI is an integral part of the assessment and should be used. | Grammar and/or spell checkers may be used to correct individual words and sentences. Your skills in using and evaluating GAI generated content is part of the assessment task in question. GAI generated content should be clearly identified and acknowledged. Any GAI outputs which are presented as your own original work/skills and are not authorised and acknowledged will be assessed for academic misconduct. |

### What you may use AI for

- Explain flowchart symbols, what pseudocode is, error messages, Python or SQL ideas in general terms
- Suggest chart types, explain library documentation
- Check grammar and clarity, or suggest a structure for your reflection
- Generate initial ideas (subject to fact checking)
- Structure your assessment

### What you must not use AI for

- Produce your requirements, flowchart, pseudocode or justification
- Write your functions, queries, cleaning code or explanations
- Edit the CSV files
- Generate your plotting or cleaning code
- Write reflective content, conclusions or interpretations

Reflections and screencasts must be your own.

### AI declaration

Declare any AI use at the end of your document: the tool, what you asked, and what you changed.

---

## Submit

Submit all deliverables as a single portfolio:

- `DAT7417_<StudentID>_Part1.docx` or `.pdf` (design specification)
- `DAT7417_<StudentID>_CodeAndDB.zip` (Python files and database)
- `DAT7417_<StudentID>_Notebook.ipynb` (Colab notebook)
- `DAT7417_<StudentID>_PortfolioReport.docx` and `DAT7417_<StudentID>_Screencast.mp4`

Declare any AI use in your report.