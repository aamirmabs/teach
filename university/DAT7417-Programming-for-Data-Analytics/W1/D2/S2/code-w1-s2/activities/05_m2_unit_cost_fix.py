# M2: Unit Cost. This file has 3 bugs. Fix one at a time.
# Check: 500, 100, 8 should give cost per unit £5.00 and total profit £300.00.
batch_cost = float(input("Total batch cost (£): "))
units = input("Units produced: ")
sell_price = float(input("Selling price per unit (£): "))

cost_per_unit = batch_cost / units
profit_per_unit = cost_per_unit - sell_price
total_profit = profit_per_unit * unit

print(f"Cost per unit: £{cost_per_unit:.2f}")
print(f"Total profit: £{total_profit:,.2f}")
