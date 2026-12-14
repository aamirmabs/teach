# Assessment 001, Part 1: Design Specification
**Weight:** 15% of the module | **Learning outcome:** LO1 | **Deadline:** shown in your Moodle dropbox

## The scenario (used in every part)

**CityRide** is a city bike-share scheme. Riders unlock a bike at a station, ride, and return it. After each ride they can leave a rating from 1 to 5. CityRide exports ride records and a list of stations as CSV files, but the files are untidy: some names are misspelt, some numbers are missing or impossible, and some rides appear twice.

The manager has three hunches and no evidence:

1. Weekend rides last longer than weekday rides.
2. Some stations get lower ratings than others.
3. Members and casual riders ride for different lengths of time.

You are a junior data analyst. Over this module you will clean the data, store it in a database, answer the hunches and report what you found.

## Your task in Part 1

Design the workflow before you code it. Submit one document with:

1. **Requirements (a short list).** At least 4 things the system must do and 2 things it must not do (for example, it must not change the original files).
2. **A flowchart** of the workflow from "raw CSV" to "answers to the hunches".
3. **Pseudocode** for the cleaning step: load the file, check each row, keep or drop it, save the clean rows.
4. **A justification of 250 to 300 words** explaining your main design choices in your own words.

You do not need to run any code in this part.

## Marking criteria (100 marks)

| Criterion | Marks | What earns the marks |
| --- | --- | --- |
| Requirements | 20 | Clear, specific, linked to the CityRide scenario, includes things the system must not do |
| Flowchart | 30 | Correct symbols, logical order, includes decisions and a loop, easy to follow |
| Pseudocode | 25 | Matches the flowchart, plain steps, covers loading, checking, keeping or dropping and saving |
| Justification | 25 | Explains why you chose these steps and what could go wrong, in your own words |

## Using AI (Category B)

You **may** ask AI to explain flowchart symbols or what pseudocode is, and to check your spelling and grammar.

You **must not** use AI to produce your requirements, flowchart, pseudocode or justification, or to write sentences you submit as your own.

Declare any AI use at the end of your document: the tool, what you asked, and what you changed.

## Submit

One document named `DAT7417_<StudentID>_Part1.docx` or `.pdf`.
