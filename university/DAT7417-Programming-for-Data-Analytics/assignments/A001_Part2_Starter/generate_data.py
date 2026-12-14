"""Generate the CityRide assessment data (synthetic, repeatable).

Run this file once. It writes two messy CSV files into the data folder.
The same seed always gives the same files.
"""
import csv
import random
from pathlib import Path

rnd = random.Random(7)
data_dir = Path(__file__).parent / "data"
data_dir.mkdir(exist_ok=True)

STATIONS = [
    ("Central", "City Centre", 24),
    ("Riverside", "Waterfront", 18),
    ("Park Gate", "North", 12),
    ("University", "West", 30),
    ("Harbour View", "Waterfront", 16),
    ("Station Road", "East", 20),
]
MISSPELLINGS = {"Central": "Cental", "Riverside": "Rivrside", "University": "Univesity"}


def pick(options):
    return options[int(rnd.random() * len(options))]


rides = []
for number in range(1, 201):
    station = pick(STATIONS)[0]
    rider = pick(["Member", "Member", "Casual"])
    bike = pick(["Standard", "Standard", "Electric"])
    day_type = pick(["Weekday", "Weekday", "Weekend"])
    minutes = int(5 + rnd.random() * 35)
    if day_type == "Weekend":
        minutes = minutes + 8
    rating = str(int(rnd.random() * 5) + 1)
    duration = str(minutes)

    if rnd.random() < 0.06:
        station = MISSPELLINGS.get(station, station)
    if rnd.random() < 0.10:
        station = station.lower()
    if rnd.random() < 0.08:
        station = " " + station + " "
    if rnd.random() < 0.03:
        station = ""
    if rnd.random() < 0.08:
        day_type = day_type.upper()
    if rnd.random() < 0.04:
        day_type = "Wkend"
    if rnd.random() < 0.04:
        duration = "abc"
    elif rnd.random() < 0.03:
        duration = "-5"
    elif rnd.random() < 0.03:
        duration = ""
    if rnd.random() < 0.03:
        rating = "9"
    elif rnd.random() < 0.02:
        rating = "0"
    elif rnd.random() < 0.03:
        rating = ""

    rides.append({
        "ride_id": "R" + str(1000 + number),
        "station": station,
        "rider_type": rider,
        "bike_type": bike,
        "day_type": day_type,
        "duration_min": duration,
        "rating": rating,
    })

for _ in range(8):
    copy = dict(rides[int(rnd.random() * len(rides))])
    rides.insert(int(rnd.random() * len(rides)), copy)

with open(data_dir / "cityride_rides_messy.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rides[0].keys()))
    writer.writeheader()
    writer.writerows(rides)

stations = []
for name, area, capacity in STATIONS:
    stations.append({"station": name.lower() if rnd.random() < 0.3 else name,
                     "area": area, "capacity": capacity})
stations.append(dict(stations[1]))
stations[2]["area"] = ""
stations.append({"station": "Depot", "area": "East", "capacity": 40})

with open(data_dir / "cityride_stations_messy.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["station", "area", "capacity"])
    writer.writeheader()
    writer.writerows(stations)

print("Wrote", len(rides), "ride rows and", len(stations), "station rows to", data_dir)
