# Medium task M3: sales total fix-it. This file has 2 problems.
# One gives a red error. The other gives no error, only a wrong total.
# Check value: 5 days of 100 each -> Total sales: 500.0
days = int(input("How many days? "))
for day in range(1, days):
    sales = float(input(f"Sales for day {day}: "))
    total = total + sales
print(f"Total sales: {total}")
