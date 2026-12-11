# Week 1, Day 2 - Solutions: Python Basics in PyCharm
**Module:** DAT7417 | *Released at end of session for self-checking*

---

## Easy Tier

### E1 - `profile_card.py`
```python
full_name = input("Full name: ").strip().title()
module_code = input("Module code: ").strip().upper()
target_score = int(input("Target score (0-100): "))

print(f"Student: {full_name}")
print(f"Module:  {module_code}")
print(f"Target:  {target_score}%")
```

### E2 - `appt_confirm.py`
```python
patient = input("Patient name: ").strip().title()
doctor = input("Doctor name: ").strip().title()
appt_time = input("Appointment time: ").strip()

print(f"Confirmation: {patient} is booked with Dr {doctor} at {appt_time}.")
```

### E3 - `gbp_to_eur.py`
```python
gbp = float(input("Amount in GBP (£): "))
eur = gbp * 1.17
print(f"£{gbp:,.2f} = €{eur:,.2f}")
```

---

## Medium Tier

### M1 - `temp_converter.py`
```python
celsius = float(input("Temperature (°C): "))
fahrenheit = (celsius * 9 / 5) + 32
print(f"{celsius:.1f}°C = {fahrenheit:.1f}°F")
```

### M2 - `unit_cost.py`
```python
batch_cost = float(input("Total batch cost (£): "))
units = int(input("Units produced: "))
sell_price = float(input("Selling price per unit (£): "))

cost_per_unit = batch_cost / units
profit_per_unit = sell_price - cost_per_unit
total_profit = profit_per_unit * units

print(f"Cost/unit: £{cost_per_unit:.2f}")
print(f"Profit/unit: £{profit_per_unit:.2f}")
print(f"Total batch profit: £{total_profit:,.2f}")
```

### M3 - `bottle_packer.py`
```python
total_ml = int(input("Total water (ml): "))
full_bottles = total_ml // 500
remainder_ml = total_ml % 500
print(f"{full_bottles} full bottles, {remainder_ml} ml remaining")
```

---

## Hard Tier

### H1 - `receipt.py`
```python
name1 = input("Item 1 name: ").strip().title()
price1 = float(input("Item 1 price (£): "))
qty1 = int(input("Item 1 qty: "))

name2 = input("Item 2 name: ").strip().title()
price2 = float(input("Item 2 price (£): "))
qty2 = int(input("Item 2 qty: "))

name3 = input("Item 3 name: ").strip().title()
price3 = float(input("Item 3 price (£): "))
qty3 = int(input("Item 3 qty: "))

line1, line2, line3 = price1 * qty1, price2 * qty2, price3 * qty3
subtotal = line1 + line2 + line3
vat = subtotal * 0.20
grand_total = subtotal + vat

print(f"\n{'Item':<20}{'Total (£)':>10}")
print("-" * 30)
print(f"{name1:<20}{line1:>10.2f}")
print(f"{name2:<20}{line2:>10.2f}")
print(f"{name3:<20}{line3:>10.2f}")
print("-" * 30)
print(f"{'Subtotal':<20}{subtotal:>10.2f}")
print(f"{'VAT (20%)':<20}{vat:>10.2f}")
print(f"{'Grand Total':<20}{grand_total:>10.2f}")
```

### H2 - `clean_survey.py`
```python
raw = input("Enter messy amount (e.g. '  £1,250.50  '): ")
cleaned = float(raw.strip().replace("£", "").replace(",", ""))
service_fee = cleaned * 0.15
print(f"Cleaned amount: £{cleaned:,.2f} | 15% service fee: £{service_fee:,.2f}")
```

### H3 - `trip_cost.py`
```python
distance = float(input("Distance (miles): "))
mpg = float(input("Car MPG: "))
price_per_litre = float(input("Fuel price per litre (£): "))

gallons_needed = distance / mpg
litres_needed = gallons_needed * 4.54609
total_cost = litres_needed * price_per_litre
cost_per_mile = total_cost / distance

print(f"Litres needed: {litres_needed:.2f} L")
print(f"Total trip cost: £{total_cost:.2f}")
print(f"Cost per mile: £{cost_per_mile:.2f}")
```

---

## Take-Home Self-Study Solutions
1. **BMI (`bmi_calc.py`):** `bmi = weight_kg / (height_m ** 2)` → `print(f"BMI: {bmi:.1f}")`.
2. **Time (`time_convert.py`):** `hours = mins // 60`, `rem = mins % 60` → `print(f"{hours} hours and {rem} minutes")`.
3. **Split Bill (`split_bill.py`):** `per_person = (bill * (1 + tip_pct / 100)) / diners`.
4. **Debug Challenge:** cast `float(input("Price: "))`, add leading `f` to `print(f"...")`, fix typo `totl` → `total`.
