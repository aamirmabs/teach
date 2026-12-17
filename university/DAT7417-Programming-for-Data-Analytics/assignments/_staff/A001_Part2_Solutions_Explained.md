# CityRide Part 2: Solutions Explained

*This document is released to students after the module ends. It explains what each function does, why, and how to approach it. Multiple valid approaches are shown.*

---

## Overview

The goal of Part 2 is to clean messy CityRide data using Python, load it into a database, and write SQL queries. You wrote 8 functions in `cityride_tools.py`. Here is what each one does, why it matters, and how you might approach it differently.

---

## 1. standardise_station(raw)

**What it does:** Takes a messy station name and returns the correct spelling, or `None` if it cannot be recognised.

**Why it matters:** The raw data has typos (`Cental`, `Rivrside`), case differences (`central` vs `Central`), and extra spaces (`  CENTRAL `). Without standardising, you cannot group rides by station in SQL.

**Approach used:**
```python
key = raw.strip().lower()
return KNOWN_STATIONS.get(key)
```

**How it works:**
1. `strip()` removes spaces at both ends.
2. `lower()` makes everything lowercase so `CENTRAL` and `central` become the same key.
3. `.get(key)` looks the key up in the `KNOWN_STATIONS` dictionary. If the key is not there (blank, unknown, typo not in the list), it returns `None`.

**Alternative approaches:**
- You could use `if key in KNOWN_STATIONS: return KNOWN_STATIONS[key]` instead of `.get()`. Both work; `.get()` is shorter.
- You could use `try/except KeyError`, but that is overkill for a dictionary lookup.
- You could build the dictionary with all possible misspellings, but the test data only has the ones listed.

**Common pitfalls:**
- Forgetting to `strip()` before `lower()`. If you do `lower()` first, `"  CENTRAL "` becomes `"  central "` and the lookup fails.
- Returning the raw text instead of `None` for unknown stations. The tests expect `None`.
- Forgetting to return the result. A function that computes the value but does not `return` it gives `None`.

---

## 2. standardise_day_type(raw)

**What it does:** Same idea as `standardise_station`, but for day types. Returns `'Weekday'` or `'Weekend'`, or `None`.

**Why it matters:** The raw data has `WEEKDAY`, `Wkend`, and `Weekend`. SQL queries grouping by day type need consistent values.

**Approach used:**
```python
return DAY_TYPES.get(raw.strip().lower())
```

This is a one-liner because the pattern is identical to `standardise_station`. The only difference is the dictionary.

**Alternative approaches:**
- You could combine both functions into one generic function that takes a dictionary as a parameter. That would reduce duplication, but the assessment asks for two separate functions.
- You could use `if/elif` chains instead of a dictionary. That works but is harder to maintain when you add new spellings.

**Common pitfalls:**
- Same as `standardise_station`: forgetting to strip, returning raw text, forgetting to return.

---

## 3. parse_duration(text)

**What it does:** Converts a text duration into a number (float). Returns `None` if the text is blank, not a number, zero or negative.

**Why it matters:** The raw data has `"abc"`, `"-5"`, and `""` in the duration column. These cannot be averaged or compared. Converting to `None` lets `clean_rides` drop those rows.

**Approach used:**
```python
try:
    minutes = float(text)
except ValueError:
    return None
if minutes <= 0:
    return None
return minutes
```

**How it works:**
1. `try: float(text)` attempts the conversion. If the text is `"abc"` or `""`, Python raises `ValueError`.
2. `except ValueError: return None` catches that error and returns `None`.
3. If conversion succeeds, check the number. Zero and negative durations are invalid, so return `None`.
4. Otherwise, return the number.

**Alternative approaches:**
- You could check `if text == ""` before trying `float()`, but `float("")` already raises `ValueError`, so the try/except handles it.
- You could use a regex to validate the text first, but that is more complex and unnecessary.
- You could catch `Exception` instead of `ValueError`, but that is too broad and hides bugs.

**Common pitfalls:**
- Catching `Exception` instead of `ValueError`. This hides real errors.
- Forgetting to check for zero and negative numbers. `float("-5")` succeeds but `-5` is not a valid ride length.
- Returning the string instead of the float. The test expects `23.0`, not `"23"`.

---

## 4. parse_rating(text)

**What it does:** Same pattern as `parse_duration`, but for ratings. Returns an int from 1 to 5, or `None`.

**Why it matters:** The raw data has `"9"`, `"0"`, and `""` in the rating column. Ratings outside 1-5 are invalid.

**Approach used:**
```python
try:
    rating = int(text)
except ValueError:
    return None
if rating < 1 or rating > 5:
    return None
return rating
```

