
# Create the itinerary with EXACT same lengths (37 rows total)
data = [
    ['Dec 20', 'Saturday', '10:00 am', 'Arrive at Euston Station', 'Euston Station', '~20 miles', '-', '0', 'London arrival'],
    ['Dec 20', 'Saturday', '11:00 am', 'Travel to Ibis Heathrow Hotel', 'Euston → Heathrow', '20 miles', '45-60 min', 'Transport', 'Tube: Piccadilly Line'],
    ['Dec 20', 'Saturday', '12:00 pm', 'Check-in & Rest (1 hour only)', 'Ibis Heathrow', '-', '-', '0', 'Reduced rest time - early departure'],
    ['Dec 20', 'Saturday', '2:00 pm', 'Depart hotel for central London', 'Ibis Heathrow', '-', '-', '0', 'Early departure to maximize time'],
    ['Dec 20', 'Saturday', '2:45 pm', 'Travel to Southbank Centre', 'Hotel → Southbank', '~15 miles', '45-60 min', 'Transport', 'Tube from Heathrow'],
    ['Dec 20', 'Saturday', '5:30 pm', 'Southbank Winter Market & Winter Light Trail (FREE)', 'Southbank Centre, SE1', '~15 miles', 'As above', '0', 'Outdoor light trail + seasonal markets'],
    ['Dec 20', 'Saturday', '7:30 pm', 'Travel back to hotel', 'Southbank → Ibis', '~15 miles', '45-60 min', 'Transport', 'Evening return'],
    ['Dec 21', 'Sunday', '7:30 am', 'Depart hotel early', 'Ibis Heathrow', '-', '-', '0', 'Early start for Southall'],
    ['Dec 21', 'Sunday', '8:15 am', 'SOUTHALL BREAKFAST 1 (Raunka Punjab Diyan/Saravanaa Bhavan)', 'Southall, UB1', '~6 miles', '~20-25 min', '6-8', 'Halwa puri, parathas, dosa, idli - budget breakfast'],
    ['Dec 21', 'Sunday', '9:30 am', 'Explore Southall Broadway (shops, sweets, grocers)', 'Southall, UB1', 'Local', '~10 min walk', '0', 'Indian shops, sweets, grocers'],
    ['Dec 21', 'Sunday', '10:30 am', 'Travel to Natural History Museum', 'Southall → South Ken', '~12 miles', '~50 min', 'Transport', 'Piccadilly Line to South Kensington'],
    ['Dec 21', 'Sunday', '11:00 am', 'Natural History Museum (FREE)', 'Natural History Museum, SW7', '~12 miles', '-', '0', 'Dinosaurs, family exhibits, world-class displays'],
    ['Dec 21', 'Sunday', '1:30 pm', 'Lunch near South Kensington', 'South Kensington area', 'Local', 'Walk', '8-12', 'Casual café or museum café'],
    ['Dec 21', 'Sunday', '2:30 pm', 'Continue Natural History Museum or explore area', 'South Kensington, SW7', '-', '-', '0', 'More exhibits or local exploration'],
    ['Dec 21', 'Sunday', '4:00 pm', 'Travel to Trafalgar Square', 'South Ken → Trafalgar', '~2 miles from museum', '~20 min', 'Transport', 'Tube: District Line'],
    ['Dec 21', 'Sunday', '4:30 pm', 'Trafalgar Square Christmas Tree & FREE Carol Singing', 'Trafalgar Square, WC2', '~16 miles', 'As above', '0', 'Iconic tree, festive carols, street performers'],
    ['Dec 21', 'Sunday', '6:00 pm', 'Travel back to hotel', 'Trafalgar → Ibis', '~15 miles', '45-60 min', 'Transport', 'Piccadilly Line return'],
    ['Dec 21', 'Sunday', '7:30 pm', 'Back at hotel - dinner & rest', 'Ibis Heathrow', '-', '-', '0', 'End of Day 21'],
    ['Dec 22', 'Monday', '7:30 am', 'Depart hotel early', 'Ibis Heathrow', '-', '-', '0', 'Early start for Southall'],
    ['Dec 22', 'Monday', '8:15 am', 'SOUTHALL BREAKFAST 2 (Brilliant/Raunka Punjab Diyan)', 'Southall, UB1', '~6 miles', '~20-25 min', '6-8', 'Return to authentic Indian breakfast - budget meal'],
    ['Dec 22', 'Monday', '9:30 am', 'Explore Southall Broadway (shops, grocers, sweets)', 'Southall, UB1', 'Local', '~10 min walk', '0', 'More shopping and local exploration'],
    ['Dec 22', 'Monday', '10:15 am', 'Travel to IFS Cloud Royal Docks', 'Southall → Royal Docks', '~12 miles', '~40-45 min', 'Transport', 'Tube: Piccadilly → Bank → DLR to Royal Victoria'],
    ['Dec 22', 'Monday', '11:00 am', 'IFS Cloud Observation Pod (10 mins, 135m views)', 'Royal Docks, E16', '~12 miles', '-', '22-25', 'Aerial views of London from 135m observation pod'],
    ['Dec 22', 'Monday', '12:15 pm', 'Travel to Tower Bridge', 'Royal Docks → Tower Bridge', '~4 miles', '~16 min DLR', 'Transport', 'DLR: Royal Victoria → Tower Gateway (direct)'],
    ['Dec 22', 'Monday', '12:45 pm', 'Tower Bridge & Budget Lunch', 'Tower Bridge, E1', '~13 miles', 'As above', '7-10', 'Maroosh (Lebanese), Madhu\'s (Indian), kebab stalls'],
    ['Dec 22', 'Monday', '2:00 pm', 'Travel to Camden Market', 'Tower Bridge → Camden', '~7 miles', '~30-35 min', 'Transport', 'Tube or bus to North London'],
    ['Dec 22', 'Monday', '2:45 pm', 'Camden Market (FREE) - street food, music, stalls', 'Camden Market, NW1', '~18 miles', 'As above', '0', 'Unique stalls, live music, family atmosphere'],
    ['Dec 22', 'Monday', '5:30 pm', 'Travel back to hotel', 'Camden → Ibis', '~18 miles', '45-60 min', 'Transport', 'Tube from Camden'],
    ['Dec 22', 'Monday', '6:45 pm', 'Back at hotel - dinner & rest', 'Ibis Heathrow', '-', '-', '0', 'End of Day 22'],
    ['Dec 23', 'Tuesday', '7:30 am', 'Light breakfast/snacks at hotel', 'Ibis Heathrow', 'Local', '-', '0', 'Pack snacks for Winter Wonderland'],
    ['Dec 23', 'Tuesday', '10:00 am', 'Travel to Hyde Park', 'Hotel → Hyde Park', '~15 miles', '~45-55 min', 'Transport', 'Tube: Heathrow → Piccadilly → Hyde Park Corner'],
    ['Dec 23', 'Tuesday', '10:30 am', 'Winter Wonderland Hyde Park (10am-3pm, pre-booked)', 'Hyde Park, W1A', '~15 miles', '-', '45-60', 'PRE-BOOKED timed entry. Rides, ice skating, festive food'],
    ['Dec 23', 'Tuesday', '3:00 pm', 'Exit Winter Wonderland', 'Hyde Park, W1A', '-', '-', '0', 'Move to lunch area'],
    ['Dec 23', 'Tuesday', '3:30 pm', 'Lunch near Hyde Park (budget Indian/Arabic)', 'Knightsbridge/South Ken', 'Local', '~10-15 min walk', '9-12', 'Maroosh, Madhu\'s, kebabs ~£9-12 per person'],
    ['Dec 23', 'Tuesday', '4:30 pm', 'Walk Kensington Gardens (FREE) & Christmas lights', 'Kensington Gardens, W8', '~14 miles', 'Walk', '0', 'Scenic walks, festive lights, family-friendly'],
    ['Dec 23', 'Tuesday', '5:30 pm', 'Travel back to hotel', 'Gardens → Ibis', '~15 miles', '45-60 min', 'Transport', 'Tube back to Heathrow'],
    ['Dec 23', 'Tuesday', '6:45 pm', 'Back at hotel - rest', 'Ibis Heathrow', '-', '-', '0', 'End of Day 23'],
    ['Dec 24', 'Wednesday', '8:00 am', 'Breakfast & pack at hotel', 'Ibis Heathrow', 'Local', '-', '0', 'Prepare for departure'],
    ['Dec 24', 'Wednesday', '11:30 am', 'Check out of hotel', 'Ibis Heathrow', '-', '-', '0', 'Final check-out'],
    ['Dec 24', 'Wednesday', '12:00 pm', 'Travel to Euston Station', 'Ibis → Euston', '~20 miles', '45-60 min', 'Transport', 'Tube: Piccadilly Line'],
    ['Dec 24', 'Wednesday', '1:00 pm', 'Depart London', 'Euston Station', '-', '-', '0', 'Final departure']
]

# Create DataFrame
import pandas as pd
columns = ['Date', 'Day', 'Time', 'Activity', 'Location', 'Distance from Hotel', 'Travel Time', 'Cost per Person (GBP)', 'Notes']
df = pd.DataFrame(data, columns=columns)

print("✓ Table created successfully with", len(df), "rows\n")
print(df.to_string(index=False))
print("\n" + "="*200)
print("COPY THE ABOVE TABLE TO EXCEL")
print("="*200)


# Export to Excel
df.to_excel("itinerary.xlsx", index=False)
print("Excel file created successfully with", len(df), "rows\n")