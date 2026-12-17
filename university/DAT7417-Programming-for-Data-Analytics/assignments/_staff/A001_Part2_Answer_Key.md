# A001 Part 2: Staff Answer Key (do not give to students)

Run in Python 3.12. The generator uses `random.Random(7)`, so the files are identical on every run.

## File checks

| File | SHA-256 |
| --- | --- |
| `cityride_rides_messy.csv` | `0639e69fd038a95cd09a818d939f7404d9d4f976ba5d0941c2803aa9a0d8a676` |
| `cityride_stations_messy.csv` | `6b964527a7f25cd7cbe0257457850ee1680dc6e4ce6c99d3097102b2996f134b` |

## What is in the rides file

- 508 rows in total, of which 8 are repeated ride IDs
- 104 further rows are dropped for an invalid value: 50 bad durations (`abc`, `-5` or blank), 39 bad ratings (`9`, `0` or blank), 18 blank or unknown stations
- Result: 396 clean rows, 112 removed
- Station names also contain lowercase, extra spaces and typos (`Cental`, `Rivrside`, `Univesity`); day types contain upper case and `Wkend`

## What is in the stations file

8 rows: one lowercase `riverside` repeated, one blank area for Park Gate, one `Depot` station that no ride uses, and some lowercase names.

## Expected figures after cleaning

| Check | Value |
| --- | --- |
| Average ride, weekday | 21.2 minutes |
| Average ride, weekend | 28.6 minutes |
| Rides by station | Central 73, Riverside 67, Harbour View 69, University 65, Park Gate 61, Station Road 61 |
| Average rating by station | Harbour View 2.64, Riverside 3.10, Station Road 3.15, Central 2.90, University 2.95, Park Gate 3.25 |
| Member rides and average length | 257 rides, 23.9 minutes |
| Casual rides and average length | 139 rides, 23.4 minutes |

The weekend gap is built into the data. The rating and rider-type differences are small, so students should describe them with care.

## Tests

14 tests: all pass against `cityride_tools_reference.py`; 13 fail and 1 passes (the file-exists check) against the student stubs.

## Notes for the build

- Keep `_staff/` out of every student zip.
- Students create the `data/` folder themselves by running `generate_data.py`; it can also be committed.
