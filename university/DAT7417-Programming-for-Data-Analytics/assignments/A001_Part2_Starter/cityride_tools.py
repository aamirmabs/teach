"""CityRide cleaning tools. Complete every function marked TODO.

Work from the top. After each function, run test_cityride_tools.py and read
the Hint under any red result.
"""
import csv
from pathlib import Path

# Lowercase spelling (including common typos) -> the correct station name.
KNOWN_STATIONS = {
    "central": "Central",
    "cental": "Central",
    "riverside": "Riverside",
    "rivrside": "Riverside",
    "park gate": "Park Gate",
    "university": "University",
    "univesity": "University",
    "harbour view": "Harbour View",
    "station road": "Station Road",
}

# Lowercase spelling -> the correct day type.
DAY_TYPES = {"weekday": "Weekday", "weekend": "Weekend", "wkend": "Weekend"}


def standardise_station(raw):
    """Return the correct station name, or None if blank or unknown."""
    # TODO: strip spaces, make lowercase, then look it up in KNOWN_STATIONS
    pass


def standardise_day_type(raw):
    """Return 'Weekday' or 'Weekend', or None if it is not recognised."""
    # TODO: same idea as the station function, using DAY_TYPES
    pass


def parse_duration(text):
    """Return the ride length in minutes as a float, or None if invalid.

    Invalid means: blank, not a number, zero or negative.
    """
    # TODO: try float(text); catch ValueError; reject numbers of 0 or less
    pass


def parse_rating(text):
    """Return the rating as an int from 1 to 5, or None if invalid."""
    # TODO: try int(text); catch ValueError; only accept 1 to 5
    pass


def load_rides(csv_path):
    """Return every row of the CSV file as a list of dictionaries."""
    # TODO: open with Path(csv_path).open(encoding="utf-8", newline="")
    #       and use csv.DictReader
    pass


def clean_rides(raw_rows):
    """Return (clean_rows, removed_count).

    Keep the first row for each ride_id. Drop a row if its station, day type,
    duration or rating is invalid. Clean rows hold the tidy values.
    """
    # TODO: loop over raw_rows, call your helper functions, build new dicts
    pass


def average_duration(rows, day_type):
    """Return the average duration (1 decimal place) for one day type, or 0.0."""
    # TODO: collect matching durations, then sum / len, rounded
    pass


def save_clean_csv(rows, csv_path):
    """Write the clean rows to a CSV file with a header row."""
    # TODO: csv.DictWriter, writeheader(), writerows(rows)
    pass