**Alternative approaches:**
- You could use `float()` and then check if it is a whole number, but the spec says ratings are 1 to 5, so `int()` is correct.
- You could check `if 1 <= rating <= 5` using Python's chained comparison. This is equivalent and slightly more readable.

**Common pitfalls:**
- Using `float()` instead of `int()`. The test expects `4` (int), not `4.0` (float).
- Forgetting to handle blank strings. `int("")` raises `ValueError`, which the try/except catches.

---

## 5. load_rides(csv_path)

**What it does:** Reads a CSV file and returns every row as a list of dictionaries.

**Why it matters:** This is the entry point for all cleaning. Without loading the data, you cannot do anything else.

**Approach used:**
```python
with Path(csv_path).open(encoding="utf-8", newline="") as f:
    return list(csv.DictReader(f))
```

**How it works:**
1. `Path(csv_path)` converts the path to a `Path` object.
2. `.open(...)` opens the file. `encoding="utf-8"` handles any special characters. `newline=""` is required by `csv` to prevent double newlines on Windows.
3. `csv.DictReader(f)` reads the header row and creates one dictionary per data row, using the header names as keys.
4. `list(...)` converts the reader (which is an iterator) into a list so you can use it multiple times.

**Alternative approaches:**
- You could use `csv.reader` instead of `DictReader`, but then you would need to map column indices manually. `DictReader` is much cleaner.
- You could use Pandas (`pd.read_csv`), but the assessment asks for the `csv` module.
- You could open the file with `open()` instead of `Path().open()`. Both work; `Path` is more modern.

**Common pitfalls:**
- Forgetting `newline=""`. On Windows, this can cause blank lines between rows.
- Forgetting `list()`. `DictReader` is a one-use iterator; if you do not convert it to a list, you can only loop over it once.
- Not specifying `encoding="utf-8"`. The default encoding varies by operating system.

---

## 6. clean_rides(raw_rows)

**What it does:** Takes a list of raw rows and returns `(clean_rows, removed_count)`. Keeps the first row for each `ride_id`. Drops rows with invalid station, day type, duration or rating. Clean rows hold the tidy values.

**Why it matters:** This is the core cleaning function. Everything else depends on it.

**Approach used:**
```python
clean_rows = []
seen_ids = set()
for row in raw_rows:
    if row["ride_id"] in seen_ids:
        continue
    seen_ids.add(row["ride_id"])
    station = standardise_station(row["station"])
    day_type = standardise_day_type(row["day_type"])
    duration = parse_duration(row["duration_min"])
    rating = parse_rating(row["rating"])
    if None in (station, day_type, duration, rating):
        continue
    clean_rows.append({
        "ride_id": row["ride_id"],
        "station": station,
        "rider_type": row["rider_type"].strip().title(),
        "bike_type": row["bike_type"].strip().title(),
        "day_type": day_type,
        "duration_min": duration,
        "rating": rating,
    })
return clean_rows, len(raw_rows) - len(clean_rows)
```

**How it works:**
1. `seen_ids` is a set that tracks which ride IDs have been kept. Sets give O(1) lookup.
2. For each row, check if the `ride_id` is already in `seen_ids`. If so, skip it (duplicate).
3. Add the `ride_id` to `seen_ids`.
4. Call the helper functions to standardise and validate each field.
5. `if None in (station, day_type, duration, rating)` checks if any field is invalid. If so, skip the row.
6. Build a new dictionary with the clean values. Note that `rider_type` and `bike_type` are stripped and title-cased even though they are not validated (the spec does not ask us to reject them).
7. `removed_count` is `len(raw_rows) - len(clean_rows)`. This counts both duplicates and invalid rows.

**Alternative approaches:**
- You could use a dictionary keyed by `ride_id` instead of a set. `seen = {}` and `if ride_id in seen: continue`. The set is slightly more efficient and clearer.
- You could check each field with separate `if` statements instead of `if None in (...)`. Both work; the tuple check is more concise.
- You could count removed rows incrementally (`removed += 1`) instead of computing the difference at the end. Both give the same result.

**Common pitfalls:**
- Checking duplicates after validation instead of before. If you validate first and then check duplicates, a duplicate with invalid data might be counted as "removed for invalid" instead of "removed for duplicate". The order matters for the count but the final count is the same.
- Forgetting to store the cleaned values (e.g., storing `row["station"]` instead of `station`). The test checks `clean[0]["station"] == "Central"`.
- Forgetting to strip and title-case `rider_type` and `bike_type`. The test does not check this directly, but the SQL queries and reports expect clean values.

---

