"""CityRide cleaning tools: reference solution (staff only)."""
import csv
from pathlib import Path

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

DAY_TYPES = {"weekday": "Weekday", "weekend": "Weekend", "wkend": "Weekend"}


def standardise_station(raw):
    """Return the correct station name, or None if blank or unknown."""
    key = raw.strip().lower()
    return KNOWN_STATIONS.get(key)


def standardise_day_type(raw):
    """Return 'Weekday' or 'Weekend', or None if it is not recognised."""
    return DAY_TYPES.get(raw.strip().lower())


def parse_duration(text):
    """Return the ride length in minutes as a float, or None if invalid.

    Invalid means: blank, not a number, zero or negative.
    """
    try:
        minutes = float(text)
    except ValueError:
        return None
    if minutes <= 0:
        return None
    return minutes


def parse_rating(text):
    """Return the rating as an int from 1 to 5, or None if invalid."""
    try:
        rating = int(text)
    except ValueError:
        return None
    if rating < 1 or rating > 5:
        return None
    return rating


def load_rides(csv_path):
    """Return every row of the CSV file as a list of dictionaries."""
    with Path(csv_path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def clean_rides(raw_rows):
    """Return (clean_rows, removed_count).

    Keep the first row for each ride_id. Drop a row if its station, day type,
    duration or rating is invalid. Clean rows hold the tidy values.
    """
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


def average_duration(rows, day_type):
    """Return the average duration (1 decimal place) for one day type, or 0.0."""
    durations = [r["duration_min"] for r in rows if r["day_type"] == day_type]
    if not durations:
        return 0.0
    return round(sum(durations) / len(durations), 1)


def save_clean_csv(rows, csv_path):
    """Write the clean rows to a CSV file with a header row."""
    fieldnames = ["ride_id", "station", "rider_type", "bike_type",
                  "day_type", "duration_min", "rating"]
    with Path(csv_path).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
