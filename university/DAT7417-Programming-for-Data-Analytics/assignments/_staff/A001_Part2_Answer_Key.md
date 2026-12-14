# A001 Part 2: Staff Answer Key (do not give to students)

Run in Python 3.12. The generator uses `random.Random(7)`, so the files are identical on every run.

## File checks

| File | SHA-256 |
| --- | --- |
| `cityride_rides_messy.csv` | `2661714f5a9d23b73daae1a8f9c9995f77207153658bb9f957a6a5900d53ad15` |
| `cityride_stations_messy.csv` | `6f8c0140e9ab96bd0ce85aa261050bca506b440cc72544d5c4a50f53b20df0be` |

## What is in the rides file

- 208 rows in total, of which 8 are repeated ride IDs
- 42 further rows are dropped for an invalid value: 23 bad durations (`abc`, `-5` or blank), 15 bad ratings (`9`, `0` or blank), 6 blank or unknown stations
- Result: 158 clean rows, 50 removed
- Station names also contain lowercase, extra spaces and typos (`Cental`, `Rivrside`, `Univesity`); day types contain upper case and `Wkend`

## What is in the stations file

8 rows: one lowercase `riverside` repeated, one blank area for Park Gate, one `Depot` station that no ride uses, and some lowercase names.

## Expected figures after cleaning

| Check | Value |
| --- | --- |
| Average ride, weekday | 21.5 minutes |
| Average ride, weekend | 29.2 minutes |
| Rides by station | Central 35, Riverside 28, University 26, Harbour View 26, Park Gate 24, Station Road 19 |
| Average rating by station | Harbour View 2.62, Riverside 3.00, Station Road 3.05, Central 3.06, University 3.08, Park Gate 3.38 |
| Member rides and average length | 100 rides, 24.6 minutes |
| Casual rides and average length | 58 rides, 23.2 minutes |

The weekend gap is built into the data. The rating and rider-type differences are small, so students should describe them with care.

## Tests

14 tests: all pass against `cityride_tools_reference.py`; 13 fail and 1 passes (the file-exists check) against the student stubs.

## Notes for the build

- Keep `_staff/` out of every student zip.
- Students create the `data/` folder themselves by running `generate_data.py`; it can also be committed.
