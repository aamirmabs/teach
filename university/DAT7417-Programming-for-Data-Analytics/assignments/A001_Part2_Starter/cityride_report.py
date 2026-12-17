"""CityRide report script.

Uses cityride_tools to load, clean and report on the ride data.

Run with: python cityride_report.py
"""

import sys
from pathlib import Path

import cityride_tools as ct


def main():
    rides_path = Path("data/cityride_rides_messy.csv")

    # TODO: Add error handling here.
    # What happens if the file is missing? Print a clear message and exit.
    # What happens if the file is empty? Handle that too.

    # 1. Load the rides file
    raw_rows = ct.load_rides(rides_path)

    # 2. Clean it
    clean_rows, removed = ct.clean_rides(raw_rows)
    print(f"Kept {len(clean_rows)} rows, removed {removed} rows.")

    # 3. Print average ride length for weekdays and weekends
    weekday_avg = ct.average_duration(clean_rows, "Weekday")
    weekend_avg = ct.average_duration(clean_rows, "Weekend")
    print(f"Average ride length: Weekday {weekday_avg} min, Weekend {weekend_avg} min.")

    # 4. Save the clean rows
    ct.save_clean_csv(clean_rows, "cityride_rides_clean.csv")
    print("Saved clean data to cityride_rides_clean.csv")


if __name__ == "__main__":
    main()