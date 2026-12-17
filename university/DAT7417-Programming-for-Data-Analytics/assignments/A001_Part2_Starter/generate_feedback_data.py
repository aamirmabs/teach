"""Generate CityRide feedback data (synthetic, repeatable).

Run this file once. It writes one messy CSV file into the data folder.
The same seed always gives the same file.
"""
import csv
import random
from pathlib import Path

rnd = random.Random(42)
data_dir = Path(__file__).parent / "data"
data_dir.mkdir(exist_ok=True)

CATEGORIES = ["Bike", "Station", "App"]
MISSPELLINGS = {"Bike": "bike", "Station": "station", "App": "app"}

feedback = []
for number in range(1, 81):
    ride_id = "R" + str(1000 + rnd.randint(1, 200))
    # Random date in Jan-Feb 2026
    day = rnd.randint(1, 28)
    month = rnd.choice([1, 2])
    date = f"2026-{month:02d}-{day:02d}"
    category = rnd.choice(CATEGORIES + CATEGORIES + ["Bike"])  # Bike more common
    comment = rnd.choice([
        "Great experience",
        "Needs improvement",
        "Broken bike",
        "Station full",
        "App crashed",
        "Easy to use",
        "Late return",
        "Clean bike",
    ])

    # Introduce messiness
    if rnd.random() < 0.10:
        ride_id = ride_id.lower()
    if rnd.random() < 0.08:
        category = category.upper()
    if rnd.random() < 0.06:
        category = category.lower()
    if rnd.random() < 0.05:
        category = " " + category + " "
    if rnd.random() < 0.04:
        date = ""
    if rnd.random() < 0.03:
        category = ""
    if rnd.random() < 0.05:
        ride_id = ""

    feedback.append({
        "ride_id": ride_id,
        "date": date,
        "category": category,
        "comment": comment,
    })

# Add 5 duplicate rows
for _ in range(5):
    copy = dict(feedback[rnd.randint(0, len(feedback) - 1)])
    feedback.insert(rnd.randint(0, len(feedback)), copy)

with open(data_dir / "cityride_feedback_messy.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["ride_id", "date", "category", "comment"])
    writer.writeheader()
    writer.writerows(feedback)

print("Wrote", len(feedback), "feedback rows to", data_dir)