## 7. average_duration(rows, day_type)

**What it does:** Returns the average duration for a given day type, rounded to 1 decimal place. Returns `0.0` if there are no matching rows.

**Why it matters:** This answers the manager's first hunch: "Do weekend rides last longer than weekday rides?"

**Approach used:**
```python
durations = [r["duration_min"] for r in rows if r["day_type"] == day_type]
if not durations:
    return 0.0
return round(sum(durations) / len(durations), 1)
```

**How it works:**
1. A list comprehension filters rows by `day_type` and extracts `duration_min`.
2. `if not durations` checks for an empty list. Division by zero would crash, so return `0.0` early.
3. `sum(durations) / len(durations)` computes the mean.
4. `round(..., 1)` rounds to 1 decimal place.

**Alternative approaches:**
- You could use `statistics.mean()` instead of `sum/len`. It handles the empty list by raising `StatisticsError`, which you would catch. The manual approach is clearer for beginners.
- You could use a loop instead of a list comprehension. Both work; the comprehension is more Pythonic.
- You could round with `f"{value:.1f}"` and convert back to float, but `round()` is simpler.

**Common pitfalls:**
- Not checking for an empty list before dividing. `sum([]) / len([])` raises `ZeroDivisionError`.
- Returning an int instead of a float. The test expects `15.0`, not `15`.
- Rounding to the wrong number of decimal places. The test expects 1 decimal place.

---

## 8. save_clean_csv(rows, csv_path)

**What it does:** Writes the clean rows to a CSV file with a header row.

**Why it matters:** The clean data needs to be saved so it can be imported into a database later.

**Approach used:**
```python
fieldnames = ["ride_id", "station", "rider_type", "bike_type",
              "day_type", "duration_min", "rating"]
with Path(csv_path).open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)
```

**How it works:**
1. `fieldnames` lists the columns in the order they should appear. This ensures the header is consistent even if the dictionary keys are in a different order.
2. `Path(csv_path).open("w", ...)` opens the file for writing. `newline=""` prevents double newlines on Windows.
3. `csv.DictWriter` creates a writer that maps dictionaries to rows.
4. `writeheader()` writes the header row.
5. `writerows(rows)` writes all data rows.

**Alternative approaches:**
- You could derive `fieldnames` from `rows[0].keys()` instead of hardcoding them. This is more flexible but assumes `rows` is not empty.
- You could use `csv.writer` with manual column ordering, but `DictWriter` is cleaner when working with dictionaries.

**Common pitfalls:**
- Forgetting `writeheader()`. The test checks that the first row is the header.
- Forgetting `newline=""`. On Windows, this causes blank lines between rows.
- Using `w+` mode instead of `w`. `w+` opens for reading and writing, which is unnecessary and can cause issues.

---

## Summary: The cleaning pipeline

```
generate_data.py  →  cityride_rides_messy.csv  (508 rows, 8 duplicates, 104 invalid)
        ↓
load_rides()     →  list of 508 dictionaries
        ↓
clean_rides()    →  396 clean rows, 112 removed
       ↓
save_clean_csv() →  cityride_rides_clean.csv
       ↓
DB Browser       →  SQLite database
       ↓
SQL queries      →  answers to the manager's hunches
```

## SQL queries you should write

1. **Average duration by day type** (checks hunch 1):
   ```sql
   SELECT day_type, AVG(duration_min) FROM rides GROUP BY day_type;
   ```

2. **Average rating by station** (checks hunch 2):
   ```sql
   SELECT station, AVG(rating) FROM rides GROUP BY station ORDER BY AVG(rating);
   ```

3. **Rides by rider type** (checks hunch 3):
   ```sql
   SELECT rider_type, COUNT(*), AVG(duration_min) FROM rides GROUP BY rider_type;
   ```

4. **Join rides and stations** (shows which station each ride started at):
   ```sql
   SELECT r.ride_id, r.station, s.area, s.capacity
   FROM rides r INNER JOIN stations s ON r.station = s.station;
   ```

5. **Filter by condition** (e.g., long rides on weekends):
   ```sql
   SELECT * FROM rides WHERE day_type = 'Weekend' AND duration_min > 30;
   ```

## What the tests taught you

- **Test-driven development:** You wrote nothing until a test told you what to do. The red/green cycle keeps you focused.
- **Incremental progress:** Fixing one function at a time is less overwhelming than trying to write everything at once.
- **Edge cases:** Tests check empty lists, unknown values, and boundary numbers (0, 1, 5). These are the cases that break real code.
- **Hints as scaffolding:** The hints under each red result are not answers; they are pointers. Reading them carefully teaches you to read error messages.